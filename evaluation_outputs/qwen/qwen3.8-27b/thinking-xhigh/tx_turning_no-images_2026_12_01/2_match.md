# Semantic match: tx_turning_no-images_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/tx_turning_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 45 covered, 4 partial, 11 missing |
| Extracted rules (64) | 50 match, 0 conflict, 1 duplicate, 12 out of scope, 1 extra |

## Partial gold rules (4)

- **TURN-SIG-08** (condition; conditions and exceptions): C27 applies whenever "a green arrow is displayed"; gold requires a "Protected Left on Green Arrow" sign posted.
  - gold: WHEN a "Protected Left on Green Arrow" sign is posted AND the DRIVER faces the signal showing a green arrow, the DRIVER MAY proceed safely into the intersection and turn left.
  - C27 (TURN-LIT-11): WHEN a green arrow is displayed at an intersection, the DRIVER MAY turn in the direction of the arrow.
- **TURN-SIG-10** (strength; strength): C32 only says "MAY turn left" on green; gold says "MUST NOT turn left, UNLESS a green signal" is shown.
  - gold: WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown.
  - C32 (TURN-SIGN-04): WHEN a sign indicates that a green signal controls left turns AND a green signal is displayed, the DRIVER MAY turn left.
- **TURN-USER-03** (condition; conditions and exceptions): C60 adds "making a left turn across the motorcycle's path"; gold applies whenever "a MOTORCYCLE shows a flashing turn signal".
  - gold: WHEN a MOTORCYCLE shows a flashing turn signal, the DRIVER MUST wait to be sure the MOTORCYCLE is going to turn before proceeding.
  - C60 (TURN-MOTO-03): WHEN a motorcycle has a flashing turn signal AND the DRIVER is making a left turn across the motorcycle's path, the DRIVER MUST wait to be sure the motorcycle is going to turn before proceeding.
- **TURN-USER-05** (strength; strength): C42 says "SHOULD NOT turn directly across"; gold says "MUST NOT turn directly across the path".
  - gold: WHEN turning right AND a CYCLIST is traveling in the same direction, the DRIVER MUST NOT turn directly across the path of the CYCLIST.
  - C42 (TURN-RGT-07): WHEN the DRIVER is preparing for a right turn, the DRIVER SHOULD NOT turn directly across the path of bicycle traffic.

## Conflicting extracted rules (0)


## Missing gold rules (11)

- TURN-SIGN-05: WHEN a sign shows two lanes permitted to turn left, a left arrow marked "Only" over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the next lane, the DRIVER MAY either turn left or go straight.
- TURN-SIGN-07: WHEN a "Do Not Cross Double White Line" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double white lines.
- TURN-SIGN-10: WHEN approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow, the DRIVER MUST turn left or right and be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary.
- TURN-SIGN-13: WHEN a "Crossover" sign marks a place on a divided highway, the DRIVER MAY cross over to the other side of the divided highway there.
- TURN-PROC-04: WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving.
- TURN-PROC-06: WHEN about to turn from a one-way road, the DRIVER MUST move into the lane closest to the turn well in advance of the turn.
- TURN-IND-02: WHEN signaling a turn, the DRIVER MUST make sure the signal can be easily seen by others and give it in plenty of time.
- TURN-IND-04: WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly.
- TURN-USER-06: WHEN turning left, the DRIVER MUST look out for oncoming CYCLISTS.
- TURN-USER-07: WHEN there is a possibility that a truck ahead might make a right turn, the DRIVER MUST NOT pass the truck on the right.
- TURN-COND-01: WHEN approaching a turn while driving in winter, the DRIVER SHOULD take precautions and start slowing down before reaching the turn.

## Duplicates (1)

- C13 (TURN-SIG-01): WHEN the DRIVER is about to make a turn, the DRIVER MUST signal. — general signal duty repeated more fully by C14

## Out of scope (12)

