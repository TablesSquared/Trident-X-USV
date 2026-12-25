# Hull Research and Design

| | |
|---|---|
| Pillar / section | 1.1 |
| Status | Partial. Research and method are documented; final dimensions and CAD renders are pending (register B1, B2) |
| Sources | [hull_shape_reference_and_findings_log.md](source_notes/hull_shape_reference_and_findings_log.md), [bilge_superellipse_section_method.md](source_notes/bilge_superellipse_section_method.md), [`CompleteHullV1.1.3.ipt`](../CAD%20files/CompleteHullV1.1.3.ipt), [`WeightsData.xlsx`](../WeightsData.xlsx) |

Labels: **[V]** Verified · **[I]** Inferred · **[A]** Assumption · **[U]** Unknown.

## 1. Requirements driving the hull

| Requirement | Source |
|---|---|
| Fit within a 300 × 500 mm footprint and be ≤ 250 mm above the waterline at the start | <R4> |
| Carry about 3.5 kg in the worst case (2 Moorings) with positive reserve buoyancy | [buoyancy_and_weight_validation.md](buoyancy_and_weight_validation.md) |
| Resist capsizing and keep a low centre of gravity | <G17>, <R5> note |
| Low drag for quick transits over a 2.9 m pool | Strategy: time-limited match |
| Leave space between the hulls for the fishing line and Hex Link handling | [fishing_mechanism_design.md](fishing_mechanism_design.md), [net_mechanism_design.md](net_mechanism_design.md) |

## 2. Configuration research

**Evidence available:**
- The team chose a **twin-hull (catamaran) layout** with two "demihulls" **[V]**.
- Each demihull has a **curved centreline**, the informal "banana" shape **[V]**.

**Evidence missing:** sketches or rationale for configurations considered and rejected (monohull, trimaran, flat pontoon) **[U]**, register B1.

The research notes collected these findings from the literature (sources in [references.md](../06_references_and_datasheets/references.md)):

**Table 1.1-1 — Literature findings used in hull design (findings log, 14 Oct 2026)**

| Finding | Source quality | Design consequence |
|---|---|---|
| Inward-angled demihulls gave higher resistance (JMSE 2025) | From abstract and introduction only | Keep the curved-centreline bend gentle; test 3 bend amounts |
| Hull interference peaks at narrow spacing (S/L ≈ 0.167) and falls by S/L ≈ 0.3 (Delft 372 data); Southampton tests cover S/L 0.2–0.6 | Literature summary | Express hull gap as S/L, not as "beams" |
| Slenderness L/B ≥ 8–10 per hull matters more than tip shape | Rule of thumb | Prioritise slender demihulls within the 500 mm length |
| Plan-view CFD cannot capture wave drag | Method limitation | CFD is used to rank shapes only |

**Inferred reasons for the twin hull [I]:**
- Two slender hulls give high roll stability for a given displacement.
- They leave a central gap where Hex Links can be funnelled (see the team sketch below) and where a fishing line can drop.

![Figure 1.1-1](../07_figures_and_diagrams/team_sketches/sketch_hex_link_funnel_twin_hull.png)

*Figure 1.1-1 — Team sketch: twin hulls funnelling Hex Links towards the centreline, with motor pods behind each hull. Source: `TridentX_Research and Documentations.docx`, image 18.*

## 3. Hull geometry definition

### 3.1 Terminology

