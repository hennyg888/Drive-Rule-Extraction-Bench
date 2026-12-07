# Semantic match: tx_turning_full-corpus_2026_11_29

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/tx_turning_full-corpus_2026_11_29.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | tx · turning · full-corpus |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 23 covered, 8 partial, 29 missing |
| Extracted rules (35) | 34 match, 0 conflict, 0 duplicate, 1 out of scope, 0 extra |

## Partial gold rules (8)

- **TURN-SIG-01** (condition; conditions and exceptions): C24 omits the condition "having stopped before entering the crosswalk or intersection" that gold requires before turning right on red.
  - gold: WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection, the DRIVER MAY turn right, UNLESS turning is prohibited by law.
  - C24 (TURN-SIG-01): WHEN facing a steady red traffic signal AND a right turn is not prohibited by law, the DRIVER MAY turn right.
- **TURN-SIG-02** (condition; conditions and exceptions): C25 omits the condition "having stopped before entering the crosswalk or intersection" that gold requires before turning left on red.
  - gold: WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection AND both the street being left and the street being entered are one-way, the DRIVER MAY turn left, UNLESS turning is prohibited by law.
  - C25 (TURN-SIG-02): WHEN facing a steady red traffic signal AND both streets are one-way AND a left turn is not prohibited by law, the DRIVER MAY turn left.
- **TURN-SIGN-06** (condition; conditions and exceptions): C32 applies whenever "a right lane must turn right sign is present"; gold limits it to "driving in the right lane".
  - gold: WHEN driving in the right lane where a "Right Lane Must Turn Right" sign is posted, the DRIVER MUST turn right at the next intersection, UNLESS the sign indicates a different turning point.
  - C32 (TURN-PROH-03): WHEN a right lane must turn right sign is present, the DRIVER MUST turn right.
- **TURN-SIGN-09** (strength; strength): C35 says "MUST have time to slow down or stop"; gold says "SHOULD enter ... only at a point".
  - gold: WHEN intending to turn left from a road with a SHARED LEFT-TURN LANE, the DRIVER SHOULD enter the SHARED LEFT-TURN LANE only at a point where the vehicle will have time to slow down or stop to make a safe left turn.
  - C35 (TURN-LANE-03): WHEN a vehicle enters the center lane, the DRIVER MUST have time to slow down or stop to make a safe left turn.
- **TURN-RT-01** (condition; conditions and exceptions): C10 says "MUST move to the far right lane" unconditionally; gold adds "when it is safe" and signalling the lane change well ahead.
  - gold: WHEN preparing to turn right, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the far right lane.
  - C10 (TURN-RIGHT-01): WHEN making a right turn, the DRIVER MUST move to the far right lane.
- **TURN-LT-01** (condition; conditions and exceptions): C15 applies to any left turn without "when it is safe"; gold limits it to turning "from a two-way street" when safe.
  - gold: WHEN preparing to turn left from a two-way street, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the center lane.
  - C15 (TURN-LEFT-01): WHEN making a left turn, the DRIVER MUST move into the center lane well ahead of the turning point.
- **TURN-LT-05** (strength; strength): C20 says "MUST turn to the right of the center line"; gold says "SHOULD turn to the right of the center line".
  - gold: WHEN completing a left turn, the DRIVER SHOULD turn to the right of the center line of the road being entered, into the lane in which the DRIVER will interfere the least with other traffic.
  - C20 (TURN-LEFT-06): WHEN making a left turn, the DRIVER MUST turn to the right of the center line of the road being entered and enter the lane that interferes least with other traffic.
- **TURN-LT-08** (strength; strength): C23 says "SHOULD enter the street in the lane"; gold says "MUST enter the one-way street in the lane".
  - gold: WHEN turning left from a two-way street onto a one-way street, the DRIVER MUST enter the one-way street in the lane in which the DRIVER will interfere the least with other traffic.
  - C23 (TURN-LEFT-09): WHEN turning left onto a one-way street, the DRIVER SHOULD enter the street in the lane that interferes least with other traffic.