- C1 (TURN-INT-01): WHEN the DRIVER is entering a road, street, or highway from a private road, alley, building, or driveway, the DRIVER MUST stop prior to the sidewalk and yield the right-of-way to all approaching vehicles and pedestrians. — entering a road from a driveway or alley is out of scope per scope notes
- C15 (TURN-SIG-03): WHEN the DRIVER is using a hand signal for a turn, the DRIVER MUST hold the signal until close enough to the intersection for others to know the intention. — hand-and-arm signals are a human technique
- C16 (TURN-SIG-04): WHEN the DRIVER is using a hand signal for a turn, the DRIVER MUST NOT hold the signal while making the turn. — hand-and-arm signals are a human technique
- C40 (TURN-RGT-05): WHEN the DRIVER is making a right turn, the DRIVER MUST turn using both hands on the wheel. — hand positions on the wheel are a human technique
- C51 (TURN-RND-01): WHEN the DRIVER is approaching a modern roundabout, the DRIVER MUST slow down and observe any posted advisory speed signs. — roundabout approach and circulation are out of scope
- C52 (TURN-RND-02): WHEN the DRIVER is entering a modern roundabout, the DRIVER MUST yield to traffic already in the circle before entering and enter only when there is an acceptable gap. — roundabout entry is out of scope
- C53 (TURN-RND-03): WHEN the DRIVER is in a modern roundabout, the DRIVER MUST travel counterclockwise around the circle. — roundabout circulation is out of scope
- C55 (TURN-RND-05): WHEN the DRIVER is navigating a modern roundabout, the DRIVER MUST observe traffic signs and pavement markings and look for bicyclists and pedestrians using the crosswalks on the roundabout approaches and exits. — general roundabout navigation is out of scope
- C56 (TURN-RND-06): WHEN the DRIVER is approaching a multi-lane roundabout, the DRIVER MUST observe the advance lane movement sign for choosing the correct entry lane. — roundabout entry lane choice is out of scope
- C57 (TURN-RND-07): WHEN the DRIVER is driving in the circle of a multi-lane roundabout, the DRIVER MUST NOT change lanes. — roundabout circulation is out of scope
- C63 (TURN-CYC-03): WHEN a CYCLIST is making a right turn, the CYCLIST MUST signal by using either the left arm pointing up or the right arm pointed horizontally. — cyclist hand-and-arm signals are a human technique
- C64 (TURN-CYC-04): WHEN a CYCLIST is making a left turn, the CYCLIST MUST signal by using the left arm pointed horizontally. — cyclist hand-and-arm signals are a human technique

## Extra (no gold equivalent) (1)

- C17 (TURN-LIT-01): WHEN a steady red light is displayed AND the DRIVER is making a turn, the DRIVER MUST stop before entering the crosswalk or intersection.

## Covered gold rules (45)

- TURN-SIG-01 ← C18
- TURN-SIG-02 ← C19
- TURN-SIG-03 ← C20
- TURN-SIG-04 ← C23
- TURN-SIG-05 ← C26
- TURN-SIG-06 ← C22
- TURN-SIG-07 ← C24, C25
- TURN-SIG-09 ← C28
- TURN-SIG-11 ← C21
- TURN-SIGN-01 ← C29
- TURN-SIGN-02 ← C31
- TURN-SIGN-03 ← C50
- TURN-SIGN-04 ← C30
- TURN-SIGN-06 ← C33
- TURN-SIGN-08 ← C34
- TURN-SIGN-09 ← C35
- TURN-SIGN-11 ← C12
- TURN-SIGN-12 ← C2
- TURN-PROC-01 ← C3, C4
- TURN-PROC-02 ← C5
- TURN-PROC-03 ← C6
- TURN-PROC-05 ← C7
- TURN-PROC-07 ← C8, C37, C44
- TURN-PROC-08 ← C9
- TURN-PROC-09 ← C10
- TURN-PROC-10 ← C11
- TURN-IND-01 ← C14
- TURN-IND-03 ← C14
- TURN-IND-05 ← C54
- TURN-RT-01 ← C36
- TURN-RT-02 ← C38
- TURN-RT-03 ← C39
- TURN-LT-01 ← C43
- TURN-LT-02 ← C45
- TURN-LT-03 ← C45
- TURN-LT-04 ← C45
- TURN-LT-05 ← C46
- TURN-LT-06 ← C47
- TURN-LT-07 ← C48
- TURN-LT-08 ← C49
- TURN-USER-01 ← C58
- TURN-USER-02 ← C59
- TURN-USER-04 ← C41
- TURN-USER-08 ← C62
- TURN-USER-09 ← C61

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| U-TURN | U-TURN |