The terms used here (bow, stern, entrance, run, beam B, length L, half-breadth, demihull, separation S) are defined in the [hull shape reference](source_notes/hull_shape_reference_and_findings_log.md#terms-official-term-then-easy-name-in-brackets).

### 3.2 Plan-view ends (bow and stern)

The bow and stern use nose-cone profiles from rocketry. They are defined as Inventor parametric equation curves [V]:

**Table 1.1-2 — Profile equations (Inventor parametric form; L = profile length, R = base half-breadth)**

| Profile | x(t) | y(t) | t range |
|---|---|---|---|
| Haack series (Q) | L/2 · (1 − cos t) | R/√π · √(t − sin(2t)/2 + Q·sin³t) | 0 … π |
| Parabolic (power 0.5) | L·t | R·√t | 0 … 1 |
| Elliptical | L·t | R·√(1 − (1 − t)²) | 0 … 1 |
| Tangent ogive | L·t | √(ρ² − (L − L·t)²) + R − ρ, with ρ = (R² + L²)/(2R) | 0 … 1 |

For the Haack series:
- Q = 0 gives LD-Haack (Von Kármán).
- Q = 1/3 gives LV-Haack.
- Q = 2/3 gives what the team calls "Tangent Haack".

Bow and stern design guidance [V, rule of thumb]:
- **Bow length:** at least 2–3 × beam.
- **Stern length:** about 1.5–2 × the bow length.
- **Stern closing half-angle:** ≤ 10–12°.

Which profile was selected, and why, is covered in [computational_fluid_dynamics_analysis.md](computational_fluid_dynamics_analysis.md).

### 3.3 Cross-section (bilge)

The underwater cross-section is a **superellipse** with exponent n [V] ([bilge method](source_notes/bilge_superellipse_section_method.md)):

$$\left|\frac{y}{R}\right|^n + \left|\frac{z}{b}\right|^n = 1$$

Where:
- R = half-beam, fixed at **24 mm** [V];
- b = draft depth of the section (mm);
- n = shape exponent. n = 2 is an ellipse; a larger n gives a flatter bottom and tighter bilge.

The full-section area is $A = 4 R b\, g(n)$, where $g(n) = \Gamma(1+1/n)^2/\Gamma(1+2/n)$.

To compare sections fairly, the required displaced volume is held constant and b is solved for:

$$b = \frac{V_{full,req}}{4 R\, g(n)\, L_{eff}}, \quad V_{full,req} = \frac{m_{total}}{N \rho_w f_{target}}$$

Where:
- N = number of floats;
- ρ_w = water density, 1000 kg/m³ (the workbook value);
- f_target = target submerged fraction;
- L_eff = the effective length, with each Haack Q = 0 end counted as half its length.

**Table 1.1-3 — Bilge exponent runs planned (bilge method)**

| Run | n | g(n) | Section |
|---|---|---|---|
| 1 | 2 | 0.7854 | Full ellipse (baseline) |
| 2 | 2.5 | 0.8452 | Slightly tighter |
| 3 | 3 | 0.8833 | Tighter, flatter bottom |
| 4 | 4 | 0.9270 | Near-box |

Results of these runs: **[U]**. No CFD or test output for the bilge study was supplied (register B5).

## 4. Design iterations

**Table 1.1-4 — Hull versions found in the evidence**

| Version | Evidence | What is known |
|---|---|---|
| `floatv3.ipt` | Original GitHub export | Early float part [I] |
| v1.1.1.1 | `WeightsData.xlsx` Sheet2 row 4 | Displaced volume 2.50 L per float (min); float mass 0.442 kg |
| v1.1.1.2 | Sheet2 row 5 | Volume 2.69 L per float (min); float mass 0.510 kg |
| **V1.1.3** | Sheet2 row 6; `CompleteHullV1.1.3.ipt` (CAD V2, 30 Oct 2026) | Same volumes as v1.1.1.2; float mass 0.376 kg. First version with positive reserve buoyancy when carrying 2 Moorings |

What changed geometrically between versions, and why: **[U]**. The workbook only shows the volume rising from v1.1.1.1 to v1.1.1.2 (+7.5 %) and the mass falling in V1.1.3. The team's future-work note lists "Optimised hull — resizing to accommodate for optimal volume to buoyancy" (Word doc), which is consistent with this trend.

## 5. Final hull (V1.1.3)

**Table 1.1-5 — Final hull parameters** (CAD values from the read-only Inventor export, 30 Oct 2026; see [cad_dimensional_review.md](../04_system_integration/cad_dimensional_review.md))

| Parameter | Value | Status |
|---|---|---|
| Configuration | Twin demihull | [V] CAD |
| Demihull length L | 400 mm | [V] CAD |
| Demihull beam B | 80 mm (half-beam 40 mm) | [V] CAD. The bilge study used a 24 mm half-beam, so the final hull is wider |
| Demihull depth (keel to deck) | 124 mm | [V] CAD |
| Slenderness L/B | 5.0 | [V] Below the 8–10 rule of thumb, a trade-off forced by the 500 mm length limit |
| Hull centreline separation S | 227.15 mm (S/L = 0.57) | [V] CAD. Inside the literature range of 0.2–0.6 |
| Overall width over the hulls | **307.2 mm** | [V] CAD. **⚠ Exceeds the 300 mm start footprint <R4>** (register E7) |
| Construction | Each demihull is **two printed halves** (`Hull-Half1/2-V4.1.1`), each **hollow** (closed internal void) | [V] CAD body check |
| Plastic volume per demihull | 1.775 L (798.6 + 976.7 cm³) | [V] CAD |
| Enclosed volume per float | 3.20 L (displaced 2.69 L) | [V] Sheet2. This is 81 % of the 80 × 124 × 400 mm bounding box, which is plausible for this shape but not measured from the CAD |
| Displaced / total volume, both floats | 5.38 / 6.40 L | [V] Sheet2 |
| Bow / stern profile on the final hull | Pointed ends, visible in the top view | Exact profile **[U]**, register B6 |

| Isometric | Top | Front (section) | Side |
|---|---|---|---|
| ![](../07_figures_and_diagrams/cad_renders/hull_v1_1_3_iso.png) | ![](../07_figures_and_diagrams/cad_renders/hull_v1_1_3_top.png) | ![](../07_figures_and_diagrams/cad_renders/hull_v1_1_3_front.png) | ![](../07_figures_and_diagrams/cad_renders/hull_v1_1_3_right.png) |

*Figure 1.1-2 — Demihull V1.1.3. The top view shows the pointed bow and stern and the grid of mounting holes in the deck. The front view shows the rounded bilge section. Source: `CompleteHullV1.1.3.ipt`, read-only export.*

## 6. Limitations

- The plan-view CFD and the bilge studies rank shapes but do not predict wave drag or seakeeping.
- The hull-gap and bend studies were planned but have no recorded results.
- Physical flotation tests are not recorded (see [buoyancy_and_weight_validation.md §5](buoyancy_and_weight_validation.md#5-physical-testing)).
