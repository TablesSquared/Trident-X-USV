# CAD Dimensional Review and Rule Compliance Check

| | |
|---|---|
| Status | Complete for geometry. The waterline position and the start configuration need team confirmation |
| Date | 2026-10-30 |
| Method | Read-only automation of Autodesk Inventor 2027. Every file was opened, measured, rendered and closed without saving, and a timestamp/size comparison confirmed 0 files changed |
| Scripts | [`export_cad_data.ps1`](../05_test_data_and_analysis/scripts/export_cad_data.ps1), [`export_assembly_occurrences.ps1`](../05_test_data_and_analysis/scripts/export_assembly_occurrences.ps1) |
| Data | [cad_mass_and_size_properties.csv](../05_test_data_and_analysis/derived/cad_mass_and_size_properties.csv), [cad_assembly_occurrences.csv](../05_test_data_and_analysis/derived/cad_assembly_occurrences.csv) |
| Renders | [`07_figures_and_diagrams/cad_renders/`](../07_figures_and_diagrams/cad_renders/) |

## 1. Provenance note

- **Which files were measured.** Inventor's active project points at the team's working folder, `Documents\CAD\Inventor\TridenXFullAssemble\`. When `CAD files\FullBoatAssembly.iam` was opened, 68 of its 69 references resolved to that folder rather than to the pack-and-go copies.
- **What that means.** The **assembly figures therefore reflect the team's latest saved CAD** (saved about 20:31, 30 Oct 2026). The **individual part figures come from the pack-and-go copies** (19:31).

## 2. Coordinate system

These axes are inferred from the geometry:
- **Y is vertical.** The hull deck is at Y = 0 and the keel at Y = −124 mm.
- **Z is fore–aft.**
- **X is athwartships.**

## 3. Assembly breakdown

**Table 4.2-1 — Top-level components (from `cad_assembly_occurrences.csv`)**

| Group | Occurrences | Notes |
|---|---|---|
| Hull | `CompleteHullV1.1.3` ×2 | Demihull centrelines at X = 0 and X = 227.15 mm |
| Propulsion | `Turbine V5.3.2` ×**4** | One pod forward and one aft under each hull. Pods hang from Y = −64 to −214 mm, i.e. 90 mm below the keel |
| Structure | `1x beam long` ×2, `2x beam long` ×3 | Kit beams spanning the hulls |
| Electronics | `Robot-Brain _1_` ×1 | |
| Fishing | `Fishing Servo Mount V1.3.1` ×2, `servo` ×2, `Spur Gear1` ×2, `Spur Gear2` ×2, `Spool Top/Middle/End` ×2 each | **Two fishing units**, one per side |
| Net | `RACKOWNV1` + `_MIR`, `BigGear_Ver3_MIR`, `Spur Gear2:3`, `Servo+Horn` + `_MIR`, `Part5` + `_MIR`, `Part6` + `_MIR`, `Spatula` ×1 | Two **vertical** racks (Y −31 → +226 mm) lift one spatula |
| Game element | `MARLIN Beacon` ×2 | **Hidden.** Used for fit checks only, so excluded from the robot envelope |

![Figure 4.2-1](../07_figures_and_diagrams/cad_renders/full_boat_assembly_colour_coded_iso.png)

![Colour key](../07_figures_and_diagrams/cad_renders/full_boat_assembly_colour_key.png)

*Figure 4.2-1 — Full boat assembly, colour-coded by subsystem (key above). Only the Beacon carried on the net fork is shown; the second, floating Beacon model is hidden. Source: `FullBoatAssembly.iam`, read-only render via [`export_colour_coded_assembly.ps1`](../05_test_data_and_analysis/scripts/export_colour_coded_assembly.ps1), 30 Oct 2026.*

| Front | Right | Top |
|---|---|---|
| ![](../07_figures_and_diagrams/cad_renders/full_boat_assembly_colour_coded_front.png) | ![](../07_figures_and_diagrams/cad_renders/full_boat_assembly_colour_coded_right.png) | ![](../07_figures_and_diagrams/cad_renders/full_boat_assembly_colour_coded_top.png) |

*Figure 4.2-2 — Full assembly, colour-coded: front, right and top orthographic views. Sketches and work features are hidden in these renders.*

## 4. Robot envelope

**Table 4.2-2 — Overall dimensions excluding the Beacon models (mm)**

| Extent | From → to | Size | Set by |
|---|---|---|---|
| Width (X) | −48.1 → 275.3 | **323.4** | Turbine pods, which overhang the hulls by 8.1 mm each side |
| Width, hulls only | −40.0 → 267.2 | **307.2** | Outer hull faces |
| Length (Z) | −252.0 → 163.3 | **415.3** | Aft turbine pods → spatula tines |
| Length, hulls only | −250.0 → 150.0 | 400.0 | |
| Height (Y) | −214.1 → 225.8 | 439.9 | Pod bottoms → top of rack |
| Height above deck | 0 → 225.8 | 225.8 | Top of the net rack |

## 5. Compliance check against <R4> (start configuration)

**Table 4.2-3 — Start-of-match size check (manual <R4>, p. 37)**

| Limit | Robot (CAD as saved) | Result |
|---|---|---|
| Footprint, short side ≤ 300 mm | 307.2 mm (hulls), 323.4 mm (with pods) | **⚠ Exceeds the limit by 7.2–23.4 mm** |
| Footprint, long side ≤ 500 mm | 415.3 mm | OK, 84.7 mm spare |
| Height above waterline ≤ 250 mm | 225.8 mm + freeboard | **⚠ Marginal.** It complies only if the freeboard (deck above the waterline) is ≤ 24.2 mm |
| Height above waterline ≤ 500 mm, any time | ≤ 225.8 mm + freeboard | OK unless the freeboard exceeds 274 mm, which is impossible with a 124 mm hull |

**Notes on the footprint:**
- **The footprint is measured in plan view**, so the underwater pods count. <R4> says "fits within a 300 mm × 500 mm rectangular horizontal footprint" and gives no exemption for submerged parts. The <SC5> exemption for submerged overhang applies only to Berthing.
- **No rotation helps.** A 307 × 400 mm rectangle cannot be rotated to fit within 300 mm.
- **The start position may differ from the CAD.** If the CAD shows the robot in a deployed state, the stowed position could be narrower. The hull spacing, however, is fixed structure.

**Suggested fixes (for the team to evaluate):**
- **Narrow the hull spacing.**
  - Reducing the centreline separation from 227.15 mm to ≤ 220 mm brings the hulls within 300 mm (220 + 80).
  - With the pods also inside, it needs to be ≤ 203.8 mm (203.8 + 2 × 48.1).
  - The trade-off is that S/L falls from 0.57 to 0.55 or 0.51. Both are still inside the literature's 0.2–0.6 range ([hull doc](../01_mechanical_engineering/hull_research_and_design.md)).
- **Or tuck the pods inboard** of the outer hull faces.

**Notes on height:**
- **Freeboard estimate [I].** The buoyancy sheet's displaced / total volume ratio of 2.69 / 3.20 = 84 % suggests the design waterline is close to the deck. That would make the freeboard small, perhaps about 20 mm. It must be measured.
- **The rack may sit lower at the start.** The top of the rack (225.8 mm) is a moving part, and its start position may be lower.

## 6. Part dimensions

**Table 4.2-4 — Part bounding boxes (mm) from `cad_mass_and_size_properties.csv`**

| Part | X | Y | Z | Notes |
|---|---|---|---|---|
| CompleteHullV1.1.3 (one demihull) | 80.0 | 124.0 | 400.0 | Beam B = 80, depth = 124, L = 400. **Two printed halves, each with an internal void** (body check, Inventor) |
| Turbine V5.3.2 | 96.3 | 150.1 | 196.9 | Ducted pod on a strut |
| Spool Top / Middle / End | 43.5 / 32.5 / 4.0 thick | 90 | 90 | Ø90 mm flanges |
| Spur Gear1 V2.1 | 70 (OD) | 70 | 15 | Has a servo-horn keyhole, so it is the **driving gear on the servo** |
| Spur Gear2 V2.1 | 24.9 (OD) | 24.9 | 27 | Pinion on the spool, helical teeth |
| Fishing Servo Mount V1.3.1 | 126.8 | 42 | 149 | |
| RACKOWNV1 | 257.2 long | 20 | 42.9 | Mounted vertically |
| BigGear_Ver3 | 90.7 (OD) | 90.7 | 15 | Servo-horn keyhole, so driven by the servo; drives the rack |
| Spatula | 35 | 146.4 | 205 | Two-tine fork |
| Part5 | 139.2 | 68.3 | 29.9 | Bracket with a slot, on a kit beam. **[I]** rack or servo mount |
| Part6 | 57.1 | 42.9 | 70 | U-channel block. **[I]** rack guide |
| MARLIN Beacon (team model) | 110 | 106.2 | 225.9 | Matches the manual's Ø110 mm <A1>; the height includes the loop |

## 7. Masses and centre of gravity: not usable yet

Inventor's mass comes from each part's material.
- **Most parts are set to "Generic"** (Inventor's default density, which reproduces the volume numerically: 1 g/cm³).
- **Three gears are set to "Steel"**, which would make them 0.38–0.47 kg each.

Neither matches 3D-printed reality, so **the CAD masses (assembly 10.5 kg) and the centre of gravity are not reported as results**. The `WeightsData` part masses (Bambu slicer weights plus some weighed test prints; team, 31 Oct 2026) remain the mass basis.

To get a usable centre of gravity:
1. Assign the real print material, or override the mass of each printed part with its slicer or scale weight.
2. Give the kit parts their known masses (Brain 0.62 kg, battery 0.132 kg, …).
3. Re-run [`export_cad_data.ps1`](../05_test_data_and_analysis/scripts/export_cad_data.ps1).

## 8. Findings fed back into the pillar documents

| Finding | Updated document |
|---|---|
| Hull dimensions; hollow printed halves; S/L = 0.57; L/B = 5 | [hull_research_and_design.md](../01_mechanical_engineering/hull_research_and_design.md), [additive_manufacturing_optimisation.md](../01_mechanical_engineering/additive_manufacturing_optimisation.md) |
| **4** turbine pods in CAD vs **2** thrusters in `main.py` | [propulsion_pump_jet_design.md](../01_mechanical_engineering/propulsion_pump_jet_design.md), [system_architecture.md](../00_project_overview/system_architecture.md) |
| Two fishing units; servo drives a 70 mm gear, which drives a 24.9 mm pinion on the spool (about 3:1 speed-up) | [fishing_mechanism_design.md](../01_mechanical_engineering/fishing_mechanism_design.md) |
| Vertical rack lifts a fork spatula (forklift) | [net_mechanism_design.md](../01_mechanical_engineering/net_mechanism_design.md) |
| ⚠ Start footprint 307–323 mm > 300 mm | [requirements_and_constraints.md](../00_project_overview/requirements_and_constraints.md), register E7 |
