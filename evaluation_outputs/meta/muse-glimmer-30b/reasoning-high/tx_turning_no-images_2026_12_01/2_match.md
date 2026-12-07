# Semantic match: tx_turning_no-images_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/tx_turning_no-images_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 26 covered, 6 partial, 28 missing |
| Extracted rules (41) | 37 match, 0 conflict, 1 duplicate, 1 out of scope, 2 extra |

## Partial gold rules (6)

- **TURN-SIG-01** (condition; conditions and exceptions): C26 omits the condition "having stopped before entering the crosswalk or intersection" that gold requires before turning right on red.
  - gold: WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection, the DRIVER MAY turn right, UNLESS turning is prohibited by law.
  - C26 (TURN-SIG-01): WHEN facing a steady red light, the DRIVER MAY turn right, UNLESS prohibited by law.
- **TURN-SIG-02** (condition; conditions and exceptions): C27 omits the condition "having stopped before entering the crosswalk or intersection" required by gold.
  - gold: WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection AND both the street being left and the street being entered are one-way, the DRIVER MAY turn left, UNLESS turning is prohibited by law.
  - C27 (TURN-SIG-02): WHEN facing a steady red light AND both streets are one way, the DRIVER MAY turn left, UNLESS prohibited by law.
- **TURN-SIG-03** (condition; conditions and exceptions): C28 applies only "turning right on a steady red light"; gold applies to any turn "on a steady red light".
  - gold: WHEN turning on a steady red light, the DRIVER MUST YIELD the RIGHT-OF-WAY to all PEDESTRIANS and other traffic lawfully using the intersection.
  - C28 (TURN-SIG-03): WHEN turning right on a steady red light, the DRIVER MUST yield to all pedestrians and other traffic lawfully using the intersection.
- **TURN-SIGN-01** (condition; conditions and exceptions): C34 applies to any "sign indicates a permitted turning direction"; gold is limited to where "a one-way sign is posted".
  - gold: WHEN turning at an intersection where a one-way sign is posted, the DRIVER MUST turn only in the direction indicated by the arrow on the sign.
  - C34 (TURN-REG-01): WHEN a sign indicates a permitted turning direction at an intersection, the DRIVER MUST turn only in the direction indicated by the arrow.
- **TURN-SIGN-06** (condition; conditions and exceptions): C37 applies "WHEN driving in the right lane"; gold requires a posted "Right Lane Must Turn Right" sign.
  - gold: WHEN driving in the right lane where a "Right Lane Must Turn Right" sign is posted, the DRIVER MUST turn right at the next intersection, UNLESS the sign indicates a different turning point.
  - C37 (TURN-REG-04): WHEN driving in the right lane, the DRIVER MUST turn right at the next intersection, UNLESS the sign indicates a different turning point.
- **TURN-SIGN-09** (strength; strength): C40 says "MUST enter it only at a point"; gold says "SHOULD enter" the shared left-turn lane only there.
  - gold: WHEN intending to turn left from a road with a SHARED LEFT-TURN LANE, the DRIVER SHOULD enter the SHARED LEFT-TURN LANE only at a point where the vehicle will have time to slow down or stop to make a safe left turn.
  - C40 (TURN-LANE-01): WHEN entering a center lane, the DRIVER MUST enter it only at a point where the vehicle will have time to slow down or stop to make a safe left turn maneuver.

## Conflicting extracted rules (0)


## Missing gold rules (28)

- TURN-SIG-04: WHEN facing a steady green light AND it is safe to do so, the DRIVER MAY turn, UNLESS another sign or signal prohibits the turn.
- TURN-SIG-08: WHEN a "Protected Left on Green Arrow" sign is posted AND the DRIVER faces the signal showing a green arrow, the DRIVER MAY proceed safely into the intersection and turn left.
- TURN-SIG-09: WHEN making a PROTECTED LEFT TURN, the DRIVER SHOULD use caution.
- TURN-SIG-10: WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown.
- TURN-SIGN-04: WHEN a sign shows two lanes permitted to turn left, a left arrow marked "Only" over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the left lane, the DRIVER MUST turn left.
- TURN-SIGN-05: WHEN a sign shows two lanes permitted to turn left, a left arrow marked "Only" over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the next lane, the DRIVER MAY either turn left or go straight.
- TURN-SIGN-07: WHEN a "Do Not Cross Double White Line" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double white lines.
- TURN-SIGN-10: WHEN approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow, the DRIVER MUST turn left or right and be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary.
- TURN-SIGN-11: WHEN preparing to turn, the DRIVER MUST watch for pavement markings and signs that permit turning right or left from or into two or more traffic lanes or that give other special turning or lane information.
- TURN-SIGN-12: WHEN approaching a T intersection on the street that ends there, the DRIVER MUST stop and YIELD the RIGHT-OF-WAY to vehicles on the through street.
- TURN-SIGN-13: WHEN a "Crossover" sign marks a place on a divided highway, the DRIVER MAY cross over to the other side of the divided highway there.
- TURN-PROC-04: WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving.
- TURN-PROC-05: WHEN preparing to turn AND the DRIVER cannot get into the proper lane within one-half block before the turn, the DRIVER MUST continue straight ahead, and not make the turn.
- TURN-PROC-06: WHEN about to turn from a one-way road, the DRIVER MUST move into the lane closest to the turn well in advance of the turn.
- TURN-IND-02: WHEN signaling a turn, the DRIVER MUST make sure the signal can be easily seen by others and give it in plenty of time.
- TURN-IND-04: WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly.
- TURN-LT-05: WHEN completing a left turn, the DRIVER SHOULD turn to the right of the center line of the road being entered, into the lane in which the DRIVER will interfere the least with other traffic.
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

## Duplicates (1)

- C1 (TURN-GEN-01): WHEN making a turn, the DRIVER MUST signal. — general signaling duty already stated more fully by C2

## Out of scope (1)

- C17 (TURN-RIGHT-06): WHEN making a right turn, the DRIVER MUST turn using both hands on the wheel. — hand position on the wheel is a human technique

## Extra (no gold equivalent) (2)

- C23 (TURN-LEFT-06): WHEN completing a left turn, the DRIVER MUST turn to the right of the center line of the road into which you are turning.
- C30 (TURN-SIG-05): WHEN a steady green light is displayed, the DRIVER MAY turn left.

## Covered gold rules (26)

- TURN-SIG-05 ← C31
- TURN-SIG-06 ← C33
- TURN-SIG-07 ← C29
- TURN-SIG-11 ← C32
- TURN-SIGN-02 ← C35
- TURN-SIGN-03 ← C36
- TURN-SIGN-08 ← C41
- TURN-PROC-01 ← C4
- TURN-PROC-02 ← C5
- TURN-PROC-03 ← C6
- TURN-PROC-07 ← C7, C14, C19
- TURN-PROC-08 ← C8
- TURN-PROC-09 ← C9
- TURN-PROC-10 ← C10
- TURN-IND-01 ← C2
- TURN-IND-03 ← C3
- TURN-IND-05 ← C38, C39
- TURN-RT-01 ← C12, C13
- TURN-RT-02 ← C15
- TURN-RT-03 ← C16
- TURN-LT-01 ← C18
- TURN-LT-02 ← C20
- TURN-LT-03 ← C21
- TURN-LT-04 ← C22, C11
- TURN-LT-07 ← C24
- TURN-LT-08 ← C25

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| ROUNDABOUT | (no gold equivalent) |
