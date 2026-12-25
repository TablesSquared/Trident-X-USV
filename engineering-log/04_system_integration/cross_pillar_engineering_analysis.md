# Cross-Pillar Engineering Analysis

| | |
|---|---|
| Status | Draft. It is only as complete as the pillar documents it links to |

The three pillars depend on each other. This document traces the main dependencies and links each one to its evidence.

```mermaid
flowchart TB
    subgraph P3[Strategy & Management]
        SC[Scoring analysis<br/>Moorings = top priority]
        TM[Time / delegation]
    end
    subgraph P1[Mechanical]
        HU[Hull V1.1.3]
        FI[Fishing mechanism]
        NE[Net mechanism]
        BU[Buoyancy]
        AM[3D printing]
        CFD[CFD tip study]
    end
    subgraph P2[Programming & Electronics]
        SW[main.py]
        RX[Radio Receiver + wire]
        IMU[IMU]
    end
    SC -->|prioritises| FI
    SC -->|flip requirement| NE
    FI -->|0.3 kg + 0.8 kg payload| BU
    NE -->|0.329 kg| BU
    BU -->|drove V1.1.3 mass cut| HU
    CFD -->|bow profile| HU
    HU -->|300×500×250 envelope| FI
    HU -->|placement & height| RX
    RX -->|RSSI quality| SW
    IMU --> SW
    SW -.->|not yet controlling| FI
    SW -.->|not yet controlling| NE
    AM -->|tolerances / part geometry| FI
    AM --> NE
    TM -->|proof-of-concept code| SW
```

*Figure 4.1-1 — Dependencies between the pillars. Dashed arrows are interfaces that do not exist yet.*

## 1. Dependencies

| # | Dependency | Evidence | Documents |
|---|---|---|---|
| X1 | **Mechanism mass → buoyancy → hull version.** Fishing (0.3 kg), Gate (0.329 kg) and the 0.8 kg Mooring payload pushed v1.1.1.x below the design waterline. V1.1.3 cut 0.62 kg of hull structure to recover a +0.43 kg margin | `WeightsData.xlsx` Sheet2 | [buoyancy](../01_mechanical_engineering/buoyancy_and_weight_validation.md), [hull](../01_mechanical_engineering/hull_research_and_design.md) |
| X2 | **Scoring analysis → mechanism priority.** A Mooring equals 10 Hex Links and there are only 3 in the pool, which justifies a dedicated fishing mechanism | Scoring workbook | [scoring](../03_competition_strategy/scoring_analysis.md), [fishing](../01_mechanical_engineering/fishing_mechanism_design.md) |
| X3 | **Rules → net mechanism function.** Hex Links score only colour-matched, and robots may flip them. Flipping is therefore a scoring multiplier and a denial tool | Manual p. 20, <SC3> | [net](../01_mechanical_engineering/net_mechanism_design.md), [strategy](../03_competition_strategy/competition_strategy.md) |
| X4 | **Start envelope → mechanism geometry.** Everything must stow within 300 × 500 × 250 mm, but can expand sideways after the start (<R4>, <SG2>) | Manual | [requirements](../00_project_overview/requirements_and_constraints.md) |
| X5 | **Electronics constraint → servo travel → spool sizing.** The MARLIN servo turns only 180°, so the gear ratio and spool diameter must deliver about 700 mm of line in one sweep | Manual p. 39; research screenshot | [fishing §5.1](../01_mechanical_engineering/fishing_mechanism_design.md#51-engineering-check-against-the-manual-flagged-not-resolved) |
| X6 | **Sensor placement and wire geometry → Beacon connectivity → autonomous viability.** Raising and coiling the lead improved results (qualitatively) | Team report | [wire experiment](../02_programming_and_electronics/wire_configuration_experimentation.md), [sensors](../02_programming_and_electronics/sensor_and_beacon_integration.md) |
| X7 | **Software capability → strategy.** With no mechanism control and an incomplete autonomous routine, the Beacon task and the mechanism automation stay "Proposed" | `main.py` | [software](../02_programming_and_electronics/software_architecture.md), [strategy](../03_competition_strategy/competition_strategy.md) |
| X8 | **Mechanism geometry → centre of mass → stability.** Servos (0.36 kg), the Brain (0.62 kg) and payloads carried high would raise the centre of gravity, and the manual stresses low CG (<R5> note) | CG not yet computed | [buoyancy §6](../01_mechanical_engineering/buoyancy_and_weight_validation.md#6-centre-of-mass-and-weight-distribution) |
| X9 | **CFD → buildability.** The CFD could not separate the Haack shapes. The log's first pick was Tangent-Haack for manufacturability, but the final hull uses LD-Haack, the lowest-drag result in both batches (team, 31 Oct 2026) | CFD log; team | [CFD §6](../01_mechanical_engineering/computational_fluid_dynamics_analysis.md#6-interpretation), [additive manufacturing](../01_mechanical_engineering/additive_manufacturing_optimisation.md) |
| X10 | **Time and delegation → engineering depth.** The CAD was finalised on 30 Oct and the code is a proof of concept, so test evidence is the main gap across all pillars | File dates | [R&D cycles](../03_competition_strategy/research_and_development_cycles.md) |

| X11 | **Hull spacing → start footprint → inspection.** The 227 mm hull spacing chosen for stability and for the central funnel makes the robot 307–323 mm wide, over the 300 mm limit | CAD export | [CAD review](cad_dimensional_review.md) |
| X12 | **Print bed → hull construction.** Each 400 mm hull is split into two hollow printed halves | CAD body check | [additive manufacturing](../01_mechanical_engineering/additive_manufacturing_optimisation.md) |

## 2. Integration risks

| Risk | Pillars | Mitigation |
|---|---|---|
| ⚠ Robot wider than the 300 mm start footprint | 1, 3 | Reduce the hull spacing to ≤ 220 mm (≤ 203.8 mm including the pods), or tuck the pods inboard |
| Spool line travel is too short for a 180° servo | 1, 2 | Check the built gear ratio; consider a larger spool or a higher ratio, then check torque |
| Beacon carried with the 2nd battery allowance plus a Mooring | 1, 3 | Excluded by team decision (never simultaneous); keep it that way in the match plan |
| Receiver lead placed near the water or the hull | 1, 2 | Fix a raised mount in CAD |
| Mechanisms have no software control | 2, 3 | Add servo commands to driver control first |
