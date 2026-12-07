# Semantic match: tx_turning_no-images_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/tx_turning_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 14 covered, 7 partial, 39 missing |
| Extracted rules (19) | 19 match, 0 conflict, 0 duplicate, 0 out of scope, 0 extra |

## Partial gold rules (7)

- **TURN-SIG-01** (condition; conditions and exceptions): C10 omits the gold condition "having stopped before entering the crosswalk or intersection"; it only says "facing a steady red light".
  - gold: WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection, the DRIVER MAY turn right, UNLESS turning is prohibited by law.
  - C10 (TURN-SIG-01): WHEN facing a steady red light at an INTERSECTION, the DRIVER MAY turn right, unless prohibited by law.
- **TURN-SIG-02** (condition; conditions and exceptions): C11 omits the gold condition "having stopped before entering the crosswalk or intersection" before turning left on red.
  - gold: WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection AND both the street being left and the street being entered are one-way, the DRIVER MAY turn left, UNLESS turning is prohibited by law.
  - C11 (TURN-SIG-02): WHEN facing a steady red light at an INTERSECTION where both streets are one-way, the DRIVER MAY turn left, unless prohibited by law.
- **TURN-SIGN-01** (condition; conditions and exceptions): C15 applies to any "sign indicates a specific turning direction"; gold is limited to where "a one-way sign is posted".
  - gold: WHEN turning at an intersection where a one-way sign is posted, the DRIVER MUST turn only in the direction indicated by the arrow on the sign.
  - C15 (TURN-SIGN-01): WHEN at an INTERSECTION where a sign indicates a specific turning direction, the DRIVER MUST turn only in the direction indicated by the arrow.
- **TURN-SIGN-08** (strength; strength): C18 says "SHOULD NOT use the lane for passing"; gold says "MUST NOT use the SHARED LEFT-TURN LANE for passing".
  - gold: WHEN a road has a SHARED LEFT-TURN LANE, the DRIVER MUST NOT use the SHARED LEFT-TURN LANE for passing or as a through-traffic lane.
  - C18 (TURN-LANE-01): WHEN in a center lane designated for left turns, the DRIVER SHOULD NOT use the lane for passing or moving through traffic.
- **TURN-PROC-07** (action; faithfulness): C3 says "slow down to a reasonable turning speed" without gold's "at least 100 feet from the corner".
  - gold: WHEN approaching a corner to turn right or left, the DRIVER MUST slow down at least 100 feet from the corner, to a reasonable turning speed before making the turn.
  - C3 (TURN-GEN-03): WHEN before making a turn, the DRIVER MUST slow down to a reasonable turning speed.
- **TURN-LT-04** (condition; conditions and exceptions): C6 limits the duty to "turning left at an INTERSECTION"; gold applies "WHEN turning left" anywhere.
  - gold: WHEN turning left, the DRIVER MUST YIELD the RIGHT-OF-WAY to ONCOMING TRAFFIC.
  - C6 (TURN-LFT-01): WHEN turning left at an INTERSECTION, the DRIVER MUST yield the right-of-way to any vehicle coming straight through from the other direction.
- **TURN-LT-08** (strength; strength): C9 says "SHOULD enter the street in the lane"; gold says "MUST enter the one-way street in the lane".
  - gold: WHEN turning left from a two-way street onto a one-way street, the DRIVER MUST enter the one-way street in the lane in which the DRIVER will interfere the least with other traffic.
  - C9 (TURN-LFT-04): WHEN turning left from a two-way street onto a one-way street, the DRIVER SHOULD enter the street in the lane in which the DRIVER will interfere the least with other traffic.

## Conflicting extracted rules (0)


## Missing gold rules (39)

