# Semantic match: tx_turning_full-corpus_2026_11_29

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/tx_turning_full-corpus_2026_11_29.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | tx · turning · full-corpus |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 33 covered, 10 partial, 17 missing |
| Extracted rules (61) | 44 match, 0 conflict, 0 duplicate, 14 out of scope, 3 extra |

## Partial gold rules (10)

- **TURN-SIG-01** (condition; conditions and exceptions): C14 omits the condition "having stopped before entering the crosswalk or intersection" stated in gold.
  - gold: WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection, the DRIVER MAY turn right, UNLESS turning is prohibited by law.
  - C14 (TURN-REDL-01): WHEN facing a steady red light, the DRIVER MAY turn right, UNLESS the turn is prohibited by law.
- **TURN-SIG-02** (condition; conditions and exceptions): C15 omits the condition "having stopped before entering the crosswalk or intersection" stated in gold.
  - gold: WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection AND both the street being left and the street being entered are one-way, the DRIVER MAY turn left, UNLESS turning is prohibited by law.
  - C15 (TURN-REDL-02): WHEN facing a steady red light AND both streets are one-way, the DRIVER MAY turn left, UNLESS the turn is prohibited by law.
- **TURN-SIG-10** (strength; strength): C27 says "MAY turn left when the green signal is displayed"; gold says "MUST NOT turn left, UNLESS a green signal" is shown.
  - gold: WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown.
  - C27 (TURN-LEFT-10): WHEN a LEFT TURN SIGNAL SIGN is posted, the DRIVER MAY turn left when the green signal is displayed.
- **TURN-SIGN-08** (strength; strength): C25 says "SHOULD NOT use the CENTER LANE for passing"; gold says "MUST NOT use" it for passing or through traffic.
  - gold: WHEN a road has a SHARED LEFT-TURN LANE, the DRIVER MUST NOT use the SHARED LEFT-TURN LANE for passing or as a through-traffic lane.
  - C25 (TURN-LEFT-08): WHEN a CENTER LANE ONLY SIGN is posted, the DRIVER SHOULD NOT use the CENTER LANE for passing or for moving through traffic.
- **TURN-SIGN-11** (strength; strength): C12 says "SHOULD watch for pavement markings and signs"; gold says "MUST watch".
  - gold: WHEN preparing to turn, the DRIVER MUST watch for pavement markings and signs that permit turning right or left from or into two or more traffic lanes or that give other special turning or lane information.
  - C12 (TURN-GEN-12): WHEN approaching an intersection, the DRIVER SHOULD watch for pavement markings and signs that permit turning right or left from or into two or more traffic lanes or that give other special turning or lane information.
- **TURN-PROC-07** (condition; granularity): Only C35 (right turns) says "at least 100 feet from the corner"; C8 omits it, so left turns lack gold's distance.
  - gold: WHEN approaching a corner to turn right or left, the DRIVER MUST slow down at least 100 feet from the corner, to a reasonable turning speed before making the turn.
  - C8 (TURN-GEN-08): WHEN preparing for a turn, the DRIVER MUST slow down to a reasonable turning speed before making the turn.
  - C35 (TURN-RIGHT-03): WHEN making a right turn, the DRIVER MUST use the right turn signal and slow down at least 100 feet from the corner.
- **TURN-USER-01** (strength; strength): C56 says "SHOULD take a second look for a MOTORCYCLIST"; gold says "MUST take a second look".
  - gold: WHEN about to turn at an intersection, the DRIVER MUST take a second look for a MOTORCYCLE before turning.
  - C56 (TURN-USER-01): WHEN turning at an intersection, particularly when making a left turn, the DRIVER SHOULD take a second look for a MOTORCYCLIST before turning.
- **TURN-USER-02** (strength; strength): C58 says "SHOULD look carefully in all directions"; gold says "MUST look carefully".
  - gold: WHEN making a left turn across lanes of approaching traffic, the DRIVER MUST look carefully in all directions for approaching MOTORCYCLES.
  - C58 (TURN-USER-03): WHEN making a left turn across lanes of oncoming traffic, the DRIVER SHOULD look carefully in all directions for approaching MOTORCYCLISTS.
