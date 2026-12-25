# Competitive Strategy and Opponent Disruption

| | |
|---|---|
| Pillar / section | 3.4 |
| Status | Draft. The strategies below are **proposed**; none is yet marked tested or implemented (register D4) |
| Inputs | [scoring_analysis.md](scoring_analysis.md), [requirements_and_constraints.md](../00_project_overview/requirements_and_constraints.md) |

Every strategy carries a status: **Proposed** (analysis only), **Tested** (tried in practice) or **Implemented** (used in matches). With no match or practice records supplied, everything is currently **Proposed**.

## 1. Objective priority

**Table 3.4-1 — Priority by expected value**

| Rank | Objective | Points | Why | Status |
|---|---|---|---|---|
| 1 | Moorings | 10 each | Highest points per action, and each one denies the opponent 10 | Proposed |
| 2 | End-of-match Berthing | 5 per robot | Cheap, but at risk from capacity <SG5> | Proposed |
| 3 | Hex Links, including flipping opponent-coloured ones | 1 each | Fills time; flipping raises our ceiling | Proposed |
| 4 | Autonomous: Beacon + Auto Berth | 10 + 3 into the Auto Bonus | Wins the Bonus and two tiebreakers <C8>, but the software is at proof-of-concept stage | Proposed |

## 2. Match plan (proposed)

```mermaid
gantt
    dateFormat ss
    axisFormat %S s
    section Autonomous (0:20)
    Scan for Beacon / or drive to Anchorage :a1, 00, 20s
    section Driver (2:40)
    Moorings 1-2 (fishing)                  :d1, 00, 70s
    Hex Links incl. flipping                :d2, after d1, 70s
    Return and Berth                        :d3, after d2, 20s
```

*Figure 3.4-1 — Proposed time allocation. The task durations are assumptions **[A]** until timed in practice.*

**Autonomous fallback.** If the Beacon routine is not reliable, drive straight to the Anchorage and Berth for 3 Auto Bonus points. This is simpler: a fixed heading of about 1.25 m.

## 3. Resource allocation in 2 v 2 qualification matches

Coordinate with the alliance partner before each match:
- one robot takes the Moorings;
- the other takes Hex Links;
- they agree which robots will Berth, so that **no more than 3 robots end up Berthed in total** <SG5>.

## 4. Limiting the opponent: permitted approaches only

**Table 3.4-2 — Disruption options checked against the rules**

| Approach | Rule basis | Permitted? | Note |
|---|---|---|---|
| Score the Moorings first, since there are only 3 | — | Yes | The most effective form of denial |
| Flip opponent-coloured Hex Links to our colour and score them | p. 20, <SC3> | Yes | Each flip is +1 for us and −1 available to them |
| De-score opponent Hex Links from their Bollards | <SG4> | Yes | Takes time away from scoring |
| Retrieve Moorings from the opponent's Starting Area | <SG4> | Yes | High value (+10 / −10), but the Mooring has to be lifted off the floor in their zone |
| Contest the Anchorage at the end of the match | <SG5> note | Yes, explicitly anticipated | The manual itself mentions pushing opponents out |
| Block access to a Bollard | Defensive per the definitions (p. 13) | Allowed, with care | Holding limits apply <G15>; offensive robots get the benefit of the doubt <G13> |
| Trap, pin or lift an opponent for more than a 5-count | <G15> | **No** | Violation |
| Ram to capsize or damage | <G12>, <G17> | **No** | Major Violation and Disqualification |
| Push an opponent into breaking a rule | <G14> | **No** | |
| Use a Scoring Element to do any of the above | <G16> | **No** | |
| Clamp onto a Bollard or Anchorage post to hold position | <G6> | **No** | |

## 5. Risk management and contingencies

| Risk | Mitigation |
|---|---|
| Fishing hook fails to engage | Switch to Hex Links; try again later if time allows |
| More than 3 robots try to Berth | Agree a plan with the alliance partner; watch the count in the last 20 s |
| Capsizing from contact or wake | Low centre of gravity and a wide twin hull. A capsized robot stays capsized <G17> |
| Autonomous error leads to a Disqualification | The opponent gets the Bonus <G11>. Keep the Auto routine conservative |
| Loss of the controller link | Controllers must stay plugged in <G9>. Check before the match (<G8> note lists the pre-match checks) |
