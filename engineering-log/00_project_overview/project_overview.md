# Project Overview

| | |
|---|---|
| Competition | Trident-X 2026, playing *MARLIN Robotics 2026: Link Lockdown* |
| Robot | Unmanned surface vehicle built on the MARLIN Robotics kit. Robot name: **Unknown** (register A2) |
| Team, school, division | **Unknown** (register A2) |
| Status | Draft. Team details pending |

## 1. Purpose

This repository is the engineering record of our team's robot for Trident-X 2026. It explains what the robot does and how and why it was researched, designed, built, tested and operated. The organisation is three pillars:

1. [Mechanical Engineering & Design](../01_mechanical_engineering/)
2. [Programming, Electronics & Sensor Integration](../02_programming_and_electronics/)
3. [Competition Strategy & Project Management](../03_competition_strategy/)

[Cross-pillar engineering analysis](../04_system_integration/cross_pillar_engineering_analysis.md) shows how the pillars depend on one another.

## 2. The challenge in one paragraph

Link Lockdown is played in a 2.9 m × 1.9 m pool filled to 500 mm. A robot has to:
- in the **20 s Autonomous Period**, find a radio Beacon and bring it home for the Autonomous Bonus;
- then, in a **2 min 40 s driver period**:
  - retrieve 0.4 kg Moorings from the pool floor (10 points each);
  - magnetically chain floating Hex Links to its alliance's Bollards (1 point each; flipping a Hex Link changes its colour);
  - finish Berthed in the central Anchorage (5 points per robot).

It must start inside a 300 × 500 mm footprint and stay below 250 mm above the waterline at the start. The full rules are in [requirements_and_constraints.md](requirements_and_constraints.md).

## 3. Our robot at a glance

Labels: **[V]** Verified from files · **[I]** Inferred · **[U]** Unknown.

| Subsystem | Approach | Evidence |
|---|---|---|
| Hull | Twin "banana" demihull floats with Haack-profile ends and a superellipse bilge. Hull **V1.1.3** is the first version with positive worst-case buoyancy | [V] CAD `CompleteHullV1.1.3.ipt`, `WeightsData.xlsx`, CFD logs |
| Propulsion | Two thrusters (ports M1/M8), differential steering. A custom pump-jet / ducted turbine was researched | [V] `main.py`; [I] `Turbine V5.3.2.ipt` |
| Mooring retrieval ("fishing") | Servo-driven spool and spur gears that pay out line with a hook, inspired by the Bambu Lab AMS filament feeder | [V] CAD part names; [U] final cord, ratio and hook |
| Hex Link handling ("net") | Forklift-inspired spatula on a rack and pinion that collects and flips Hex Links | [I] CAD part names only |
| Electronics | MARLIN Brain, one 2S battery, IMU on S6, Radio Receiver on S4, two thrusters | [V] `main.py`, manual p. 39–40 |
| Software | Python on the Team Laptop: compass calibration, rotating RSSI scan to find the Beacon, heading controller. **Proof of concept** | [V] `main.py` |

![Full robot, realistic render, 360° spin](../07_figures_and_diagrams/media/clips/14_team_realistic_360_spin.gif)

*The full robot CAD in a realistic render, turning through 360°. Team screen recording, 30 Oct 2026. Clip: [`14_team_realistic_360_spin.mp4`](../07_figures_and_diagrams/media/clips/14_team_realistic_360_spin.mp4) (21 s).*

## 4. Development timeline (evidence-dated)

| Date | Event | Source |
|---|---|---|
| 11 Aug 2026 | Game Manual v1.0 released | Manual cover |
| 27 Sep 2026 | MARLIN starter-kit assembly exported from Onshape (STEP) | `Starter-Kit-Assembly.step` header |
| 14 Oct 2026 | Hull-shape CFD findings log | `hull_shape_reference_and_findings_log.md` |
| 21 Oct 2026 | Kit electronics CAD imported into the full assembly | CAD file dates |
| 29 Oct 2026 | Fishing spool and gear parts revised (V2.1) | CAD file dates |
| 30 Oct 2026 | Full boat assembly V5 and pack-and-go; hull V1.1.3, net mechanism parts | `packngo.log` |
| 30 Oct 2026 | Special Awards video submission deadline | Information Package |

The full R&D narrative is in [research_and_development_cycles.md](../03_competition_strategy/research_and_development_cycles.md).

## 5. How to read this repository

See the top-level [README](../README.md) for the folder map, and [PROJECT_KNOWLEDGE.md](../PROJECT_KNOWLEDGE.md) for the condensed index. Open questions are tracked in the [Missing Information Register](../08_appendices/missing_information_register.md).
