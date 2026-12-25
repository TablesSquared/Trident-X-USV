# Fishing Mechanism (Mooring Retrieval)

| | |
|---|---|
| Pillar / section | 1.3 |
| Status | Partial. The concept and CAD parts are identified; the cord, ratio, hook, prototypes and tests are pending (register B7–B9) |
| Sources | `TridentX_Research and Documentations.docx`; CAD: [`Spool Top V2.1`](../CAD%20files/Spool%20Top%20V2.1.ipt), [`Spool Middle V2.1`](../CAD%20files/Spool%20Middle%20V2.1.ipt), [`Spool End V1.1`](../CAD%20files/Spool%20End%20V1.1.ipt), [`Spur Gear1 V2.1`](../CAD%20files/Spur%20Gear1%20V2.1.ipt), [`Spur Gear2 V2.1`](../CAD%20files/Spur%20Gear2%20V2.1.ipt), [`Fishing Servo Mount V1.3.1`](../CAD%20files/Fishing%20Servo%20Mount%20V1.3.1.ipt) |

## 1. Requirement

| Requirement | Source |
|---|---|
| Lift a Mooring (Ø150 mm base ring, 157 mm tall, about 0.4 kg) off the Pool Floor at about 500 mm depth and carry it to the Starting Area | <A3> p. 53, <SC4> |
| **Release it** so that it rests on the floor and is not in Possession when scored | <SC4 a, c> |
| Robot hull may not touch the floor; the mechanism may dip below the waterline | <SG6> |
| Must not detach from the robot | <R11>, <G5> |
| Stow within 300 × 500 × 250 mm at the start | <R4> |
| Score value: 10 points per Mooring. Three Moorings are on the pool's centreline | p. 24 |

## 2. Concept development

The concepts recorded in the Word document and the team sketches are listed in order. The order follows the document; dates are **[U]**.

| # | Concept | Evidence | Outcome |
|---|---|---|---|
| C1 | Wheel under the hull to bear the Mooring's weight (foldable to meet the size limit), plus a claw to grab it | Sketches, Figures 1.3-1 and 1.3-2 | Not selected [I] |
| C2 | Cylinder that the Mooring fits inside, instead of a claw | Text note | Not selected [I] |
| C3 | Four-finger claw driven by a central slider rod and linkages | Reference diagram, Figure 1.3-3 | Not selected [I] |
| C4 | Retractable arm with a string attached at the top, pulled by a winch, so gravity brings the arm down | Notebook sketch, Figure 1.3-4 | Evolved into the spool [I] |
| **C5** | **Servo-driven spool paying out a cord with a hook** | CAD spool and gear parts (V2.1, 29 Oct 2026) | **Selected** [V from CAD] |

| | |
|---|---|
| ![Figure 1.3-1](../07_figures_and_diagrams/team_sketches/sketch_mooring_retrieval_concept_front.png) | ![Figure 1.3-2](../07_figures_and_diagrams/team_sketches/sketch_mooring_retrieval_wheel_concept_side.png) |
| *Figure 1.3-1 — Mooring retrieval concept, front view (team sketch)* | *Figure 1.3-2 — Wheel-supported concept, side view (team sketch)* |

| | |
|---|---|
| ![Figure 1.3-3](../07_figures_and_diagrams/research_references/reference_four_finger_claw_linkage.png) | ![Figure 1.3-4](../07_figures_and_diagrams/team_sketches/sketch_retractable_arm_winch_concept.jpg) |
| *Figure 1.3-3 — Four-finger claw linkage reference (research diagram)* | *Figure 1.3-4 — Retractable arm and winch idea (team notebook)* |

**Why a spool? [I]** These reasons are inferred from the concept list and must be confirmed by the team.
- **Depth.** A cord reaches 500 mm depth without a long rigid arm, which would break the 250 mm start-height limit.
- **Mass.** It adds little mass.
- **Hook-and-lift.** A hook can engage the Mooring's top post or its ring without clamping onto anything. Clamping onto Pool Elements is forbidden by <G6>, although Moorings are Scoring Elements, not Pool Elements.

## 3. Design inspiration: Bambu Lab AMS

The mechanism is **inspired by** the Bambu Lab Automatic Material System (AMS) filament feeder. It is not a copy and does not share parts. The common idea is a motor-driven spool that winds and unwinds a strand under control. In the AMS the strand is filament; here it is cord. *(Basis: team brief. Which AMS features were borrowed, such as the spool geometry or the feed roller, is **[U]**, register B9.)*

## 4. Mechanical architecture

