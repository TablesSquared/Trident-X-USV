# Net Mechanism: Hex Link Collection and Flipping

| | |
|---|---|
| Pillar / section | 1.4 |
| Status | Partial. The rules basis and inferred architecture are documented; the team must confirm the mechanism, its research and its tests (register B10, B11) |
| Sources | CAD: [`RACKOWNV1`](../CAD%20files/RACKOWNV1.ipt), [`BigGear_Ver3`](../CAD%20files/BigGear_Ver3.ipt), [`Spatula`](../CAD%20files/Spatula.ipt), [`Part5`](../CAD%20files/Part5.ipt), [`Part6`](../CAD%20files/Part6.ipt), [`servo`](../CAD%20files/servo.ipt), [`Servo+Horn _1_.iam`](../CAD%20files/Servo+Horn%20_1_.iam) (+ `_MIR` mirrors); Word document |

Terminology: the brief calls these game pieces "tiles". The manual's term **Hex Link** is used here.

## 1. Requirement

| Requirement | Source |
|---|---|
| Collect floating Hex Links: 82.7 mm across flats, 25 mm thick, magnetic edges | <A2> p. 52 |
| Present each Hex Link with its **colour side matching our Bollard** facing up. Robots may flip Hex Links | p. 20, <SC3> |
| Connect them face-to-face to the Bollard Hex Link or to a scored chain, then let go (not Possessed) | <SC3 a–c> |
| Do not clamp or latch onto the Alliance Bollard | <G6> |
| Score value: 1 point per Hex Link. 56 in the pool, 28 of each colour at the start | p. 9, 24 |

The flip requirement is the key engineering driver. Only 28 Hex Links start in our colour. Flipping opposing-colour Hex Links both raises our ceiling and denies the opponent (see [competition_strategy.md](../03_competition_strategy/competition_strategy.md)).

## 2. Research and inspiration

| Source of inspiration | Idea taken | Evidence |
|---|---|---|
| Fishing boats and net collection | Funnel floating objects between hulls towards a collection point | Team sketch (Figure 1.4-1); research sources **[U]**, register B11 |
| Forklifts | A flat tine (spatula) slides under an object and lifts or tilts it, which flips the Hex Link | Team brief; CAD `Spatula`, `RACKOWNV1` |

![Figure 1.4-1](../07_figures_and_diagrams/team_sketches/sketch_hex_link_funnel_twin_hull.png)

*Figure 1.4-1 — Team sketch: twin hulls form a funnel that guides Hex Links (blue hexagons) to the centreline. Source: Word document, image 18.*

Team notes (Word document):
- "Funnel to collect and line up the hexlinks?"
- "Maybe add a stopper at the front/end to allow it to flow through."

## 3. Inferred mechanism architecture [I]

The following is inferred from the CAD part names and must be confirmed by the team (register B10):

```mermaid
flowchart LR
    SV[MARLIN Servo + horn<br/>servo.ipt, Servo+Horn.iam] --> BG[BigGear_Ver3<br/>pinion]
    BG --> RK[RACKOWNV1<br/>rack, linear travel]
    RK --> SPT[Spatula<br/>forklift tine]
    SPT --> HL((Hex Link<br/>lift / flip))
    P5[Part5 / Part6<br/>guides or brackets?] -.-> RK
```

*Figure 1.4-2 — Inferred net mechanism: the servo turns a gear that drives a rack; the rack moves a spatula that slides under a Hex Link and tips it. Mirrored (`_MIR`) parts suggest one unit on each side of the robot.*

**Inferred flipping principle [I]:**
1. The spatula slides under a floating Hex Link.
2. The rack raises the leading edge.
3. Past the tipping point the Hex Link rotates 180° about its trailing edge and lands colour-reversed.

Geometric check:
- The Hex Link is 82.7 mm across flats and 25 mm thick.
- To tip it, the spatula must lift one edge more than about 25 mm above the far edge before the Hex Link slides off. **The actual rack stroke is [U].**

### 3.1 CAD confirmation (read-only export, 30 Oct 2026)

