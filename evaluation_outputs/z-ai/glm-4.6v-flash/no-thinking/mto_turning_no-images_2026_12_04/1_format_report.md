# Format check: mto_turning_no-images_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/mto_turning_no-images_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | mto · turning · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 14 · 7 |
| **Format validity** | **0 of 14 rules without a format error (0.0%)** |
| Errors | 52 (48 in rules, 4 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 14 | 14 | **fail** |
| 4. Ids | ids and numbering | 32 | 14 | **fail** |
| 5. Force/modal | the force allows the modal | 2 | 2 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 4 | 3 | **fail** |

## 3. Statement: statement is the fields filled into the grammar (14)

- **TURN-RIGHT-01 (rule 1)**: «before,» → «before the turn,»; added «the way is»; «right,» → «right and»; … (8 more)
  - fields: `WHEN making a right turn, the DRIVER MUST begin and end the turn close to the right side of the road, signal well before, move into the right-hand lane when clear, look ahead, left, right, left again, check right rear blind spot, let cyclists/mopeds go through intersection before turning, complete turn into right-hand lane of entering road..`
  - statement: `WHEN making a right turn, the DRIVER MUST begin and end the turn close to the right side of the road, signal well before the turn, move into the right-hand lane when the way is clear, look ahead, left, right and left again before starting to turn, check the right rear blind spot, let cyclists, limited-speed motorcycles, or moped riders go through the intersection before turning, and complete the turn into the right-hand lane of the road being entered.`
- **TURN-RIGHT-02 (rule 2)**: dropped «first come to a complete stop, wait until the way is clear,»; «turn,» → «turn after first coming to a complete stop and waiting until the way is clear,»; «prohibits right turn on red light.» → «tells you not to.»
  - fields: `WHEN facing a red light, first come to a complete stop, wait until the way is clear, the DRIVER MAY ONLY make a right turn, UNLESS a sign prohibits right turn on red light.`
  - statement: `WHEN facing a red light, the DRIVER MAY ONLY make a right turn after first coming to a complete stop and waiting until the way is clear, UNLESS a sign tells you not to.`
- **TURN-LEFT-01 (rule 3)**: added «the turn»; «lane,» → «lane in the direction of travel,»; «before,» → «before the turn,»; … (10 more)
  - fields: `WHEN making a left turn, the DRIVER MUST begin and end in the far left lane, signal well before, look ahead, behind, left, right, left again, check blind spots, make turn when way is clear, do not turn left until can complete turn, wait for oncoming traffic/pedestrians, do not pull up beside left-turning vehicle to turn simultaneously, wait for smaller vehicle to move right before passing..`
  - statement: `WHEN making a left turn, the DRIVER MUST begin and end the turn in the far left lane in the direction of travel, signal well before the turn, look ahead, behind, left, right and left again, check blind spots, make the turn when the way is clear, not turn the steering wheel left until can complete the turn, wait for oncoming traffic and pedestrians to clear, and not pull up beside a left-turning vehicle to make the turn at the same time.`
- **TURN-LEFT-02 (rule 4)**: dropped «first come to a complete stop, wait until the way is clear,»; «turn,» → «turn on a red light after first coming to a complete stop and waiting until the way is clear,»; «prohibits left turn on red light.» → «tells you not to.»
  - fields: `WHEN moving from a one-way road to another one-way road, first come to a complete stop, wait until the way is clear, the DRIVER MAY ONLY make a left turn, UNLESS a sign prohibits left turn on red light.`
  - statement: `WHEN moving from a one-way road to another one-way road, the DRIVER MAY ONLY make a left turn on a red light after first coming to a complete stop and waiting until the way is clear, UNLESS a sign tells you not to.`
- **TURN-LEFT-03 (rule 5)**: added «the»; «lane,» → «lane and»
  - fields: `WHEN at an intersection with left-turn lanes marked on pavement, the DRIVER MUST make the turn from the marked lane, keep this lane position as you turn onto the other road.`
  - statement: `WHEN at an intersection with left-turn lanes marked on the pavement, the DRIVER MUST make the turn from the marked lane and keep this lane position as you turn onto the other road.`
- **TURN-LEFT-04 (rule 6)**: added «the»; added «a»; «road/driveway,» → «the road or driveway where you want to turn,»; … (5 more)
  - fields: `WHEN using a two-way left-turn lane, the DRIVER MUST signal and move into the centre lane shortly before turn, slow down, move forward to spot opposite road/driveway, make turn when way is clear, do not use for passing, vehicles from opposite direction also use this lane..`
  - statement: `WHEN using a two-way left-turn lane, the DRIVER MUST signal and move into the centre lane shortly before the turn, slow down, move forward to a spot opposite the road or driveway where you want to turn, make the turn when the way is clear, and not use this lane for passing.`
- **TURN-ROUNDABOUT-01 (rule 7)**: added «the»; added «the»; «left/right/straight,» → «left or straight,»; … (15 more)
  - fields: `WHEN approaching or entering a roundabout, the DRIVER MUST choose lane based on exit (left lane for left/right/straight, right lane for right/straight), slow down, watch for pedestrians at yield line, do visual checks, look left for traffic in roundabout, adjust speed/stop at yield sign if needed, enter when safe gap exists, travel counter-clockwise, do not stop except to avoid collision, do not change lanes, if missing exit continue around..`
  - statement: `WHEN approaching or entering a roundabout, the DRIVER MUST choose the lane based on the exit (left lane for left or straight, right lane for right or straight), slow down, watch for pedestrians at the yield line, do visual checks of all vehicles in the roundabout, look left for traffic in the roundabout, adjust speed or stop at the yield sign if necessary, enter when there is a safe gap in the traffic flow, travel counter-clockwise, keep moving except to avoid a collision, not change lanes while in the roundabout, and if missing an exit continue around until reaching it again.`
- **TURN-ROUNDABOUT-02 (rule 8)**: «exit,» → «exit and»; added «the»; added «the»; … (9 more)
  - fields: `WHEN exiting a roundabout, the DRIVER MUST signal intent to exit, watch for pedestrians, stay to left if entered from left lane, stay to right if entered from right lane, maintain position relative to other vehicles, signal intent to exit once passed the exit before desired, watch out for vehicles continuing on left lane if exiting from left lane..`
  - statement: `WHEN exiting a roundabout, the DRIVER MUST signal intent to exit and watch for pedestrians, stay to the left if entered from the left lane or to the right if entered from the right lane, maintain position relative to other vehicles, signal intent to exit once passed the exit before the desired one, and watch out for vehicles continuing to circulate on the left if exiting from the left lane.`
- **TURN-ROUNDABOUT-03 (rule 9)**: «(trucks/buses),» → «and»; added «the»; «roundabout, give them plenty of room..» → «the roundabout.»
  - fields: `WHEN allowing extra room for large vehicles in a roundabout, the DRIVER SHOULD give extra room alongside large vehicles (trucks/buses), allow them to swing wide on approach or within roundabout, give them plenty of room..`
  - statement: `WHEN allowing extra room for large vehicles in a roundabout, the DRIVER SHOULD give extra room alongside large vehicles and allow them to swing wide on the approach or within the roundabout.`
- **TURN-ROUNDABOUT-04 (rule 10)**: added «the»; «exit,» → «exit and»; added «the»; … (4 more)
  - fields: `WHEN in a roundabout when an emergency vehicle approaches, the DRIVER MUST exit at intended exit, proceed beyond traffic island before pulling over, if not yet entered, pull over to right if possible and wait until emergency vehicle has passed..`
  - statement: `WHEN in a roundabout when an emergency vehicle approaches, the DRIVER MUST exit at the intended exit and proceed beyond the traffic island before pulling over, or if not yet entered, pull over to the right if possible and wait until the emergency vehicle has passed.`
- **TURN-ROUNDABOUT-05 (rule 11)**: «manoeuvre,» → «manoeuvre and»; added «the»; added «the»; … (2 more)
  - fields: `WHEN driving a large vehicle in a roundabout, the DRIVER SHOULD give large vehicles plenty of room to manoeuvre, may need to use full width of roadway including apron if provided, give them room to occupy both lanes before entering..`
  - statement: `WHEN driving a large vehicle in a roundabout, the DRIVER SHOULD give large vehicles plenty of room to manoeuvre and may need to use the full width of the roadway including the apron if provided.`
- **BACKUP-01 (rule 12)**: added «the»; added «the»; added «selector»; … (22 more)
  - fields: `WHEN backing up (reversing) the vehicle, the DRIVER MUST check that the way is clear behind, hold steering wheel firmly, put gear in reverse, turn sideways in seat to look over shoulder in direction of movement, if reversing straight back/right, turn body/head to right and look over right shoulder, if reversing left, turn body/head to left and look over left shoulder, always check opposite shoulder, if turning as you reverse, check that front end does not hit anything, do not wear seatbelt while backing up if needed to see, but buckle up again before moving forward, illegal to drive in reverse on divided road >80 km/h except to help someone in trouble..`
  - statement: `WHEN backing up (reversing) the vehicle, the DRIVER MUST check that the way is clear behind, hold the steering wheel firmly, put the gear selector in reverse, turn sideways in the seat to look over the shoulder in the direction of movement, if reversing straight back or to the right, turn the body and head to the right and look back over the right shoulder, if reversing to the left, turn the body and head to the left and look over the left shoulder, always check the opposite shoulder, if turning as you reverse, check that the front end of the vehicle does not hit anything, not wear a seatbelt while backing up if needed to see properly but buckle up again before moving forward, and not drive in reverse on a divided road with a speed limit of more than 80 km/h except to help someone in trouble.`
- **U-TURN-01 (rule 13)**: «for» → «that there is»; added «a»; «illegal to» → «not»; … (18 more)
  - fields: `WHEN making a U-turn, the DRIVER MUST check for no sign prohibiting U-turn, ensure good visibility in both directions (at least 150 metres), illegal to make U-turn on curve, near railway crossing/hilltop/bridge/tunnel blocking view, illegal to make U-turn on curve in road, near railway crossing or hilltop, or near bridge/tunnel blocking view, illegal to make U-turn unless can see at least 150 metres in both directions, signal right turn, check mirror/over shoulder, pull over to right side, stop, signal left turn, when traffic clear in both directions, move forward and turn quickly sharply into opposite lane, check for traffic as you turn..`
  - statement: `WHEN making a U-turn, the DRIVER MUST check that there is no sign prohibiting a U-turn, ensure good visibility in both directions (at least 150 metres), not make a U-turn on a curve in the road, near a railway crossing or hilltop, or near a bridge or tunnel that blocks the view, and not make a U-turn unless they can see at least 150 metres in both directions, signal a right turn, check the mirror and over the shoulder, pull over to the right side of the road, stop, signal a left turn, when traffic is clear in both directions, move forward and turn quickly and sharply into the opposite lane, and check for traffic as they turn.`
- **THREE-POINT-TURN-01 (rule 14)**: added «a»; added «the»; added «is»; … (17 more)
  - fields: `WHEN making a three-point turn on a narrow road, the DRIVER MUST signal left turn, when way clear in both directions, move forward turning steering wheel sharply left towards far side curb, stop when reached left side of road, shift to reverse, signal right turn, after checking way clear, turn steering wheel sharply right while backing up slowly to other side of road, stop, shift to forward gear, check traffic, when way clear, drive forward..`
  - statement: `WHEN making a three-point turn on a narrow road, the DRIVER MUST signal a left turn, when the way is clear in both directions, move forward, turning the steering wheel sharply left towards the curb on the far side of the road, stop when reached the left side of the road, shift the vehicle into reverse, signal a right turn, after checking that the way is still clear, turn the steering wheel sharply to the right while backing up slowly to the other side of the road, stop, shift to forward gear, check traffic, when the way is clear, drive forward.`

## 4. Ids: ids and numbering (32)

- **TURN-RIGHT-01 (rule 1)**: id is not topic-group-number (turning-GENERAL-01)
- group code 'GENERAL' is not 2-5 capital letters: 6 rules (TURN-RIGHT-01 (rule 1), TURN-RIGHT-02 (rule 2), TURN-LEFT-01 (rule 3), TURN-LEFT-02 (rule 4), TURN-LEFT-03 (rule 5), TURN-LEFT-04 (rule 6))
- **TURN-RIGHT-02 (rule 2)**: id is not topic-group-number (turning-GENERAL-02)
- **TURN-LEFT-01 (rule 3)**: id is not topic-group-number (turning-GENERAL-03)
- **TURN-LEFT-02 (rule 4)**: id is not topic-group-number (turning-GENERAL-04)
- **TURN-LEFT-03 (rule 5)**: id is not topic-group-number (turning-GENERAL-05)
- **TURN-LEFT-04 (rule 6)**: id is not topic-group-number (turning-GENERAL-06)
- **TURN-ROUNDABOUT-01 (rule 7)**: id is not topic-group-number (turning-ROUNDABOUT-07)
- group code 'ROUNDABOUT' is not 2-5 capital letters: 5 rules (TURN-ROUNDABOUT-01 (rule 7), TURN-ROUNDABOUT-02 (rule 8), TURN-ROUNDABOUT-03 (rule 9), TURN-ROUNDABOUT-04 (rule 10), TURN-ROUNDABOUT-05 (rule 11))
- **TURN-ROUNDABOUT-02 (rule 8)**: id is not topic-group-number (turning-ROUNDABOUT-08)
- **TURN-ROUNDABOUT-03 (rule 9)**: id is not topic-group-number (turning-ROUNDABOUT-09)
- **TURN-ROUNDABOUT-04 (rule 10)**: id is not topic-group-number (turning-ROUNDABOUT-10)
- **TURN-ROUNDABOUT-05 (rule 11)**: id is not topic-group-number (turning-ROUNDABOUT-11)
- **BACKUP-01 (rule 12)**: id is not topic-group-number (turning-BACKING-12)
- **BACKUP-01 (rule 12)**: group code 'BACKING' is not 2-5 capital letters
- **U-TURN-01 (rule 13)**: id is not topic-group-number (turning-U-TURN-13)
- **U-TURN-01 (rule 13)**: group code 'U-TURN' is not 2-5 capital letters
- **THREE-POINT-TURN-01 (rule 14)**: id is not topic-group-number (turning-THREE-POINT-TURN-14)
- **THREE-POINT-TURN-01 (rule 14)**: group code 'THREE-POINT-TURN' is not 2-5 capital letters
- group ROUNDABOUT: numbers 07, 08, 09, 10, 11 (expected 01, 02, 03, 04, 05)
- group BACKING: numbers 12 (expected 01)
- group U-TURN: numbers 13 (expected 01)
- group THREE-POINT-TURN: numbers 14 (expected 01)

## 5. Force/modal: the force allows the modal (2)

- force INSTRUCTION does not allow modal MAY ONLY (allowed: MUST, MUST NOT): 2 rules (TURN-RIGHT-02 (rule 2), TURN-LEFT-02 (rule 4))

## 7. Vague terms: vague terms appear in the statement (4)

- vague term 'wait until the way is clear' is not in the statement: 2 rules (TURN-RIGHT-02 (rule 2), TURN-LEFT-02 (rule 4))
- **THREE-POINT-TURN-01 (rule 14)**: vague term 'way clear' is not in the statement
- **THREE-POINT-TURN-01 (rule 14)**: vague term 'sharp left/right' is not in the statement