## Conflicting extracted rules (0)


## Missing gold rules (29)

- TURN-SIG-03: WHEN turning on a steady red light, the DRIVER MUST YIELD the RIGHT-OF-WAY to all PEDESTRIANS and other traffic lawfully using the intersection.
- TURN-SIG-04: WHEN facing a steady green light AND it is safe to do so, the DRIVER MAY turn, UNLESS another sign or signal prohibits the turn.
- TURN-SIG-08: WHEN a "Protected Left on Green Arrow" sign is posted AND the DRIVER faces the signal showing a green arrow, the DRIVER MAY proceed safely into the intersection and turn left.
- TURN-SIG-09: WHEN making a PROTECTED LEFT TURN, the DRIVER SHOULD use caution.
- TURN-SIG-10: WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown.
- TURN-SIGN-01: WHEN turning at an intersection where a one-way sign is posted, the DRIVER MUST turn only in the direction indicated by the arrow on the sign.
- TURN-SIGN-04: WHEN a sign shows two lanes permitted to turn left, a left arrow marked "Only" over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the left lane, the DRIVER MUST turn left.
- TURN-SIGN-05: WHEN a sign shows two lanes permitted to turn left, a left arrow marked "Only" over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the next lane, the DRIVER MAY either turn left or go straight.
- TURN-SIGN-07: WHEN a "Do Not Cross Double White Line" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double white lines.
- TURN-SIGN-10: WHEN approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow, the DRIVER MUST turn left or right and be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary.
- TURN-SIGN-11: WHEN preparing to turn, the DRIVER MUST watch for pavement markings and signs that permit turning right or left from or into two or more traffic lanes or that give other special turning or lane information.
- TURN-SIGN-12: WHEN approaching a T intersection on the street that ends there, the DRIVER MUST stop and YIELD the RIGHT-OF-WAY to vehicles on the through street.
- TURN-SIGN-13: WHEN a "Crossover" sign marks a place on a divided highway, the DRIVER MAY cross over to the other side of the divided highway there.
- TURN-PROC-04: WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving.
- TURN-PROC-06: WHEN about to turn from a one-way road, the DRIVER MUST move into the lane closest to the turn well in advance of the turn.
- TURN-IND-02: WHEN signaling a turn, the DRIVER MUST make sure the signal can be easily seen by others and give it in plenty of time.
- TURN-IND-03: WHEN the turn is complete, the DRIVER MUST turn off the turn signal.
- TURN-IND-04: WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly.
- TURN-IND-05: WHEN exiting a roundabout, the DRIVER MUST make a right turn out of the circle using the turn signal.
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

- C14 (TURN-RIGHT-05): WHEN making a right turn, the DRIVER MUST turn using both hands on the wheel. — hand position on the wheel is a human technique

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (23)

- TURN-SIG-05 ← C28
- TURN-SIG-06 ← C27
- TURN-SIG-07 ← C29
- TURN-SIG-11 ← C26
- TURN-SIGN-02 ← C30
- TURN-SIGN-03 ← C31
- TURN-SIGN-08 ← C34, C33
- TURN-PROC-01 ← C1
- TURN-PROC-02 ← C2
- TURN-PROC-03 ← C3
- TURN-PROC-05 ← C4
- TURN-PROC-07 ← C6, C11, C16
- TURN-PROC-08 ← C7
- TURN-PROC-09 ← C8
- TURN-PROC-10 ← C9
- TURN-IND-01 ← C5, C11, C16
- TURN-RT-02 ← C12
- TURN-RT-03 ← C13
- TURN-LT-02 ← C17
- TURN-LT-03 ← C18
- TURN-LT-04 ← C19
- TURN-LT-06 ← C21
- TURN-LT-07 ← C22

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
