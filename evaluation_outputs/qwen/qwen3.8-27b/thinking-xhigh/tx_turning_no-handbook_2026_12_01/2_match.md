# Semantic match: tx_turning_no-handbook_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/tx_turning_no-handbook_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | tx · turning · no-handbook |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 9 covered, 4 partial, 47 missing |
| Extracted rules (34) | 10 match, 2 conflict, 0 duplicate, 6 out of scope, 16 extra |

## Partial gold rules (4)

- **TURN-SIG-03** (condition; conditions and exceptions): C12 requires yielding only when turning "right" on red; gold applies to any "turning on a steady red light".
  - gold: WHEN turning on a steady red light, the DRIVER MUST YIELD the RIGHT-OF-WAY to all PEDESTRIANS and other traffic lawfully using the intersection.
  - C12 (TURN-TRS-02): WHEN the DRIVER is facing a SOLID RED SIGNAL at an INTERSECTION and intends to make a RIGHT TURN, the DRIVER MAY turn right after stopping and yielding the right of way to vehicles and pedestrians, UNLESS a sign prohibits the RIGHT TURN OR the INTERSECTION is at a HIGHWAY-RAIL GRADE CROSSING.
- **TURN-SIG-07** (condition; conditions and exceptions): C15 yields only to those "lawfully in the CROSSWALK"; gold requires yielding to "other vehicles and PEDESTRIANS" generally.
  - gold: WHEN a green arrow is displayed at the same time as a red light AND the DRIVER has given the RIGHT-OF-WAY to other vehicles and PEDESTRIANS, the DRIVER MAY proceed carefully in the direction of the arrow.
  - C15 (TURN-TRS-05): WHEN the DRIVER is facing a GREEN ARROW and intends to make a turn in the direction of the GREEN ARROW, the DRIVER MAY turn in the direction of the GREEN ARROW after yielding the right of way to vehicles and pedestrians lawfully in the CROSSWALK.
- **TURN-SIGN-04** (condition; conditions and exceptions): C26 applies whenever "a sign says left turn only"; gold limits it to the driver "in the left lane" under a two-lane sign.
  - gold: WHEN a sign shows two lanes permitted to turn left, a left arrow marked "Only" over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the left lane, the DRIVER MUST turn left.
  - C26 (TURN-STN-08): WHEN a sign says left turn only, the DRIVER MUST make a LEFT TURN.
- **TURN-SIGN-06** (condition; conditions and exceptions): C25 applies whenever "a sign says right turn only"; gold limits it to "driving in the right lane" where the sign is posted.
  - gold: WHEN driving in the right lane where a "Right Lane Must Turn Right" sign is posted, the DRIVER MUST turn right at the next intersection, UNLESS the sign indicates a different turning point.
  - C25 (TURN-STN-07): WHEN a sign says right turn only, the DRIVER MUST make a RIGHT TURN.

## Conflicting extracted rules (2)

- **C2 (TURN-GEN-02): WHEN the DRIVER is making a LEFT TURN, the DRIVER MUST keep to the left of the center of the roadway until the LEFT TURN is completed and make the turn into the lane lawfully designated for the direction of travel.** (action; faithfulness): C2 says "keep to the left of the center of the roadway"; gold says "stay to the right of the center line".
  - gold TURN-LT-03: WHEN entering an intersection to turn left, the DRIVER MUST stay to the right of the center line.
- **C13 (TURN-TRS-03): WHEN the DRIVER is facing a SOLID RED SIGNAL at an INTERSECTION or in a BUSINESS DISTRICT or RESIDENTIAL DISTRICT and intends to make a LEFT TURN, the DRIVER MUST NOT turn left, UNLESS a sign permits the LEFT TURN.** (action; faithfulness): C13 says "MUST NOT turn left, UNLESS a sign permits"; gold says left on red one-way to one-way "MAY turn left".
  - gold TURN-SIG-02: WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection AND both the street being left and the street being entered are one-way, the DRIVER MAY turn left, UNLESS turning is prohibited by law.

## Missing gold rules (47)

