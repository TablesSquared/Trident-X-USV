# Findings

Each result is marked by how it was obtained: **CFD**, **calculated**, **CAD**, **slicer**, **simulated** or **tested**. Few physical test records exist, so most numbers below are predictions.

## 1. Hull and nose shape (CFD)

Autodesk CFD, water at 1 m/s, pressure drag only, no free surface or waves.

| Nose profile | Batch 2, all profiles (N) | Finest mesh (N) |
|---|---|---|
| **LD-Haack (chosen)** | **2.843** | **2.293** |
| LV-Haack | 2.885 | 2.315 |
| Tangent-Haack | 2.895 | 2.302 |
| Parabolic | 3.328 | – |
| Cone | 3.822 | – |
| Elliptical | 4.334 | – |
| Tangent ogive | 4.348 | – |

- LD-Haack has 15–35 % less drag than the four non-Haack noses.
- The Haack variants differ by under 1 % on the finest mesh, while the noise is 1–3 %. LD-Haack was chosen because it was lowest in both batches, not because it is proven better than the other two.
- The two batches use different meshes, so their values must not be compared with each other. Batch 1 was discarded: two of its runs (LD-Haack and elliptical) used a wrong inlet condition.
- The full design gave 5.12 N for one hull with two pods, or about 10.2 N for the whole robot if the sides do not affect each other.

Data: [`analysis/cfd_nose_tips/`](../analysis/cfd_nose_tips/), [`nose_tip_cfd_drag_summary.csv`](../analysis/data/nose_tip_cfd_drag_summary.csv).

## 2. Propulsion

- One thruster could just hold up a mooring of about 0.4 kg, so it gives about 3.9 N (**tested**; no raw log kept).
- Four thrusters would give about 15.7 N if their thrust simply adds up. Set against the CFD drag, this suggests a top speed of about 1.2 m/s (**calculated**). Static thrust falls with speed, so the real value is probably lower.
- Suggested next steps: 60 mm propellers, removing the low-pressure pocket in the duct, and a CFD run of the full boat.

## 3. Buoyancy (calculated)

Worst case: two moorings on board (0.8 kg), using the lower estimate of displaced volume.

| Hull version | Hull structure (kg) | Margin (kg) |
|---|---|---|
| v1.1.1.1 | 2.036 | −0.433 |
| v1.1.1.2 | 2.044 | −0.168 |
| **V1.1.3** | **1.420** | **+0.428** |

![Buoyancy margin by hull version](../analysis/charts/buoyancy_margin.png)

The final margin comes mostly from removing 0.62 kg of structure. No flotation test record was found.

## 4. Mechanisms and size (CAD)

- **Over the width limit.** The rules allow a 300 mm wide starting box. The hulls alone span 307.2 mm and the pods reach 323.4 mm, so the CAD design does not fit widthways. How this was handled at the event is not recorded.
- **Winch reach is marginal.** One 180° servo sweep through the 3:1 gears turns the Ø60 mm drum 1.5 times, paying out about 0.30 m of 4 mm cord. About 0.32 m is needed to reach a mooring. A Ø66 mm drum would close the gap.
- **Forklift.** Both sides use the same gear, mirrored. One occurrence is named `Spur Gear2:3` in the assembly, but it points to `BigGear_Ver3.ipt`.
- **CAD masses are unusable.** Parts carry the default Generic or Steel materials, so weights come from the slicer and the team's weight sheet.

## 5. Software

### Competition program, `code/main.py` (simulated)

Checked with [`test_competition.py`](../code/simulation/test_competition.py). The file is kept as found.

| Finding | Effect |
|---|---|
| `move()` calls `range(REVERSE_DURATION * 10)` with 0.3, which is a float | `TypeError`: the autonomous routine crashes when it starts braking. Fix: `range(int(REVERSE_DURATION * 10))` |
| The heading controller assumes one gyro sign | 10 of 10 runs settle with one sign, 0 of 10 with the other. Check the sign on the robot |
| Calibration takes 10 s | Calibrating and turning took 10.3–18.9 s of the 20 s autonomous period, leaving little time to score |
| Forward uses opposite signs for the M8 thruster in the two phases | Driver control sends M8 negative duty for forward; `move()` sends it positive. One of them is wrong, unless the wiring changed in between |
| Autonomous drives only M5 and M8 | Half the available thrust is unused |

The simulator uses assumed physics. It tests the logic, not real performance.

### Prototype, `code/prototype/main.py` (simulated)

| Test | Result |
|---|---|
| Compass calibration | Largest heading error 2° |
| Beacon scan within ±20° | 17/20 runs at 1 dB noise, 13/20 at 3 dB, 10/20 at 6 dB |
| Scan and turn | 14.5 s of the 20 s autonomous period |

### Radio link (tested, qualitative)

Raising the receiver lead and coiling it clearly improved reception. No signal readings were recorded.

## 6. 3D printing (slicer)

Bambu Lab P1S, 0.4 mm nozzle, PETG.

| Thruster part | Method | Filament | Support | Time |
|---|---|---|---|---|
| V4.152 | Planar, automatic supports | 87.4 g | 15.2 g | 3 h 42 min |
| V4.152 | Non-planar, no supports | 74.3 g | 0 g | 4 h 09 min |
| V5.3.2, half | Planar, automatic supports | 84.2 g | 4.0 g | 3 h 17 min |
| **V5.3.2, half** | **Planar, custom support (used)** | 84.6 g | **1.0 g** | 3 h 06 min |

Non-planar slicing was unreliable, so it was dropped. The custom support cut slicer-generated support by 75 %. Total filament stayed about the same, because the custom support is itself printed. The gains were 6 % less print time and, by the team's judgement, a better surface.

![Printing method comparison](../analysis/charts/printing_methods.png)

## 7. Scoring strategy (calculated)

One mooring is worth ten Hex Links, but only three moorings exist. Of 684 possible driver-period combinations, 372 reach 46 points, which was the team's working target; its origin is not documented. With no moorings, the 28 Hex Links of one colour cannot reach it, even with two robots berthed.

![Hex Links needed to reach 46 points](../analysis/charts/scoring_hex_links.png)

## 8. Not recorded

- Competition result
- Photos and logs of physical tests
- Flotation and speed measurements
- As-built width
