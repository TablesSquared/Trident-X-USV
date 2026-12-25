# Additive Manufacturing and 3D Printing Optimisation

| | |
|---|---|
| Pillar / section | 1.5 |
| Status | Partial. Slicer profiles, the planar test print and a three-way comparison of printing approaches (Section 5b) are complete. The team found non-planar (Unlayered) printing **unreliable**, so it was not adopted; the final approach is planar printing with a custom premade support. Print photographs are pending (register E12) |
| Sources | [`test_module.gcode.3mf`](../test_module.gcode.3mf) (sliced, contains G-code), [`test_module2.3mf`](../test_module2.3mf) (non-planar project), [`FullBoatAssembly.3mf`](../FullBoatAssembly.3mf) (production plates). All three were read-only; their contents were extracted to a temporary folder |

Per the documentation rules, non-planar printing is **not** presumed to be stronger or cheaper. Nothing below goes beyond what the files show.

## 1. Why printing method mattered

Rule <R8> (p. 41) allows team-fabricated parts, and several of our parts are curved or intricate:
- the hull halves;
- the turbine ducts;
- the gears (up to CAD revision V16);
- the rack and the spatula.

Curved, overhanging surfaces such as the turbine duct normally need support material when printed in flat layers. That costs filament and time, and it leaves marks where the support is removed.

**[U] — team to describe** the problems actually seen with planar prints (register E12).

**CAD evidence of design-for-printing [V]** (from [cad_dimensional_review.md](../04_system_integration/cad_dimensional_review.md)):
- **The hull is split in two.** Each 400 mm demihull is modelled as **two halves** (`Hull-Half1/2-V4.1.1`), which suggests it was split to fit the print bed [I].
- **Each half is hollow**, with a closed internal void. This keeps the float light: 0.376 kg per float in `WeightsData`, against 1.775 L of plastic volume.
- **Several parts are lightened** with spoke and truss cut-outs (`BigGear_Ver3`, `RACKOWNV1`).

## 2. Equipment and baseline profile

**Table 1.5-1 — Printer and material (identical in all three project files)**

| Item | Value | Source |
|---|---|---|
| Printer | Bambu Lab P1S, 0.4 mm nozzle (CoreXY, 250 mm build height) | `project_settings.config` |
| Filament | Bambu PETG Basic, Ø1.75 mm, density 1.25 g/cm³ | same |
| Filament cost setting | 17.99 per kg (`test_module`, production); 24.99 per kg (`test_module2`). The currency is not stated | same |
| Slicer | Bambu Studio 02.08.02.60 (`test_module`, production) | 3MF header |

