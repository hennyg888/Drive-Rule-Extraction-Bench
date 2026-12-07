# Semantic match: tx_turning_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/tx_turning_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | tx · turning · no-handbook |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 32 covered, 3 partial, 25 missing |
| Extracted rules (46) | 23 match, 0 conflict, 1 duplicate, 11 out of scope, 11 extra |

## Partial gold rules (3)

- **TURN-SIGN-12** (condition; conditions and exceptions): C31 applies only when "the intersection is uncontrolled"; gold applies to any T intersection on "the street that ends there".
  - gold: WHEN approaching a T intersection on the street that ends there, the DRIVER MUST stop and YIELD the RIGHT-OF-WAY to vehicles on the through street.
  - C31 (TURN-YLD-04): WHEN approaching to turn from a street or ROADWAY that terminates at the intersection AND the intersection is uncontrolled, the DRIVER MUST stop and yield to vehicles on the continuing street or ROADWAY that are in the intersection or are approaching closely enough to be a hazard.
- **TURN-LT-05** (action; faithfulness): C6 says leave "in a lane lawfully available"; gold adds the lane "in which the DRIVER will interfere the least with other traffic".
  - gold: WHEN completing a left turn, the DRIVER SHOULD turn to the right of the center line of the road being entered, into the lane in which the DRIVER will interfere the least with other traffic.
  - C6 (TURN-LANE-02): WHEN making a left turn at an intersection, the DRIVER MUST approach in the extreme left-hand lane lawfully available in the direction of travel and turn left after entering the intersection so as to leave it in a lane lawfully available in the direction of travel on the ROADWAY being entered, UNLESS a TRAFFIC CONTROL DEVICE directs a different turning course or lane for the vehicle.
- **TURN-USER-07** (condition; conditions and exceptions): C46 applies when the truck "is signaling or setting up for a wide right turn"; gold applies whenever "there is a possibility" it might turn right.
  - gold: WHEN there is a possibility that a truck ahead might make a right turn, the DRIVER MUST NOT pass the truck on the right.
  - C46 (TURN-PROC-05): WHEN a truck or bus ahead is signaling or setting up for a wide right turn, the DRIVER MUST NOT move into the space between the turning vehicle and the right curb or edge of the ROADWAY.

## Conflicting extracted rules (0)


## Missing gold rules (25)

- TURN-SIG-10: WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown.
- TURN-SIGN-07: WHEN a "Do Not Cross Double White Line" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double white lines.
- TURN-SIGN-09: WHEN intending to turn left from a road with a SHARED LEFT-TURN LANE, the DRIVER SHOULD enter the SHARED LEFT-TURN LANE only at a point where the vehicle will have time to slow down or stop to make a safe left turn.
- TURN-SIGN-10: WHEN approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow, the DRIVER MUST turn left or right and be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary.
- TURN-SIGN-11: WHEN preparing to turn, the DRIVER MUST watch for pavement markings and signs that permit turning right or left from or into two or more traffic lanes or that give other special turning or lane information.
- TURN-PROC-01: WHEN approaching a turning point, the DRIVER MUST decide on the turn before reaching the turning point, and not make a last-minute turn.
- TURN-PROC-02: WHEN preparing to turn AND about to change lanes, the DRIVER MUST look behind and to both sides to see where other vehicles are.
- TURN-PROC-04: WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving.
- TURN-PROC-05: WHEN preparing to turn AND the DRIVER cannot get into the proper lane within one-half block before the turn, the DRIVER MUST continue straight ahead, and not make the turn.
- TURN-PROC-08: WHEN making a turn, the DRIVER MUST NOT use the brake or clutch.
- TURN-PROC-09: WHEN making a turn, the DRIVER MUST stay in the proper turn lane at all times.
- TURN-IND-02: WHEN signaling a turn, the DRIVER MUST make sure the signal can be easily seen by others and give it in plenty of time.
- TURN-IND-03: WHEN the turn is complete, the DRIVER MUST turn off the turn signal.
- TURN-IND-04: WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly.
- TURN-IND-05: WHEN exiting a roundabout, the DRIVER MUST make a right turn out of the circle using the turn signal.
- TURN-LT-03: WHEN entering an intersection to turn left, the DRIVER MUST stay to the right of the center line.
- TURN-LT-06: WHEN the DRIVER has completed a left turn, the DRIVER MAY signal and change lanes if necessary.
- TURN-LT-08: WHEN turning left from a two-way street onto a one-way street, the DRIVER MUST enter the one-way street in the lane in which the DRIVER will interfere the least with other traffic.
- TURN-USER-01: WHEN about to turn at an intersection, the DRIVER MUST take a second look for a MOTORCYCLE before turning.
- TURN-USER-02: WHEN making a left turn across lanes of approaching traffic, the DRIVER MUST look carefully in all directions for approaching MOTORCYCLES.
- TURN-USER-03: WHEN a MOTORCYCLE shows a flashing turn signal, the DRIVER MUST wait to be sure the MOTORCYCLE is going to turn before proceeding.
- TURN-USER-04: WHEN preparing to turn right AND a CYCLIST is traveling in the same direction, the DRIVER SHOULD slow down and merge with the bicycle traffic before turning.
- TURN-USER-06: WHEN turning left, the DRIVER MUST look out for oncoming CYCLISTS.
- TURN-USER-09: WHEN changing lanes to make a left turn, the CYCLIST SHOULD follow the same path any other vehicle would take traveling in the same direction.
- TURN-COND-01: WHEN approaching a turn while driving in winter, the DRIVER SHOULD take precautions and start slowing down before reaching the turn.

