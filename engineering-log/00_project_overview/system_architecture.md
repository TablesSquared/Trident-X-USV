# System Architecture

| | |
|---|---|
| Status | Draft. Mechanism-to-port mapping is unknown (register C3) |
| Sources | [`main.py`](../main.py), [`CAD files/packngo.log`](../CAD%20files/packngo.log), manual p. 39–41, [`WeightsData.xlsx`](../WeightsData.xlsx) |

## 1. Control and data flow

The MARLIN system is a thin client (manual p. 41). Our code runs on the Team Laptop, never on the robot.

```mermaid
flowchart LR
    subgraph Poolside
        PL[Pool Laptop<br/>match timing]
        TL[Team Laptop<br/>main.py via MARLIN VSCode Extension]
        RC[Robot Controller<br/>joysticks, buttons]
    end
    subgraph Robot
        BR[Robot Brain]
        BAT[2S LiPo 7.4 V]
        IMU[IMU - port S6]
        RX[Radio Receiver - port S4]
        T1[Thruster - M1 'LEFT']
        T2[Thruster - M8 'RIGHT']
        SV[Servos - fishing / net<br/>ports unknown]
    end
    PL <-- Wi-Fi --> TL
    RC <-- USB --> TL
    RC <-- Bluetooth --> BR
    BAT --> BR
    IMU --> BR
    RX --> BR
    BR --> T1
    BR --> T2
    BR --> SV
    BEACON((Beacon<br/>radio)) -. RSSI .-> RX
```

*Figure 0.2-1 — Control and data flow. Port assignments come from `main.py` lines 14–21. The servo ports are unknown.*

## 2. Physical breakdown

**Table 0.2-1 — Subsystems and their CAD files (from the Inventor pack-and-go of 30 Oct 2026)**

| Subsystem | CAD files ([`CAD files/`](../CAD%20files/)) | Pillar document |
|---|---|---|
| Top assembly | `FullBoatAssembly.iam` (V5) | — |
| Hull and floats | `CompleteHullV1.1.3.ipt`; earlier `trident-x-hehehehe-main/.../floatv3.ipt` | [hull_research_and_design.md](../01_mechanical_engineering/hull_research_and_design.md) |
| Propulsion | `Turbine V5.3.2.ipt` | [propulsion_pump_jet_design.md](../01_mechanical_engineering/propulsion_pump_jet_design.md) |
| Fishing mechanism | `Spool Top V2.1`, `Spool Middle V2.1`, `Spool End V1.1`, `Spur Gear1 V2.1`, `Spur Gear2 V2.1`, `Fishing Servo Mount V1.3.1` | [fishing_mechanism_design.md](../01_mechanical_engineering/fishing_mechanism_design.md) |
| Net / Hex Link mechanism | `RACKOWNV1`, `BigGear_Ver3`, `Spatula`, `Part5`, `Part6`, `servo`, `servo horn (simplified)`, `Servo+Horn _1_.iam` (with `_MIR` mirrors) | [net_mechanism_design.md](../01_mechanical_engineering/net_mechanism_design.md) |
| Electronics (kit models) | `Robot-Brain _1_.iam`, Baseplate, Faceplate, Gasket, Heatsinks, connectors, `2S Battery v2`, battery holder | [sensor_and_beacon_integration.md](../02_programming_and_electronics/sensor_and_beacon_integration.md) |
| Structure | `1x beam long`, `2x beam long` | — |
| Game element (fit checks) | `MARLIN Beacon.ipt` | — |

`_MIR` files are mirrored copies for the left and right sides. This was first inferred from the naming and is now confirmed by their placement in the assembly.

The full layout, envelope and rule check are in [cad_dimensional_review.md](../04_system_integration/cad_dimensional_review.md). The key points:
- **4** turbine pods in CAD vs **2** thrusters in code;
- two fishing units;
- vertical twin-rack forklift;
- **⚠ the hulls are 307 mm wide overall, more than the 300 mm start limit**.

![Figure 0.2-2](../07_figures_and_diagrams/cad_renders/full_boat_assembly_colour_coded_iso.png)

*Figure 0.2-2 — Full boat assembly, colour-coded by subsystem: hull blue, propulsion orange, electronics green, structure grey, fishing purple, net red, carried Beacon yellow. Source: read-only CAD export, 30 Oct 2026.*

## 3. Mass budget (worst case)

**Table 0.2-2 — Component masses used in the buoyancy calculation (`WeightsData.xlsx` Sheet2, adjusted per team decisions of 30 Oct 2026)**

| Item | Mass (kg) | Note |
|---|---|---|
| Hull structure V1.1.3 ("Total Weight", column K) | 1.420 | 2 floats × 0.376 + 4 "ports" × 0.167 |
| Robot battery ×1 | 0.132 | <R6 a> allows one battery |
| Thruster/motor ×4 | 0.488 | 0.122 kg each |
| Servo ×4 | 0.360 | 0.09 kg each |
| Brain | 0.620 | |
| Metal pieces ×5 | 0.500 | |
| Fishing mechanism | 0.300 | |
| Gate | 0.329 | |
| **Payload: 2 Moorings** | **0.800** | Worst case. Never carried together with the Beacon |
| Payload alternative: Beacon incl. battery | 0.481 | 0.349 + 0.132 |

Buoyancy is analysed in [buoyancy_and_weight_validation.md](../01_mechanical_engineering/buoyancy_and_weight_validation.md).

## 4. Interfaces between subsystems

| Interface | Constraint |
|---|---|
| Hull ↔ mechanisms | The mechanisms must stow within 300 × 500 × 250 mm at the start <R4>. Their mass sets the waterline |
| Fishing line ↔ pool | The line must reach about 500 mm depth. The hull may not touch the floor <SG6> |
| Receiver ↔ Beacon | Placement and lead geometry affect RSSI (see [wire_configuration_experimentation.md](../02_programming_and_electronics/wire_configuration_experimentation.md)) |
| Software ↔ thrusters | Differential duty commands −100…100 (inferred from the duty values used in `main.py`) |
| Software ↔ servos | Not implemented in the proof of concept |
