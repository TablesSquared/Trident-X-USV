# Requirements and Constraints

| | |
|---|---|
| Pillar | Cross-pillar (feeds all three) |
| Status | Complete. Every rule is verified against the manual |
| Primary source | [`MARLIN-2026-Game-Manual-v1.0.pdf`](../MARLIN-2026-Game-Manual-v1.0.pdf), *MARLIN Robotics 2026: Link Lockdown*, v1.0, 11 August 2026 |

Page numbers are PDF pages of the manual. Rule tags such as <R4> are the manual's own. The manual is authoritative ("Head Referees have ultimate and final authority", <C1>, p. 44). This document summarises the rules and cites where each one comes from; it does not replace the manual's wording.

## 1. The game

Link Lockdown is played in a pool of about 3 m × 2 m, filled to 500 mm ± 10 mm (p. 9, <C4 e> p. 46).

**Table 0.1-1 — Pool contents (Pool Overview, p. 9)**

| Element | Quantity | Type | Key dimensions (Appendix A) |
|---|---|---|---|
| Hex Link | 56 (28 red-up, 28 blue-up) | Floating Scoring Element | 82.7 mm across flats, 25 mm thick <A2> p. 52–53 |
| Mooring | 3, on the Centerline | Submerged, negatively buoyant Scoring Element | Ø150 mm base ring, 157.2 mm tall, 36.1 mm top <A3> p. 53–54 |
| Beacon | 1, random position on the Centerline | Floating Scoring Element with radio and battery | Ø110 mm, 180 mm tall, Ø42 mm bottom loop <A1> p. 50–51 |
| Alliance Bollard | 4 (2 per alliance, in the corners) | Pool Element with a tethered Bollard Hex Link | <A5> p. 56–57 |
| Anchorage | 1, centre of the pool | Pool Element, white base with 6 posts | 895 × 420 mm base, posts Ø48 mm <A4> p. 54–55 |
| Alliance Starting Area | 2 | 2 m × 0.4 m zone on each short edge | p. 22 |
| Pool | — | — | 2929 × 1905 mm nominal <A6> p. 58 |

![Figure 0.1-1](../07_figures_and_diagrams/competition_manual/manual_p58_pool_dimensions_A6.png)

*Figure 0.1-1 — Pool dimensions and layout (manual <A6>, p. 58). Source: game manual.*

## 2. Match structure

| Period | Duration | Control | Source |
|---|---|---|---|
| Autonomous | 0:20 | Robot acts on its own; no driver input of any kind <G10> | Match definition p. 14, <G10> p. 31 |
| Intermission | Unspecified | Referees score Auto and announce the Autonomous Bonus | p. 15 |
| Driver Controlled | 2:40 | Drive Team Members use controllers | p. 14 |

- Scores are evaluated 5 s after each period ends, or once everything is at rest, whichever comes first <SC1> (p. 24).
- Robots designed to exploit the 5 s grace period get a Minor Violation.
- Qualification matches are 2 v 2 (two teams per alliance). Elimination matches are 1 v 1 (p. 15).
- Each team plays at least 6 qualification matches <C7>.
- The top 16 teams go on to a seeded elimination bracket <C10> (p. 48).

## 3. Scoring

**Table 0.1-2 — Point values (Scoring Rules table, p. 24)**

| Scoring action | Points | Counts towards | Rule |
|---|---|---|---|
| Beacon Scored in own Starting Area at the end of Auto | 10 | Autonomous Bonus only | <SC2 d>, <SC6> |
| Each Robot Berthed in the Anchorage at the end of Auto | 3 | Autonomous Bonus only | <SC5 c> |
| Each Hex Link Scored (directly or Chained) | 1 | Auto Bonus during Auto; Match Score at the end of the match | <SC2 b>, <SC3> |
| Each Mooring Scored | 10 | Auto Bonus during Auto; Match Score at the end of the match | <SC2 c>, <SC4> |
| Each Robot Berthed in the Anchorage at the end of Driver | 5 | Match Score | <SC5 c> |

**Autonomous Bonus <SC2> (p. 24–25).**
- The Autonomous Bonus is the alliance's total score in the Autonomous Period.
- It is added to the final score of whichever alliance scored more in Auto. On a tie, including 0–0, both alliances get it.
- Every other Auto point is voided, but the scored elements stay where they are.

**Scoring conditions:**
- **Hex Link <SC3> (p. 25).**
  - The Hex Link must be face-to-face with the Bollard Hex Link, or Chained to an already-scored Hex Link, with the **same upward-facing colour**.
  - It must not be in a robot's Possession.
  - Robots **may flip Hex Links** to change their colour (Hex Link definition, p. 20).
- **Mooring <SC4> (p. 26).**
  - The Mooring must rest on the Pool Floor.
  - Any part of it must touch the vertical projection of the Starting Area boundary, or the whole Mooring must be inside.
  - It must **not be in a robot's Possession**.
- **Berthing <SC5> (p. 26).** Every part of the robot above water must sit inside the vertical projection of the Anchorage base. Submerged hull overhang is acceptable.
- **Anchorage capacity <SG5> (p. 35).** The Anchorage holds 3 robots in qualification matches and 1 in elimination matches. **If more robots qualify as Berthed than that, no robot receives the bonus.**
- **De-scoring <SG4> (p. 35).** Teams may remove opponent Hex Links from opponent Bollards and take Moorings out of the opponent's Starting Area.

**Tiebreakers <C8> (p. 47)**, in order:
1. The alliance with no Disqualified team.
2. The alliance that won the Autonomous Bonus.
3. The alliance that scored the Beacon.