## Duplicates (1)

- C13 (TURN-SIGN-01): WHEN intending to turn the vehicle, the DRIVER MUST give an authorized turn signal indicating the intended turn. — general signal duty repeated more fully by C14

## Out of scope (11)

- C12 (TURN-LANE-08): WHEN driving around a rotary traffic island, the DRIVER MUST drive only to the right of the island. — roundabout circulation, out of scope per scope notes
- C15 (TURN-SIGN-03): WHEN giving a required turn signal, the DRIVER MUST signal by hand and arm or by lighting approved signal lamps, UNLESS the vehicle is required to use approved signal lamps. — concerns hand-and-arm signal technique
- C17 (TURN-SIGN-05): WHEN signaling a left turn by hand and arm, the DRIVER MUST extend the hand and arm horizontally from the left side of the vehicle. — hand-and-arm signal
- C18 (TURN-SIGN-06): WHEN signaling a right turn by hand and arm, the DRIVER MUST extend the hand and arm upward from the left side of the vehicle, UNLESS the DRIVER is a CYCLIST using the permitted horizontal right-arm signal. — hand-and-arm signal
- C19 (TURN-SIGN-07): WHEN signaling a right turn by hand and arm, the CYCLIST MAY extend the right hand and arm horizontally. — hand-and-arm signal
- C23 (TURN-LITE-04): WHEN approaching an intersection to turn AND facing only a steady red signal, the DRIVER MUST stop at the clearly marked stop line or, if none, before entering the near CROSSWALK or, if neither exists, before entering the intersection, UNLESS a traffic or police officer directs otherwise. — stopping behind a stop line, out of scope per scope notes
- C29 (TURN-YLD-02): WHEN approaching an intersection to turn AND a stop sign applies to the approach, the DRIVER MUST stop at the marked stop line or, if none, before the near CROSSWALK or, if neither exists, at the nearest point before entering the intersecting ROADWAY from which approaching traffic can be seen and then yield to traffic in or approaching the intersection closely enough to be a hazard, UNLESS a traffic or police officer directs otherwise. — stop-sign stop line rule applies whatever the driver is heading for
- C35 (TURN-YLD-08): WHEN turning onto a highway from an alley, private road, or driveway AND a vehicle is approaching on the highway, the DRIVER MUST yield the right-of-way to the approaching vehicle. — entering a road from a driveway or alley, out of scope
- C36 (TURN-USER-01): WHEN turning across a CROSSWALK with no traffic-control signal in place or in operation AND a pedestrian crossing there is on the vehicle's half of the ROADWAY or is approaching from the opposite half so closely as to be in danger, the DRIVER MUST stop and yield the right-of-way to the pedestrian. — pedestrians' right of way at crosswalks, out of scope
- C37 (TURN-USER-02): WHEN turning into or out of a driveway, alley, or other access across a sidewalk AND a pedestrian is on the sidewalk in the vehicle's path, the DRIVER MUST yield the right-of-way to the pedestrian. — driveway/sidewalk pedestrian yielding, out of scope
- C38 (TURN-USER-03): WHEN emerging from an alley, driveway, or building in a business or residence district to make a turn across a sidewalk or sidewalk area, the DRIVER MUST stop before moving onto the sidewalk or sidewalk area and yield to pedestrians to avoid collision. — emerging from alley or driveway, out of scope

## Extra (no gold equivalent) (11)

