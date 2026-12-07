# Semantic match: tx_turning_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/tx_turning_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | tx · turning · no-handbook |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 28 covered, 7 partial, 25 missing |
| Extracted rules (44) | 23 match, 0 conflict, 0 duplicate, 7 out of scope, 14 extra |

## Partial gold rules (7)

- **TURN-PROC-05** (condition; conditions and exceptions): C4 applies when "turning point has been reached without having prepared"; gold when unable to reach lane "within one-half block".
  - gold: WHEN preparing to turn AND the DRIVER cannot get into the proper lane within one-half block before the turn, the DRIVER MUST continue straight ahead, and not make the turn.
  - C4 (TURN-PREP-04): WHEN the turning point has been reached without having prepared to turn, the DRIVER MUST continue to a place where the turn can be made safely instead of turning at the last moment.
- **TURN-PROC-06** (condition; conditions and exceptions): C14/C15 require the edge/extreme lane on approach but omit gold's "well in advance of the turn" from a one-way road.
  - gold: WHEN about to turn from a one-way road, the DRIVER MUST move into the lane closest to the turn well in advance of the turn.
  - C14 (TURN-PATH-01): WHEN making a right turn at an INTERSECTION, the DRIVER MUST make both the approach and the turn as closely as practicable to the right-hand curb or edge of the ROADWAY, UNLESS an official traffic-control device directs a different course.
  - C15 (TURN-PATH-02): WHEN approaching an INTERSECTION to turn left, the DRIVER MUST use the extreme left-hand lane lawfully available for travel in the direction of approach, UNLESS an official traffic-control device directs a different course.
- **TURN-PROC-07** (condition; conditions and exceptions): C5 says "slow to a reasonable turning speed" without gold's "at least 100 feet from the corner".
  - gold: WHEN approaching a corner to turn right or left, the DRIVER MUST slow down at least 100 feet from the corner, to a reasonable turning speed before making the turn.
  - C5 (TURN-PREP-05): WHEN preparing to turn, the DRIVER MUST slow to a reasonable turning speed before starting the turn.
- **TURN-RT-01** (action; faithfulness): C14 requires approach "close to the right-hand curb" but omits gold's "signal for a lane change well ahead".
  - gold: WHEN preparing to turn right, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the far right lane.
  - C14 (TURN-PATH-01): WHEN making a right turn at an INTERSECTION, the DRIVER MUST make both the approach and the turn as closely as practicable to the right-hand curb or edge of the ROADWAY, UNLESS an official traffic-control device directs a different course.
- **TURN-LT-01** (action; faithfulness): C15 requires "extreme left-hand lane" but omits gold's "signal for a lane change well ahead of the turning point".
  - gold: WHEN preparing to turn left from a two-way street, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the center lane.
  - C15 (TURN-PATH-02): WHEN approaching an INTERSECTION to turn left, the DRIVER MUST use the extreme left-hand lane lawfully available for travel in the direction of approach, UNLESS an official traffic-control device directs a different course.
- **TURN-LT-03** (condition; conditions and exceptions): C15 keeps the driver's side of center on approach; gold requires staying right of center line "when entering an intersection".
  - gold: WHEN entering an intersection to turn left, the DRIVER MUST stay to the right of the center line.
  - C15 (TURN-PATH-02): WHEN approaching an INTERSECTION to turn left, the DRIVER MUST use the extreme left-hand lane lawfully available for travel in the direction of approach, UNLESS an official traffic-control device directs a different course.
- **TURN-LT-05** (action; faithfulness): C16 requires "a lane lawfully available" in the vehicle's direction but omits gold's lane that will "interfere the least with other traffic".
  - gold: WHEN completing a left turn, the DRIVER SHOULD turn to the right of the center line of the road being entered, into the lane in which the DRIVER will interfere the least with other traffic.
  - C16 (TURN-PATH-03): WHEN making a left turn at an INTERSECTION, the DRIVER MUST turn after entering the INTERSECTION so as to arrive in a lane lawfully available to traffic moving in the vehicle's direction on the ROADWAY being entered and if practicable turn in the portion of the INTERSECTION to the left of its center, UNLESS an official traffic-control device directs a different course.

## Conflicting extracted rules (0)


## Missing gold rules (25)