```mermaid
flowchart LR
    S[MARLIN Servomotor<br/>180° absolute position] --> G1[Spur Gear 1 V2.1]
    G1 --> G2[Spur Gear 2 V2.1]
    G2 --> SP[Spool: Top V2.1 / Middle V2.1 / End V1.1]
    SP --> C[Cord] --> H[Hook] --> M((Mooring))
    MT[Fishing Servo Mount V1.3.1] -.holds.-> S
```

*Figure 1.3-5 — Fishing mechanism drive train. The CAD export confirms the order: the servo drives Spur Gear 1, which drives Spur Gear 2 on the spool (see below).*

**CAD findings (read-only export, 30 Oct 2026; [cad_dimensional_review.md](../04_system_integration/cad_dimensional_review.md)):**
- **There are two fishing units**, one on each side, each with its own servo, gear pair and spool [V].
- **Spur Gear 1** (Ø70 mm OD) has the servo-horn keyhole, so it is the **driving gear on the servo**. **Spur Gear 2** (Ø24.9 mm OD, helical) drives the spool. The pair is a **speed-up** [V].
- **Ratio ≈ 2.8–3:1** [I]. That is the ratio of the outside diameters, assuming both gears have the same tooth size. It is consistent with the 48:16 recommendation, but the teeth were not counted.
- **Spool flanges are Ø90 mm** [V]. The drum (winding) diameter was not measured.

| Spur Gear 1 (servo) | Spur Gear 2 (spool pinion) | Spool Middle | Servo mount |
|---|---|---|---|
| ![](../07_figures_and_diagrams/cad_renders/fishing_spur_gear1_v2_1_front.png) | ![](../07_figures_and_diagrams/cad_renders/fishing_spur_gear2_v2_1_iso.png) | ![](../07_figures_and_diagrams/cad_renders/fishing_spool_middle_v2_1_iso.png) | ![](../07_figures_and_diagrams/cad_renders/fishing_servo_mount_v1_3_1_iso.png) |

*Figure 1.3-9 — Fishing mechanism parts. Source: read-only CAD export.*

**Table 1.3-1 — Fishing mechanism parts (CAD revision numbers from the pack-and-go log)**

| Part | CAD revision | Inferred function |
|---|---|---|
| Spool Top V2.1 | V12 | Upper flange of the spool |
| Spool Middle V2.1 | V12 | Drum the cord winds onto |
| Spool End V1.1 | V6 | End flange / shaft end |
| Spur Gear1 V2.1 | V9 | Pinion or driven gear |
| Spur Gear2 V2.1 | V16 | Mating gear |
| Fishing Servo Mount V1.3.1 | V12 | Mounts the servo to the hull |

## 5. Sizing study

The team used an AI research assistant to make a first sizing estimate (Figures 1.3-6 and 1.3-7). These are **planning estimates, not measured or built values**.

**Table 1.3-2 — Research recommendation (research screenshot)**

| Item | Recommendation |
|---|---|
| Line travel | 550 mm to the surface + 100 mm lift + 50 mm margin ≈ 700 mm |
| Spool | Ø ≈ 75 mm, so 233 mm of line per turn and 3 turns for 700 mm |
| Gearing | Single-stage 3:1 speed-up: 16-tooth pinion on the servo, 48-tooth gear on the spool. Module 1.5; pitch diameters 24 mm / 72 mm |
| Line | 1 mm Dyneema instead of paracord |
| Width | About 90–100 mm per unit, so each unit fits within 150 mm |
| Spool torque | At 1.6 kg of line force, about 6 kg·cm |

**Table 1.3-3 — Servo torque check (research screenshot; formula as shown there: servo torque = F × 55 cm ÷ (2π × 0.9), against a 22 kg·cm stall at 5 V)**

| Case | Line force | Servo torque | % of stall |
|---|---|---|---|
| Static | 0.8 kg | ≈ 7.8 kg·cm | 35 % |
| Moderate waves and drag | 1.2 kg | ≈ 11.7 kg·cm | 53 % |
| Heavy waves (2× snatch) | 1.6 kg | ≈ 15.6 kg·cm | 71 % |

| | |
|---|---|
| ![Figure 1.3-6](../07_figures_and_diagrams/research_references/research_spool_sizing.png) | ![Figure 1.3-7](../07_figures_and_diagrams/research_references/research_servo_torque_check.png) |
| *Figure 1.3-6 — Spool sizing (research output)* | *Figure 1.3-7 — Servo torque check (research output)* |

### 5.1 Engineering check against the manual (flagged, not resolved)

1. **Servo travel.** The MARLIN Servomotor Module is a **180° absolute-position servo** (manual p. 39). With a 3:1 speed-up, 0.5 servo turn gives **1.5 spool turns ≈ 350 mm** of line with a Ø75 mm spool. That is half the 700 mm target.
   - Reaching 700 mm with one 180° sweep would need either a 6:1 ratio or a spool of about Ø150 mm.
   - Either change also doubles the servo torque per unit of line force (next point).
   - **The CAD shows a speed-up of about 3:1, as researched**, so this concern applies to the actual design. The drum diameter is still **[U]** (register B7, E1). Even at the Ø90 mm flange, 1.5 turns give at most about 424 mm of line.
