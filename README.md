# Trident-X USV

A twin-hull robot boat built by team GYARADOS (Nanyang Polytechnic) for **Trident-X 2026**, played under the *MARLIN Robotics 2026: Link Lockdown* rules. It has four ducted thruster pods, two servo-driven winches that lift moorings off the pool floor, and a twin-rack forklift that collects floating Hex Links.

![Coloured CAD model of the Trident-X robot](cad/renders/trident-x_iso.png)

| | |
|---|---|
| Size (CAD) | 323.4 W × 415.3 L × 439.9 H mm |
| Hulls | Two 400 × 80 × 124 mm demihulls, LD-Haack nose, printed in PETG |
| Propulsion | Four ducted thruster pods, about 3.9 N each in a lift test |
| Mooring retrieval | Two winches, 48T:16T gears (3:1 speed-up), driven by 180° servos |
| Hex Link collection | Fork on two vertical racks, one servo and gear per side |
| Sensing | IMU compass and gyro, radio beacon signal strength |
| Code | Python on the MARLIN Brain |

## My role

**Main designer.** I came up with the CAD design and ran the simulations.

## Key results

- **Nose shape:** seven profiles were compared in CFD. LD-Haack had 15–35 % less pressure drag than the parabolic, cone, elliptical and ogive noses. The three Haack variants were too close to separate.
- **Buoyancy:** the first hull had a calculated margin of −0.43 kg with two moorings on board. Removing 0.62 kg of hull structure brought the final version to **+0.43 kg**.
- **Printing:** a custom support cut support material from 4.0 g to 1.0 g per thruster-pod half. Non-planar slicing saved 15 % filament but was unreliable, so it was not used.
- **Software:** running the code against a simulated robot exposed a crash in the autonomous routine and a gyro-sign assumption that stops the heading controller from settling.

Numbers, methods and limitations are in [docs/FINDINGS.md](docs/FINDINGS.md).

![Nose profile pressure drag from CFD](analysis/charts/nose_tip_drag.png)

## Mechanisms

| Forklift | Mooring winch |
|---|---|
| ![Forklift animation](media/05_mechanism_net_gate.gif) | ![Winch animation](media/06_mechanism_spool.gif) |

The animations illustrate the motion; stroke and speed are not measured. The hook is a generic stand-in. These clips use an earlier colour scheme.

## CAD

| File | Use |
|---|---|
| [`cad/export/Trident-X.glb`](cad/export/Trident-X.glb) | Coloured model for web viewers and Blender |
| [`cad/export/Trident-X_coloured.stp`](cad/export/Trident-X_coloured.stp) | Coloured STEP for any CAD package |
| [`cad/inventor/FullBoatAssembly.iam`](cad/inventor/FullBoatAssembly.iam) | Native Autodesk Inventor 2027 assembly; open `FullBoatAssembly.ipj` first |
| [`cad/renders/`](cad/renders/) | Isometric, front, right and top views |

| Colour | Part |
|---|---|
| Slate | Demihulls |
| Light grey | Thruster pods, kit beams, forklift mounts |
| Yellow | Winch servo mounts |
| Orange and copper | Winch gears |
| Off-white | Winch spools |
| Blue | Forklift gears |
| Lavender | Forklift racks |
| Purple | Fork |

To rebuild the model (Windows, Inventor 2027, Inventor closed):

```
pwsh -File cad/tools/export_coloured_model.ps1 -MeshDir <empty temp folder>
pip install numpy trimesh fast-simplification
python cad/tools/build_glb.py <same temp folder>
```

Colours are set in [`cad/tools/palette.json`](cad/tools/palette.json). The script never saves the Inventor files.

## Code

| File | Content |
|---|---|
| [`code/main.py`](code/main.py) | Latest robot program found (12 Nov 2026), unmodified. See the [known issues](docs/FINDINGS.md#5-software) before running it. |
| [`code/prototype/main.py`](code/prototype/main.py) | Earlier proof of concept: calibrate, scan for the beacon, turn towards it |
| [`code/variants/spatula_test.py`](code/variants/spatula_test.py) | Test program (10 Nov 2026) with separate control of each thruster and the fork servos |
| [`code/simulation/`](code/simulation/) | Simulated MARLIN SDK and offline tests for both programs |

```
python code/simulation/test_competition.py
python code/simulation/test_prototype.py
python analysis/plot_results.py
```

## Repository layout

```
cad/        Inventor source, coloured exports, renders, export tools
code/       robot program, prototype, simulator
analysis/   CFD exports, derived data, chart script, charts
docs/       findings
media/      mechanism animations
engineering-log/  full working record: design documents, scripts, CFD data, renders, clips, print files
CAD files/base/   original starter-kit CAD
*.md        early notes on nose shapes and hull design
```

The [engineering log](engineering-log/README.md) holds everything behind the summary, including the scripts that produced the data, plots, animations and slicing comparison.

## Credits

Designed and built by team GYARADOS, Nanyang Polytechnic. CAD of the kit parts (Brain, servos, beams, beacon) belongs to MARLIN Robotics and is included only so that the assembly opens. No licence has been chosen, so all rights are reserved by the respective authors.