The full assembly ([cad_dimensional_review.md](../04_system_integration/cad_dimensional_review.md)) confirms the forklift layout:
- **Two vertical racks**, `RACKOWNV1` and its mirror, each 257 mm long. They run from Y = −31 mm (below the deck, near the waterline) to +226 mm.
- Each rack is driven by a **servo-mounted gear**. `BigGear_Ver3` (Ø90.7 mm, with a servo-horn keyhole) is on one side, and a `Spur Gear2` is in the matching position on the other. The two sides use different gears, which is **[U]**: possibly a work in progress.
- The racks carry one **`Spatula`**: a two-tine fork, 146 × 205 mm, projecting forward to the bow. **The mechanism lifts vertically, like a forklift**.
- **`Part5`** (slotted bracket on a kit beam) and **`Part6`** (U-channel block) sit at the racks. They are probably the servo/rack mount and the rack guide **[I]**.

| Rack | Big gear | Spatula (fork) | Part5 | Part6 |
|---|---|---|---|---|
| ![](../07_figures_and_diagrams/cad_renders/net_rack_v1_iso.png) | ![](../07_figures_and_diagrams/cad_renders/net_big_gear_v3_front.png) | ![](../07_figures_and_diagrams/cad_renders/net_spatula_iso.png) | ![](../07_figures_and_diagrams/cad_renders/net_part5_iso.png) | ![](../07_figures_and_diagrams/cad_renders/net_part6_iso.png) |

*Figure 1.4-3 — Net mechanism parts. Source: read-only CAD export.*

**Revised flipping principle [I]:**
1. The fork tines slide under a floating Hex Link at the waterline.
2. The racks lift the fork.
3. How the Hex Link is made to flip (rather than simply being lifted) is still **[U]**. It could be tilting off one tine edge or a stop on the frame (register B10).

## 4. Iterations and testing

| Part | CAD revision | Note |
|---|---|---|
| RACKOWNV1 | V9 | "OWN" may mean a team-designed rather than library rack [I] |
| BigGear_Ver3 | V6 | Third design version |
| Spatula | V6 | |
| Part5 / Part6 | V2 / V3 | Generic names; **purpose [U]**. Should be renamed descriptively in CAD (rename needs approval) |

Tests, success rate per Hex Link, cycle time and failure modes: **[U]**.

## 5. Final implementation

| Item | Value |
|---|---|
| Mass ("Gate" column, `WeightsData.xlsx` Sheet2, V1.1.3) | 0.329 kg [V]. That "Gate" = the net mechanism is **[I]** |
| Servo port and control code | **[U]**; not in the proof-of-concept code |

## 6. Media

![Figure 1.4-4](../07_figures_and_diagrams/media/net_gate_motion_sequence.png)

*Figure 1.4-4 — Net / gate mechanism in motion: the servo gears drive the vertical racks, lifting the fork and the carried Beacon. **Representative animation** with an illustrative 120 mm stroke. Clip: [`05_mechanism_net_gate.mp4`](../07_figures_and_diagrams/media/clips/05_mechanism_net_gate.mp4); close-up of the fork: [`02_closeup_spatula.mp4`](../07_figures_and_diagrams/media/clips/02_closeup_spatula.mp4).*

![Net mechanism animation](../07_figures_and_diagrams/media/clips/05_mechanism_net_gate.gif)

**Team screen recordings (Inventor, 30 Oct 2026).** The three clips below are trimmed and cropped from the team's own recordings of the CAD being moved in Inventor. They show the modelled motion, not a physical test.

| Fork lifting and lowering | Servo gear driving the rack |
|---|---|
| ![Figure 1.4-5](../07_figures_and_diagrams/media/clips/10_closeup_mech_net_fork.gif) | ![Figure 1.4-6](../07_figures_and_diagrams/media/clips/11_closeup_mech_net_gear_rack.gif) |

*Figure 1.4-5 — The vertical racks lift and lower the fork (spatula). Clip: [`10_closeup_mech_net_fork.mp4`](../07_figures_and_diagrams/media/clips/10_closeup_mech_net_fork.mp4) (11.4 s).*
*Figure 1.4-6 — Close-up of the blue servo gear meshing with the rack during the same motion. Clip: [`11_closeup_mech_net_gear_rack.mp4`](../07_figures_and_diagrams/media/clips/11_closeup_mech_net_gear_rack.mp4) (11.4 s).*

![Figure 1.4-7](../07_figures_and_diagrams/media/clips/13_net_beacon_upright_to_lying.gif)

*Figure 1.4-7 — The Beacon on the fork, moving from upright to lying down and back. Clip: [`13_net_beacon_upright_to_lying.mp4`](../07_figures_and_diagrams/media/clips/13_net_beacon_upright_to_lying.mp4) (8.2 s, cropped to remove the online editor's watermark). The recording shows the two Beacon positions; the pivot and the mechanism that tips the Beacon are not defined in the CAD **[U]**.*
