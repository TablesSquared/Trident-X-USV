# Bow and stern test matrix

Change one end at a time. Fill in drag from the Autodesk CFD Wall Calculator (Results tab > Results Tasks > Wall Calculator).

## Fixed for every run

- Length, beam, bend, domain, speed and mesh identical.
- Bow length at least 2-3x beam. Stern about 1.5-2x bow length.
- Rank by drag (N), not by colour. Rules of thumb here are guesses until the CFD confirms them.

## Profile key

| Name | Meaning |
|---|---|
| Haack Q = 1/3 | LV-Haack, fuller, low drag |
| Von Karman (Haack Q = 0) | Finest, lowest pressure drag |
| Parabolic 0.5 | Power-series y = R * sqrt(x/L) |
| Elliptical | Round tip, no shoulder separation |
| Tangent ogive | Smooth tangent blend |
| Truncated | Tapered end cut off with a small flat end |
| Blunt transom | Flat back end, control case |
| Blunt / rounded | Short rounded nose, control case |

Equations are in `README.md` (Inventor parametric format).

## Round 1: bow sweep, stern fixed (Von Karman)

| ID | Bow | Stern | Drag (N) | Notes |
|---|---|---|---|---|
| B1 | Haack Q = 1/3 | Von Karman | | |
| B2 | Parabolic 0.5 | Von Karman | | |
| B3 | Elliptical | Von Karman | | |
| B4 | Tangent ogive | Von Karman | | |
| B5 | Blunt / rounded (control) | Von Karman | | |

Winner of Round 1: ____

## Round 2: stern sweep, bow fixed to the Round 1 winner

| ID | Bow | Stern | Drag (N) | Notes |
|---|---|---|---|---|
| S1 | winner | Von Karman | | same run as the winner |
| S2 | winner | Parabolic 0.5 | | |
| S3 | winner | Truncated Von Karman | | |
| S4 | winner | Blunt transom (control) | | |

Winner of Round 2: ____

## Round 3: checks

| ID | Bow | Stern | Drag (N) | Notes |
|---|---|---|---|---|
| C1 | Haack Q = 1/3 | Haack Q = 1/3 | | same curve both ends, for use in both directions |
| C2 | best bow | best stern, 2x bow length | | does a longer stern help? |
| C3 | best bow | best stern | | repeat at 3 bend amounts |

Total: 11 runs (S1 is the Round 1 winner, so it is not repeated).
