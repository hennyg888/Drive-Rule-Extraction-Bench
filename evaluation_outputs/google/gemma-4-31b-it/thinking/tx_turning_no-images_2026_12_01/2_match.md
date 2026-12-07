# Semantic match: tx_turning_no-images_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/tx_turning_no-images_2026_12_01.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 25 covered, 6 partial, 29 missing |
| Extracted rules (35) | 33 match, 0 conflict, 0 duplicate, 1 out of scope, 1 extra |

## Partial gold rules (6)

- **TURN-SIG-01** (condition; conditions and exceptions): C23 omits the gold condition "having stopped before entering the crosswalk or intersection".
  - gold: WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection, the DRIVER MAY turn right, UNLESS turning is prohibited by law.
  - C23 (TNR-SGNL-01): WHEN facing a steady red light, the DRIVER MAY turn right, UNLESS prohibited by law.
- **TURN-SIG-02** (condition; conditions and exceptions): C24 omits the gold condition "having stopped before entering the crosswalk or intersection".
  - gold: WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection AND both the street being left and the street being entered are one-way, the DRIVER MAY turn left, UNLESS turning is prohibited by law.
  - C24 (TNR-SGNL-02): WHEN facing a steady red light AND both streets are one way, the DRIVER MAY turn left, UNLESS prohibited by law.
- **TURN-SIG-08** (condition; conditions and exceptions): C29 says "facing a green arrow" without the gold condition "Protected Left on Green Arrow" sign posted.
  - gold: WHEN a "Protected Left on Green Arrow" sign is posted AND the DRIVER faces the signal showing a green arrow, the DRIVER MAY proceed safely into the intersection and turn left.
  - C29 (TNR-SGNL-07): WHEN facing a green arrow, the DRIVER MAY proceed into the intersection.
- **TURN-SIGN-06** (condition; conditions and exceptions): C33 applies to anyone "driving in the right lane"; gold requires a "Right Lane Must Turn Right" sign posted.
  - gold: WHEN driving in the right lane where a "Right Lane Must Turn Right" sign is posted, the DRIVER MUST turn right at the next intersection, UNLESS the sign indicates a different turning point.
  - C33 (TNR-SGN-03): WHEN driving in the right lane, the DRIVER MUST turn right at the next intersection, UNLESS a sign indicates a different turning point.
- **TURN-IND-05** (condition; conditions and exceptions): C35 requires the signal only when "exiting a single-lane roundabout"; gold applies to every roundabout exit.
  - gold: WHEN exiting a roundabout, the DRIVER MUST make a right turn out of the circle using the turn signal.
  - C34 (TNR-ROUND-01): WHEN in a modern roundabout, the DRIVER MUST make a right turn to exit.
  - C35 (TNR-ROUND-02): WHEN exiting a single-lane roundabout, the DRIVER MUST use a TURN SIGNAL to make a right turn.
- **TURN-LT-08** (strength; strength): C21 says "SHOULD enter the street in the lane"; gold says "MUST enter the one-way street in the lane".
  - gold: WHEN turning left from a two-way street onto a one-way street, the DRIVER MUST enter the one-way street in the lane in which the DRIVER will interfere the least with other traffic.
  - C21 (TNR-LEFT-08): WHEN turning left onto a one-way street, the DRIVER SHOULD enter the street in the lane in which they will interfere the least with other traffic.

## Conflicting extracted rules (0)


## Missing gold rules (29)

- TURN-SIG-04: WHEN facing a steady green light AND it is safe to do so, the DRIVER MAY turn, UNLESS another sign or signal prohibits the turn.
- TURN-SIG-09: WHEN making a PROTECTED LEFT TURN, the DRIVER SHOULD use caution.
- TURN-SIG-10: WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown.
- TURN-SIGN-04: WHEN a sign shows two lanes permitted to turn left, a left arrow marked "Only" over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the left lane, the DRIVER MUST turn left.
- TURN-SIGN-05: WHEN a sign shows two lanes permitted to turn left, a left arrow marked "Only" over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the next lane, the DRIVER MAY either turn left or go straight.
- TURN-SIGN-07: WHEN a "Do Not Cross Double White Line" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double white lines.
- TURN-SIGN-08: WHEN a road has a SHARED LEFT-TURN LANE, the DRIVER MUST NOT use the SHARED LEFT-TURN LANE for passing or as a through-traffic lane.
- TURN-SIGN-09: WHEN intending to turn left from a road with a SHARED LEFT-TURN LANE, the DRIVER SHOULD enter the SHARED LEFT-TURN LANE only at a point where the vehicle will have time to slow down or stop to make a safe left turn.
- TURN-SIGN-10: WHEN approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow, the DRIVER MUST turn left or right and be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary.
- TURN-SIGN-11: WHEN preparing to turn, the DRIVER MUST watch for pavement markings and signs that permit turning right or left from or into two or more traffic lanes or that give other special turning or lane information.
- TURN-SIGN-12: WHEN approaching a T intersection on the street that ends there, the DRIVER MUST stop and YIELD the RIGHT-OF-WAY to vehicles on the through street.
- TURN-SIGN-13: WHEN a "Crossover" sign marks a place on a divided highway, the DRIVER MAY cross over to the other side of the divided highway there.
- TURN-PROC-03: WHEN preparing to turn, the DRIVER MUST move into the proper lane as soon as possible.
- TURN-PROC-04: WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving.
- TURN-PROC-06: WHEN about to turn from a one-way road, the DRIVER MUST move into the lane closest to the turn well in advance of the turn.
- TURN-IND-02: WHEN signaling a turn, the DRIVER MUST make sure the signal can be easily seen by others and give it in plenty of time.
- TURN-IND-03: WHEN the turn is complete, the DRIVER MUST turn off the turn signal.
- TURN-IND-04: WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly.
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

## Out of scope (1)

- C13 (TNR-RIGHT-05): WHEN making a right turn, the DRIVER MUST turn using both hands on the wheel. — hand position on the wheel is a human technique

## Extra (no gold equivalent) (1)

- C30 (TNR-SGNL-08): WHEN a green signal is displayed, the DRIVER MAY turn left.

## Covered gold rules (25)

- TURN-SIG-03 ← C25
- TURN-SIG-05 ← C28
- TURN-SIG-06 ← C26
- TURN-SIG-07 ← C27
- TURN-SIG-11 ← C26
- TURN-SIGN-01 ← C31
- TURN-SIGN-02 ← C32
- TURN-SIGN-03 ← C22
- TURN-PROC-01 ← C1
- TURN-PROC-02 ← C2
- TURN-PROC-05 ← C3
- TURN-PROC-07 ← C5, C10, C15
- TURN-PROC-08 ← C6
- TURN-PROC-09 ← C7
- TURN-PROC-10 ← C8
- TURN-IND-01 ← C4, C10, C15
- TURN-RT-01 ← C9
- TURN-RT-02 ← C11
- TURN-RT-03 ← C12
- TURN-LT-01 ← C14
- TURN-LT-02 ← C16
- TURN-LT-03 ← C17
- TURN-LT-04 ← C18
- TURN-LT-05 ← C19
- TURN-LT-07 ← C20

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| RIGHT-OF-WAY | RIGHT-OF-WAY |
| PROPER LANE | (no gold equivalent) |
| TURN SIGNAL | (no gold equivalent) |
