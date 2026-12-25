# Receiver Wire Configuration Experiment

| | |
|---|---|
| Pillar / section | 2.3 |
| Status | **Qualitative only.** The observations come from the team's account. No photos, measurements or configuration details were supplied (register C5) |
| Sources | Team brief (30 Oct 2026). No test files |

## 1. What happened

| Stage | Configuration | Observed effect | Evidence |
|---|---|---|---|
| Baseline | Original receiver wire routing | Baseline connectivity with the Beacon | Team account; **no measurements** |
| Observation | Wire bent or raised upwards | **Improved** connectivity and results | Team account |
| Experiment | Wire coiled to imitate an antenna | **Greatly improved** observed results | Team account |

"Results" is not yet defined: it could mean RSSI values, scan success or detection range (register C5).

## 2. Hypotheses (theory, not proven)

These are possible explanations. **None has been confirmed by measurement.**

1. **Height and line of sight.** Raising the lead moves it further above the water surface. Water absorbs and reflects RF strongly, so a lead close to the surface or the wet hull is likely to receive less signal.
2. **Orientation and polarisation.** A raised, roughly vertical lead may line up better with the Beacon's antenna polarisation. The Beacon's antenna orientation is **[U]**.
3. **Coiling.** A coil changes the lead's effective electrical length and its radiation pattern. It **could** bring the lead closer to resonance at the Beacon frequency. However, the operating frequency is unknown and the coil's inductance and length were not measured, so **we cannot claim the coil is a properly tuned antenna**. An equally plausible explanation is that coiling just moved the lead away from the hull and the water.

## 3. Rule check

<R6> (p. 37) requires unmodified MARLIN electronics, and <R6 d> forbids harness changes that "alter electrical function". Bending, raising or routing a lead does not change any connection. Whether coiling counts as changing "electrical function" is an **open question** to raise with the Head Referee (Q-R3 in [requirements](../00_project_overview/requirements_and_constraints.md#7-open-rule-questions)).

## 4. Data needed to complete this experiment

**Table 2.3-1 — Proposed measurement sheet (to be completed by the team)**

| Config ID | Description | Photo | Lead height above water (mm) | Coil turns / diameter (mm) | Distance to Beacon (m) | Mean RSSI (dBm) | RSSI std dev | Scan picks the correct bearing (x / 10) |
|---|---|---|---|---|---|---|---|---|
| W0 | Original routing | | | — | | | | |
| W1 | Raised / bent up | | | — | | | | |
| W2 | Coiled | | | | | | | |

**Method suggestions:**
- Use the same Beacon position, distances of 0.5, 1 and 2 m, and 30 samples per point.
- Log `radio.rssi` with a short script.

## 5. Final configuration

**[U]**: which configuration is on the competition robot, with a photo (register C5).
