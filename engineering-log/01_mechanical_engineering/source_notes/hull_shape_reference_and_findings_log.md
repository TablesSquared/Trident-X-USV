# Hull shape reference

Log of hull / bow / stern shape work for the two-hull boat. Rules of thumb are marked as such. Confirm with CFD drag.

## Terms (official term, then easy name in brackets)

| Term | Easy name | Meaning |
|---|---|---|
| Plan view | (top view) | Hull seen from above. This is the 2D shape being tested. |
| Bow | (front) | Forward end of the hull. |
| Stern | (back / rear) | After end of the hull. |
| Stem | (tip of the front) | Foremost point of the bow, x = 0. |
| Transom | (flat back end) | Flat cut-off face at the stern. |
| Entrance | (bow taper) | Section where the hull narrows toward the bow. |
| Run | (stern taper) | Section where the hull narrows toward the stern. |
| Parallel middle body | (straight middle) | Constant-width section between entrance and run. |
| Centreline | (middle line) | Line along the middle of the hull, bow to stern. |
| Beam, B | (width) | Widest full width of the hull. |
| Half-breadth | (half width) | B/2 at a given x. This is what y(t) in the equations gives. |
| LOA, L | (length) | Length overall, bow to stern. |
| L/B | (slenderness ratio) | Length divided by beam. Higher means slimmer. |
| Demihull | (each of the 2 hulls) | One hull of a twin-hull boat. |
| Hull separation, S | (gap) | Distance between the two hulls. Literature uses S/L, centreline to centreline. |
| Curved centreline | (banana shape) | Hull bent along its length. "Banana" is informal. |

## Plan view of one hull

```
 flow ->    x = 0                                              x = L

            BOW (front)                          STERN (back)
                  _______________________________
             _.-''                                '-._
 Stem --> *- - - - - - - - - - - - - - - - - - - - - -|<-- Transom
             '-._                                _.-'
                  '''''''''''''''''''''''''''''''
            |<- Entrance ->|<- Parallel mid body ->|<-- Run -->|
            |<------------- L (length overall) -------------->|

  - - -  Centreline        Beam B = full width at the widest point
  Half-breadth = B/2 at any x. Hull edge is y(x), mirrored about the centreline.
```

Two hulls (top view):

```
 flow ->
      _.--''''--._        Demihull 1
     '            '
           ^
           |  S  (hull separation)
           v
      _.--''''--._        Demihull 2
     '            '
```

## Bow and stern

| End | Profile | Length | Notes |
|---|---|---|---|
| Bow, entrance (front) | Haack Q = 1/3 or parabolic 0.5 | At least 2-3x beam | Fuller shape copes with a slight angle to the flow on a curved hull. Von Karman (Q = 0) gives the lowest drag but is the finest. |
| Stern, run (back) | Von Karman (Q = 0) or parabolic, mirrored | About 1.5-2x bow length | Flow slows here and separates if the taper is steep. Keep the closing half angle at 10-12 deg or less. |
| Stern, transom (flat end) | Truncated tail | Flat end a few % of beam | Easier to build, little extra drag. Blunt transom is the control case. |

- Elliptical: safe, no shoulder separation, slightly more drag. Cone: shoulder suction. Keep the shoulder (where the bow meets the middle) smooth.
- Banana hulls: keep the bend gentle. Inward-angled demihulls gave higher resistance in a 2025 paper (see log). Test 3 bend amounts, then the gap.
- Slenderness: L/B of 8-10 or more per hull matters more than the tip type.
- Waves dominate drag at ship speed. Plan-view CFD cannot show this, so use it to rank shapes only.

Test order: bow (Haack 1/3 vs parabolic vs elliptical), then bend (3 amounts), then gap (2, 3, 4 beams, also as S/L), then stern (tapered Haack, parabolic, truncated, blunt). Keep L, beam, domain, speed and mesh identical. Rank by Wall Calculator drag, not colour.

## Dimensions

### Nose test profile (L = 40 mm, R = 19.2 mm, L/D about 1.04, so blunt)

Tip at x = 0, base radius R at x = L. Revolve about the x axis, or mirror y(x) for a plan-view hull edge.

| Name | Unit | Value | Used by |
|---|---|---|---|
| L | mm | 40 | all |
| R | mm | 19.2 | all |
| Q | ul | 0 / 0.3333 / 0.6667 | Haack |
| rho | mm | (R * R + L * L) / (2 ul * R) = 51.267 | tangent ogive |

Q: 0 = Von Karman (LD-Haack), 0.3333 = LV-Haack, 0.6667 = tangent Haack.

### Inventor equations (Sketch > Equation Curve > Parametric, Cartesian)

Inventor is unit-aware: trig arguments need `1 rad * t`, and x(t), y(t) must each be a length. Only the Haack equations follow Autodesk's documented trig form; the rest are untested. Tick **Show units** if one turns red.