- **TURN-USER-03** (strength; strength): C61 says "SHOULD wait to be sure the motorcycle is going to turn"; gold says "MUST wait".
  - gold: WHEN a MOTORCYCLE shows a flashing turn signal, the DRIVER MUST wait to be sure the MOTORCYCLE is going to turn before proceeding.
  - C61 (TURN-USER-06): WHEN a motorcycle's turn signal is flashing and the motorcycle is not turning, the DRIVER SHOULD wait to be sure the motorcycle is going to turn before proceeding.
- **TURN-USER-05** (strength; strength): C39 says "SHOULD ... merge ... instead of turning across the path"; gold says "MUST NOT turn directly across the path".
  - gold: WHEN turning right AND a CYCLIST is traveling in the same direction, the DRIVER MUST NOT turn directly across the path of the CYCLIST.
  - C39 (TURN-RIGHT-07): WHEN preparing for a right turn and bicycle traffic is moving in the same direction, the DRIVER SHOULD slow down and merge with the bicycle traffic instead of turning across the path of the bicycle.

## Conflicting extracted rules (0)


## Missing gold rules (17)

- TURN-SIG-04: WHEN facing a steady green light AND it is safe to do so, the DRIVER MAY turn, UNLESS another sign or signal prohibits the turn.
- TURN-SIG-06: WHEN turning left on a flashing yellow arrow, the DRIVER MUST YIELD the RIGHT-OF-WAY to ONCOMING TRAFFIC.
- TURN-SIG-09: WHEN making a PROTECTED LEFT TURN, the DRIVER SHOULD use caution.
- TURN-SIG-11: WHEN facing a flashing yellow arrow, the DRIVER MAY turn left.
- TURN-SIGN-07: WHEN a "Do Not Cross Double White Line" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double white lines.
- TURN-SIGN-10: WHEN approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow, the DRIVER MUST turn left or right and be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary.
- TURN-SIGN-12: WHEN approaching a T intersection on the street that ends there, the DRIVER MUST stop and YIELD the RIGHT-OF-WAY to vehicles on the through street.
- TURN-SIGN-13: WHEN a "Crossover" sign marks a place on a divided highway, the DRIVER MAY cross over to the other side of the divided highway there.
- TURN-PROC-04: WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving.
- TURN-PROC-06: WHEN about to turn from a one-way road, the DRIVER MUST move into the lane closest to the turn well in advance of the turn.
- TURN-IND-02: WHEN signaling a turn, the DRIVER MUST make sure the signal can be easily seen by others and give it in plenty of time.
- TURN-IND-04: WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly.
- TURN-LT-01: WHEN preparing to turn left from a two-way street, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the center lane.
- TURN-LT-02: WHEN about to start a left turn, the DRIVER MUST look in all directions.
- TURN-USER-06: WHEN turning left, the DRIVER MUST look out for oncoming CYCLISTS.
- TURN-USER-07: WHEN there is a possibility that a truck ahead might make a right turn, the DRIVER MUST NOT pass the truck on the right.
- TURN-COND-01: WHEN approaching a turn while driving in winter, the DRIVER SHOULD take precautions and start slowing down before reaching the turn.

## Duplicates (0)

None.

## Out of scope (14)