- TURN-SIG-02: WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection AND both the street being left and the street being entered are one-way, the DRIVER MAY turn left, UNLESS turning is prohibited by law.
- TURN-SIG-04: WHEN facing a steady green light AND it is safe to do so, the DRIVER MAY turn, UNLESS another sign or signal prohibits the turn.
- TURN-SIG-09: WHEN making a PROTECTED LEFT TURN, the DRIVER SHOULD use caution.
- TURN-SIG-10: WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown.
- TURN-SIG-11: WHEN facing a flashing yellow arrow, the DRIVER MAY turn left.
- TURN-SIGN-01: WHEN turning at an intersection where a one-way sign is posted, the DRIVER MUST turn only in the direction indicated by the arrow on the sign.
- TURN-SIGN-05: WHEN a sign shows two lanes permitted to turn left, a left arrow marked "Only" over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the next lane, the DRIVER MAY either turn left or go straight.
- TURN-SIGN-07: WHEN a "Do Not Cross Double White Line" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double white lines.
- TURN-SIGN-08: WHEN a road has a SHARED LEFT-TURN LANE, the DRIVER MUST NOT use the SHARED LEFT-TURN LANE for passing or as a through-traffic lane.
- TURN-SIGN-09: WHEN intending to turn left from a road with a SHARED LEFT-TURN LANE, the DRIVER SHOULD enter the SHARED LEFT-TURN LANE only at a point where the vehicle will have time to slow down or stop to make a safe left turn.
- TURN-SIGN-10: WHEN approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow, the DRIVER MUST turn left or right and be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary.
- TURN-SIGN-11: WHEN preparing to turn, the DRIVER MUST watch for pavement markings and signs that permit turning right or left from or into two or more traffic lanes or that give other special turning or lane information.
- TURN-SIGN-12: WHEN approaching a T intersection on the street that ends there, the DRIVER MUST stop and YIELD the RIGHT-OF-WAY to vehicles on the through street.
- TURN-SIGN-13: WHEN a "Crossover" sign marks a place on a divided highway, the DRIVER MAY cross over to the other side of the divided highway there.
- TURN-PROC-01: WHEN approaching a turning point, the DRIVER MUST decide on the turn before reaching the turning point, and not make a last-minute turn.
- TURN-PROC-02: WHEN preparing to turn AND about to change lanes, the DRIVER MUST look behind and to both sides to see where other vehicles are.
- TURN-PROC-03: WHEN preparing to turn, the DRIVER MUST move into the proper lane as soon as possible.
- TURN-PROC-04: WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving.
- TURN-PROC-05: WHEN preparing to turn AND the DRIVER cannot get into the proper lane within one-half block before the turn, the DRIVER MUST continue straight ahead, and not make the turn.
- TURN-PROC-06: WHEN about to turn from a one-way road, the DRIVER MUST move into the lane closest to the turn well in advance of the turn.
- TURN-PROC-07: WHEN approaching a corner to turn right or left, the DRIVER MUST slow down at least 100 feet from the corner, to a reasonable turning speed before making the turn.
- TURN-PROC-08: WHEN making a turn, the DRIVER MUST NOT use the brake or clutch.
- TURN-PROC-09: WHEN making a turn, the DRIVER MUST stay in the proper turn lane at all times.
- TURN-PROC-10: WHEN completing a turn, the DRIVER MUST finish the turn in the proper lane.
- TURN-IND-02: WHEN signaling a turn, the DRIVER MUST make sure the signal can be easily seen by others and give it in plenty of time.
- TURN-IND-03: WHEN the turn is complete, the DRIVER MUST turn off the turn signal.
- TURN-IND-04: WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly.
- TURN-IND-05: WHEN exiting a roundabout, the DRIVER MUST make a right turn out of the circle using the turn signal.
- TURN-RT-01: WHEN preparing to turn right, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the far right lane.
- TURN-RT-02: WHEN about to start a right turn, the DRIVER MUST look both ways.
- TURN-LT-01: WHEN preparing to turn left from a two-way street, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the center lane.
- TURN-LT-02: WHEN about to start a left turn, the DRIVER MUST look in all directions.
- TURN-LT-03: WHEN entering an intersection to turn left, the DRIVER MUST stay to the right of the center line.
- TURN-LT-05: WHEN completing a left turn, the DRIVER SHOULD turn to the right of the center line of the road being entered, into the lane in which the DRIVER will interfere the least with other traffic.
- TURN-LT-06: WHEN the DRIVER has completed a left turn, the DRIVER MAY signal and change lanes if necessary.
- TURN-LT-07: WHEN turning left from a one-way street onto a two-way street, the DRIVER SHOULD turn from the left lane into the right lane moving in the same direction.
- TURN-LT-08: WHEN turning left from a two-way street onto a one-way street, the DRIVER MUST enter the one-way street in the lane in which the DRIVER will interfere the least with other traffic.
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

