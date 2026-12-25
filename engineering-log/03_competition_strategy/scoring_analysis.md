# Scoring Analysis and Strategic Decision-Making

| | |
|---|---|
| Pillar / section | 3.3 |
| Status | Complete except for the meaning of the 46-point threshold (register A5) |
| Workbook | [`RSN points(1).xlsx`](../RSN%20points%281%29.xlsx), corrected 30 Oct 2026 ([change log](../08_appendices/scoring_workbook_change_log.md)); original preserved in [`_documentation_audit/original_backups/`](../_documentation_audit/original_backups/) |
| Derived | [driver_period_score_combinations.csv](../05_test_data_and_analysis/derived/driver_period_score_combinations.csv), [hex_links_needed_for_46_points.csv](../05_test_data_and_analysis/derived/hex_links_needed_for_46_points.csv) |
| Rules | Manual p. 24–26 (<SC1>–<SC6>), <SG4>, <SG5>, <C8> |

## 1. Individual scoring opportunities

**Table 3.3-1 — Scoring opportunities (manual p. 24)**

| Task | Points | Max per match | Period | Difficulty for our robot |
|---|---|---|---|---|
| Beacon to Starting Area | 10 (Auto Bonus) | 1 Beacon, shared | Auto | High: needs autonomous navigation within 20 s |
| Berth in Anchorage (Auto) | 3 per robot (Auto Bonus) | Capacity 3 | Auto | Medium: drive about 1.25 m to the centre |
| Mooring to Starting Area | 10 each | 3, shared by both alliances | Auto or Driver | High: needs the fishing mechanism |
| Hex Link on Bollard | 1 each | 56, shared; 28 per colour at the start, flippable | Auto or Driver | Medium per piece; slow in volume |
| Berth in Anchorage (Driver) | 5 per robot | Capacity 3 in Quals, 1 in Elims | End of Driver | Low: drive and hold position |

**Points per scoring action:** one Mooring is worth as much as **10 Hex Links**, and two Berthed robots as much as one Mooring.

## 2. The workbook model

The workbook has five sheets:

| Sheet | What it does |
|---|---|
| `Points ` | The point table, with labels corrected to the manual's terms |
| `final ` | **Exhaustive enumeration** of every Driver-period combination for one alliance: Moorings 0–3 × Hex Links 0–56 × Berthed robots 0–2, giving **684 combinations**. Each one is classed Win/Lose against a 45.5-point threshold |
| `Test1` / `Test2` | **Monte-Carlo** match simulations, 57 and 457 rows of `RANDBETWEEN`. Each row draws our alliance's and the opponent's results under the shared-element limits: Moorings ≤ 3 in total, Hex Links ≤ 56 in total, berthing zeroed if more than 3 robots Berth (<SG5>). The outcome is WIN/LOSS/TIE |
| Draft sheet | Mostly empty draft. Its purpose is **[U]** (register D3) |

**Calculation:**

$$S = 10\,n_{moor} + 1\,n_{hex} + 5\,n_{berth}\cdot[\,n_{berth,us} + n_{berth,opp} \le 3\,]$$

Rule basis:
- the point values are from p. 24;
- the capacity condition is <SG5>;
- the shared-element limits are from Pool Overview, p. 9.

Since the 30 Oct corrections the model is consistent with the manual. The full correction list is in the [change log](../08_appendices/scoring_workbook_change_log.md).

## 3. Results

**Table 3.3-2 — Key results (recalculated 30 Oct 2026)**

| Quantity | Value | Source |
|---|---|---|
| All Driver-period combinations | 684 | `final !G2` |
| Combinations reaching ≥ 46 points | 372 (54 %) | `final !G3`, independently checked in Python |
| Maximum possible alliance score (3 Moorings, 56 Hex Links, 2 Berthed) | 96 | Enumeration |
| Simulated win rate (`Test2`, one recalculation) | 80 % (366 W / 5 T / 86 L of 457) | `Test2!Q12:Q15`. Changes on every recalculation |

![Figure 3.3-1](../07_figures_and_diagrams/plots/scoring_hex_links_needed_for_46_points.png)

*Figure 3.3-1 — Hex Links needed to reach 46 points for each combination of Moorings and Berthed robots. The dashed line marks the 28 Hex Links of each colour at the start; going above it needs flipping or picking up the opponent's colour. Source: `hex_links_needed_for_46_points.csv`.*

**Reading Figure 3.3-1:**
- **Without Moorings**, 46 points needs at least 36 Hex Links, more than exist in our colour, so flipping is unavoidable.
- **One Mooring + 2 Berthed** needs 26 Hex Links, which is just within our colour's 28.
- **Two Moorings + 2 Berthed** needs only 16 Hex Links.
- **Three Moorings + 2 Berthed** needs 6 Hex Links.

**Moorings are the highest-leverage task.**

## 4. Practical feasibility

| Factor | Effect on the choice of tasks |
|---|---|
| **Time** (2:40 Driver) | A Hex Link is attached one at a time. At an assumed 10 s per Hex Link **[A]**, 26 Hex Links would take the whole period. Moorings give 10× the points per scoring action |
| **Shared elements** | Only 3 Moorings exist. Each one we score is also one the opponent cannot score, a 20-point swing in the margin |
| **Mechanism readiness** | Fishing and net mechanisms are designed but untested; control code doesn't exist yet ([software_architecture.md](../02_programming_and_electronics/software_architecture.md)) |
| **Buoyancy** | Hull V1.1.3 can carry 2 Moorings (+0.43 kg margin), so carrying two at once is feasible on buoyancy grounds ([buoyancy doc](../01_mechanical_engineering/buoyancy_and_weight_validation.md)) |
| **Berthing risk** | More than 3 robots Berthed means nobody scores <SG5>. In Qualifications, 4 robots competing for 3 places is likely, especially late in the match |
| **Autonomous** | The Beacon (10 points) also decides the Autonomous Bonus and two tiebreakers <C8>, but the code is a proof of concept |

## 5. The 46-point threshold

The workbook uses **46 points** as the winning target (`A2` text, `final !K14`, and the 45.5 cut-off). Its origin is **[U]** (register A5). Before the correction, the `final ` sheet's input row gave exactly 46 because the Mooring and berthing weights were swapped (1×5 + 1 + 4×10). The figure is therefore kept as a *reference line*, not as a derived requirement.

## 6. Conclusions [I — pending team confirmation]

1. **Prioritise Moorings.** They have the highest points per action, and denying them is worth double.
2. **Berth at the end only when the Anchorage count allows it.** Otherwise keep scoring.
3. **Hex Links fill the remaining time.** Flipping opponent-coloured ones raises our ceiling above 28 and lowers theirs.
4. **Autonomous Beacon retrieval** affects the Bonus and the tiebreakers. It is worth developing once the scan → approach → return sequence is reliable.

The strategy that builds on these conclusions is in [competition_strategy.md](competition_strategy.md).