| Shape | tmin | tmax | x(t) | y(t) |
|---|---|---|---|---|
| Cone | 0 | 1 | `L * t` | `R * t` |
| Parabolic (power 0.5) | 0 | 1 | `L * t` | `R * sqrt(t)` |
| Elliptical | 0 | 1 | `L * t` | `R * sqrt(1 ul - (1 ul - t) * (1 ul - t))` |
| Tangent ogive | 0 | 1 | `L * t` | `sqrt(rho * rho - (L - L * t) * (L - L * t)) + R - rho` |
| Haack (Q) | 0 | 3.14 | `L / 2 ul * (1 ul - cos(1 rad * t))` | `R / sqrt(3.14 ul) * sqrt(t - sin(2 rad * t) / 2 ul + Q * sin(1 rad * t) * sin(1 rad * t) * sin(1 rad * t))` |

- Haack uses pi = 3.14 (tmax too), so the end lands about 0.03% short of R. `PI` is exact.
- If Q was created with a length unit, use `Q / 1 mm` in place of `Q`.
- Close the profile: line (L, R) to (L, 0), then back along the x axis to (0, 0).
- Stern from the same equation: flip with `L - L / 2 ul * (1 ul - cos(1 rad * t))` for x(t), using the longer stern L.

### Check values: y (mm) at each x (mm)

| x | Cone | Parabolic 0.5 | Elliptical | Tangent ogive | Haack Q=0 | Haack Q=1/3 | Haack Q=2/3 |
|---|---|---|---|---|---|---|---|
| 0 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| 5 | 2.40 | 6.79 | 9.30 | 5.39 | 5.16 | 6.16 | 7.02 |
| 10 | 4.80 | 9.60 | 12.70 | 9.51 | 8.49 | 9.87 | 11.09 |
| 20 | 9.60 | 13.58 | 16.63 | 15.14 | 13.58 | 14.95 | 16.20 |
| 30 | 14.40 | 16.63 | 18.59 | 18.22 | 17.22 | 17.94 | 18.64 |
| 40 | 19.20 | 19.20 | 19.20 | 19.20 | 19.20 | 19.20 | 19.20 |

### Test float (STEP files, mm)

Body of revolution: R = 250, D = 500, L = 4000 (L/D = 8). Same stern (Haack, 1000) for all.

| Set | Bow length | Variants | Volume (L) |
|---|---|---|---|
| `floats/float_1..6` | 1000 (blunt: 250) | blunt, cone, ogive, parabolic, elliptic, Haack | 700, 714, 616, 664, 639, 621 |
| `sweepA_bowlen_*` | 500 / 750 / 1000 / 1500 / 2000 | Haack bow, midbody adjusts | 707, 659, 621, 554, 498 |
| `sweepB_power_*` | 1000 | power exponent 0.3 / 0.5 / 0.7 / 0.9 | 671, 674, 687, 704 |

Volumes differ, so compare drag per litre as well as drag.

### CFD domain for the 4 m float (Autodesk CFD)

| Item | Value |
|---|---|
| Upstream of bow | 6 m (1.5 L) |
| Downstream of stern | 20 m (5 L) |
| Width x height | 3 m x 3 m (6 D); half model: about 1.5 m below waterline |
| Inlet / outlet | 1 m/s velocity / 0 Pa gauge pressure |
| Sides | Slip / symmetry |
| Mesh target | 300-500k elements, same settings for every shape |
| Blockage | float cross-section under 5% of box (about 2%) |
| Sanity drag, one float | about 10-20 N at 1 m/s (my rough estimate, not checked) |

### Stern taper lengths for R = 19.2 mm (straight taper)

| Half angle | 8 deg | 10 deg | 12 deg | 15 deg |
|---|---|---|---|---|
| Stern length (mm) | 137 | 109 | 90 | 72 |

### SU2 2D plan-view case (`hull_opt/`)

| Item | Value |
|---|---|
| Hull | L = 4 m, 10 half-width stations, stern end half-width 0.02 m |
| Fixed during search | plan area 0.8 m^2, max beam 0.5 m |
| Domain | 6 m upstream, 20 m downstream, half-width 1.5 m |
| Fluid | water 998.2 kg/m^3, mu 1.003e-3 Pa.s, 1 m/s |
| Expected CD | about 0.02-0.05 for a slender hull |

## Files

| Path | What it is |
|---|---|
| `haack/haack_C0_vonkarman`, `haack_C033_lvhaack`, `haack_C067_tangent` (.step / .dxf / .csv) | Haack noses at L = 40, R = 19.2 |
| `haack/haack.py` | Regenerates them. Edit L, R and C at the top. |
| `floats/gen.py`, `floats/sweep.py` | Generate the test floats and sweeps |
| `hull_opt/mesh.py`, `hull.cfg`, `optimise.py` | SU2 2D mesh, config and optimiser loop |

- `.step` is a finished solid. `.dxf` is the half profile (Insert > AutoCAD file, then Revolve). `.csv` is x, y points in mm (Sketch > Insert > Points from spreadsheet).
- These are fixed values. Changing parameters in Inventor will not update them.
- Opening a STEP file breaks the associative link to CFD.

## Findings log

[verified] = seen in docs or run in the sandbox. [unverified] = from memory or untested in your version.

### 2026-10-14

