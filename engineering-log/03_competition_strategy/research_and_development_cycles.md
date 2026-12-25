# Research and Development Cycles

| | |
|---|---|
| Pillar / section | 3.2 |
| Status | Draft. Cycles are reconstructed from file evidence; dates of tests and decisions are pending (register D2) |

## 1. Development timeline

```mermaid
timeline
    title Development timeline (file-dated evidence)
    11 Aug 2026 : Game Manual v1.0 released
    27 Sep 2026 : Starter-kit CAD exported (Onshape STEP)
    By 14 Oct 2026 : Nose-tip CFD batches 1, 2 and SUPERTEST : Hull-shape research log
    21 Oct 2026 : Kit electronics imported into Inventor assembly
    29 Oct 2026 : Fishing spool and gears V2.1
    30 Oct 2026 : Full assembly V5 with hull V1.1.3 and net mechanism : Scoring workbook corrected
```

*Figure 3.2-1 — Timeline. Only events with a date in the evidence are shown. The CFD runs are dated "by 14 Oct" from the findings-log date; the exact run dates are **[U]**.*

## 2. Cycles

**Table 3.2-1 — R&D cycles reconstructed from the evidence**

| Cycle | Objective | Problem | Solutions proposed | Experiments / prototypes | Findings | Decision | Next priority |
|---|---|---|---|---|---|---|---|
| 1. Game analysis | Understand scoring | Which tasks to pursue | Rules summary; scoring workbook | Enumeration + Monte-Carlo | Moorings carry the most value per action | Prioritise Moorings ([scoring](scoring_analysis.md)) | Mechanism concepts |
| 2. Hull form | Low drag, stable twin hull | Choice of bow shape | 7 nose profiles | 3 CFD batches | Haack family 17–53 % better than the others; no difference inside the family | LD-Haack, the lowest drag in both batches (the log's first pick was Tangent-Haack for buildability) ([CFD](../01_mechanical_engineering/computational_fluid_dynamics_analysis.md)) | Bilge, bend, gap and yaw studies (not run) |
| 3. Buoyancy | Carry 2 Moorings | v1.1.1.x below the design waterline with payload | More volume (v1.1.1.2), then less mass (V1.1.3) | Workbook calculation | V1.1.3 margin +0.43 kg | V1.1.3 adopted ([buoyancy](../01_mechanical_engineering/buoyancy_and_weight_validation.md)) | Physical flotation test |
| 4. Mooring retrieval | Lift a Mooring from 500 mm depth | Reach, start-height limit | Wheel, cylinder, claw, winch arm, spool | Spool/gear CAD to V2.1 (gear revisions up to V16) | [U] | Spool and hook ([fishing](../01_mechanical_engineering/fishing_mechanism_design.md)) | Pool test; servo-travel check |
| 5. Hex Link handling | Collect and flip Hex Links | Colour must match the Bollard | Funnel, forklift spatula | Rack/gear/spatula CAD | [U] | [U] ([net](../01_mechanical_engineering/net_mechanism_design.md)) | Test flip reliability |
| 6. Beacon finding | Autonomous Beacon | Direction to the Beacon | RSSI rotating scan + compass | `main.py` proof of concept; wire geometry trials | Raising, then coiling, the wire greatly improved results (qualitative) | Keep the scan approach ([sensors](../02_programming_and_electronics/sensor_and_beacon_integration.md)) | Approach and return; timing within 20 s |
| 8. Printing method | Print curved ducts without support | Supports on the turbine overhangs cost about 15 g per duct | Non-planar slicing (Unlayered) | Turbine V4.152 sliced both ways; trial print | −15 % filament, +12 % time on paper; **found unreliable** (prints failed; needs rotary axes the P1S lacks [I]) | Planar with a **custom premade support** designed into the turbine: slicer support −75 % per half (1.0 vs 4.0 g), about −11 min (three-way comparison: [printing §5b](../01_mechanical_engineering/additive_manufacturing_optimisation.md#5b-comparison-of-the-three-printing-approaches)) | Measure surface quality with vs without |
| 7. Propulsion | Better thrust and turning | Thrusters taking in each other's wash | Pump-jet duct, wider motor spacing | Turbine CAD V5.3.2; particle traces (9/400) **[I]** | [U] | [U] ([propulsion](../01_mechanical_engineering/propulsion_pump_jet_design.md)) | 60 mm propeller; fix the low-pressure pocket |

## 3. Future work (from the team's list)

From "Future Aspects To Work" in the Word document:
- **Mechanical:**
  - larger propellers (60 mm);
  - fix the duct's low-pressure point and blade pocket;
  - optimise the hull volume relative to buoyancy.
- **Simulation:**
  - full-boat simulation;
  - adaptive simulation of the boat and individual components.