**Table 1.5-2 — Team baseline print profile "0.20mm-Standard-OptimisedForSupports-V1"** (a custom profile based on Bambu's 0.20 mm Standard)

| Setting | Value |
|---|---|
| Layer height | 0.20 mm (first layer 0.20 mm) |
| Walls / top / bottom | 2 walls, 5 top layers, 3 bottom layers |
| Sparse infill | 15 %, adaptive cubic |
| Supports | On, **tree (auto)**, overhang threshold **50°** |
| Changed from the system profile | Support settings (threshold, top/bottom Z distance, critical regions only, build plate only, first-layer gap), infill pattern, thin-wall detection, flush into infill/support |

The profile's name and its changed settings show that the team **tuned the support settings** to reduce support material on the planar prints [V for the settings; the purpose is I].

## 3. Experiment A: planar test module (sliced G-code)

`test_module.gcode.3mf` contains a sliced plate: an oval mounting block 17.4 mm tall with a central slot and two holes (Figure 1.5-1).

**Table 1.5-3 — Planar test module: slicer report and G-code analysis**

| Quantity | Value | Source |
|---|---|---|
| Layers | 87 at 0.20 mm (max Z 17.4 mm) | G-code header |
| Estimated time | 40 min 12 s (33 min 57 s printing) | G-code header |
| Filament | 4.88 m, **14.67 g** PETG | G-code header |
| Cost (at 17.99 per kg) | ≈ 0.26 | Derived |
| Support material | **2.14 g, 14.7 % of the filament** (support 13.4 % + interface 1.3 %) | G-code, per-feature extrusion during XY moves. My total (14.58 g) is within 0.6 % of the slicer's figure |
| Walls (outer + inner) | 5.43 g, 37.3 % | same |
| Infill (sparse + internal solid) | 5.43 g, 37.2 % | same |
| **Non-planar moves** | **None.** 0 of 31,492 extrusion moves change Z; all 87 layers are flat | G-code analysis |

![Figure 1.5-1](../07_figures_and_diagrams/slicer_plates/test_module_planar_plate.png)

*Figure 1.5-1 — `test_module` plate thumbnail from Bambu Studio. Source: `test_module.gcode.3mf`.*

> **⚠ Evidence conflict (register E10).** The team describes the test modules as the tested non-linear print, but this G-code is **conventional planar** with tree supports. Possible explanations are below; please confirm which is right.
> - **(a)** This is the planar baseline.
> - **(b)** The non-planar G-code was produced by a different tool and has not been supplied.
> - **(c)** The file was overwritten by a planar re-slice.

## 4. Experiment B: non-planar turbine test (`test_module2`, Unlayered)

`test_module2.3mf` holds **Turbine V4.152**, an earlier version of the thruster duct. It was set up for non-planar slicing.
- **Slicer.** The file header reports a slicer based on Bambu Studio 02.08.01.55 with `OrcaSlicer-Version 0.1.7`. The team identifies this as **Unlayered**. The file has no Unlayered branding of its own [I].
- **No G-code in the file.** The project held no G-code, so it was sliced for this comparison (Section 5).

**Table 1.5-4 — Non-planar settings in `test_module2.3mf`** (values as stored; how the slicer uses each one is described only where the setting name makes it clear)

| Setting | Value | Reading |
|---|---|---|
| `enable_nonplanar` | 1 | Non-planar slicing enabled [V] |
| `axis_selection` | `ab` | Rotation axes A and B are used for the layer orientation [V setting; I meaning] |
| Object `layer_rotation_b` / `layer_rotation_c` | **−30.7°** / −180° | The slicing layers are **tilted about 31°** relative to the part, and rotated 180° about the vertical [I] |
| `nonplanar_hotend_angle_xpos/xneg/ypos/yneg` | 45° each | Nozzle clearance cone half-angle, which limits how steep a non-planar path can be before the hotend collides [I] |
| `nonplanar_hotend_cone_height` | 40 mm | Height of the clearance cone [I] |
| `nonplanar_nozzle_to_b_axis` | 47 mm | Nozzle offset from the rotation axis [I] |
| `nonplanar_approach_distance` / `departure_distance` | 5 mm / 1 mm | Lead-in and lead-out distance for tilted paths [I] |
| Cut planes | 2 inclined planes (normals about 14° and 17° from vertical) | The part was split into segments, each printed in its own orientation [I] |
| Supports | **Off** (the planar baseline has them on) | [V] |
| Sparse infill | 10 %, crosshatch | [V] |
| Print sequence | By group | [V] |

![Figure 1.5-2](../07_figures_and_diagrams/slicer_plates/test_module2_turbine_v4_152_nonplanar_plate.png)

*Figure 1.5-2 — `test_module2` plate thumbnail: Turbine V4.152 cut into segments for non-planar printing. Source: `test_module2.3mf`.*

**What the settings indicate [I]:**
- The approach was to **tilt the slicing layers by about 31° and cut the duct into segments**, so its curved overhangs could be printed **without support material** (supports are switched off).
- The 45° clearance cone keeps the tilted toolpaths within what the P1S nozzle can reach without collision.

**What the generated G-code shows** (Section 5):
- **Unlayered prints the part in 3 sections**, each in flat layers.
- **It rotates the part between sections** with rotary-axis moves (`G1 A0 B-16.944`, `B-14.291`, `B0`, commented "rotate to the next section").
- **There is no curved, non-planar Z motion within a layer.** The largest Z change during any extrusion move is 0.001 mm, which is rounding.

## 5. Planar vs non-planar comparison (same part, sliced 30 Oct 2026)

**Method.**
- **Same part and settings.** Turbine V4.152 was sliced twice, with the same printer profile (P1S, 0.4 mm), filament (PETG) and infill (10 % crosshatch).
- **Non-planar:** `test_module2.3mf` exactly as configured, sliced with **Unlayered Slicer 0.1.7**.
- **Planar:** a copy with non-planar off, the layer rotation and cut planes removed, and the team's baseline **tree supports (50°)** on, sliced with **Bambu Studio 02.08.02.60**.
- **The planar copy needs supports.** The duct's overhangs cannot print flat without them, so this is the realistic alternative.
- **The original file is unchanged.** Script: [`slice_turbine_planar_vs_nonplanar.py`](../05_test_data_and_analysis/scripts/slice_turbine_planar_vs_nonplanar.py). Data: [turbine_v4_152_planar_vs_nonplanar.csv](../05_test_data_and_analysis/derived/turbine_v4_152_planar_vs_nonplanar.csv).

**Table 1.5-5 — Turbine V4.152: planar vs non-planar (slicer estimates)**

| Quantity | Planar (supports) | Non-planar (Unlayered) | Difference |
|---|---|---|---|
| Estimated print time | 3 h 42 min 19 s | 4 h 09 min 01 s | **+26 min 42 s (+12.0 %)** |
| Filament used | 87.44 g | 74.29 g | **−13.15 g (−15.0 %)** |
| of which support material | 15.20 g (17.4 %) | 0 g | −15.20 g |
| Filament cost (24.99 per kg) | 2.19 | 1.86 | −0.33 |
| Layers | 184 | 404 (3 sections) | |
| Rotary-axis moves | 0 | 3 (B −16.9°, −14.3°, 0°) | |
| Print outcome | Not printed in this form | **Unreliable**: prints failed (team report) | |

![Figure 1.5-4](../07_figures_and_diagrams/plots/turbine_planar_vs_nonplanar.png)

*Figure 1.5-4 — Slicer-estimated print time and filament for Turbine V4.152, planar vs non-planar. Source: the derived CSV above.*

The table quotes each slicer's own filament total. The CSV and chart use the script's count of extrusion along XY moves, which is 0.1 g lower for both methods (87.34 / 74.19 g). The re-run reproduced the times to within 3 s.

**Interpretation:**
1. **The non-planar slice saves material by eliminating support.** The 13.15 g saving is slightly less than the 15.20 g of support it removes. The extra 2 g is probably the overlap between sections [I].
2. **It takes longer.** It prints more than twice as many layers (404 vs 184), across 3 re-oriented sections.
3. **It needs a printer this team doesn't have.** The G-code depends on **rotary A/B axes**, but the Bambu Lab P1S is a 3-axis CoreXY printer. That is a **likely reason the prints were unreliable [I]**: the section rotations cannot be executed. The team has confirmed the failure, but not its cause.

**Conclusion.** Non-planar printing was a **short exploratory experiment**. On paper it would cut filament by about 15 % for a 12 % longer print. **The team found it unreliable in practice, so it was not adopted.** Planar printing with a custom premade support was chosen instead (Section 5b).

## 5b. Comparison of the three printing approaches

The team tried three ways of printing the turbine's curved, overhanging duct:

1. **Normal slicer with normal supports.** Bambu Studio's automatic tree supports.
2. **Unlayered slicer with no supports.** Non-planar slicing that tilts the layers so overhangs need no support.
3. **Normal slicer with a custom premade support.** Support geometry designed into the turbine model, so the slicer adds very little support of its own.

Each approach exists in the team's files for a particular turbine version, so the comparison uses **two like-for-like pairs**. Approaches 1 and 2 are compared on Turbine V4.152, and approaches 1 and 3 on a Turbine V5.3.2_B half. All runs use the P1S profile and PETG, sliced on copies of the team's projects.

**Table 1.5-9 — Three printing approaches (slicer estimates)**

| Approach | Part | Filament | Slicer support | Print time | Reliability / outcome |
|---|---|---|---|---|---|
| 1. Normal slicer, normal supports | Turbine V4.152 | 87.4 g | 15.2 g (17.4 %) | 3 h 42 min | Printable; supports leave marks on the curved duct [I] |
| 2. Unlayered slicer, no supports | Turbine V4.152 | 74.3 g (**−15 %** vs 1) | 0 g | 4 h 09 min (**+12 %** vs 1) | **Unreliable** (team): prints failed, so **not adopted**. The G-code needs rotary axes the P1S lacks [I] |
| 1. Normal slicer, normal supports | Turbine V5.3.2_B half | 84.2 g | 4.0 g (4.8 %) | 3 h 17 min | Printable |
| 3. Normal slicer, **custom premade support** | Turbine V5.3.2_B half | 84.6 g (≈ same as 1) | **1.0 g** (1.2 %; **−75 %** vs 1) | ≈ 3 h 06 min (**−6 %** vs 1) | **Adopted.** Less slicer support and better surface quality (team) |

![Figure 1.5-6](../07_figures_and_diagrams/plots/printing_method_comparison.png)

*Figure 1.5-6 — The three printing approaches. Each panel compares the same part. Data: [printing_method_comparison.csv](../05_test_data_and_analysis/derived/printing_method_comparison.csv), generated by [`build_derived_data.py`](../05_test_data_and_analysis/scripts/build_derived_data.py) from the slices in Sections 5 and 6a.*

**Why the custom premade support was chosen:**
- **Unlayered saves the most material on paper, but it could not be relied on.** A method that fails some of the time costs more in reprints than it saves.
- **The custom premade support keeps planar printing,** which was reliable on the P1S, while cutting slicer-generated support by about three-quarters and shaving about 6 % off the print time.
- **Fewer support contact points on the duct** gave the better surface quality the team was after. This is a team observation; surface quality was not measured.

**Limitations:**
- These are slicer estimates, not measured prints.
- V4.152 and V5.3.2 are different turbine versions, so values are only compared within each pair.
- Approach 3's time is the time for plate 1 (two halves) divided by two.

Limitations:
- These are slicer estimates, not measured prints.
- The planar baseline was sliced for this comparison and may differ from what the team would have chosen.
- Surface finish, accuracy and strength were not compared.

## 6. Production plan (`FullBoatAssembly.3mf`)

The production project lays out the robot's printed parts on 6 plates (one is empty). It has **not been sliced** (no G-code or statistics), so production filament use and time are **[U]**.

**Table 1.5-6 — Production plates and per-object overrides** (base profile: Table 1.5-2)

| Plate | Objects | Overrides |
|---|---|---|
| 1 | Turbine V5.3.2_B ×2 | Infill 10 %; support threshold 40° |
| 2 | Turbine V5.3.2_A ×2 | Infill 10 %; support threshold 40° |
| 3 | CompleteHullV1.1.3 halves (`_1`, `_4`) | Infill **7 %**; supports **tree (manual)** |
| 4 | (empty) | — |
| 5 | RACKOWNV1 ×2, Part1 ×2, Part4-2 ×2 | Infill 8 % |
| 6 | BigGear_Ver3 ×2, SOLID (spatula [I]) | Base profile (15 %) |

| Plates 1–2: turbine halves | Plate 3: hull halves | Plate 5: racks and brackets | Plate 6: gears and spatula |
|---|---|---|---|
| ![](../07_figures_and_diagrams/slicer_plates/production_plate_1.png) | ![](../07_figures_and_diagrams/slicer_plates/production_plate_3.png) | ![](../07_figures_and_diagrams/slicer_plates/production_plate_5.png) | ![](../07_figures_and_diagrams/slicer_plates/production_plate_6.png) |

*Figure 1.5-3 — Production plates. Source: `FullBoatAssembly.3mf` thumbnails.*

**Observations:**
- **The turbines are split into A and B halves** and printed in conventional planar mode with supports (threshold 40°). The **non-planar method was not carried into the production project** for the V5.3.2 turbine [V for this file].
- **Infill is cut to 7–10 % on the large parts** (hulls, turbines, racks), against 15 % in the base profile. This saves material [V settings]; the effect on strength is untested.
- **The hull halves use manually placed tree supports.**
- **The print object names don't match the CAD.** `Part1` and `Part4-2` here do not match `Part5` and `Part6` in the CAD (register E3).

## 6a. Custom premade support (final approach)

After the non-planar trial, the team **switched to a custom premade support**: support geometry designed into the turbine model itself. It replaces most of the slicer-generated support, to **reduce the amount of support and improve surface quality** (team statement, 30 Oct 2026).

Evidence: the updated production project `FullBoatAssembly_2026-10-30_2217.3mf`, saved 22:17.
- **Plate 1:** two `Turbine V5.3.2_B` halves **with** the custom support.
- **Plate 4:** one standalone `Turbine V5.3.2_B` **without** it. The team identifies this as the version without custom support. In the file, the support is cut away by a thin negative part (a 25 × 2 × 16 mm "Generic-Cube") [I].

Both plates use the same profile (10 % infill, supports at 40°), and both were sliced on a copy with Bambu Studio 02.08.02.60.

**Table 1.5-8 — Turbine V5.3.2_B half, with vs without the custom premade support (slicer estimates)**

| Quantity (per half) | With custom support (plate 1) | Without (standalone, plate 4) | Difference |
|---|---|---|---|
| Slicer-generated support | **1.0 g (1.2 %)** | **4.0 g (4.8 %)** | **−3.0 g (−75 %)** |
| Total filament | 84.6 g | 84.2 g | ≈ 0. The premade support is itself printed as part of the model |
| Print time | ≈ 3 h 06 min (plate: 6 h 11 min for two) | 3 h 17 min | ≈ −11 min (−6 %) |
| Layers | 237 | 237 | |

**Interpretation:**
- **Less slicer support.** The custom support cuts slicer-generated support by about three-quarters. Less tree support means fewer support contact marks on the curved duct and less clean-up, which is the quality gain the team reports. Surface quality was not measured.
- **Material is unchanged; time is slightly lower.** The premade support is itself printed, so total filament stays about the same.

For comparison, the hull halves (plate 3) use **painted (manual) tree supports**: about 1,040 painted triangles per half, with support type "tree (manual)". The slicer only adds support where it is painted, about 2.2 g (1.2 %) per half.

## 7. Final manufacturing decisions

**Table 1.5-7 — Methods by component (from the production project)**

| Component | Method in production file | Justification in evidence |
|---|---|---|
| Hull halves | Planar, 7 % infill, **painted (manual) tree supports** | Light, hollow float (Section 1). Strength effect not recorded |
| Turbines V5.3.2 | Planar, split A/B, 10 % infill, **custom premade support** (plus supports at 40°) | Non-planar (Unlayered) was found unreliable (Section 5). The custom premade support cut slicer support by about 75 % per half (Sections 5b, 6a) |
| Racks, brackets | Planar, 8 % infill | [U] |
| Gears, spatula | Planar, 15 % adaptive cubic | Default; gear teeth need solid walls [I] |

## 8. Data still needed

| ID | Item |
|---|---|
| E10 | Confirm what `test_module` is (planar baseline, or a non-planar print whose G-code is missing) |
| E11 | Answered 30 Oct: sliced both ways (Section 5). The team found Unlayered unreliable and did not adopt it. Optional: how the prints failed, to confirm the rotary-axis explanation |
| E12 | Photographs (the team will provide these), the planar problems observed, and measurements: grams, time, dimensional checks, failures |

## 9. Media

| 1. Normal slicer, normal supports | 2. Unlayered slicer, no supports | 3. Normal slicer, custom premade support |
|---|---|---|
| ![](../07_figures_and_diagrams/media/slicer_normal_supports.png) | ![](../07_figures_and_diagrams/media/slicer_nonlinear.png) | **▣ Image slot.** `07_figures_and_diagrams/media/slicer_custom_support.png`: Bambu Studio preview of the turbine half with the custom premade support (plate 1) |
| Baseline | **Unreliable**: not adopted | **Adopted** |

*Figure 1.5-5 — The turbine in each of the three printing approaches (Table 1.5-9). Slot 1 is from the Bambu Studio recording of plate 4, the standalone turbine half without custom support (237 layers). Slot 2 is from the Unlayered recording. Slot 3 is to be supplied by the team.*

**Screen recordings** (team-supplied, compressed copies; the originals are in the team's `Videos/Screen Recordings`):

| Clip | Content |
|---|---|
| [`07_slicer_nonlinear_unlayered_turbine.mp4`](../07_figures_and_diagrams/media/clips/07_slicer_nonlinear_unlayered_turbine.mp4) | Unlayered slicer: scrubbing through the turbine's non-planar toolpath preview (28 s) |
| [`08_slicer_normal_supports_plate4_overview.mp4`](../07_figures_and_diagrams/media/clips/08_slicer_normal_supports_plate4_overview.mp4) | Bambu Studio, approach 1: the plate 4 slice (standalone turbine half, normal supports), then the Prepare view of the production plates (10 s) |
| [`09_slicer_normal_supports_turbine.mp4`](../07_figures_and_diagrams/media/clips/09_slicer_normal_supports_turbine.mp4) | Bambu Studio, approach 1: scrubbing through the plate 4 slice (standalone turbine half, normal supports, 237 layers) (33 s) |
| `10_slicer_custom_support_turbine.mp4` (optional, team to supply) | Bambu Studio, approach 3: the turbine half with the custom premade support (plate 1) |
