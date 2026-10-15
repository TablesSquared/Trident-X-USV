# Haack Nose-Tip CFD Comparison

Autodesk CFD, two banana-shaped hulls. Units: CGS (dyne, cm). Inlet 1 m/s (100 cm/s) along Z.
Drag = |TOTAL FZ|. Tip surfaces = boundaries 11 + 8. Lower drag is better.

## Recommendation

- Final test (SUPERTEST): LD, Tangent and LV Haack are tied on drag (<1% spread). Choose on build ease.
- Default pick: **Tangent Haack** (simplest to build). Low-confidence guess for turning: LV Haack.
- Parabolic, Cone, Elliptical, Tangent Ogive are 15-50% worse on drag (older mesh).
- Straight-line runs say nothing about turning. Next test: 10-20 deg yaw runs on LD, LV, Tangent. Compare side force, yaw moment, drag at angle.

## Final test: SUPERTEST (finest mesh and settings, most reliable)

| Tip | Drag (dyne) | vs LD | Tip surfaces (dyne) | Tip share | Residual FX | Tip avg P (b11 / b8) |
|---|---|---|---|---|---|---|
| LD Haack | 229,330 | +0.0% | 166,319 | 73% | -5,034 | 896 / 882 |
| Tangent | 230,223 | +0.4% | 166,108 | 72% | 3,346 | 780 / 765 |
| LV Haack | 231,501 | +0.9% | 167,018 | 72% | 3,320 | 839 / 807 |

Velocity plots (all three): inlet about 100 cm/s, peak about 131-132 cm/s at the shoulders, narrow wake, no separation bubble at the tip, plots near-identical.
Absolute drag is about 20% lower than the earlier batch due to the mesh/settings change. Do not compare across batches.

### Per-boundary, SUPERTEST

**LD Haack**

| Boundary | Area (cm²) | Avg P (dyne/cm²) | FX | FZ |
|---|---|---|---|---|
| 1 | 145.1 | -847 | 121,394 | -25,742 |
| 2 | 34.2 | -875 | 29,928 | -1,101 |
| 5 | 145.1 | -880 | -125,914 | -27,387 |
| 7 | 34.2 | -882 | -30,150 | -1,120 |
| 8 | 82.9 | 882 | 33,043 | -83,069 |
| 9 | 102.6 | -1,184 | -121,516 | -3,796 |
| 11 | 82.9 | 896 | -34,300 | -83,250 |
| 13 | 102.6 | -1,194 | 122,481 | -3,865 |

**Tangent**

| Boundary | Area (cm²) | Avg P (dyne/cm²) | FX | FZ |
|---|---|---|---|---|
| 1 | 145.1 | -898 | 128,352 | -27,629 |
| 2 | 34.2 | -995 | 34,044 | -1,124 |
| 5 | 145.1 | -872 | -124,942 | -26,151 |
| 7 | 34.2 | -992 | -33,922 | -1,097 |
| 8 | 83.2 | 765 | 22,001 | -82,804 |
| 9 | 102.6 | -1,285 | -131,791 | -4,029 |
| 11 | 83.2 | 780 | -23,088 | -83,304 |
| 13 | 102.6 | -1,293 | 132,693 | -4,085 |

**LV Haack**

| Boundary | Area (cm²) | Avg P (dyne/cm²) | FX | FZ |
|---|---|---|---|---|
| 1 | 145.1 | -905 | 129,421 | -27,859 |
| 2 | 34.2 | -995 | 34,014 | -1,116 |
| 5 | 145.1 | -877 | -125,620 | -26,318 |
| 7 | 34.2 | -992 | -33,930 | -1,099 |
| 8 | 83.1 | 807 | 26,148 | -82,748 |
| 9 | 102.6 | -1,295 | -132,874 | -4,045 |
| 11 | 83.1 | 839 | -28,272 | -84,270 |
| 13 | 102.6 | -1,310 | 134,432 | -4,046 |

## Earlier batch (older mesh), all 7 tips

| Tip | Drag (dyne) | vs LV | Residual FX |
|---|---|---|---|
| LD Haack (rerun) | 284,292 | -1.5% | 161 |
| LV Haack | 288,519 | baseline | 1,667 |
| Tangent | 289,497 | +0.3% | -124 |
| Parabolic | 332,761 | +15.3% | 4,584 |
| Cone | 382,209 | +32.5% | -136 |
| Elliptical (rerun) | 433,437 | +50.2% | 6,257 |
| Tangent Ogive | 434,769 | +50.7% | -4,765 |

## First batch (superseded)

| Tip | Drag (dyne) | Tip surfaces | Residual FX | Note |
|---|---|---|---|---|
| LV Haack | 281,193 | 193,324 | 1,649 | |
| Tangent | 282,477 | 195,898 | -1,592 | |
| Parabolic | 330,587 | 239,845 | -2,003 | |
| Cone | 375,026 | 281,900 | -15,122 | FX asymmetry |
| Tangent Ogive | 438,852 | 343,977 | -18,904 | FX asymmetry |
| LD Haack | 515 | n/a | 1 | invalid, wrong inlet |
| Elliptical | 654 | n/a | 13 | invalid, wrong inlet |

## Notes

- Boundary IDs: 11/8 = tip surfaces, 13/9 = flat side faces (lateral forces cancel), rest = aft/body. IDs 7/5 vs 5/3 differ between files but don't affect the tip numbers.
- Run-to-run variation between reruns was 1-3%, so differences below that are noise.
- Forces are from the CSV exports only (pressure totals). No Cd computed.

## To check / next

- Yaw-angle runs (10-20 deg) on LD, LV, Tangent for turning.
- Rerun the four rejected tips with the SUPERTEST settings only if needed.
- Settings to keep identical across runs: velocity inlet 1 m/s, outlet pressure 0, same fluid, domain, mesh refinement region, 400+ iterations, same turbulence model.