- C1 (TURN-GEN-01): WHEN turning into a private road or driveway OR otherwise turning from a direct course, the DRIVER MUST NOT make the turn, UNLESS the movement can be made safely.
- C10 (TURN-LANE-06): WHEN preparing for a left turn on a ROADWAY divided into three lanes for two-way traffic AND the center lane is available for the movement, the DRIVER MAY use the center lane to prepare for the left turn.
- C11 (TURN-LANE-07): WHEN making a left turn into or out of an alley, private road, or driveway AND the movement can be made safely AND no separate device or physical divider prohibits it, the DRIVER MAY cross a pavement marking designating a no-passing zone to make the turn.
- C16 (TURN-SIGN-04): WHEN a turn signal is required AND either the distance from the center of the top of the steering post to the left outside limit of the body, cab, or load exceeds 24 inches or the distance from that point to the rear limit of the body or load exceeds 14 feet, the DRIVER of a motor vehicle MUST give the signal using approved signal lamps.
- C26 (TURN-LITE-07): WHEN approaching an intersection to turn AND facing an applicable flashing red signal, the DRIVER MUST stop as for a stop sign and proceed with the turn only under the right-of-way rules that apply after a stop, UNLESS a traffic or police officer directs otherwise.
- C27 (TURN-LITE-08): WHEN approaching an intersection to turn AND the traffic-control signal is present but displays no indication in any signal head, the DRIVER MUST stop and yield before making the turn and proceed only when the intersection can be entered safely without interference or collision, UNLESS a traffic or police officer directs otherwise.
- C30 (TURN-YLD-03): WHEN approaching to turn AND a yield sign applies to the approach, the DRIVER MUST slow to a speed reasonable for the existing conditions or stop if necessary and yield to traffic in or approaching the intersection closely enough to be a hazard, UNLESS a traffic or police officer directs otherwise.
- C32 (TURN-YLD-05): WHEN approaching to turn from an unpaved street or ROADWAY onto a paved street or ROADWAY, the DRIVER MUST stop and yield to vehicles on the paved street or ROADWAY that are in the intersection or are approaching closely enough to be a hazard.
- C33 (TURN-YLD-06): WHEN approaching to turn from a single-lane or two-lane street or ROADWAY onto a divided street or ROADWAY or one with three or more marked traffic lanes, the DRIVER MUST stop and yield to vehicles on the intersecting street or ROADWAY that are in the intersection or are approaching closely enough to be a hazard.
- C34 (TURN-YLD-07): WHEN approaching to turn at an uncontrolled intersection AND a vehicle from the right has entered or is approaching closely enough to be a hazard, the DRIVER MUST stop and yield to the vehicle from the right, UNLESS a more specific intersection priority rule applies because of the road surface, lane configuration, or a terminating road.
- C41 (TURN-REV-01): WHEN approaching a curve or the crest of a grade AND the vehicle is not visible to a driver approaching from either direction within 500 feet, the DRIVER MUST NOT make a U-TURN.

## Covered gold rules (32)

- TURN-SIG-01 ← C24
- TURN-SIG-02 ← C25
- TURN-SIG-03 ← C24, C25
- TURN-SIG-04 ← C20
- TURN-SIG-05 ← C28
- TURN-SIG-06 ← C22
- TURN-SIG-07 ← C21
- TURN-SIG-08 ← C21
- TURN-SIG-09 ← C21
- TURN-SIG-11 ← C22
- TURN-SIGN-01 ← C3
- TURN-SIGN-02 ← C2
- TURN-SIGN-03 ← C2
- TURN-SIGN-04 ← C8
- TURN-SIGN-05 ← C7
- TURN-SIGN-06 ← C8
- TURN-SIGN-08 ← C9
- TURN-SIGN-13 ← C4
- TURN-PROC-03 ← C42
- TURN-PROC-06 ← C5, C6
- TURN-PROC-07 ← C43
- TURN-PROC-10 ← C5, C6
- TURN-IND-01 ← C14
- TURN-RT-01 ← C42, C5
- TURN-RT-02 ← C44
- TURN-RT-03 ← C5, C45
- TURN-LT-01 ← C42, C6
- TURN-LT-02 ← C44
- TURN-LT-04 ← C28
- TURN-LT-07 ← C6
- TURN-USER-05 ← C39
- TURN-USER-08 ← C40

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| U-TURN | U-TURN |
| ROADWAY | (no gold equivalent) |
| CROSSWALK | (no gold equivalent) |
| TRAFFIC CONTROL DEVICE | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | SHARED LEFT-TURN LANE |
