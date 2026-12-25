# Trident-X 2026: MARLIN Link Lockdown Robot — Engineering Documentation

> **About this folder.** This is the team's working record from October 2026, kept in its original structure. The current summary is [docs/FINDINGS.md](../docs/FINDINGS.md); where the two differ, use that one. The record predates the competition code in [`code/main.py`](../code/main.py) and describes the earlier prototype.
>
> - Left out: the game manual, third-party reference images, Word and PDF submissions, and the audit and appendix folders. Links to them do not work here.
> - `CAD files/` in the text and scripts is now [`cad/inventor/`](../cad/inventor/). The CAD export scripts need that path changed before they run.
> - `trident-x-hehehehe-main/` is now the root of this repository.
> - Bambu Studio print projects are in [`print-files/`](print-files/).

This is the engineering record for our autonomous and remotely operated surface vehicle in **Trident-X 2026**, played under the *MARLIN Robotics 2026: Link Lockdown* game manual. It explains how and why the robot was researched, designed, built, tested and operated. Claims are traced to the original files and labelled **[V]** Verified, **[I]** Inferred, **[A]** Assumption or **[U]** Unknown.

Start with the [Project Overview](00_project_overview/project_overview.md). Future sessions should start with [PROJECT_KNOWLEDGE.md](PROJECT_KNOWLEDGE.md).

## Repository map

| Folder | Contents |
|---|---|
| [`00_project_overview/`](00_project_overview/) | **[3-page engineering summary (Word)](00_project_overview/engineering_summary_3_page.docx)** ([PDF](00_project_overview/engineering_summary_3_page.pdf)) · [Overview](00_project_overview/project_overview.md) · [System architecture](00_project_overview/system_architecture.md) · [Requirements and constraints](00_project_overview/requirements_and_constraints.md) (rules, cited to the manual) |
| [`01_mechanical_engineering/`](01_mechanical_engineering/) | [Hull](01_mechanical_engineering/hull_research_and_design.md) · [CFD](01_mechanical_engineering/computational_fluid_dynamics_analysis.md) · [Propulsion](01_mechanical_engineering/propulsion_pump_jet_design.md) · [Fishing mechanism](01_mechanical_engineering/fishing_mechanism_design.md) · [Net mechanism](01_mechanical_engineering/net_mechanism_design.md) · [3D printing](01_mechanical_engineering/additive_manufacturing_optimisation.md) · [Buoyancy](01_mechanical_engineering/buoyancy_and_weight_validation.md) · [`source_notes/`](01_mechanical_engineering/source_notes/) |
| [`02_programming_and_electronics/`](02_programming_and_electronics/) | [Software architecture](02_programming_and_electronics/software_architecture.md) · [Sensors and Beacon](02_programming_and_electronics/sensor_and_beacon_integration.md) · [Wire experiment](02_programming_and_electronics/wire_configuration_experimentation.md) · [Testing](02_programming_and_electronics/software_testing_and_validation.md) |
| [`03_competition_strategy/`](03_competition_strategy/) | [Team](03_competition_strategy/team_organisation_and_delegation.md) · [R&D cycles](03_competition_strategy/research_and_development_cycles.md) · [Scoring analysis](03_competition_strategy/scoring_analysis.md) · [Strategy](03_competition_strategy/competition_strategy.md) · [Special Awards video script](03_competition_strategy/special_awards_video_script.md) |
| [`04_system_integration/`](04_system_integration/) | [Cross-pillar engineering analysis](04_system_integration/cross_pillar_engineering_analysis.md) · [CAD dimensional review and rule check](04_system_integration/cad_dimensional_review.md) |
| [`05_test_data_and_analysis/`](05_test_data_and_analysis/) | `derived/` CSVs and JSON; `scripts/` (plots, CAD export, slicing comparison, summary builder); `software_simulation/` (offline tests of `main.py` against a simulated SDK) |
| [`06_references_and_datasheets/`](06_references_and_datasheets/) | [References](06_references_and_datasheets/references.md) |
| [`07_figures_and_diagrams/`](07_figures_and_diagrams/) | `cad_renders/` (read-only Inventor export, incl. colour-coded assembly), `media/` (slots for team videos and images), `slicer_plates/`, `plots/`, `team_sketches/`, `research_references/`, `competition_manual/` |
| [`08_appendices/`](08_appendices/) | [Missing Information Register](08_appendices/missing_information_register.md) · [File inventory](08_appendices/file_inventory.md) · [Source file index](08_appendices/source_file_index.md) · [Scoring workbook change log](08_appendices/scoring_workbook_change_log.md) |
| `_documentation_audit/` | Audit working notes and the backup of the original scoring workbook |

**Original engineering files stay where they are:**
- `CAD files/`
- `DifferentTipsTEST/`
- `trident-x-hehehehe-main/`
- `main.py`
- `RSN points(1).xlsx`
- `WeightsData.xlsx`
- the Word document
- the manual

## Document status

| Document | Status |
|---|---|
| Requirements and constraints, CFD analysis, Buoyancy (calculation), Scoring analysis, Software architecture | Substantially complete |
| Hull, Fishing, Net, Propulsion, Sensors, Strategy, R&D cycles, System architecture, Cross-pillar, 3D printing | Draft: evidence gaps are flagged inline |
| Software testing | Simulation tests complete; hardware tests pending |
| Wire experiment (data), Team organisation | Skeleton: awaiting team input |

Open items are tracked in the [Missing Information Register](08_appendices/missing_information_register.md).

## Conventions

- **Units:** SI (mm, kg, N, m/s). The CFD raw data is in CGS (dyne, cm); 1 dyne = 10⁻⁵ N.
- **Numbering:** figures and tables are numbered by section, e.g. *Figure 1.2-1* is the first figure of section 1.2 (CFD). Rules are cited as the manual's tags, e.g. <SC4>, with the PDF page.
- **Terminology:** the manual's terms are used (Hex Link, Mooring, Beacon, Anchorage, Berthed, Starting Area, Alliance Bollard). The brief's "tiles" are Hex Links.
- **File names:** new documents use descriptive `snake_case`. Original files are never renamed without approval.
