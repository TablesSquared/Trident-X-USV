# Special Awards Video Script (≤ 3:00)

| | |
|---|---|
| For | Trident-X 2026 Special Awards: one video considered for Best Teamwork, Best Engineering and Best Storytelling |
| Rules | ≤ 3 minutes; anything beyond 3:00 is not assessed. Submissions close **30 Oct 2026, 23:59**. Upload to Google Drive or YouTube ("Anyone with the link") and email the link with the subject `Trident-X Video Submission_[School Name]_[Team Name]` ([Information Package](../Information%20Package%20for%20Trident-X%20Special%20Awards%20Category.pdf), paras 2–4) |
| Length | About 430 words of narration ≈ 2:50 at a natural pace, leaving 10 s of margin |
| Placeholders | `[Team]`, `[Name A…D]` and each member's role and strength must be filled in by the team. They are not in the evidence (register D1) |

Every technical claim below comes from the documentation. Do not add numbers that are not there.

## Script

| Time | Visual (file in this repository) | Narration | Award criterion |
|---|---|---|---|
| 0:00–0:15 | Pool layout ([manual_p58_pool_dimensions_A6.png](../07_figures_and_diagrams/competition_manual/manual_p58_pool_dimensions_A6.png)), then a quick spin of the full assembly ([full_boat_assembly_iso.png](../07_figures_and_diagrams/cad_renders/full_boat_assembly_iso.png)) | "Three minutes. Fifty-six Hex Links, three Moorings on the pool floor, and one Beacon you have to find on your own. We're [Team], and this is how we engineered our answer to Link Lockdown." | Storytelling: creative engagement |
| 0:15–0:40 | Scoring chart ([scoring_hex_links_needed_for_46_points.png](../07_figures_and_diagrams/plots/scoring_hex_links_needed_for_46_points.png)) | "Before we designed anything, we read the manual and built a scoring model: every combination of Moorings, Hex Links and Berthing, 684 in all. One number stood out. A Mooring is worth ten points, as much as ten Hex Links, and there are only three. Every Mooring we score is one our opponent can't. So our strategy became Moorings first, Hex Links second, and Berth at the end, without overfilling the Anchorage." | Storytelling: competition strategy; Engineering: design rationale |
| 0:40–1:05 | Spool and gear renders ([fishing_spur_gear1_v2_1_front.png](../07_figures_and_diagrams/cad_renders/fishing_spur_gear1_v2_1_front.png), [fishing_spool_middle_v2_1_iso.png](../07_figures_and_diagrams/cad_renders/fishing_spool_middle_v2_1_iso.png)); concept sketches ([sketch_retractable_arm_winch_concept.jpg](../07_figures_and_diagrams/team_sketches/sketch_retractable_arm_winch_concept.jpg)) | "To reach a Mooring half a metre down, we tried a wheel, a claw and a winch arm. Then we borrowed an idea from the Bambu Lab AMS filament feeder: a servo-driven spool that pays out cord with a hook on the end. For the Hex Links we went to forklifts. Two vertical racks lift a fork that scoops the links up and flips them to our colour." | Engineering: innovative design |
| 1:05–1:35 | CFD drag chart ([cfd_nose_tip_drag_comparison.png](../07_figures_and_diagrams/plots/cfd_nose_tip_drag_comparison.png)); velocity plot ([Tangent-HaackGraph-SUPERTEST.png](../DifferentTipsTEST/Graphs/Tangent-HaackGraph-SUPERTEST.png)); hull render ([hull_v1_1_3_iso.png](../07_figures_and_diagrams/cad_renders/hull_v1_1_3_iso.png)) | "We tested seven hull nose shapes in CFD. The Haack shapes produced seventeen to fifty-three percent less drag than the rest, but the three variants were within one percent of each other, which is inside our measurement noise. So we picked the easiest to build. Buoyancy then forced a redesign: Hull 1.1.3 cut over half a kilo, and now it carries both Moorings with spare lift." | Engineering: rigorous evaluation |
| 1:35–2:05 | Team at work (footage); [Name] at the laptop; the receiver lead before, raised, and coiled (photos to supply) | "Our hardest problem was the Beacon. In autonomous, the robot spins, listens for the strongest signal, and turns towards it, but the signal was weak. [Name A] noticed that bending the wire upwards helped. [Name B] suggested coiling it like an antenna, and the results improved a lot. We didn't measure the frequency, so we call it an experiment, not a tuned antenna." | Teamwork: adaptive strategy, shared participation |
| 2:05–2:25 | Simulation results table (from [software_testing_and_validation.md](../02_programming_and_electronics/software_testing_and_validation.md)); three-way printing chart ([printing_method_comparison.png](../07_figures_and_diagrams/plots/printing_method_comparison.png)) | "We test everything we can. We ran our code against a simulated robot. It showed our compass calibration is accurate to two degrees, and it flagged a possible sign problem in our braking that we're now checking on the robot. For 3D printing we compared three approaches. Non-planar slicing saved fifteen percent of the filament on paper, but in practice it was unreliable. So we designed our own support into the part, which cut the slicer's support by three-quarters." | Engineering: rigorous evaluation; Teamwork: adaptive strategy |
| 2:25–2:50 | Quick shots of each member (footage) | "[Name A] designs in CAD and runs the CFD. [Name B] writes the code. [Name C] prints and builds. [Name D] runs strategy and drives. *(Replace with real roles and one strength each.)* Different strengths, one robot." | Teamwork: shared participation, complementary strengths |
| 2:50–2:58 | Logo / team name over the robot in the pool | "We're [Team]. Ready to lock down the links." | Storytelling: effective communication |

## Delivery notes

- **Timing.** Rehearse with a timer. If it runs over 2:55, cut the 2:05–2:25 block to one sentence about the simulation.
- **Corrected claims only.** Each sentence above survived the documentation's evidence checks:
  - the CFD numbers are batch-relative;
  - the coil is described as an experiment;
  - non-planar printing is described as unreliable and not adopted.
- **Missing visuals.** No pool footage or receiver photos are in the repository yet. Film:
  - the robot floating;
  - a spool deployment;
  - the three wire configurations.
- **Coverage check.** The criteria column covers all nine subcategories in the information package (para 5).
