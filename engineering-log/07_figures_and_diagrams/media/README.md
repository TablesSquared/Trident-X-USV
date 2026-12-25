# Media Slots

Drop the team's videos and images here using these exact file names. The engineering summary and the pillar documents already reserve a slot for each one.

| File | Type | Content | Used in |
|---|---|---|---|
| `cfd_animation.mp4` | Video (link or QR code in the Word report) | Autodesk CFD simulation running: the flow field developing around the hull or turbine | Summary Figure 2; [CFD analysis](../../01_mechanical_engineering/computational_fluid_dynamics_analysis.md#9-media) |
| `turbine_cfd_before.png` | Image | Turbine CFD result **before** the diameter increase. *Filled 31 Oct 2026 (team screenshot, 768 × 432; green streamlines)* | Summary Figure 3; [propulsion](../../01_mechanical_engineering/propulsion_pump_jet_design.md#6-media-turbine-diameter-cfd) |
| `turbine_cfd_after.png` | Image | Turbine CFD result **after** the diameter increase, same view, scale and conditions as "before". *Filled 31 Oct 2026 (team screenshot, 560 × 288; blue streamlines)* | Summary Figure 3; [propulsion](../../01_mechanical_engineering/propulsion_pump_jet_design.md#6-media-turbine-diameter-cfd) |
| `net_gate_motion.png` | Image (or GIF) | Net / gate mechanism moving: the fork lowering, scooping and lifting | Summary Figure 3; [net mechanism](../../01_mechanical_engineering/net_mechanism_design.md#6-media) |
| `spool_motion.png` | Image (or GIF) | Spool (fishing) mechanism moving: the cord paying out and winding in | Summary Figure 3; [fishing mechanism](../../01_mechanical_engineering/fishing_mechanism_design.md#8-media) |
| `slicer_normal_supports.png` | Image | **Approach 1:** turbine half in the normal slicer (Bambu Studio) with **normal automatic supports** (plate 4, standalone). From clip 09 | Summary Figure 4; [3D printing](../../01_mechanical_engineering/additive_manufacturing_optimisation.md#9-media) |
| `slicer_nonlinear.png` | Image | **Approach 2:** turbine in the **Unlayered** (non-linear) slicer, no supports. Found unreliable | Summary Figure 4; [3D printing](../../01_mechanical_engineering/additive_manufacturing_optimisation.md#9-media) |
| `slicer_custom_support.png` | Image | **Approach 3:** turbine half in the normal slicer with the **custom premade support** (plate 1). Adopted. *Still to supply* | Summary Figure 4; [3D printing](../../01_mechanical_engineering/additive_manufacturing_optimisation.md#9-media) |

**Rules for the documentation:**
- **Before/after pairs** must share the same view, colour scale and boundary conditions. State the turbine diameters (before and after) and the CFD settings in the propulsion document.
- **Images only illustrate.** Any numbers (thrust, drag, velocity) have to come from the CFD exports, not be read off the pictures.
- **Video in the Word report.** Word can't play video reliably, so put a link (YouTube or Drive) or a QR code in the slot.

## Generated clips (`clips/`)

These are rendered from the team's CAD by [`render_animation_frames.ps1`](../../05_test_data_and_analysis/scripts/render_animation_frames.ps1) and encoded by [`encode_clips.py`](../../05_test_data_and_analysis/scripts/encode_clips.py). The render is read-only: colours, positions and hidden parts change only in memory, and the CAD is closed without saving. 1280 × 720, 24 fps, H.264. Each MP4 has a GIF preview of the same name.

| Clip | Content | Notes |
|---|---|---|
| `00_showreel_all_clips.mp4` | All clips back to back | |
| `01_full_design_360_spin.mp4` | 360° orbit of the colour-coded full assembly, with one (carried) Beacon | Same colour key as the CAD review |
| `02_closeup_spatula.mp4` | 360° close-up of the net fork (`Spatula.ipt`) | |
| `03_closeup_hook.mp4` | 360° close-up of the three-prong hook | **Representation only**: a generic 70 mm hook modelled for the visuals ([`generic_three_prong_hook.ipt`](../../05_test_data_and_analysis/representative_models/generic_three_prong_hook.ipt)), not a team CAD part |
| `04_closeup_floatie.mp4` | 360° close-up of a demihull (`CompleteHullV1.1.3.ipt`) | |
| `05_mechanism_net_gate.mp4` | The servo gears turn, the vertical racks lift the fork and the carried Beacon, then lower them | **Representative animation**: a 120 mm illustrative stroke, not a measured stroke or speed |
| `06_mechanism_spool.mp4` | The servo gear turns the spools; cords (drawn lines) pay out and the hooks drop 300 mm below the hull, then wind in | **Representative animation**: drop, drum radius (30 mm assumed) and timing are illustrative. The real reach is about 500 mm to the pool floor |

Still images fill two of the slots above, with no title bars or overlays: `net_gate_motion.png` is a frame from the team recording `clips/10_closeup_mech_net_fork.mp4` (fork raised, t = 2 s), and `spool_motion.png` is cropped from the representative spool animation (end of stroke). The 3-step `_sequence.png` strips come from the representative clips.

## Team screen recordings: slicers (`clips/07–09`)

These are compressed copies (1280 px wide, H.264, no audio) of the team's recordings from 30 Oct 2026. The originals stay in `Videos/Screen Recordings`.

| Clip | Original recording | Content |
|---|---|---|
| `07_slicer_nonlinear_unlayered_turbine.mp4` | `Screen Recording 2026-10-30 215926.mp4` | Unlayered (non-linear) slicer: the turbine's toolpath preview being scrubbed (28 s) |
| `08_slicer_normal_supports_plate4_overview.mp4` | `Screen Recording 2026-10-30 220151.mp4` | Bambu Studio, approach 1: the plate 4 slice (standalone turbine half, normal supports), then the production plates (10 s) |
| `09_slicer_normal_supports_turbine.mp4` | `Screen Recording 2026-10-30 220624.mp4` | Bambu Studio, approach 1: scrubbing through the plate 4 slice (standalone turbine half, normal supports, 237 layers) (33 s) |
| `10_slicer_custom_support_turbine.mp4` | *(optional, team to supply)* | Bambu Studio, approach 3: the turbine half with the custom premade support (plate 1) |

The stills `slicer_normal_supports.png` (approach 1, from clip 09) and `slicer_nonlinear.png` (approach 2, from clip 07) are filled. Both Bambu Studio recordings show plate 4, the standalone turbine without the custom support. The approach 3 slot, `slicer_custom_support.png`, is still open. Context is in [3D printing §6a and §9](../../01_mechanical_engineering/additive_manufacturing_optimisation.md#6a-custom-premade-support-final-approach). The final approach was planar printing with a custom premade support.

## Team screen recordings: mechanisms and model (`clips/10–14`)

Trimmed and cropped from the team's Inventor screen recordings (H.264, no audio, 30 fps). Each MP4 has a GIF preview of the same name. The originals stay in `Videos/Screen Recordings` and `Downloads`. Selection highlights, a blurred pop-up and the online editor's watermark were cut or cropped out.

| File | Source (time range) | Content | Status |
|---|---|---|---|
| `clips/10_closeup_mech_net_fork.mp4` | `Screen Recording 2026-10-30 223432.mp4` (5.0–16.4 s) | Racks lifting and lowering the net fork (11.4 s) | Filled 31 Oct 2026 |
| `clips/11_closeup_mech_net_gear_rack.mp4` | same recording, same range, cropped to the gear | Servo gear driving the rack (11.4 s) | Filled 31 Oct 2026 |
| `clips/12_closeup_mech_spool.mp4` | — | Spool and gear train paying out cord | **Still open**: no usable spool motion in the recordings (`223452` is zooming and selecting only) |
| `clips/13_net_beacon_upright_to_lying.mp4` | `clideo_editor_6545c0cda7e141c990ec72291949a11b.mp4` (13.8–22.0 s) | Beacon on the fork going from upright to lying down and back (8.2 s) | Filled 31 Oct 2026 |
| `clips/14_team_realistic_360_spin.mp4` | `Screen Recording 2026-10-30 224021.mp4` (full) | Realistic render of the full robot turning 360° (21 s) | Filled 31 Oct 2026 |

Not used: `Screen Recording 2026-10-30 223530.mp4` (snapping between standard views, no motion beyond clip 10) and `Screen Recording 2026-10-31 134536.mp4` (78 s; the same Beacon motion as clip 13, but with selections and a context menu over it).
