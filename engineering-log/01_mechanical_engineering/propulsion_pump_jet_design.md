# Propulsion: Pump-Jet Pod Research

| | |
|---|---|
| Pillar / section | 1 (supplementary; not in the original brief, but the CAD and research evidence exist) |
| Status | Research documented. Whether it is used on the final robot, and any test data, are **unknown** (register B15) |
| Sources | `TridentX_Research and Documentations.docx` ("Design for the motor pod"), [`Turbine V5.3.2.ipt`](../CAD%20files/Turbine%20V5.3.2.ipt) |

## 1. Context

The robot must use official, unmodified MARLIN Thruster Modules <R6>. A team-fabricated duct or fairing around a thruster is a structural part, which <R8> allows. That makes the duct geometry the area open to improvement **[I]**.

## 2. Research

The team studied published work on **pump-jet propulsion**: a ducted rotor with a stator, in rotor–stator (R/S) or stator–rotor (S/R) order. They also studied airfoil sections for the duct (fairing) profile.

**Table 1.P-1 — Research references (from the Word document)**

| Topic | Reference |
|---|---|
| S/R pump-jet hydrodynamics | ScienceDirect, *Ocean Engineering* (2023), article S0029801823006881 |
| Two-dimensional wing / airfoil theory | ScienceDirect Topics, "two-dimensional wing" |
| Airfoil types | SlideShare overview of airfoil types |

![Figure 1.P-1](../07_figures_and_diagrams/research_references/reference_ducted_propeller_vs_pump_jet.png)

*Figure 1.P-1 — Ducted propeller compared with R/S and S/R pump-jets. Third-party figure from the referenced pump-jet paper, kept for research context.*

## 3. Concepts

![Figure 1.P-2](../07_figures_and_diagrams/team_sketches/sketch_motor_pod_flow_concepts.png)

*Figure 1.P-2 — Team sketch: motor pods placed behind the hulls, with the expected flow lines. Source: Word document, image 3.*

![Figure 1.P-3](../07_figures_and_diagrams/team_sketches/sketch_pump_jet_fairing_dimensions.png)

*Figure 1.P-3 — Team fairing section sketch. The labelled dimensions are 777, 70, 75, 14.6, 3.0, 11.6 and R6.4. The units and scale are **[U]**. Source: Word document, image 7.*

The team's design questions, recorded in the Word document:
- Will the thruster lose peak speed because the floats in front block its inflow?
- Would mounting the motors further out to the sides make turning faster?

## 4. Implementation and testing

| Item | Evidence | Status |
|---|---|---|
| `Turbine V5.3.2.ipt` | CAD revision V8. Ducted pod on a vertical strut, 96 × 150 × 197 mm | [V] CAD export (Figure 1.P-4) |
| Pods in the full assembly | **4**: fore and aft under each hull, hanging 90 mm below the keel and overhanging the hull sides by 8 mm | [V] [cad_dimensional_review.md](../04_system_integration/cad_dimensional_review.md) |
| Thrusters in code | **2** (M1, M8) in `main.py` | [V]. The mismatch with the 4 pods in CAD, and the "Motor ×4" in `WeightsData`, is **[U]** (register B15) |
| Future-work note: "Fix scram jet low pressure point and blade pocket (it's sucking its own water on the second thruster) (out of 20×20 traces, 9 traces catch)" | Word document | [V] note. Method and meaning of "traces" **[U]** |
| Future-work note: "Larger propeller sizes (60 mm)" | Word document | Planned |
| Thrust or speed tests | — | **[U]** |

![Figure 1.P-4](../07_figures_and_diagrams/cad_renders/turbine_v5_3_2_iso.png)

*Figure 1.P-4 — `Turbine V5.3.2`, a ducted thruster pod with its mounting strut. Source: read-only CAD export, 30 Oct 2026.*

**Inferred reading [I]:** "traces" are probably CFD particle traces, and 9 of the 400 traces were captured by the second thruster's intake. That would indicate that one thruster ingests the other's flow. Needs confirmation (register B15).

### 4.1 Thrust lift test and thrust against drag

**Test (team, 31 Oct 2026) [V]:** one MARLIN thruster, pulling on a string tied to a Mooring hanging in air, could just hold the Mooring's weight when actuated.

| Quantity | Value | Basis |
|---|---|---|
| Thrust, one thruster (static) | ≈ 0.4 kg × 9.81 = **≈ 3.9 N** | Mooring mass 0.4 kg (team) |
| Thrust, four thrusters | **≈ 15.7 N** | 4 × 3.9 N, assuming they add **[A]** |
| Drag of the full design at 1 m/s | ≈ 10.2 N | 2 × 5.12 N, CFD §6.1 **[I]** |
| Margin | ≈ 1.5 × | 15.7 ÷ 10.2 |
| Estimated top speed | ≈ 1.2 m/s | Drag ∝ v², so v ≈ √(15.7 ÷ 10.2) × 1 m/s **[I]** |

The thrust is static: a propeller gives less thrust as the boat speeds up, so the real top speed will be somewhat lower. "Just held" is the threshold, so 3.9 N is close to the maximum for one thruster.

## 5. Open questions

See register B15: final propulsion configuration, duct on or off, and any measured speed. Static thrust is now estimated from the lift test (§4.1).

## 6. Media: turbine diameter CFD

The team increased the turbine diameter and compared CFD results before and after the change. The future-work list mentions "Larger propeller sizes (60 mm)". The two CFD screenshots were supplied on 31 Oct 2026 (Figure 1.P-5). **The CFD files and numerical results are not yet in the repository** (register B15), so the table below stays open until the CFD exports are supplied.

| Before (original diameter) | After (increased diameter) |
|---|---|
| ![Figure 1.P-5a](../07_figures_and_diagrams/media/turbine_cfd_before.png) | ![Figure 1.P-5b](../07_figures_and_diagrams/media/turbine_cfd_after.png) |

*Figure 1.P-5 — Turbine CFD with two different duct diameters: streamlines around the pod, side view, flow from left to right; the red arrow is the vertical axis indicator. Source: team Autodesk CFD screenshots, 31 Oct 2026; the before/after assignment was confirmed by the team **[V]**. The two runs use different streamline colours and possibly different settings, so compare the flow pattern only, not values read from the pictures.*

| Quantity | Before | After | Source |
|---|---|---|---|
| Turbine / duct diameter (mm) | [U] | [U] | CAD |
| CFD conditions (inlet speed, mesh) | [U] | [U] | CFD set-up |
| Result metric (e.g. thrust or outlet velocity) | [U] | [U] | CFD export |