- TURN-SIG-10: WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown.
- TURN-SIGN-07: WHEN a "Do Not Cross Double White Line" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double white lines.
- TURN-SIGN-09: WHEN intending to turn left from a road with a SHARED LEFT-TURN LANE, the DRIVER SHOULD enter the SHARED LEFT-TURN LANE only at a point where the vehicle will have time to slow down or stop to make a safe left turn.
- TURN-SIGN-10: WHEN approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow, the DRIVER MUST turn left or right and be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary.
- TURN-SIGN-11: WHEN preparing to turn, the DRIVER MUST watch for pavement markings and signs that permit turning right or left from or into two or more traffic lanes or that give other special turning or lane information.
- TURN-SIGN-12: WHEN approaching a T intersection on the street that ends there, the DRIVER MUST stop and YIELD the RIGHT-OF-WAY to vehicles on the through street.
- TURN-PROC-04: WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving.
- TURN-PROC-08: WHEN making a turn, the DRIVER MUST NOT use the brake or clutch.
- TURN-PROC-09: WHEN making a turn, the DRIVER MUST stay in the proper turn lane at all times.
- TURN-PROC-10: WHEN completing a turn, the DRIVER MUST finish the turn in the proper lane.
- TURN-IND-02: WHEN signaling a turn, the DRIVER MUST make sure the signal can be easily seen by others and give it in plenty of time.
- TURN-IND-03: WHEN the turn is complete, the DRIVER MUST turn off the turn signal.
- TURN-IND-04: WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly.
- TURN-IND-05: WHEN exiting a roundabout, the DRIVER MUST make a right turn out of the circle using the turn signal.
- TURN-RT-02: WHEN about to start a right turn, the DRIVER MUST look both ways.
- TURN-LT-02: WHEN about to start a left turn, the DRIVER MUST look in all directions.
- TURN-LT-06: WHEN the DRIVER has completed a left turn, the DRIVER MAY signal and change lanes if necessary.
- TURN-LT-07: WHEN turning left from a one-way street onto a two-way street, the DRIVER SHOULD turn from the left lane into the right lane moving in the same direction.
- TURN-LT-08: WHEN turning left from a two-way street onto a one-way street, the DRIVER MUST enter the one-way street in the lane in which the DRIVER will interfere the least with other traffic.
- TURN-USER-01: WHEN about to turn at an intersection, the DRIVER MUST take a second look for a MOTORCYCLE before turning.
- TURN-USER-02: WHEN making a left turn across lanes of approaching traffic, the DRIVER MUST look carefully in all directions for approaching MOTORCYCLES.
- TURN-USER-03: WHEN a MOTORCYCLE shows a flashing turn signal, the DRIVER MUST wait to be sure the MOTORCYCLE is going to turn before proceeding.
- TURN-USER-04: WHEN preparing to turn right AND a CYCLIST is traveling in the same direction, the DRIVER SHOULD slow down and merge with the bicycle traffic before turning.
- TURN-USER-09: WHEN changing lanes to make a left turn, the CYCLIST SHOULD follow the same path any other vehicle would take traveling in the same direction.
- TURN-COND-01: WHEN approaching a turn while driving in winter, the DRIVER SHOULD take precautions and start slowing down before reaching the turn.

## Duplicates (0)

None.

## Out of scope (7)

- C9 (TURN-SIG-03): WHEN giving a required turn signal, the DRIVER MUST use signal lamps or a lawful hand-and-arm signal. — about choosing hand-and-arm signals, a human technique
- C11 (TURN-SIG-05): WHEN giving a left-turn signal by hand and arm, the DRIVER MUST extend the left hand and arm horizontally to the left. — hand-and-arm signal technique
- C12 (TURN-SIG-06): WHEN giving a right-turn signal by hand and arm, the DRIVER MUST extend the left hand and arm upward from the left side, UNLESS the DRIVER is a CYCLIST signaling with the right hand and arm extended horizontally to the right. — hand-and-arm signal technique
- C30 (TURN-CTRL-05): WHEN approaching an INTERSECTION to turn while facing only a steady red signal, the DRIVER MUST stop at the clearly marked stop line or, if none, before entering the near-side CROSSWALK or, if none, before entering the INTERSECTION, UNLESS directed otherwise by a police officer. — stopping behind a stop line at red, out of scope per notes
- C35 (TURN-YLD-02): WHEN turning onto a highway from an alley, building, private road or driveway, the DRIVER MUST YIELD to vehicles approaching on the highway. — entering a road from a driveway or alley, out of scope per notes
- C36 (TURN-YLD-03): WHEN turning into or emerging from an alley, building, private road or driveway across a sidewalk used by a pedestrian, the DRIVER MUST YIELD to the pedestrian using the sidewalk. — driveway/alley sidewalk yielding, out of scope per notes
- C37 (TURN-YLD-04): WHEN the turning path crosses a CROSSWALK without an operating traffic signal AND a pedestrian crossing there is on the half of the ROADWAY occupied by the vehicle or approaching so closely from the opposite half as to be in danger, the DRIVER MUST stop and YIELD to the pedestrian. — pedestrians' right of way at crosswalks, out of scope per notes

## Extra (no gold equivalent) (14)