## Out of scope (6)

- C7 (TURN-GEN-07): WHEN two vehicles arrive at an INTERSECTION at approximately the same time AND the right of way is not controlled by a traffic control device AND the DRIVER's vehicle is on the left of the other vehicle, the DRIVER MUST yield the right of way to the other vehicle. — general intersection right-of-way, not specific to turning
- C11 (TURN-TRS-01): WHEN the DRIVER is facing a SOLID RED SIGNAL, the DRIVER MUST stop at the STOP LINE or before entering the CROSSWALK if there is no STOP LINE or at the point nearest the INTERSECTION where the DRIVER has a view of through traffic if there is no CROSSWALK. — stopping behind a stop line at red applies regardless of turning
- C18 (TURN-TRS-08): WHEN the DRIVER is facing a FLASHING RED SIGNAL and intends to make a turn, the DRIVER MUST stop at the STOP LINE or before entering the CROSSWALK or before entering the INTERSECTION if there is no STOP LINE or CROSSWALK and yield the right of way to vehicles and pedestrians lawfully in the INTERSECTION or approaching the INTERSECTION closely before making the turn. — stopping at flashing red applies whatever the driver is heading for
- C19 (TURN-STN-01): WHEN the DRIVER is facing a STOP SIGN and intends to make a turn, the DRIVER MUST stop at the STOP LINE or before entering the CROSSWALK or before entering the INTERSECTION if there is no STOP LINE or CROSSWALK and yield the right of way to vehicles and pedestrians lawfully in the INTERSECTION or approaching the INTERSECTION closely before making the turn. — stopping at stop sign applies whatever the driver is heading for
- C20 (TURN-STN-02): WHEN the DRIVER is facing a YIELD SIGN and intends to make a turn, the DRIVER MUST slow down and if necessary stop and yield the right of way to vehicles and pedestrians lawfully in the INTERSECTION or approaching the INTERSECTION closely and make the turn only when it can be done safely. — yield sign duty applies whatever the driver is heading for
- C27 (TURN-PED-01): WHEN the DRIVER is making a turn and a pedestrian is lawfully in a CROSSWALK or entering the CROSSWALK into which the DRIVER is turning, the DRIVER MUST yield the right of way to the pedestrian. — pedestrians' right of way at crosswalks is out of scope per scope notes

## Extra (no gold equivalent) (16)