- Autodesk CFD solver is CPU-only. Scalable solver is for roughly 10-50M elements across nodes; use Classic on a laptop. [verified]
- Mesh Adaptation changes the mesh only. Run it off first, then enable and continue from the last iteration; starting from iteration 0 deletes results. [verified]
- Wall Calculator: Results tab > Results Tasks > Wall Calculator. Select hull surfaces, tick Force, Calculate, read the total in the Output tab. [verified]
- Mesh sizing: Setup tab > Mesh Sizing > Autosize, then Generate mesh. Labels vary by version. [verified]
- Autodesk CFD has no shape optimiser. Fusion Generative Design is structural only. [unverified beyond a search]
- Inventor equation curves need unit-aware syntax (`1 rad * t`, lengths out). Not yet confirmed working on your file. [verified in docs and forum]
- SU2 pipeline: the optimiser loop runs end to end, but the 2D RANS solve did not converge in my sandbox (CD 1-3, expected 0.02-0.05). Validate on your install first. The plain SU2 binary has no adjoint, so the loop is derivative-free. [verified]
- SU2 adjoint optimisation needs `SU2_CFD_AD` and `SU2_DOT_AD`, which a forum thread suggests means compiling from source. [verified from a CFD Online thread]
- 2025 JMSE paper: inward-angled demihulls gave higher resistance. Delft 372 data cited there: narrow spacing (S/L about 0.167) peaks interference, wider (S/L about 0.3) lowers resistance. Read the paper itself. [from abstract and introduction]
- Hull spacing in the literature is S/L (Southampton tests 0.2-0.6), not beams. Convert my "3 beams or more" before comparing.
- Correction: bow length should be at least 2-3x beam, not 1-2x as I first said. The shorter figure conflicted with the nose-length rule.
- Plan-view and double-body CFD rank shapes only. They cannot show wave drag.

### To check out

- [ ] Does the Inventor equation curve accept the Haack equations with Q set to `ul`?
- [ ] Does the SU2 solve converge on your install, and is drag about 0.02-0.05 for a slender hull?
- [ ] Bow: Haack Q = 1/3 vs parabolic vs elliptical, in CFD drag.
- [ ] Banana bend: 3 amounts, same length and beam.
- [ ] Hull gap: 2, 3, 4 beams, also as S/L against the 0.2-0.6 literature range.
- [ ] Stern: tapered Haack vs parabolic vs truncated vs blunt.
- [ ] Repeat the tip test with L of at least 2x the diameter (nose test is L/D about 1).
- [ ] Read the JMSE 2025 demihull angle paper before trusting the banana bend guess.

## Resources

Links are from searches. Summaries are mine, so check the pages.

- Nose cone design (Wikipedia): nose profiles with equations. https://en.wikipedia.org/wiki/Nose_cone_design
- Catamaran spacing and angle, CFD (JMSE 2025): https://mdpi-res.com/d_attachment/jmse/jmse-13-00815/article_deploy/jmse-13-00815.pdf
- Catamaran interference, Southampton (S/L 0.2-0.6): https://eprints.soton.ac.uk/462776
- Delft catamaran interference, URANS CFD: https://repository.tudelft.nl/file/File_8bb2b89c-71ca-4ca7-ac27-8d590475c969
- Slender catamaran, viscous interference: https://ijtech.eng.ui.ac.id/download/article/4269
- Inventor Equation Curve reference: https://help.autodesk.com/cloudhelp/2015/ENU/Inventor-Help/files/GUID-A86513B2-9624-4F4D-B6BA-8409AC4F0EB8.htm
- Forum, Haack nose in Inventor: https://forums.autodesk.com/t5/inventor-forum/difficulties-with-equation-curves/m-p/8654089
- Forum, PI and units in trig: https://forums.autodesk.com/t5/inventor-forum/pi-in-equations-does-not-evaluate/m-p/11978194/highlight/true
- Autodesk CFD Wall Calculator: https://help.autodesk.com/cloudhelp/2023/ENU/SimCFD-UsersGuide/files/GUID-4EE581FA-CE48-4571-9627-E91C10649172.htm
- Autodesk CFD automatic sizing: https://help.autodesk.com/cloudhelp/2017/ENU/SimCFD-UsersGuide/files/GUID-AA5E9A73-6088-476A-88E5-CADE9951A1A2.htm
- Autodesk CFD mesh adaptation: https://help.autodesk.com/cloudhelp/2023/ENU/SimCFD-UsersGuide/files/GUID-CB2F0968-7149-4679-AC93-DD2D4070BD13.htm
- Autodesk CFD scalable solver: https://help.autodesk.com/cloudhelp/2023/ENU/SimCFD-UsersGuide/files/GUID-16809D30-587A-497E-B973-604536307770.htm
- SU2 site, tutorials and docs: https://su2code.github.io/
- CFD Online, SU2 adjoint shape optimisation: https://cfd-online.com/Forums/su2/253458-su2-adjoint-shape-optimization.html
- SU2 worked example, drag minimisation: https://rescale.com/blog/design_optimization_su2_software/
- Gmsh (mesher used by `mesh.py`): https://gmsh.info
