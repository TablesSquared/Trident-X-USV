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

## Best tip, general use

Rule of thumb, not verified for this boat. Confirm with CFD drag.

| Pick | When |
|---|---|
| Von Karman (Q = 0) | Lowest drag for a given length and base. Default choice. |
| LV-Haack (Q = 1/3) | Slightly fuller, holds more volume. Best when displacement matters. |
| Parabolic (power 0.5) | Close to Haack in drag, easier to draw and build. |
| Elliptical | Safe, no shoulder separation, blunter tip so slightly more drag. |

- Nose length matters more than tip type: at least 2-3x the diameter. At L/D of about 1 none of them do well.
- Keep the shoulder smooth, with no sharp corner where the nose meets the body.
- At higher speed, waves dominate. A fine waterline entry (or wave-piercing bow) wins there. Double-body CFD cannot show it.

## Banana hulls (the 2 hulls on the ship)

Start with Haack Q = 1/3 or parabolic ends, but the hull curve matters more than the tip. Guesses to confirm in CFD.

| Factor | Advice |
|---|---|
| Tip | Haack Q = 1/3 or parabolic 0.5. A curved body meets the flow at a small angle, so a slightly fuller tip tolerates it better than a needle-sharp cone or Von Karman. |
| Bend | Keep it gentle. A strongly curved hull sits at an angle to the flow: extra drag and a sideways force. Test 3 bend amounts. |
| Ends | Same profile at both ends if the hull works in both directions. Otherwise a Haack bow and a longer, tapered stern. |
| Slenderness | Length to beam of 8-10 or more per hull. Matters more than the tip type. |
| Gap | 3 beams or more between hulls. A tight gap speeds up the flow between them. |

Test order (2D plan view):
1. Tip: Haack Q = 1/3 against parabolic and elliptical.
2. Bend: 3 amounts, same length and beam.
3. Gap: 2, 3, 4 beams.

Keep length, beam, domain, speed and mesh identical between runs. Rank by Wall Calculator drag, not colour.

Caveat: at ship speeds waves dominate drag. Plan-view CFD cannot show that, so use it to rank shapes only. A fine waterline entry matters more than the tip's mathematical type.

## Stern (end of the hull / ship)

Rule of thumb, not verified for this boat. Confirm with CFD.

| Factor | Advice |
|---|---|
| Shape | Tapered tail: the Haack or parabolic nose profile mirrored, or a gentler version. Shortest wake. |
| Length | Make the stern taper longer than the bow (about 1.5-2x). Flow separates on the closing taper, so it needs to be gradual. |
| Half angle | Keep the closing taper at about 10-12 degrees or less to avoid separation. For R = 19.2 mm that means a stern length of about 90 mm (12 deg) to 109 mm (10 deg) if the taper were straight. |
| Blunt transom | Control case. Big wake, high pressure drag. At speed a clean flat transom can run dry and be acceptable, but double-body CFD cannot show that. |
| Truncated tail | A tapered tail cut off with a small flat end (a few percent of beam) is easier to build and costs little drag. `mesh.py` uses a 0.02 m end half-width for this reason. |
| Banana hulls | Ends meet the flow at a small angle, so keep the stern taper gradual and check for a blue separation pocket behind the tail in the plot. |

Test order: tapered Haack tail, then parabolic tail, then truncated tail, then blunt transom as control. Same length, beam, domain, speed and mesh.

## Findings log

Verified means seen in docs or run in my sandbox. Unverified means from memory or untested in your version.

### 2026-10-14

- Autodesk CFD solver is CPU-only. Scalable solver is for roughly 10-50M elements across nodes; use Classic on a laptop. (Verified in Autodesk docs.)
- Mesh Adaptation changes the mesh only, not the shape. Run Adaptation off first, then enable it and continue from the last iteration. Starting from iteration 0 deletes results. (Verified in Autodesk docs.)
- Wall Calculator: Results tab > Results Tasks panel > Wall Calculator. Select hull surfaces, tick Force, Calculate, read the total in the Output tab. (Verified in Autodesk docs.)
- Mesh sizing: Setup tab > Mesh Sizing > Autosize, then Generate mesh. (Verified in Autodesk docs; exact labels vary by version.)
- Autodesk CFD has no shape optimiser. Fusion Generative Design is structural only. (Unverified beyond a search.)
- Inventor equation curves are unit-aware. Trig arguments need `1 rad * t`, and x(t), y(t) must each be a length. Haack equations are in the table above. (Verified in Autodesk docs and forum; not yet confirmed working on your file.)
- SU2 optimiser pipeline (`hull_opt/`: `mesh.py`, `hull.cfg`, `optimise.py`): the loop runs end to end, but the 2D RANS solve did not converge in my sandbox (drag coefficient 1-3, expected about 0.02-0.05). Needs validating on your install before trusting any result. The free SU2 binary has no adjoint, so it uses a derivative-free loop.
- Plan-view and double-body CFD rank shapes only. They cannot show wave drag.

