# Bilge (superellipse section)

Cross-section of the banana float, tuned by one exponent `n`. Volume is held constant across `n` so CFD runs compare fairly.

## Installation & Setup

```
BananaHull/
├─ BananaHull_v2_1_1-params.xml   all params (hull, mass, bilge)
├─ Master.ipt                     params only, no geometry
└─ Bilge.ipt                      section sketch + 50 mm test extrude
```

Quick start:

1. New part `Master.ipt`. Open Manage > Parameters and import `BananaHull_v2_1_1-params.xml`.
2. Replace the PLACEHOLDER params with real values: `m_rest`, `m_payload`, `m_float`, `V_full`.
3. New part `Bilge.ipt`. Manage > Derive > `Master.ipt`, untick solids/sketches, tick Parameters only.
4. Sketch on XY > Create > Equation Curve (Parametric), t min `0 deg`, t max `90 deg`:
   - x(t) = `R * cos(1 rad * t) ^ (2 ul / n)`
   - y(t) = `-b * sin(1 rad * t) ^ (2 ul / n)`
5. Mirror the curve about the Y axis, close the top with a line (the waterline), extrude 50 mm.

## Operation

Edit only these two in `Master.ipt`, save, then Update `Bilge.ipt`:

| Run | n | g | Bilge |
|---|---|---|---|
| 1 | 2 | 0.7854 | Full ellipse (baseline) |
| 2 | 2.5 | 0.8452 | Slightly tighter |
| 3 | 3 | 0.8833 | Tighter, flatter bottom |
| 4 | 4 | 0.9270 | Near-box |

Fixed: `R` (half-beam, 24 mm), `T_L`, `BL1`, `TL1`, `Q` = 0.
Auto: `b`, `L_eff`, `V_full_req`.

Per run:

1. Set `n` and `g`, Update.
2. iProperties volume of the test extrude should equal `2 * R * b * g * 50 mm` (half-section area x length).
3. Export or note `b` for the CFD waterline.

## How It Works & Debugging

```
m_total ──► V_sub = m_total / (N·ρ_w) ──► V_full_req = V_sub / f_target
                                                  │
L_eff = T_L − 0.5(BL1+TL1) ───────────────────────┤
R (half-beam) ────────────────────────────────────┤
g(n) ─────────────────────────────────────────────┘
                                                  ▼
                              b = V_full_req / (4·R·g·L_eff)
                                                  ▼
              section: |y/R|^n + |z/b|^n = 1  ──►  curve in Bilge.ipt
```

- Full section area = 4·R·b·g, with g = Γ(1+1/n)² / Γ(1+2/n). Same volume for every `n` because `b` re-solves.
- Haack C=0 ends hold half the section area, so they count as half their length in `L_eff` (valid for `Q` = 0).
- Inference, not confirmed: bow and tail are Haack C=0 with the tail tip length doubled (`TL1` = 2 · `BL1`) and a straight mid-body.

| Symptom | Cause / fix |
|---|---|
| Red cell in Parameters | Unit mismatch. Retype the unit on that cell. |
| Curve unit error | Use `1 rad * t` and `2 ul / n`. |
| `n` = 2 not a half-ellipse | `g` not updated, or `R`/`b` swapped. |
| `b` far larger than `R` | Placeholder `V_full` / masses. A circular float with `R` = 24 mm holds about 380 cm³ over `L_eff`. |
| Volume off by more than a few % | `g` doesn't match `n`, or the sketch isn't closed on the waterline. |
| Derived param can't be edited | Read-only. Edit in `Master.ipt`. |
