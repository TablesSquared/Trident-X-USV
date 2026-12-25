# PROJECT_KNOWLEDGE — Condensed Index

Last updated: 2026-10-30. Keep this short; link to the documents, don't copy them.

## Purpose and context

- **Competition.** Trident-X 2026, playing *MARLIN Robotics 2026: Link Lockdown*. The manual v1.0 (11 Aug 2026) is the authoritative rule source: [`MARLIN-2026-Game-Manual-v1.0.pdf`](MARLIN-2026-Game-Manual-v1.0.pdf).
- **Pool and match.** The pool is 2929 × 1905 mm, 500 mm deep. A match is 20 s Autonomous, then 2:40 Driver.
- **Points:**
  - Mooring 10; Hex Link 1 (colour-matched, flippable); Berth in the Anchorage 5 (Driver).
  - Auto only: Beacon 10 and Berth 3, both counted towards the Autonomous Bonus.
- **Robot limits:**
  - Start within 300 × 500 mm, ≤ 250 mm above the waterline.
  - Never more than 500 mm above the waterline.
  - 1 Brain and 1 battery, MARLIN electronics only.
- **Rules summary:** [requirements_and_constraints.md](00_project_overview/requirements_and_constraints.md).

## Robot overview

[project_overview.md](00_project_overview/project_overview.md) · [system_architecture.md](00_project_overview/system_architecture.md)

- **Hull.** Twin curved-centreline demihulls, Haack ends, superellipse bilge; current version **V1.1.3**.
- **Propulsion.** 2 thrusters (M1 = LEFT, M8 = RIGHT in code); pump-jet duct researched.
- **Fishing (Moorings).** Servo → spur gears → spool → cord → hook, inspired by the Bambu AMS.
- **Net (Hex Links).** Servo → gear → rack → spatula ("forklift") to collect and flip. **Inferred** from CAD names.
- **Sensors.** IMU on S6, Radio Receiver on S4.
- **Software.** `main.py` is a **proof of concept**: compass calibration, RSSI scan, heading turn.

## Key decisions and findings