**Qualification ranking <C9>:** Win Rate, then Average Score, then Average Schedule Difficulty Points.

## 4. Robot design constraints

**Table 0.1-3 — Inspection and robot rules (Section 3, p. 36–43)**

| ID | Requirement | Design consequence | Rule |
|---|---|---|---|
| RC-1 | Fits within a **300 × 500 mm** footprint and is ≤ **250 mm** above the waterline at the start | Limits hull length, beam and mechanism stowage | <R4> p. 37, <SG1> p. 34 |
| RC-2 | Never more than **500 mm** above the waterline. Horizontal expansion is unlimited after the start but must stay inside the pool | Mechanisms may unfold sideways once the match starts | <R5> p. 37, <SG2> p. 34 |
| RC-3 | Only official, unmodified MARLIN electronics. **At most 1 Robot Brain and 1 battery** | Fixes the electronics architecture and mass; antenna changes must not modify electronics | <R6> p. 37 |
| RC-4 | Inert cable harnesses only (no added power, splitting or breakout) | Rewiring is limited to routing | <R6 d> |
| RC-5 | Official batteries in sealed jackets, unmodified | — | <R7> p. 41 |
| RC-6 | Structure must be MARLIN parts, **team-fabricated parts** (e.g. 3D prints), or commercial springs, fasteners, O-rings and bearings | Allows printed hulls, gears and spools; paracord/Dyneema need checking (see [Q-R1](#7-open-rule-questions)) | <R8> p. 41 |
| RC-7 | Waterproof; no sharp edges; no contaminating materials | Seals around the Brain; printed parts must not shed | <R9> p. 42 |
| RC-8 | Two ID flags (≥ 50 × 100 mm, team number ≥ 40 mm tall), facing opposite ways, above water | Mast and flag space on top of the robot | <R10> p. 43 |
| RC-9 | A single unified robot that cannot split apart | The fishing hook must stay attached to the robot | <R11>, <G5> |
| RC-10 | Must not resemble Scoring or Pool Elements | Avoid hex shapes or yellow beacon-like parts | <R12> p. 43 |
| RC-11 | Never fully submerged; must not rest on the Pool Floor. Mechanisms may dip below the waterline | The fishing line may go to the floor; the hull may not | <SG6> p. 35 |
| RC-12 | Should be hard to capsize and able to right itself; no manual recovery | Low centre of gravity, wide twin hull | <G17> p. 33, <R5> note |

**Compliance status of the current CAD** (details in [cad_dimensional_review.md §5](../04_system_integration/cad_dimensional_review.md#5-compliance-check-against-r4-start-configuration)):
- **RC-1 footprint: ⚠ fails.** The robot is 307.2 mm wide over the hulls and 323.4 mm with the pods, against the 300 mm limit.
- **RC-1 height: ⚠ marginal.** It complies only if the freeboard is ≤ 24 mm.
- **RC-2: OK.**

## 5. Interaction rules relevant to strategy

| Rule | Summary | Page |
|---|---|---|
| <G6> | Do not clamp or latch onto Pool Elements (Bollards, Anchorage posts, walls) | 29 |
| <G12> | Strategies aimed solely at destroying, capsizing or entangling opponents are not allowed. Defensive play that is not destructive is allowed | 31 |
| <G13> | Referees favour the offensive robot in judgement calls | 32 |
| <G14> | You cannot force an opponent into a penalty | 32 |
| <G15> | Holding (Trapping in ≤ 60 × 60 cm, Pinning, Lifting) is limited to a 5-count | 32 |
| <G16> | Scoring Elements cannot be used as "gloves" to break other rules | 33 |
| <G17> | Accidentally capsizing an opponent is Minor; doing it on purpose can be Major and lead to Disqualification | 33 |
| <SG3> | Removing elements from the pool is a Minor Violation | 34 |

## 6. Control architecture constraint

The robot is a **thin client** (Control architecture, p. 41):
- All team code runs on the **Team Laptop** through the MARLIN VSCode Extension.
- The Robot Controller relays commands to the Robot Brain over Bluetooth.

This shapes the software design (see [software_architecture.md](../02_programming_and_electronics/software_architecture.md)).

**Table 0.1-4 — Official MARLIN electronics (component table, p. 39–40)**

| Component | Key specification from the manual |
|---|---|
| Robot Battery | 7.4 V, 3000 mAh 50C 2S LiPo, XT60 |
| Robot Brain | 8 Motor Ports, 6 Sensor Ports, Bluetooth to the controller |
| Thruster Module | Clockwise and counter-clockwise variants, on Motor Ports |
| Servomotor Module | **180° absolute-position** servo, on Motor Ports |
| Inertial Sensor Module | 9-axis IMU (magnetometer, accelerometer, gyroscope), on Sensor Ports |
| Radio Receiver Module | Receives the Beacon signal; on Sensor Ports |

## 7. Open rule questions

| ID | Question | Why it matters | Suggested action |
|---|---|---|---|
| Q-R1 | Does paracord or Dyneema line count as a legal structural material under <R8>? It is not obviously a "fastener" or a "spring" | The fishing mechanism depends on it | Ask the Head Referee at the pre-event clarification session (<C1> note, p. 45) |
| Q-R2 | Does hooking a Mooring count as Possession only while it is lifted? <SC4 c> requires release before scoring | Defines the fishing mechanism's release step | Same |
| Q-R3 | Does coiling or re-routing the Radio Receiver lead change "electrical function" under <R6 d>? | The wire-configuration experiment | Same. See [wire_configuration_experimentation.md](../02_programming_and_electronics/wire_configuration_experimentation.md) |