- SU2 gradient (adjoint) optimisation needs the AD tools `SU2_CFD_AD` and `SU2_DOT_AD`, which a forum thread suggests means compiling from source. This matches why the plain binary only supports my derivative-free loop. (Verified from a CFD Online thread.)
- Catamaran literature: a 2025 JMSE CFD paper reports that inward-angled demihulls give higher resistance, and that Delft 372 data shows narrow spacing (S/L about 0.167) peaks interference while wider (S/L about 0.3) lowers resistance. This supports testing bow-in against bow-out banana layouts and gap size. (From the paper's abstract and introduction, so check the paper itself.)
- Hull spacing in the literature is given as S/L (spacing over length), with Southampton tests spanning 0.2-0.6, not in beams. Convert my "3 beams or more" advice to S/L before comparing.

### To check out

- [ ] Does the Inventor equation curve accept the Haack equations with Q set to `ul`?
- [ ] Does the SU2 solve converge on your install, and is drag about 0.02-0.05 for a slender hull?
- [ ] Haack Q = 1/3 against parabolic and elliptical bow, in CFD drag numbers.
- [ ] Banana bend: 3 amounts, same length and beam.
- [ ] Hull gap: 2, 3, 4 beams.
- [ ] Stern: tapered Haack tail against parabolic, truncated and blunt.
- [ ] Nose length: L/D is about 1 here, so repeat the tip test with L of at least 2x the diameter.
- [ ] Express the hull gap as S/L as well as beams, and compare with the 0.2-0.6 range in the literature.
- [ ] Read the JMSE 2025 demihull angle paper for the inward vs outward result before trusting my banana bend guess.

## Resources

Links are from searches in this session. Summaries are mine, so check the pages themselves.

### Nose and hull shape
- Nose cone design (Wikipedia): conical, power series, ogive, Haack and other nose profiles with equations. https://en.wikipedia.org/wiki/Nose_cone_design
- Catamaran hull spacing and angle, CFD (JMSE 2025): effect of demihull spacing ratio and demihull angle on calm-water resistance. https://mdpi-res.com/d_attachment/jmse/jmse-13-00815/article_deploy/jmse-13-00815.pdf
- Catamaran interference resistance, Southampton: tests over S/L 0.2-0.6 and a range of Froude numbers. https://eprints.soton.ac.uk/462776
- Delft catamaran interference, URANS CFD: spacing effects with verification and validation. https://repository.tudelft.nl/file/File_8bb2b89c-71ca-4ca7-ac27-8d590475c969
- Slender-body catamaran, viscous interference (CFD): velocity and pressure changes between hulls. https://ijtech.eng.ui.ac.id/download/article/4269

### Inventor equation curves
- Equation Curve reference and examples: syntax and unit rules. https://help.autodesk.com/cloudhelp/2015/ENU/Inventor-Help/files/GUID-A86513B2-9624-4F4D-B6BA-8409AC4F0EB8.htm
- Forum: Haack nose profile in Inventor (units and acos in degrees). https://forums.autodesk.com/t5/inventor-forum/difficulties-with-equation-curves/m-p/8654089
- Forum: PI and unit errors inside trig functions. https://forums.autodesk.com/t5/inventor-forum/pi-in-equations-does-not-evaluate/m-p/11978194/highlight/true

### Autodesk CFD
- Wall Calculator: https://help.autodesk.com/cloudhelp/2023/ENU/SimCFD-UsersGuide/files/GUID-4EE581FA-CE48-4571-9627-E91C10649172.htm
- Automatic sizing (mesh): https://help.autodesk.com/cloudhelp/2017/ENU/SimCFD-UsersGuide/files/GUID-AA5E9A73-6088-476A-88E5-CADE9951A1A2.htm
- Mesh adaptation: https://help.autodesk.com/cloudhelp/2023/ENU/SimCFD-UsersGuide/files/GUID-CB2F0968-7149-4679-AC93-DD2D4070BD13.htm
- Scalable solver: https://help.autodesk.com/cloudhelp/2023/ENU/SimCFD-UsersGuide/files/GUID-16809D30-587A-497E-B973-604536307770.htm

### Shape optimisation (SU2)
- SU2 site, with tutorials and docs: https://su2code.github.io/
- CFD Online thread on adjoint shape optimisation and the AD tools: https://cfd-online.com/Forums/su2/253458-su2-adjoint-shape-optimization.html
- Worked example, lift-constrained drag minimisation: https://rescale.com/blog/design_optimization_su2_software/
- Gmsh (free mesher used by `mesh.py`): https://gmsh.info