| Topic | Finding / decision | Doc |
|---|---|---|
| Bow profile | Haack family 17–53 % lower drag than the other shapes; Haack variants tied within 0.9 % (SUPERTEST, noise 1–3 %), the final hull uses **LD-Haack**, the lowest drag in both batches (team, 31 Oct; the CFD log's first pick was Tangent-Haack) | [CFD](01_mechanical_engineering/computational_fluid_dynamics_analysis.md) |
| Hull version | V1.1.3 cut hull structure mass by 0.62 kg, giving a worst-case margin of **+0.43 kg** with 2 Moorings (v1.1.1.x were negative) | [Buoyancy](01_mechanical_engineering/buoyancy_and_weight_validation.md) |
| Mass basis | 2 Moorings = 0.8 kg; 1 robot battery; Beacon = 0.481 kg including its battery allowance; the Beacon and Moorings are never carried together | Team decisions, 30 Oct |
| Scoring | Moorings first (1 Mooring = 10 Hex Links, only 3 exist); 372 of 684 Driver combinations reach 46 points | [Scoring](03_competition_strategy/scoring_analysis.md) |
| Scoring workbook | Corrected on 30 Oct (swapped weights, shared-element limits, 2 v 2 berthing with capacity rule, broken formulas) | [Change log](08_appendices/scoring_workbook_change_log.md) |
| ⚠ Start footprint | The CAD is 307.2 mm wide over the hulls and 323.4 mm with the pods, against the 300 mm <R4> limit. Start height complies only if the freeboard is ≤ 24 mm | [CAD review](04_system_integration/cad_dimensional_review.md) |
| CAD layout | 4 turbine pods (code drives 2); two fishing units, with the servo driving a Ø70 gear that drives a Ø24.9 pinion on the spool (about 3:1 speed-up); a vertical twin-rack forklift with a fork spatula; hollow hulls printed in two halves | [CAD review](04_system_integration/cad_dimensional_review.md) |
| 3D printing | Bambu P1S, 0.4 mm, PETG; custom 0.20 mm support-optimised profile. Planar `test_module`: 14.67 g, 40 min, 14.7 % support, **no non-planar moves**. Non-planar (Unlayered) trial on Turbine V4.152, sliced both ways: 4 h 09 min / 74.3 g vs planar 3 h 42 min / 87.4 g (−15 % filament, +12 % time). **Found unreliable, so not adopted** (the G-code uses rotary A/B axes the P1S lacks [I]). Three-way comparison: printing §5b. Production turbines are planar with a **custom premade support** (slicer support 1.0 vs 4.0 g per half, −75 %; standalone plate-4 turbine = without). Hulls use painted manual tree support | [3D printing](01_mechanical_engineering/additive_manufacturing_optimisation.md) |
| Software (simulation) | Calibration accurate (max 2° error); scan hits ±20° in 17/20 runs at 1 dB noise, 10/20 at 6 dB; **the brake only works if the gyro sign is opposite to the heading change** (check on robot, C7); scan + turn = 14.5 s of the 20 s Auto | [Testing](02_programming_and_electronics/software_testing_and_validation.md) |
| Beacon link | Raising, then coiling, the receiver lead greatly improved results (qualitative; not proven to be a tuned antenna) | [Wire experiment](02_programming_and_electronics/wire_configuration_experimentation.md) |

## Confirmed specifications (with sources)

| Spec | Value | Source |
|---|---|---|
| Float displaced / total volume (both floats) | 5.38 L / 6.40 L | `WeightsData.xlsx` Sheet2 row 6 |
| Hull structure mass V1.1.3 | 1.420 kg (2 × 0.376 floats + 4 × 0.167 ports) | Sheet2 K6 |
| Robot load excluding payload | 2.729 kg | Derived |
| Demihull L × B × depth | 400 × 80 × 124 mm, 2 hollow printed halves | CAD export |
| Hull centreline separation | 227.15 mm (S/L 0.57) | CAD export |
| Robot envelope (excluding Beacon models) | 323.4 W × 415.3 L × 439.9 H mm; 225.8 mm above the deck | CAD export |
| Bilge half-beam (study only) | 24 mm | Bilge method note |
| CFD best tip drag (SUPERTEST, 1 m/s) | 2.29 N | CFD CSV |
| Mooring | Ø150 × 157 mm, about 0.4 kg | Manual <A3>; team |
| Hex Link | 82.7 mm across flats × 25 mm | Manual <A2> |
| Servo | 180° absolute position | Manual p. 39 |

## Deliverables

- [3-page engineering summary](00_project_overview/engineering_summary_3_page.docx) (+ PDF). Rebuild with `05_test_data_and_analysis/scripts/build_engineering_summary.py`; team name placeholder.
- [Special Awards video script](03_competition_strategy/special_awards_video_script.md) (≈ 2:50). Member names and roles are placeholders; the deadline is 30 Oct 2026, 23:59.

- **Showcase clips:** in `07_figures_and_diagrams/media/clips/` (360° spin, close-ups of the spatula, hook and floatie, and the net and spool mechanism animations, plus a showreel). The hook is a generic 70 mm representation; the mechanism motion is illustrative. Regenerate with `render_animation_frames.ps1` + `encode_clips.py` (Inventor closed).
- **Media slots:** 7 placeholders (CFD animation, turbine before/after, net and spool motion, non-linear vs linear slicer). File names are listed in [07_figures_and_diagrams/media/README.md](07_figures_and_diagrams/media/README.md).

## Current status

- **Documentation:** the structure is complete. The skeleton documents are 3D printing, wire data, testing and team.
- **Code:** proof of concept; no mechanism control yet; the autonomous routine needs calibration first (L1).
- **CAD:** full assembly V5 (30 Oct 2026). Renders and dimensions were exported read-only on 30 Oct.
  - The assembly resolves to the working folder `Documents\CAD\Inventor\TridenXFullAssemble\` through the active project.
  - Run the export scripts only with Inventor closed.
  - CAD masses are not usable: the materials are Generic or Steel.

## Outstanding questions

See the [Missing Information Register](08_appendices/missing_information_register.md). The most important open items:
- A2: team, school and robot name.
- A5: what the 46-point threshold means.
- B2: final hull dimensions.
- B7 / E1: built spool and gear ratio versus the 180° servo's travel.
- B12: all 3D printing evidence.
- C5: wire experiment data.
- D1: team roles.

## Important source locations

| What | Where |
|---|---|
| Code | `main.py` |
| CAD | `CAD files/FullBoatAssembly.iam` (+ parts); `trident-x-hehehehe-main/.../CAD files/base/` |
| CFD raw / plots | `DifferentTipsTEST/ExcelStats/`, `DifferentTipsTEST/Graphs/` |
| Spreadsheets | `RSN points(1).xlsx` (scoring, corrected), `WeightsData.xlsx` (buoyancy) |
| Research notes | `TridentX_Research and Documentations.docx`; `01_mechanical_engineering/source_notes/` |
| Derived data and the regeneration script | `05_test_data_and_analysis/` |
| Original scoring workbook backup | `_documentation_audit/original_backups/` |

## Terminology and naming

- **Game terms:** use the manual's terms, i.e. Hex Link (not "tile"), Mooring, Beacon, Anchorage, Berthed, Starting Area, Alliance Bollard.
- **"Fishing mechanism"** is the Mooring retrieval mechanism (spool and hook).
- **"Net mechanism"** is the Hex Link collection and flipping mechanism.
- **Haack variants:** LD-Haack = Von Kármán (Q = 0); LV-Haack (Q = 1/3); Tangent-Haack (Q = 2/3; the team's name).
- **Files:** new documents use `snake_case`. Figures and tables are numbered by section (e.g. Figure 1.2-1).