2. **Torque with the speed-up.** The servo sees spool torque × gear ratio ÷ efficiency.
   - Example: 1.6 kg × 3.75 cm × 3 ÷ 0.9 ≈ 20 kg·cm, which is close to the quoted 22 kg·cm stall.
   - The MARLIN servo's own stall torque is **not given in the manual [U]**.
3. **Line force basis.** The 0.8 kg static case is consistent with the team's mass of 0.8 kg for 2 Moorings, or 0.4 kg per Mooring.
4. **Line material.** The brief describes paracord; the research recommends Dyneema. Which one was used is **[U]**. Its legality under <R8> is an open question (Q-R1 in [requirements](../00_project_overview/requirements_and_constraints.md#7-open-rule-questions)).

### 5.2 CAD reach check (31 Oct 2026)

The CAD now fixes the drum and the ratio: the drum is **Ø60 mm** and the gears are **48:16 teeth, exactly 3:1** (Design Accelerator parameters in `Spur Gear1 V2.1` and `Spur Gear2 V2.1`) **[V]**.

| Quantity | Value | Basis |
|---|---|---|
| Spool turn per 180° servo sweep | 540° = 1.5 turns | Servo 180° (manual p. 39) × 3:1 **[V]** |
| Cord paid out per sweep | ≈ 0.30 m (4 mm paracord, pitch Ø64 mm); ≈ 0.29 m (1 mm Dyneema) | 1.5 × π × pitch diameter |
| Drum axis to the top of a Mooring | ≈ 0.45 m | Drum axis 88 mm above the deck **[V]** + freeboard ≈ 20 mm **[I]** + (500 − 157) mm of water **[V]** |
| Cord needed to reach it | ≈ 0.32 m | With a ≈ 70 mm hook hanging ≈ 60 mm below the drum when stowed **[A]** |
| Proposed drum | **Ø66 mm**, giving ≈ 0.33 m per sweep | Still inside the Ø90 mm flanges |

The research target of 700 mm (Table 1.3-2) assumed lifting the Mooring to the surface. A Mooring only scores resting on the floor of the Starting Area (<SC4>), so the cord mainly has to reach it and lift it clear of the floor while the robot moves. The reach must still be confirmed in the pool, along with the real hook length and stowed position.

## 6. Operating sequence (intended)

```mermaid
stateDiagram-v2
    [*] --> Stowed
    Stowed --> Positioning: drive over Mooring on Centerline
    Positioning --> Lowering: servo unwinds spool
    Lowering --> Hooked: hook engages Mooring
    Hooked --> Lifting: servo winds spool
    Lifting --> Transport: drive to Starting Area
    Transport --> Release: lower until Mooring rests on floor
    Release --> Stowed: unhook and retract (Mooring no longer Possessed)
```

*Figure 1.3-8 — Intended operating sequence, derived from the rules (<SC4>). How the hook releases the Mooring is **[U]**, register B8.*

## 7. Prototypes, testing and integration

| Item | Status |
|---|---|
| Prototype iterations (spool V1 → V2.1; gear revisions up to V16) | CAD history shows heavy iteration; **reasons [U]**, register B9 |
| Pool tests: hook success rate, lift time, line tangling | **[U]** |
| Control code | Not implemented in the proof-of-concept `main.py` (see [software_architecture.md](../02_programming_and_electronics/software_architecture.md)) |
| Mass on the robot | 0.3 kg ("Fishing" column, `WeightsData.xlsx` Sheet2) |

## 8. Media

![Figure 1.3-10](../07_figures_and_diagrams/media/spool_motion_sequence.png)

*Figure 1.3-10 — Spool mechanism in motion: the servo gear turns the spools, and the cords pay out and lower the hooks below the hull. **Representative animation**: the hook is a generic 70 mm three-prong model made for illustration ([`generic_three_prong_hook.ipt`](../05_test_data_and_analysis/representative_models/generic_three_prong_hook.ipt)), the cords are drawn lines, and the 300 mm drop and 30 mm drum radius are assumptions. Clips: [`06_mechanism_spool.mp4`](../07_figures_and_diagrams/media/clips/06_mechanism_spool.mp4), [`03_closeup_hook.mp4`](../07_figures_and_diagrams/media/clips/03_closeup_hook.mp4).*

![Spool mechanism animation](../07_figures_and_diagrams/media/clips/06_mechanism_spool.gif)