- C6 (TURN-PREP-06): WHEN turning from a direct course OR turning to enter a private road or driveway, the DRIVER MUST NOT make the turn, UNLESS the movement can be made safely.
- C8 (TURN-SIG-02): WHEN preparing to slow for a turn, the DRIVER SHOULD give the turn signal before applying the brakes.
- C10 (TURN-SIG-04): WHEN signaling a turn AND the distance from the top of the steering post to the left outside limit of the body, cab or load exceeds 24 inches OR signaling a turn AND the distance from the top of the steering post to the rear limit of the body or load exceeds 14 feet, the DRIVER of a motor vehicle MUST give the signal by signal lamps.
- C13 (TURN-SIG-07): WHEN intending to turn, the CYCLIST MUST signal continuously for at least the last 100 feet of movement before the turn, UNLESS the hand is needed to control the bicycle or operate it.
- C17 (TURN-PATH-04): WHEN turning left from a one-way ROADWAY onto another one-way ROADWAY, the DRIVER MUST make the turn as closely as practicable to the left-hand curb or edge of the ROADWAY, UNLESS an official traffic-control device directs a different course.
- C18 (TURN-PATH-05): WHEN decelerating before a right turn AND driving on the IMPROVED SHOULDER to the right of the main traveled portion is necessary AND that movement can be made safely, the DRIVER MAY use that IMPROVED SHOULDER to decelerate, UNLESS an official traffic-control device prohibits the movement.
- C22 (TURN-LANE-04): WHEN preparing to turn left AND the TWO-WAY LEFT-TURN LANE can be entered safely, the DRIVER MAY move into the TWO-WAY LEFT-TURN LANE to make the turn.
- C23 (TURN-LANE-05): WHEN a left turn into or out of an alley, private road or driveway requires crossing a marked no-passing zone AND the turn can be made safely, the DRIVER MAY cross the no-passing marking for that turn, UNLESS a separate traffic-control device prohibits the turn.
- C29 (TURN-CTRL-04): WHEN approaching a steady yellow turn arrow, the DRIVER MUST stop before entering the INTERSECTION if a safe stop can be made.
- C33 (TURN-CTRL-08): WHEN a steady red arrow controls the intended turn, the DRIVER MUST NOT enter the INTERSECTION to make the movement indicated by the arrow, UNLESS a traffic-control device permits the turn after stopping OR a police officer directs the movement.
- C38 (TURN-YLD-05): WHEN turning at an INTERSECTION AND there is insufficient space on the far side to accommodate the vehicle without obstructing other vehicles or pedestrians, the DRIVER MUST NOT enter the INTERSECTION or a marked CROSSWALK.
- C39 (TURN-YLD-06): WHEN turning from a frontage or service road of a controlled-access highway AND a vehicle entering or about to enter that road from the highway or leaving or about to leave that road for the highway approaches closely enough to be a hazard, the DRIVER MUST YIELD to that vehicle, UNLESS an official traffic-control device directs otherwise.
- C40 (TURN-REV-01): WHEN approaching a curve or the crest of a grade AND the vehicle is not visible to a driver approaching from either direction within 500 feet, the DRIVER MUST NOT make a U-TURN.
- C41 (TURN-REV-02): WHEN intending to make a U-TURN, the DRIVER MUST NOT begin the U-TURN, UNLESS the movement can be made safely and is permitted by the applicable traffic controls.

## Covered gold rules (28)

- TURN-SIG-01 ← C31
- TURN-SIG-02 ← C32
- TURN-SIG-03 ← C31, C32
- TURN-SIG-04 ← C26
- TURN-SIG-05 ← C26, C34
- TURN-SIG-06 ← C28
- TURN-SIG-07 ← C27
- TURN-SIG-08 ← C27
- TURN-SIG-09 ← C27
- TURN-SIG-11 ← C28
- TURN-SIGN-01 ← C25
- TURN-SIGN-02 ← C19
- TURN-SIGN-03 ← C19
- TURN-SIGN-04 ← C20
- TURN-SIGN-05 ← C20
- TURN-SIGN-06 ← C20
- TURN-SIGN-08 ← C21
- TURN-SIGN-13 ← C24
- TURN-PROC-01 ← C1, C4
- TURN-PROC-02 ← C2
- TURN-PROC-03 ← C3
- TURN-IND-01 ← C7
- TURN-RT-03 ← C14
- TURN-LT-04 ← C34
- TURN-USER-05 ← C42
- TURN-USER-06 ← C42
- TURN-USER-07 ← C44
- TURN-USER-08 ← C43

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| INTERSECTION | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| IMPROVED SHOULDER | (no gold equivalent) |
| CROSSWALK | (no gold equivalent) |
| YIELD | YIELD |
| U-TURN | U-TURN |
| TWO-WAY LEFT-TURN LANE | SHARED LEFT-TURN LANE |
