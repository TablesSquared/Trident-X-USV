# Software Testing and Validation

| | |
|---|---|
| Pillar / section | 2.4 |
| Status | Module-level testing done **in simulation**. Pool and hardware test records are still pending (register C6) |
| Code under test | [`main.py`](../main.py), unchanged (proof of concept) |
| Test harness | [`software_simulation/marlin.py`](../05_test_data_and_analysis/software_simulation/marlin.py) (a simulated stand-in for the MARLIN SDK) and [`test_main_simulation.py`](../05_test_data_and_analysis/software_simulation/test_main_simulation.py) |
| Results | [software_simulation_results.json](../05_test_data_and_analysis/derived/software_simulation_results.json) |

## 1. Approach

Hardware and pool logs are not available, so `main.py`'s algorithms were exercised offline. A simulated SDK stands in for the real one:
- **What is simulated:** a yaw model of the boat; a magnetometer with deliberate hard- and soft-iron distortion; a gyro; and a directional Beacon signal (RSSI) with adjustable noise.
- **Time:** the clock advances only when the code calls `sleep`.
- **What runs:** `main.py` is imported unchanged, and its own functions are called directly.

> **What this does and does not show.** The tests check the **logic** of the code: does the calibration maths work, does the scan find the strongest direction, does the controller settle? **They do not show real-world performance.** Every physical constant in the simulator is an assumption **[A]**: about 90°/s yaw at full duty with a 0.3 s lag, a 12 dB front-to-back receiver pattern, and the noise levels. Pool testing is still required.

## 2. Test levels and results

**Table 2.4-1 — Module and integration tests (simulation, 30 Oct 2026)**

| ID | Level | Test | Pass criterion | Result |
|---|---|---|---|---|
| T1 | Module | `auto_calibrate_compass` + `get_heading`, with a hard-iron offset of (12, −7) and soft-iron gains of (1.25, 0.85) | Heading within ±5° over 0–355° | **Pass.** Offsets recovered as (12.04, −7.30); max heading error **2°**, mean 0.43°. The calibration spin takes **15 s** |
| T2 | Module | Heading-error wrap `(target − current + 180) % 360 − 180` | Correct shortest-turn sign at 0/360 and 180 | **Pass**, 5/5 cases |
| T3 | Integration | `scan()` finds the Beacon bearing, 20 random set-ups per noise level | Best heading within ±20° of the true bearing | 1 dB noise: **17/20**; 3 dB: **13/20**; 6 dB: **10/20**. Worst error 62°. Each scan takes about 6.3 s |
| T4 | Integration | `turn_to_direction()` settles, 10 random turns, **tested for both possible gyro sign conventions** | Settles within 60 s | gyro sign **+**: **0/10, never settles**. Gyro sign **−**: **10/10** settle, mean **7.2 s**, final error ≤ 7.4° |
| T5 | System | `autonomous()` without prior calibration | Runs | **Fails:** `TypeError: 'NoneType' object is not subscriptable` (confirms L1) |
| T6 | Module | Driver dead-zone, stick y = 0.03 (nearly centred) | Thrusters stay at 0 | **Fails:** duties ±0.03 are sent, so there is no dead-zone (confirms L3) |
| T7 | System | Autonomous time budget | Scan + turn + approach + return ≤ 20 s | Scan 7.3 s (with its 1 s pause) + turn 7.2 s = **14.5 s**, leaving **5.5 s** for approach and return. Running calibration inside Auto (15 s) cannot fit |

## 3. Findings

1. **Compass calibration is sound** (T1). The hard- and soft-iron method recovers the simulated distortion accurately. Its cost is a 15 s spin, which is why it has to run **before** the match (L1, T5, T7).
2. **The scan works but is sensitive to noise** (T3). Keeping the single strongest sample means one noisy spike can win, and accuracy drops from 85 % to 50 % as the noise rises from 1 to 6 dB.
   - The commented-out median-of-9 filter ([main.py:129](../main.py:129)) is the obvious next step to test.
   - This is also why the **wire-configuration improvements** matter ([wire_configuration_experimentation.md](wire_configuration_experimentation.md)): a stronger, steadier signal raises the scan's hit rate.
3. **The braking logic depends on the IMU's sign convention** (T4, new finding).
   - When `gyro_z > 0`, the code fires the same thrust pattern that `turn_to_direction` uses to turn towards *increasing* heading.
   - So the brake only opposes the rotation if a **positive gyro rate means the compass heading is decreasing**. With the opposite convention the "brake" accelerates the spin and the turn never settles.
   - **Check on the robot:** rotate it by hand and see whether `gyro_z` and `get_heading()` change in opposite directions (register C7).
4. **The final heading error (≤ 7.4°) slightly exceeds the 5° tolerance** (T4). The loop stops once the error is within 5° and the rate is under 5, and the boat then coasts. That is acceptable for pointing at a Beacon.
5. **Known limitations L1 and L3 are confirmed by execution** (T5, T6). The full list is in [software_architecture.md §6](software_architecture.md#6-known-limitations-of-the-proof-of-concept).

## 4. Hardware and pool testing

**Table 2.4-2 — Tests still needed on the real robot**

| Test | Pass criterion | Status |
|---|---|---|
| Gyro vs compass sign check (finding 3) | `gyro_z` sign known; braking opposes rotation | [U] |
| Heading vs a phone compass after calibration | ±10° | [U] |
| RSSI vs distance and angle in the pool | RSSI rises approaching the Beacon; front/back difference measured | [U] |
| Scan success rate | Best heading within ±20° in 8/10 runs | [U] |
| Driver control feel and dead-zone | Robot holds still with the stick centred | [U] |
| Full autonomous: Beacon to the Starting Area within 20 s | Beacon Scored <SC6> | Not possible yet (proof of concept) |

## 5. Bugs found and fixed during development

[U]: the team to list problems seen in pool tests and how each was fixed.

## 6. How to re-run

```bash
python 05_test_data_and_analysis/software_simulation/test_main_simulation.py
```

This needs only Python 3; it has no hardware or SDK dependencies. Edit the assumed constants at the top of `marlin.py` to test sensitivity.
