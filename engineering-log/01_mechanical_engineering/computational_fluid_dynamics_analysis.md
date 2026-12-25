# Computational Fluid Dynamics Analysis: Nose-Tip Profile Study

| | |
|---|---|
| Pillar / section | 1.2 |
| Status | Complete for the nose-tip study. Bow/stern, bend, gap and yaw studies were planned but not run (register B5) |
| Raw data | [`DifferentTipsTEST/ExcelStats/*.csv`](../DifferentTipsTEST/ExcelStats/) (12 Wall Calculator exports) |
| Processed | [`DifferentTipsTEST/Graphs/*.png`](../DifferentTipsTEST/Graphs/), [nose_tip_cfd_drag_summary.csv](../05_test_data_and_analysis/derived/nose_tip_cfd_drag_summary.csv) |
| Team logs | [nose_tip_cfd_results_log.md](source_notes/nose_tip_cfd_results_log.md), [bow_and_stern_cfd_test_matrix.md](source_notes/bow_and_stern_cfd_test_matrix.md) |

## 1. Objective

The study ranks candidate bow (nose-tip) profiles by pressure drag so the hull can use the lowest-drag shape that is still practical to build (requirement: [hull_research_and_design.md §1](hull_research_and_design.md#1-requirements-driving-the-hull)).

## 2. Geometry tested

All seven profiles share the same body: two curved-centreline hull bodies. The tip is defined by:
- length L = 40 mm;
- base radius R = 19.2 mm;
- L/D ≈ 1.04, so a blunt nose.

The equations are in [hull_research_and_design.md, Table 1.1-2](hull_research_and_design.md#32-plan-view-ends-bow-and-stern).

**Table 1.2-1 — Profile half-breadth y (mm) at station x (mm), from the hull shape reference**

| x | Cone | Parabolic 0.5 | Elliptical | Tangent ogive | LD-Haack (Q=0) | LV-Haack (Q=1/3) | Tangent-Haack (Q=2/3) |
|---|---|---|---|---|---|---|---|
| 5 | 2.40 | 6.79 | 9.30 | 5.39 | 5.16 | 6.16 | 7.02 |
| 10 | 4.80 | 9.60 | 12.70 | 9.51 | 8.49 | 9.87 | 11.09 |
| 20 | 9.60 | 13.58 | 16.63 | 15.14 | 13.58 | 14.95 | 16.20 |
| 30 | 14.40 | 16.63 | 18.59 | 18.22 | 17.22 | 17.94 | 18.64 |
| 40 | 19.20 | 19.20 | 19.20 | 19.20 | 19.20 | 19.20 | 19.20 |

## 3. Simulation set-up

**Table 1.2-2 — Simulation conditions (from the results log; project files not supplied)**

| Item | Value | Status |
|---|---|---|
| Solver | Autodesk CFD (Classic solver, CPU) | [V] |
| Units | CGS (dyne, cm) | [V] CSV headers |
| Inlet | Velocity 1 m/s (100 cm/s) along +Z | [V] |
| Outlet | 0 Pa gauge pressure | [V] |
| Fluid | Water | [V] |
| Iterations | 400 or more | [V] (planned setting) |
| Mesh | Batch 2 "older mesh"; SUPERTEST "finest mesh and settings" | [V] qualitative; **element counts [U]** |
| Turbulence model | "Same for all runs"; model name **[U]** | register B4 |
| Output | Wall Calculator ΣF per boundary. Drag = \|ΣFz\| over all boundaries. Tip = boundaries 8 + 11 | [V] |

Boundary IDs:
- 8 and 11: tip surfaces.
- 9 and 13: flat side faces, whose lateral forces cancel.
- The rest: aft and body surfaces.

## 4. Test batches

| Batch | Runs | Validity |
|---|---|---|
| 1 | 7 tips | Superseded. LD-Haack and Elliptical used the wrong inlet (drag about 0.005 N). Only 2 of its 7 CSVs were kept (`LDHaack-HaackResults.csv`, `EllipitalHaackResults.csv`). The other values exist only in the team log |
| 2 | All 7 tips, older mesh | Valid for ranking within the batch |
| SUPERTEST | 3 best tips, finest mesh | Most reliable. Absolute drag is about 20 % lower than batch 2, so **the two batches must not be compared directly** |

The team measured run-to-run repeatability at 1–3 %, so differences smaller than that are noise.

## 5. Results

**Table 1.2-3 — Drag results recomputed from the raw CSVs (1 dyne = 10⁻⁵ N)**

| Tip profile | Batch 2 drag (N) | vs best in batch | SUPERTEST drag (N) | vs best | Tip share of drag |
|---|---|---|---|---|---|
| LD-Haack (Von Kármán) | 2.843 | best | **2.293** | best | 72.5 % |
| LV-Haack | 2.885 | +1.5 % | 2.315 | +0.9 % | 72.1 % |
| Tangent-Haack | 2.895 | +1.8 % | 2.302 | +0.4 % | 72.2 % |
| Parabolic | 3.328 | +17.1 % | — | — | — |
| Cone | 3.822 | +34.4 % | — | — | — |
| Elliptical | 4.334 | +52.5 % | — | — | — |
| Tangent ogive | 4.348 | +52.9 % | — | — | — |

The recomputed totals match the team's log to the dyne. The team log quotes percentages against LV-Haack; this table uses the best in each batch.

![Figure 1.2-1](../07_figures_and_diagrams/plots/cfd_nose_tip_drag_comparison.png)

*Figure 1.2-1 — Nose-tip pressure drag by profile. Left: batch 2. Right: SUPERTEST. Bars within a panel are directly comparable; bars across panels are not. Source: `05_test_data_and_analysis/scripts/build_derived_data.py` run on the raw CSVs.*

**Velocity field (SUPERTEST, team observation):**
- The inlet is about 100 cm/s, peaking at about 131–132 cm/s at the shoulders.
- The wake is narrow, with no separation bubble at the tip.
- The three plots are near-identical.

| LD-Haack | Tangent-Haack | LV-Haack |
|---|---|---|
| ![](../DifferentTipsTEST/Graphs/LDHaack-HaackGraph-SUPERTEST.png) | ![](../DifferentTipsTEST/Graphs/Tangent-HaackGraph-SUPERTEST.png) | ![](../DifferentTipsTEST/Graphs/LVHaack-HaackGraph-SUPERTEST.png) |

*Figure 1.2-2 — SUPERTEST velocity magnitude (cm/s, scale at the top left of each plot). Source: `DifferentTipsTEST/Graphs/`. Plots are as exported, without annotation.*

## 6. Interpretation

1. **The Haack family is clearly better than the other shapes.** In batch 2, Parabolic is 17 % worse and Cone, Elliptical and Tangent ogive are 34–53 % worse. These gaps are far larger than the 1–3 % noise.
2. **Within the Haack family there is no meaningful difference.** The SUPERTEST spread of 0.9 % is inside the noise.
3. **The tip carries about 72 % of total pressure drag** for these blunt (L/D ≈ 1) noses, so tip shape matters a lot at this slenderness.
4. **Decision: the final hull uses LD-Haack** (Von Kármán, Q = 0) (team confirmation, 31 Oct 2026) **[V]**. The CFD results log first gave Tangent-Haack as a default pick because it is the simplest to build, with LV-Haack as a low-confidence alternative for turning. LD-Haack was adopted because it had the lowest drag in both valid batches (2.84 N in batch 2, 2.29 N in SUPERTEST), even though the Haack shapes are tied within the noise.

Traceability: requirement (low drag, §1) → research (nose-cone literature) → concept (7 profiles) → analysis (3 batches) → result (Haack family best, internally tied) → decision (LD-Haack, lowest drag in both batches) → implementation on hull V1.1.3 **[V]**.

### 6.1 Full-design CFD run (31 Oct 2026)

The team ran Autodesk CFD on the latest design. Raw wall-calculator export: [`full_design_cfd_2026-10-31.csv`](../05_test_data_and_analysis/raw_cfd_full_design/full_design_cfd_2026-10-31.csv); per-surface forces: [`full_design_cfd_surface_forces.csv`](../05_test_data_and_analysis/derived/full_design_cfd_surface_forces.csv).

**Table 1.2-5 — Full-design run compared with the tip tests**

| | Tip tests, SUPERTEST (LD-Haack) | Full-design run |
|---|---|---|
| Model | 2 simplified hull bodies, 8 surfaces | **One full hull side with its 2 turbine pods** (team), 846 surfaces |
| Inlet | 1 m/s | 1 m/s (team) |
| Wetted area | 730 cm² | 4,662 cm² (6.4 ×) |
| Drag, along the flow (Z) | 2.29 N | **5.12 N** |
| Side force (X) | −0.05 N | −0.03 N |
| Vertical force (Y) | ≈ 0 N | +0.31 N |

**Reading:**
- **This is a different model, not a re-run.** It covers one detailed hull side with its two turbine pods, against the tip tests' simplified bodies, so its drag must not be compared with the 2.29 N of the tip tests.
- **Whole-robot drag ≈ 10.2 N at 1 m/s [I]:** two hull sides × 5.12 N, ignoring interaction between the hulls. Pressure drag scales with speed squared, so ≈ 2.6 N at 0.5 m/s. This is the thrust the propulsion must supply to hold that speed.
- **Side force is almost zero** (−0.03 N), so the flow around the hull side is balanced.
- **Drag is concentrated.** 20 of the 846 surfaces carry 94 % of the drag. A mirrored pair of 66.9 cm² surfaces alone carries 32 %; which parts they are is **[U]**.
- **Some pressure is recovered.** 84 rear-facing surfaces push forwards by 0.65 N in total, so the net 5.12 N is 5.77 N of rearward push minus 0.65 N.
- **The turbines are unpowered in this run**, so their drag is that of the pods and ducts only.

**Still to record [U]:** mesh settings and whether the free surface is modelled. The MARLIN thruster's thrust is not given in the manual, so the ≈ 10 N cannot yet be checked against the available thrust.

## 7. Limitations

- **What the model leaves out.** Straight-line flow at a single speed of 1 m/s, with no free surface, so no wave drag and no yaw.
- **Pressure drag only.** No drag coefficient was computed.
- **The test nose is blunter than the planned bow.** The guidance is a bow of at least 2–3 × beam. The team flagged repeating the test with L ≥ 2D.
- **Settings are not fully documented.** Mesh and turbulence settings are known only qualitatively.

## 8. Planned but not executed

| Study | Plan | Status |
|---|---|---|
| Bow/stern matrix (11 runs) | [bow_and_stern_cfd_test_matrix.md](source_notes/bow_and_stern_cfd_test_matrix.md) | All result cells blank |
| Yaw 10–20° on the three Haack tips | Results log, "Next" | Not run |
| Bend (3 amounts) and gap (2/3/4 beams, S/L) | Hull shape reference | Not run |
| 4 m float sweep (`floats/`), SU2 2D optimiser (`hull_opt/`) | Hull shape reference | Scripts not supplied. SU2 did not converge in the sandbox (CD 1–3 vs an expected 0.02–0.05) |

## 9. Media

> **▶ Video slot: CFD simulation running.** File `07_figures_and_diagrams/media/cfd_animation.mp4` (in the Word report, use a link or QR code). Note the model, mesh batch and inlet speed shown in the clip, so it can be traced to Table 1.2-2.