- TURN-SIG-03: WHEN turning on a steady red light, the DRIVER MUST YIELD the RIGHT-OF-WAY to all PEDESTRIANS and other traffic lawfully using the intersection.
- TURN-SIG-04: WHEN facing a steady green light AND it is safe to do so, the DRIVER MAY turn, UNLESS another sign or signal prohibits the turn.
- TURN-SIG-08: WHEN a "Protected Left on Green Arrow" sign is posted AND the DRIVER faces the signal showing a green arrow, the DRIVER MAY proceed safely into the intersection and turn left.
- TURN-SIG-09: WHEN making a PROTECTED LEFT TURN, the DRIVER SHOULD use caution.
- TURN-SIG-10: WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown.
- TURN-SIGN-04: WHEN a sign shows two lanes permitted to turn left, a left arrow marked "Only" over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the left lane, the DRIVER MUST turn left.
- TURN-SIGN-05: WHEN a sign shows two lanes permitted to turn left, a left arrow marked "Only" over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the next lane, the DRIVER MAY either turn left or go straight.
- TURN-SIGN-07: WHEN a "Do Not Cross Double White Line" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double white lines.
- TURN-SIGN-09: WHEN intending to turn left from a road with a SHARED LEFT-TURN LANE, the DRIVER SHOULD enter the SHARED LEFT-TURN LANE only at a point where the vehicle will have time to slow down or stop to make a safe left turn.
- TURN-SIGN-10: WHEN approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow, the DRIVER MUST turn left or right and be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary.
- TURN-SIGN-11: WHEN preparing to turn, the DRIVER MUST watch for pavement markings and signs that permit turning right or left from or into two or more traffic lanes or that give other special turning or lane information.
- TURN-SIGN-12: WHEN approaching a T intersection on the street that ends there, the DRIVER MUST stop and YIELD the RIGHT-OF-WAY to vehicles on the through street.
- TURN-SIGN-13: WHEN a "Crossover" sign marks a place on a divided highway, the DRIVER MAY cross over to the other side of the divided highway there.
- TURN-PROC-01: WHEN approaching a turning point, the DRIVER MUST decide on the turn before reaching the turning point, and not make a last-minute turn.
- TURN-PROC-02: WHEN preparing to turn AND about to change lanes, the DRIVER MUST look behind and to both sides to see where other vehicles are.
- TURN-PROC-04: WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving.
- TURN-PROC-06: WHEN about to turn from a one-way road, the DRIVER MUST move into the lane closest to the turn well in advance of the turn.
- TURN-PROC-08: WHEN making a turn, the DRIVER MUST NOT use the brake or clutch.
- TURN-PROC-09: WHEN making a turn, the DRIVER MUST stay in the proper turn lane at all times.
- TURN-IND-02: WHEN signaling a turn, the DRIVER MUST make sure the signal can be easily seen by others and give it in plenty of time.
- TURN-IND-03: WHEN the turn is complete, the DRIVER MUST turn off the turn signal.
- TURN-IND-04: WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly.
- TURN-IND-05: WHEN exiting a roundabout, the DRIVER MUST make a right turn out of the circle using the turn signal.
- TURN-RT-01: WHEN preparing to turn right, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the far right lane.
- TURN-RT-02: WHEN about to start a right turn, the DRIVER MUST look both ways.
- TURN-LT-01: WHEN preparing to turn left from a two-way street, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the center lane.
- TURN-LT-02: WHEN about to start a left turn, the DRIVER MUST look in all directions.
- TURN-LT-03: WHEN entering an intersection to turn left, the DRIVER MUST stay to the right of the center line.
- TURN-LT-06: WHEN the DRIVER has completed a left turn, the DRIVER MAY signal and change lanes if necessary.
- TURN-USER-01: WHEN about to turn at an intersection, the DRIVER MUST take a second look for a MOTORCYCLE before turning.
- TURN-USER-02: WHEN making a left turn across lanes of approaching traffic, the DRIVER MUST look carefully in all directions for approaching MOTORCYCLES.
- TURN-USER-03: WHEN a MOTORCYCLE shows a flashing turn signal, the DRIVER MUST wait to be sure the MOTORCYCLE is going to turn before proceeding.
- TURN-USER-04: WHEN preparing to turn right AND a CYCLIST is traveling in the same direction, the DRIVER SHOULD slow down and merge with the bicycle traffic before turning.
- TURN-USER-05: WHEN turning right AND a CYCLIST is traveling in the same direction, the DRIVER MUST NOT turn directly across the path of the CYCLIST.
- TURN-USER-06: WHEN turning left, the DRIVER MUST look out for oncoming CYCLISTS.
- TURN-USER-07: WHEN there is a possibility that a truck ahead might make a right turn, the DRIVER MUST NOT pass the truck on the right.
- TURN-USER-08: WHEN preparing for a left turn at an intersection or onto a private road or driveway, the CYCLIST MAY leave the right side of the road, change lanes and take the full lane.
- TURN-USER-09: WHEN changing lanes to make a left turn, the CYCLIST SHOULD follow the same path any other vehicle would take traveling in the same direction.
- TURN-COND-01: WHEN approaching a turn while driving in winter, the DRIVER SHOULD take precautions and start slowing down before reaching the turn.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (14)

- TURN-SIG-05 ← C12
- TURN-SIG-06 ← C13
- TURN-SIG-07 ← C14
- TURN-SIG-11 ← C13
- TURN-SIGN-02 ← C16
- TURN-SIGN-03 ← C17
- TURN-SIGN-06 ← C19
- TURN-PROC-03 ← C2
- TURN-PROC-05 ← C2
- TURN-PROC-10 ← C4
- TURN-IND-01 ← C1
- TURN-RT-03 ← C5
- TURN-LT-05 ← C7
- TURN-LT-07 ← C8

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| INTERSECTION | (no gold equivalent) |
