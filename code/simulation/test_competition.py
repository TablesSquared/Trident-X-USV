"""Checks the competition program (code/main.py) against the simulated SDK in marlin.py.

Run from the repository root:  python code/simulation/test_competition.py
"""
import contextlib
import importlib.util
import io
import sys
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import marlin  # noqa: E402

marlin.World.LEFT_PORT = "M5"
clock = marlin.SimClock()
fake_time = types.ModuleType("time")
fake_time.time, fake_time.sleep = clock.time, clock.sleep
sys.modules["time"] = fake_time


def new_world(**kw):
    marlin.Robot.world = clock.world = marlin.World(**kw)
    return marlin.Robot.world


def quiet(fn, *a, **kw):
    with contextlib.redirect_stdout(io.StringIO()):
        return fn(*a, **kw)


spec = importlib.util.spec_from_file_location("competition", HERE.parent / "main.py")
main = importlib.util.module_from_spec(spec)
new_world()
quiet(spec.loader.exec_module, main)

# [cheesecake] calibration, then turning to heading 0, for both gyro signs
for sign in (1, -1):
    settled, times = 0, []
    for trial in range(10):
        new_world(heading=float(trial * 71 % 360), seed=trial, gyro_sign=sign)
        t0 = clock.t
        main.auto_calibration = quiet(main.auto_calibrate_compass, calibration_runtime_sec=10, speed=80)

        def guarded_sleep(dt):
            if clock.t - t0 > 60:
                raise TimeoutError
            clock.sleep(dt)

        fake_time.sleep = guarded_sleep
        try:
            quiet(main.turn_to_direction, 0)
            settled += 1
            times.append(clock.t - t0)
        except TimeoutError:
            pass
        fake_time.sleep = clock.sleep
    span = f"{min(times):.1f}-{max(times):.1f} s of the 20 s autonomous period" if times else "timed out"
    print(f"calibrate + turn, gyro sign {sign:+d}: {settled}/10 settle, {span}")

# [cheesecake] move() with the signal already below the floor, so only the braking part runs
marlin.RSSI_PEAK = -80.0
new_world()
try:
    quiet(main.move, speed=50, rssi_floor=-70)
    print("move(): completed")
except Exception as exc:
    print(f"move(): {type(exc).__name__}: {exc}")

# [cheesecake] duty signs for "forward" in the two phases
w = new_world()
ticks = iter([True, False])
type(main.robot).running = property(lambda self: next(ticks), lambda self, v: None)
main.robot.__dict__.pop("running", None)
main.left_stick_x.value, main.left_stick_y.value = 0.0, 50.0
quiet(main.driver, main.robot)
print("driver, stick forward 50:", {k: w.duty[k] for k in ("M5", "M4", "M8", "M1")})
print("move() forward sends +speed to M5 and M8 only")
