# Nose / bow shape reference (L = 40 mm, R = 19.2 mm)

All shapes: tip at x = 0, base radius R at x = L. Revolve the closed profile 360 degrees about the x axis.
Inventor equation syntax is unit-aware. Trig arguments need `1 rad * t`, and x(t) and y(t) must each come out as a length (mm).
Only the Haack equations follow Autodesk's documented trig form; the others are untested in Inventor. Tick **Show units** if one turns red.

## Parameters (Manage > Parameters > User Parameters)

| Name | Unit | Value | Used by |
|---|---|---|---|
| L | mm | 40 | all |
| R | mm | 19.2 | all |
| Q | ul | 0 / 0.3333 / 0.6667 | Haack |
| rho | mm | (R * R + L * L) / (2 ul * R) = 51.267 | tangent ogive |

Q values: 0 = Von Karman (LD-Haack), 0.3333 = LV-Haack, 0.6667 = tangent Haack.

## Equations (Sketch > Equation Curve > Parametric, Cartesian)

| Shape | tmin | tmax | x(t) | y(t) |
|---|---|---|---|---|
| Cone | 0 | 1 | `L * t` | `R * t` |
| Parabolic (power 0.5) | 0 | 1 | `L * t` | `R * sqrt(t)` |
| Elliptical | 0 | 1 | `L * t` | `R * sqrt(1 ul - (1 ul - t) * (1 ul - t))` |
| Tangent ogive | 0 | 1 | `L * t` | `sqrt(rho * rho - (L - L * t) * (L - L * t)) + R - rho` |
| Haack (Q) | 0 | 3.14 | `L / 2 ul * (1 ul - cos(1 rad * t))` | `R / sqrt(3.14 ul) * sqrt(t - sin(2 rad * t) / 2 ul + Q * sin(1 rad * t) * sin(1 rad * t) * sin(1 rad * t))` |

Notes
- Haack: pi is entered as 3.14 (tmax too), so the end point lands about 0.03% short of R. `PI` is the exact built-in.
- If Q was created with a length unit, use `Q / 1 mm` in place of `Q`.
- Close the profile with a line from (L, R) to (L, 0), then along the x axis back to (0, 0).

## Check values: y (mm) at each x (mm)

| x | Cone | Parabolic 0.5 | Elliptical | Tangent ogive | Haack Q=0 | Haack Q=1/3 | Haack Q=2/3 |
|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 5 | 2.40 | 6.79 | 9.30 | 5.39 | 5.16 | 6.16 | 7.02 |
| 10 | 4.80 | 9.60 | 12.70 | 9.51 | 8.49 | 9.87 | 11.09 |
| 20 | 9.60 | 13.58 | 16.63 | 15.14 | 13.58 | 14.95 | 16.20 |
| 30 | 14.40 | 16.63 | 18.59 | 18.22 | 17.22 | 17.94 | 18.64 |
| 40 | 19.20 | 19.20 | 19.20 | 19.20 | 19.20 | 19.20 | 19.20 |

## Generated files

| File | What it is |
|---|---|
| `haack_C0_vonkarman.step / .dxf / .csv` | Von Karman nose, Q = 0 |
| `haack_C033_lvhaack.step / .dxf / .csv` | LV-Haack nose, Q = 1/3 |
| `haack_C067_tangent.step / .dxf / .csv` | Tangent Haack nose, Q = 2/3 |
| `haack.py` | Regenerates all of the above. Edit L, R and the C values at the top. |

- `.step` is a finished revolved solid. Open it directly.
- `.dxf` is the half profile (spline, base line, axis line). Use Insert > AutoCAD file in a sketch, then Revolve.
- `.csv` is the point list (x_mm, y_mm), for Sketch > Insert > Points from spreadsheet.
- These files are fixed values. Changing L, R or Q in Inventor will not update them.
- Opening a STEP file breaks the associative link to CFD.

## Test notes

- L/D is about 1 here, so every nose is blunt. A longer L lowers drag.
- Keep L, R, domain, speed and mesh identical across shapes in CFD.
- Rank by the Wall Calculator drag, not by colour.
