# Software Architecture

| | |
|---|---|
| Pillar / section | 2.1 |
| Status | Complete for the current proof of concept. Mechanism control is not yet implemented |
| Source | [`main.py`](../main.py) (305 lines). Imports `marlin`, the official MARLIN Python SDK used through the VSCode extension; the SDK itself is not in the repository (register C1) |

> **Status statement.** The team confirmed on 30 Oct 2026 that `main.py` is a **proof of concept**. It shows beacon direction finding and heading control. It is not the final match program. Everything below describes the code as it is.

## 1. Runtime environment

| Item | Detail | Source |
|---|---|---|
| Where the code runs | Team Laptop, through the MARLIN VSCode Extension. The robot is a thin client | Manual p. 41 |
| Entry point | `robot.run(initialize=..., autonomous=..., driver=...)` | [main.py:305](../main.py:305) |
| Period callbacks | `autonomous(robot)` and `driver(robot)` are each called once at the start of their period and loop while `robot.running` | [main.py:250](../main.py:250), [main.py:286](../main.py:286) |

## 2. Hardware configuration

**Table 2.1-1 — Port map (from [main.py:14–21](../main.py:14))**

| Constant | Port | Device |
|---|---|---|
| `LEFT` | M1 | Thruster |
| `RIGHT` | M8 | Thruster |
| `IMU_PORT` | S6 | Inertial Sensor Module (9-axis IMU) |
| `LORA_PORT` | S4 | Radio Receiver Module ("LoRa" is the team's name; the radio protocol is **[U]**) |

The inline comment at line 21 says the opposite of the code: "M1 is the right thruster, M8 is the left". It also mentions "M2 is the servo for the claw", but no servo is configured. **The code is taken as authoritative**, and the physical wiring is **[U]** (register C3).

## 3. Module responsibilities

**Table 2.1-2 — Functions**

| Function | Lines | Responsibility | Implemented? |
|---|---|---|---|
| `auto_calibrate_compass(runtime, speed)` | [36–82](../main.py:36) | Spins the robot in place, tracks the magnetometer min/max, and returns **hard-iron offsets** and **soft-iron scale factors** | Yes |
| `get_heading(read, cal)` | [84–95](../main.py:84) | Applies the calibration, heading = atan2(y, x) in 0–359° | Yes |
| `scan(increment, range)` | [98–168](../main.py:98) | Rotates in place, integrates gyro z to detect a full 360°, and records the heading with the strongest RSSI | Yes. Median filtering is written but commented out |
| `turn_to_direction(target, increment, tolerance)` | [171–227](../main.py:171) | Closed-loop heading controller with slow-down and counter-thrust braking | Yes |
| `move(speed, distance)` | [230–243](../main.py:230) | Drives forward while RSSI > threshold | Written; its call is commented out ([line 275](../main.py:275)) |
| `autonomous(robot)` | [250–283](../main.py:250) | scan → turn to the best heading → stop | Partial. Exits after the turn ([line 274](../main.py:274)) |
| `driver(robot)` | [286–303](../main.py:286) | Arcade-style thruster mixing from the left stick; button X runs compass calibration | Yes |

## 4. Algorithms

### 4.1 Compass calibration (hard- and soft-iron)

While rotating for T seconds at 20 Hz, the code records the magnetometer extremes and computes:

$$o_x = \frac{x_{max}+x_{min}}{2}, \quad s_x = \frac{\bar\delta}{(x_{max}-x_{min})/2}, \quad \bar\delta = \frac{1}{2}\left(\frac{x_{max}-x_{min}}{2} + \frac{y_{max}-y_{min}}{2}\right)$$

The same is done for y. The heading is then:

$$\psi = \operatorname{atan2}\big((y-o_y)s_y,\ (x-o_x)s_x\big)$$

This method assumes the IMU is held level, since no tilt compensation is applied.

### 4.2 Beacon direction finding (RSSI scan)

```mermaid
flowchart TD
    A[Start scan: thrusters ±increment] --> B[Read IMU + Radio]
    B --> C{imu.ok and radio.ok?}
    C -- no --> B
    C -- yes --> D[rotation += gyro_z · dt]
    D --> E[heading = get_heading]
    E --> F{rssi > best?}
    F -- yes --> G[best_signal, best_heading = rssi, heading]
    F -- no --> H
    G --> H{abs total_rotation ≥ 360?}
    H -- no --> B
    H -- yes --> I[Stop thrusters, wait 1 s, return best]
```

*Figure 2.1-1 — `scan()` control flow.*

RSSI is negative, and values closer to 0 are stronger. The scan keeps the single highest sample. A commented-out alternative kept a 9-sample median per heading, which resists noise better (see [software_testing_and_validation.md](software_testing_and_validation.md)).

### 4.3 Heading controller

**Table 2.1-3 — `turn_to_direction` parameters**

| Parameter | Value | Role |
|---|---|---|
| `tolerance` | 5° (autonomous call) | Heading error accepted as on target |
| `slowdown_angle` | 30° | Inside this, duty ramps down ∝ error |
| `min_increment` | 75 | Minimum turning duty |
| `brake_duty` / `brake_rate` | 85 / 10 | Counter-thrust pulse when spinning faster than 10 (gyro units) near the target |
| `settle_rate` | 5 | Angular rate that counts as settled |

The heading error is wrapped to ±180° with `(target − current + 180) % 360 − 180`.

### 4.4 Autonomous sequence (as implemented)

```mermaid
stateDiagram-v2
    [*] --> CheckLink
    CheckLink --> Scan: link ok
    CheckLink --> [*]: link lost
    Scan --> Turn: best heading found
    Turn --> [*]: break (approach & return not implemented)
```

*Figure 2.1-2 — Autonomous state machine in the proof of concept. The intended full sequence (approach the Beacon, capture it, return to the Starting Area) is described in [competition_strategy.md](../03_competition_strategy/competition_strategy.md).*

### 4.5 Driver control

- `LEFT duty = y + x` and `RIGHT duty = x − y` ([lines 295–296](../main.py:295)).
- The sign pattern suggests one thruster is mounted reversed or is the counter-rotating variant (manual p. 39) **[I]**.
- The joystick value range is **[U]**. If it is −1…1, the duties sent would be very small next to the ±75–100 used elsewhere.

## 5. Software–hardware interaction

| Interface | Implemented | Note |
|---|---|---|
| Thrusters (`set_duty`) | Yes | Duty range inferred as −100…100 |
| IMU (`mag_x`, `mag_y`, `gyro_z`, `ok`) | Yes | |
| Radio Receiver (`rssi`, `beacon_id`, `ok`) | Yes | `beacon_id == 7` check at [line 279](../main.py:279), which is unreachable |
| Servos: fishing and net mechanisms | **No** | See [fishing_mechanism_design.md](../01_mechanical_engineering/fishing_mechanism_design.md), [net_mechanism_design.md](../01_mechanical_engineering/net_mechanism_design.md) |

## 6. Known limitations of the proof of concept

These are recorded, not fixed (the source code is preserved as supplied).

| # | Observation | Line | Effect |
|---|---|---|---|
| L1 | Autonomous calls `get_heading(..., auto_calibration)` while `auto_calibration` is still `None`. Calibration only runs from the driver phase (button X) | [34](../main.py:34), [127](../main.py:127), [299](../main.py:299) | Autonomous raises `TypeError` unless calibration is supplied beforehand |
| L2 | The port comment contradicts the constants | [14–21](../main.py:14) | Wiring is ambiguous |
| L3 | The dead-zone test `y > 0.1 or y < 0.1` is always true | [294](../main.py:294) | No joystick dead-zone |
| L4 | `link` and the joystick handles are read once at start-up | [26–31](../main.py:26) | Link loss mid-match may go undetected, depending on SDK behaviour **[U]** |
| L5 | `scan()` keeps the single peak RSSI sample | [145](../main.py:145) | Sensitive to multipath and noise |
| L6 | `scan()` re-checks `heading < 0` after `get_heading` already normalised it | [142](../main.py:142) | Redundant, harmless |
| L7 | No time budget against the 20 s Autonomous Period: the calibration spin alone is 10–15 s | — | The full Beacon task is unlikely to fit without an earlier calibration |
| L8 | No mechanism control | — | Fishing and net operation are manual-only once implemented |
| L9 | The braking pulse in `turn_to_direction` opposes rotation only if `gyro_z` has the opposite sign to the heading change (found in simulation) | [192–199](../main.py:192) | The turn may never settle (register C7) |