- C4 (TURN-GEN-04): WHEN the DRIVER is making a RIGHT TURN, the DRIVER MUST yield the right of way to all vehicles and pedestrians lawfully in the lane of the roadway into which the DRIVER is turning and to vehicles and pedestrians lawfully in the INTERSECTION.
- C5 (TURN-GEN-05): WHEN the DRIVER is making a turn, the DRIVER MUST NOT interfere with the movement of other vehicles or pedestrians lawfully using the roadway.
- C6 (TURN-GEN-06): WHEN the DRIVER is making a turn at an INTERSECTION, the DRIVER MUST NOT enter the INTERSECTION, UNLESS there is enough space beyond the INTERSECTION to clear it without blocking vehicles or pedestrians.
- C8 (TURN-GEN-08): WHEN the DRIVER is making a turn into a private road or driveway or alley, the DRIVER MUST yield the right of way to vehicles and pedestrians lawfully in the private road or driveway or alley or approaching the private road or driveway or alley.
- C9 (TURN-POS-01): WHEN the DRIVER is in a TURN LANE marked with TURN ARROWS, the DRIVER MUST proceed only in a direction indicated by a TURN ARROW in that TURN LANE.
- C14 (TURN-TRS-04): WHEN the DRIVER is facing a RED ARROW, the DRIVER MUST NOT turn in the direction of the RED ARROW.
- C17 (TURN-TRS-07): WHEN the DRIVER is facing a SOLID RED SIGNAL at a HIGHWAY-RAIL GRADE CROSSING, the DRIVER MUST NOT turn.
- C22 (TURN-STN-04): WHEN a sign prohibits a RIGHT TURN, the DRIVER MUST NOT make a RIGHT TURN.
- C24 (TURN-STN-06): WHEN a sign prohibits turning on a red signal, the DRIVER MUST NOT turn on a SOLID RED SIGNAL.
- C28 (TURN-PED-02): WHEN the DRIVER is making a turn and a cyclist is lawfully in the lane into which the DRIVER is turning or in a CROSSWALK, the DRIVER MUST yield the right of way to the cyclist.
- C29 (TURN-UTR-01): WHEN the DRIVER intends to make a U-TURN, the DRIVER MUST NOT make a U-TURN in a BUSINESS DISTRICT or RESIDENTIAL DISTRICT or on an interstate highway, UNLESS a sign permits the U-TURN.
- C30 (TURN-UTR-02): WHEN the DRIVER intends to make a U-TURN on a curve or hill or where visibility is less than 500 feet, the DRIVER MUST NOT make a U-TURN.
- C31 (TURN-UTR-03): WHEN the DRIVER is making a U-TURN, the DRIVER MUST yield the right of way to all vehicles and pedestrians lawfully in the INTERSECTION or approaching the INTERSECTION and to vehicles and pedestrians lawfully in the lane into which the DRIVER is turning.
- C32 (TURN-UTR-04): WHEN the DRIVER intends to make a U-TURN at a HIGHWAY-RAIL GRADE CROSSING, the DRIVER MUST NOT make a U-TURN.
- C33 (TURN-UTR-05): WHEN the DRIVER intends to make a U-TURN within 100 feet of a bridge or viaduct or tunnel or INTERSECTION, the DRIVER MUST NOT make a U-TURN, UNLESS a sign permits the U-TURN.
- C34 (TURN-RRD-01): WHEN the DRIVER is making a turn at a HIGHWAY-RAIL GRADE CROSSING, the DRIVER MUST NOT enter the HIGHWAY-RAIL GRADE CROSSING, UNLESS the vehicle can clear the HIGHWAY-RAIL GRADE CROSSING without stopping on the railroad tracks.

## Covered gold rules (9)

- TURN-SIG-01 ← C12
- TURN-SIG-05 ← C3, C16
- TURN-SIG-06 ← C3
- TURN-SIG-08 ← C15
- TURN-SIGN-02 ← C21
- TURN-SIGN-03 ← C23
- TURN-IND-01 ← C10
- TURN-RT-03 ← C1
- TURN-LT-04 ← C3

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| LEFT TURN | (no gold equivalent) |
| RIGHT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | (no gold equivalent) |
| STOP LINE | (no gold equivalent) |
| SOLID RED SIGNAL | (no gold equivalent) |
| RED ARROW | (no gold equivalent) |
| GREEN ARROW | (no gold equivalent) |
| FLASHING RED SIGNAL | (no gold equivalent) |
| STOP SIGN | (no gold equivalent) |
| YIELD SIGN | (no gold equivalent) |
| TURN LANE | (no gold equivalent) |
| TURN ARROW | (no gold equivalent) |
| BUSINESS DISTRICT | (no gold equivalent) |
| RESIDENTIAL DISTRICT | (no gold equivalent) |
| HIGHWAY-RAIL GRADE CROSSING | (no gold equivalent) |
