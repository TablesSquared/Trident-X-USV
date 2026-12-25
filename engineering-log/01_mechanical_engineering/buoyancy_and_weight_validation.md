# Buoyancy, Weight Distribution and Physical Testing

| | |
|---|---|
| Pillar / section | 1.6 |
| Status | Calculation complete. Two workbook definitions are open (register B13); physical tests and centre of mass are pending (B14) |
| Raw data | [`WeightsData.xlsx`](../WeightsData.xlsx) Sheet2 (the original is unchanged; per the team, Sheet1 is not used) |
| Derived | [buoyancy_margin_by_hull_version.csv](../05_test_data_and_analysis/derived/buoyancy_margin_by_hull_version.csv) via [`build_derived_data.py`](../05_test_data_and_analysis/scripts/build_derived_data.py) |

## 1. Method

The upward (buoyant) force of the two floats, expressed as a mass, comes from Archimedes' principle:

$$F_{up} = 2 \cdot \frac{V}{10^9} \cdot \rho_w \quad [\text{kg}]$$

Where:
- V = the volume of one float in mm³;
- ρ_w = 1000 kg/m³, fresh water as in the workbook;
- the factor 2 accounts for the two floats.

The workbook gives two volumes per version:

| Workbook column | Volume used | Meaning |
|---|---|---|
| "Min" (I) | "vol displaced" (G) | **[I]** Volume below the design waterline; **[U]** confirmation needed (register B13) |
| "Max" (J) | "Total vol" (H) | Whole float volume, i.e. the reserve buoyancy just before the float is fully submerged |

Net upward margin = F_up − hull structure mass ("Total Weight", column K = 2 × float mass + 4 × port mass) − load (columns L–U). This matches the workbook formulas `W = I − K − V` and `X = J − K − V`.

A positive "Min" margin means the robot floats at or above its design waterline. A positive "Max" margin means it does not sink.

## 2. Mass budget

**Source of the part masses in `WeightsData.xlsx`:** Bambu Studio slicer weights for the printed parts, plus some parts that were printed and weighed (team confirmation, 31 Oct 2026). Which entries are weighed and which are slicer values is **[U]**. The robot has not been fabricated yet, so its net weight without payload is the sum: hull structure 1.420 kg + equipment 2.729 kg = **4.149 kg** (register B14).

Team decisions, 30 Oct 2026:
- **Two Moorings weigh 0.8 kg in total.** The workbook's 0.864 kg is superseded.
- **The robot carries one battery.** The workbook's second battery was an allowance for the Beacon's battery, so it is now counted in the Beacon: **0.349 + 0.132 = 0.481 kg**.
- **The Beacon and the Moorings are never carried together**, so they are two separate payload cases.

**Table 1.6-1 — Load (kg) for hull V1.1.3**

| Item | Mass | Source |
|---|---|---|
| Hull structure, "Total Weight" (column K) | 1.420 | Sheet2 K6 `=D6*2 + E6*4`: 2 floats × 0.376 kg + 4 "ports" × 0.167 kg. What a "port" is (motor pod?) is **[U]** |
| Battery ×1 | 0.132 | Sheet2 N6 / 2 |
| Motors ×4 | 0.488 | Sheet2 O6 |
| Servos ×4 | 0.360 | Sheet2 P6 |
| Metal pieces ×5 | 0.500 | Sheet2 Q6 |
| Brain | 0.620 | Sheet2 R6 |
| Fishing mechanism | 0.300 | Sheet2 S6 |
| Gate (net mechanism [I]) | 0.329 | Sheet2 T6 |
| **Robot excluding payload and hull** | **2.729** | |
| Payload case A: 2 Moorings | 0.800 | Team decision |
| Payload case B: Beacon incl. battery | 0.481 | Team decision |

## 3. Results

**Table 1.6-2 — Net upward margin (kg) by hull version and payload case**

| Version | Payload | F_up min / max | Hull | Load | **Net min** | Net max |
|---|---|---|---|---|---|---|
| v1.1.1.1 | 2 Moorings | 5.003 / 6.027 | 2.036 | 3.400 | **−0.433** | +0.591 |
| v1.1.1.1 | Beacon | 5.003 / 6.027 | 2.036 | 3.081 | −0.114 | +0.910 |
| v1.1.1.2 | 2 Moorings | 5.376 / 6.399 | 2.044 | 3.500 | **−0.168** | +0.855 |
| v1.1.1.2 | Beacon | 5.376 / 6.399 | 2.044 | 3.181 | +0.151 | +1.174 |
| **V1.1.3** | **2 Moorings** | 5.376 / 6.399 | 1.420 | 3.529 | **+0.428** | **+1.451** |
| V1.1.3 | Beacon | 5.376 / 6.399 | 1.420 | 3.210 | +0.747 | +1.770 |

![Figure 1.6-1](../07_figures_and_diagrams/plots/buoyancy_margin_by_hull_version.png)

*Figure 1.6-1 — Net upward margin with 2 Moorings on board, for each hull version. The "min" bars use the displaced volume and the "max" bars use the total volume. Source: derived CSV above.*

## 4. Interpretation

1. **v1.1.1.1 and v1.1.1.2 would sit below their design waterline when carrying 2 Moorings** (negative "min" margin). They would still float, because the "max" margin is positive.
2. **V1.1.3 keeps the same float volume as v1.1.1.2** but cuts the hull structure mass from 2.044 to 1.420 kg (−0.62 kg). The float mass fell from 0.510 to 0.376 kg each and the port mass from 0.256 to 0.167 kg each. That reduction alone turns the worst case positive: +0.43 kg at the design waterline.
3. **V1.1.3 can therefore carry both Moorings** with about 0.43 kg of spare lift at the design waterline, and about 1.45 kg before submerging.

Traceability: requirement (carry the Moorings and stay afloat, <SG6>) → calculation (Sheet2) → iteration (v1.1.1.1 → v1.1.1.2 adds volume → V1.1.3 cuts mass) → result (positive worst case) → decision (V1.1.3 in the full assembly of 30 Oct 2026).

## 5. Physical testing

| Test | Status |
|---|---|
| Measured mass of the built robot | **[U]**, register B14 |
| Flotation and waterline check with and without Moorings | **[U]** |
| Stability / heel test, self-righting (<G17>) | **[U]** |
| Theory vs experiment comparison | Pending test data |

## 6. Centre of mass and weight distribution

**[U].** No centre-of-mass data was supplied. The Inventor assembly `FullBoatAssembly.iam` can report the centre of gravity if each part has a material or mass override. This is recommended because of the manual's emphasis on a low centre of gravity (<SG2> note, <R5> note).

## 7. Limitations and open items

- What "vol displaced" means is inferred (register B13).
- V1.1.3 reuses v1.1.1.2's volumes, which suggests the volume was not re-measured after the V1.1.3 changes (register B13).
- The float mass 0.37576 kg is entered as a constant, and its source is unknown (register B13).
- Fresh water at 1000 kg/m³ is assumed. Pool water density may differ slightly.