- C13 (TURN-OTHR-01): WHEN entering or crossing a road from a private road, alley, building, or driveway, the DRIVER MUST stop prior to the sidewalk and yield the right-of-way to all approaching vehicles and pedestrians. — entering a road from a driveway or alley is out of scope per scope notes
- C38 (TURN-RIGHT-06): WHEN making a right turn, the DRIVER MUST turn using both hands on the wheel. — hand position on the wheel is a human technique
- C42 (TURN-SIG-02): WHEN making a turn with a hand signal, the DRIVER MUST hold the signal until close enough to the intersection for others to know the intention. — hand-and-arm signals are a human technique
- C43 (TURN-SIG-03): WHEN making a turn with a hand signal, the DRIVER MUST NOT hold the signal while making the turn. — hand-and-arm signals are a human technique
- C45 (TURN-ROUB-01): WHEN approaching a ROUNDABOUT, the DRIVER MUST slow down and yield to traffic already in the circle. — roundabout entry is out of scope per scope notes
- C46 (TURN-ROUB-02): WHEN in the circle of a ROUNDABOUT, the DRIVER MUST travel counterclockwise around the circle. — roundabout circulation is out of scope
- C47 (TURN-ROUB-03): WHEN approaching a single-lane ROUNDABOUT, the DRIVER MAY enter the circle only when there is an acceptable gap in the traffic. — roundabout entry is out of scope
- C49 (TURN-ROUB-05): WHEN navigating a ROUNDABOUT, the DRIVER SHOULD look for bicyclists and pedestrians using the crosswalks on the approaches and exits. — general roundabout navigation, not the exit turn
- C50 (TURN-ROUB-06): WHEN approaching a multi-lane ROUNDABOUT, the DRIVER MUST observe the advance lane movement sign to choose the correct entry lane. — roundabout entry lane is out of scope
- C51 (TURN-ROUB-07): WHEN driving in the circle of a multi-lane ROUNDABOUT, the DRIVER MUST NOT change lanes. — roundabout circulation is out of scope
- C52 (TURN-ROUB-08): WHEN navigating a ROUNDABOUT, the DRIVER MUST give space for large vehicles such as semitrailers, buses, and fire trucks that need more than one lane. — roundabout circulation is out of scope
- C53 (TURN-ROUB-09): WHEN an emergency vehicle is on a ROUNDABOUT approach or exit and the DRIVER is on the approach or exit, the DRIVER MUST pull over for the emergency vehicle. — emergency vehicles at roundabouts, not turning
- C54 (TURN-ROUB-10): WHEN the DRIVER is in the circle of a ROUNDABOUT and an emergency vehicle is present, the DRIVER MUST NOT stop for the emergency vehicle in the circle. — emergency vehicles in roundabout circulation, not turning
- C55 (TURN-ROUB-11): WHEN the DRIVER in the circle of a ROUNDABOUT must yield to an emergency vehicle, the DRIVER MUST clear the circle first and then pull over. — emergency vehicles in roundabout circulation, not turning

## Extra (no gold equivalent) (3)

- C1 (TURN-GEN-01): WHEN the DRIVER is turning at an intersection controlled by signs or signals, the DRIVER MUST obey the signs and signals.
- C24 (TURN-LEFT-07): WHEN a CENTER LANE ONLY SIGN is posted, the DRIVER MAY ONLY use the CENTER LANE for turning left.
- C57 (TURN-USER-02): WHEN at an intersection, the DRIVER SHOULD be on the lookout for CYCLISTS.

## Covered gold rules (33)

- TURN-SIG-03 ← C16
- TURN-SIG-05 ← C19
- TURN-SIG-07 ← C17
- TURN-SIG-08 ← C23
- TURN-SIGN-01 ← C2
- TURN-SIGN-02 ← C22
- TURN-SIGN-03 ← C40
- TURN-SIGN-04 ← C20
- TURN-SIGN-05 ← C21
- TURN-SIGN-06 ← C33
- TURN-SIGN-09 ← C26
- TURN-PROC-01 ← C3, C4
- TURN-PROC-02 ← C5
- TURN-PROC-03 ← C6
- TURN-PROC-05 ← C7
- TURN-PROC-08 ← C9
- TURN-PROC-09 ← C10
- TURN-PROC-10 ← C11
- TURN-IND-01 ← C41
- TURN-IND-03 ← C44
- TURN-IND-05 ← C48
- TURN-RT-01 ← C34
- TURN-RT-02 ← C36
- TURN-RT-03 ← C37
- TURN-LT-03 ← C28
- TURN-LT-04 ← C18
- TURN-LT-05 ← C29
- TURN-LT-06 ← C30
- TURN-LT-07 ← C31
- TURN-LT-08 ← C32
- TURN-USER-04 ← C39
- TURN-USER-08 ← C60
- TURN-USER-09 ← C59

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| MOTORCYCLIST | (no gold equivalent) |
| TURNING POINT | (no gold equivalent) |
| PROPER LANE | (no gold equivalent) |
| ONE WAY SIGN | (no gold equivalent) |
| TWO LEFT-TURN LANES SIGN | (no gold equivalent) |
| NO LEFT TURN SIGN | (no gold equivalent) |
| NO U-TURN SIGN | (no gold equivalent) |
| PROTECTED LEFT TURN SIGNAL | (no gold equivalent) |
| CENTER LANE | SHARED LEFT-TURN LANE |
| CENTER LANE ONLY SIGN | (no gold equivalent) |
| LEFT TURN SIGNAL SIGN | (no gold equivalent) |
| RIGHT LANE MUST TURN RIGHT SIGN | (no gold equivalent) |
| ROUNDABOUT | (no gold equivalent) |
