"""Offline module tests of main.py against the simulated SDK in marlin.py (same folder).

main.py is imported unchanged; only `marlin` and `time` are substituted. Results are written to
05_test_data_and_analysis/derived/software_simulation_results.json and printed as a summary.

Run from the repository root:  python 05_test_data_and_analysis/software_simulation/test_main_simulation.py
"""
import contextlib
import importlib.util
import io
import json
import os
import sys
import types

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import marlin  # noqa: E402  (the simulated SDK)

clock = marlin.SimClock()
fake_time = types.ModuleType("time")
fake_time.time, fake_time.sleep = clock.time, clock.sleep
sys.modules["time"] = fake_time


def load_main():
    spec = importlib.util.spec_from_file_location("main_under_test", os.path.join(ROOT, "main.py"))
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod


def new_world(**kw):
    w = marlin.World(**kw)
    marlin.Robot.world = w
    clock.world = w
    return w


def quiet(fn, *a, **kw):
    with contextlib.redirect_stdout(io.StringIO()):
        return fn(*a, **kw)


def ang_err(a, b):
    return abs((a - b + 180) % 360 - 180)


main = load_main()
results = {}

# T1 compass calibration and heading accuracy ------------------------------------------------
new_world(heading=0.0, seed=1)
t0 = clock.t
cal = quiet(main.auto_calibrate_compass, calibration_runtime_sec=15, speed=80)
cal_time = clock.t - t0
main.robot.thruster(main.LEFT).set_duty(0)
main.robot.thruster(main.RIGHT).set_duty(0)
errs = []
for h in range(0, 360, 5):
    w = new_world(heading=float(h), seed=h)
    errs.append(ang_err(main.get_heading(main.robot.imu(main.IMU_PORT).read, cal), h))
results["T1_calibration"] = {
    "duration_s": round(cal_time, 1),
    "offset_found": [round(cal["offset_x"], 2), round(cal["offset_y"], 2)],
    "offset_true": list(marlin.HARD_IRON),
    "scale_found": [round(cal["scale_x"], 3), round(cal["scale_y"], 3)],
    "heading_error_max_deg": round(max(errs), 1),
    "heading_error_mean_deg": round(sum(errs) / len(errs), 2),
}

# T2 heading-error wrap used by turn_to_direction ----------------------------------------------
wrap = lambda target, cur: (target - cur + 180) % 360 - 180
cases = [(10, 350, 20), (350, 10, -20), (0, 180, -180), (90, 90, 0), (270, 0, -90)]
results["T2_wrap"] = {"cases": [[t, c, wrap(t, c), e] for t, c, e in cases],
                      "all_pass": all(wrap(t, c) == e for t, c, e in cases)}

# T3 beacon scan: does the best heading point at the Beacon? -----------------------------------
main.auto_calibration = cal
scan = {}
for noise in (1.0, 3.0, 6.0):
    hits, worst, durations = 0, 0, []
    for trial in range(20):
        bearing = (trial * 37) % 360
        new_world(heading=float((trial * 53) % 360), beacon_bearing=float(bearing), rssi_noise=noise, seed=100 + trial)
        t0 = clock.t
        _, best = quiet(main.scan, 80, 9)
        durations.append(clock.t - t0)
        e = ang_err(best, bearing)
        worst = max(worst, e)
        hits += e <= 20
    scan[f"noise_{noise:g}dB"] = {"within_20deg": f"{hits}/20", "worst_error_deg": round(worst, 1),
                                  "mean_duration_s": round(sum(durations) / len(durations), 1)}
results["T3_scan"] = scan

# T4 heading controller, for both possible gyro sign conventions --------------------------------
turn = {}
for sign in (1, -1):
    settled, times, finals = 0, [], []
    for trial in range(10):
        start, target = float((trial * 71) % 360), float((trial * 113 + 40) % 360)
        new_world(heading=start, seed=200 + trial, gyro_sign=sign)
        t0 = clock.t
        deadline = 60.0

        def guarded_sleep(dt, _t0=t0):
            if clock.t - _t0 > deadline:
                raise TimeoutError
            clock.sleep(dt)

        fake_time.sleep = guarded_sleep
        try:
            quiet(main.turn_to_direction, target, increment=100, tolerance=5)
            settled += 1
            times.append(clock.t - t0)
            finals.append(ang_err(marlin.Robot.world.heading, target))
        except TimeoutError:
            pass
        finally:
            fake_time.sleep = clock.sleep
    turn[f"gyro_sign_{'+' if sign > 0 else '-'}"] = {
        "settled": f"{settled}/10",
        "mean_time_s": round(sum(times) / len(times), 1) if times else None,
        "max_final_error_deg": round(max(finals), 1) if finals else None,
    }
results["T4_turn"] = turn

# T5 autonomous without prior calibration (limitation L1) --------------------------------------
main.auto_calibration = None
new_world(seed=300)
try:
    quiet(main.autonomous, main.robot)
    results["T5_autonomous_uncalibrated"] = "ran without error"
except Exception as exc:  # noqa: BLE001 - we want to record whatever the code raises
    results["T5_autonomous_uncalibrated"] = f"{type(exc).__name__}: {exc}"

# T6 driver dead-zone with a nearly centred stick (limitation L3) ------------------------------
main.auto_calibration = cal
w = new_world(seed=400)
main.left_stick_x.value, main.left_stick_y.value = 0.0, 0.03
calls = {"n": 0}


class StopAfterTwoLoops(marlin.Robot):
    # driver() loops on `robot.running` with no sleep; end it after two passes.
    @property
    def running(self):
        calls["n"] += 1
        return calls["n"] < 3

    @running.setter
    def running(self, value):
        pass


original_class = main.robot.__class__
main.robot.__dict__.pop("running", None)
main.robot.__class__ = StopAfterTwoLoops
try:
    quiet(main.driver, main.robot)
finally:
    main.robot.__class__ = original_class
    main.robot.running = True
results["T6_driver_deadzone"] = {"stick_y": 0.03, "duty_M1": w.duty["M1"], "duty_M8": w.duty["M8"]}

# T7 autonomous time budget ---------------------------------------------------------------------
budget = results["T3_scan"]["noise_3dB"]["mean_duration_s"] + 1.0  # scan + 1 s settle pause in scan()
turn_t = results["T4_turn"]["gyro_sign_-"]["mean_time_s"] or results["T4_turn"]["gyro_sign_+"]["mean_time_s"] or 0
results["T7_time_budget_s"] = {"calibration_if_run_in_auto": results["T1_calibration"]["duration_s"],
                               "scan_incl_pause": round(budget, 1), "turn": turn_t,
                               "remaining_of_20s_without_calibration": round(20 - budget - turn_t, 1)}

out = os.path.join(ROOT, "05_test_data_and_analysis", "derived", "software_simulation_results.json")
with open(out, "w") as f:
    json.dump(results, f, indent=2)
print(json.dumps(results, indent=2))
