# Semantic match: tx_overtaking_no-images_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 45 covered, 10 partial, 3 missing |
| Extracted rules (72) | 57 match, 0 conflict, 1 duplicate, 8 out of scope, 6 extra |

## Partial gold rules (10)

- **PASS-GEN-09** (condition; conditions and exceptions): C11 applies "on a multilane HIGHWAY"; gold limits it to "a multi-lane FREEWAY".
  - gold: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
  - C11 (PASS-LANE-04): WHEN passing other vehicles on a multilane HIGHWAY, the DRIVER MUST use the middle or left lane.
- **PASS-LOC-05** (action; faithfulness): C13 only bans using the lane "to pass"; gold also bans using it "as a through-traffic lane".
  - gold: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
  - C13 (PASS-MARK-01): WHEN a center lane is designated for left turns only, the DRIVER MUST NOT use that lane to pass another vehicle.
- **PASS-MARK-02** (condition; conditions and exceptions): C15 bans crossing only a "solid yellow center line"; gold also bans it when "crossing it is not safe".
  - gold: WHEN on a two-lane road with two-way traffic AND either the center line on the DRIVER's side is a SOLID YELLOW LINE or crossing it is not safe, the DRIVER MUST NOT cross the center line to pass.
  - C15 (PASS-MARK-03): WHEN a solid yellow center line is on the DRIVER's side of the road, the DRIVER MUST NOT cross it to OVERTAKE.
- **PASS-USER-09** (condition; scope): C63-C65 address only "a large truck"; gold covers "a TRUCK or bus", and C64 weakens the construction case to SHOULD NOT.
  - gold: WHEN trying to reach an exit or turn, or a single-lane construction zone, ahead of a TRUCK or bus, the DRIVER MUST either slow down and exit, or stay behind the TRUCK or bus, and not cut into the open space in front of it.
  - C65 (PASS-TRUCK-14): WHEN reaching an exit or turn would require overtaking and cutting in front of a large truck, the DRIVER MUST either slow down and exit or stay behind the truck.
  - C64 (PASS-TRUCK-13): WHEN approaching a single-lane construction zone alongside or behind a large truck, the DRIVER SHOULD NOT try to beat the truck to the single lane.
  - C63 (PASS-TRUCK-12): WHEN passing a large truck or truck-tractor combination, the DRIVER MUST NOT cut in front of the truck.
- **PASS-USER-12** (strength; strength): C72 says "MUST ... be very careful"; gold says "SHOULD be very careful".
  - gold: WHEN passing the vehicle of a DRIVER who seems to be distracted, the PASSER SHOULD be very careful.
  - C72 (PASS-DIST-01): WHEN approaching to pass or passing a driver who seems to be distracted, the DRIVER MUST give the distracted driver plenty of room, maintain a safe following distance while still behind, and be very careful while passing.
- **PASS-USER-15** (exception; conditions and exceptions): C48/C49 omit "UNLESS a law enforcement officer directs otherwise" and low-limit case for non-emergency SERVICE VEHICLES, which gold applies to all.
  - gold: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
  - C47 (PASS-MOVE-01): WHEN approaching to pass a stopped emergency vehicle with its lights activated, the DRIVER MUST vacate the closest lane if the HIGHWAY has two or more lanes traveling in the direction of the emergency vehicle, or slow to no more than the posted limit minus 20 mph if the posted limit is at least 25 mph and to less than 5 mph if it is below 25 mph, UNLESS a law enforcement officer directs otherwise.
  - C48 (PASS-MOVE-02): WHEN approaching to pass a tow truck or Texas Department of Transportation vehicle stopped on the road AND that vehicle's lights are on or flashing, the DRIVER MUST reduce speed to 20 mph below the speed limit or move out of the closest lane if the road has multiple lanes traveling in the same direction.
  - C49 (PASS-MOVE-03): WHEN approaching to pass a utility service vehicle or other highway construction or maintenance vehicle not listed in the move-over alternative AND that vehicle is stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the speed limit.
- **PASS-USER-16** (exception; conditions and exceptions): C48/C49 lack the officer-direction exception and "less than 5 mph" case that gold applies to every SERVICE VEHICLE.
  - gold: WHEN the road has one lane in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
  - C47 (PASS-MOVE-01): WHEN approaching to pass a stopped emergency vehicle with its lights activated, the DRIVER MUST vacate the closest lane if the HIGHWAY has two or more lanes traveling in the direction of the emergency vehicle, or slow to no more than the posted limit minus 20 mph if the posted limit is at least 25 mph and to less than 5 mph if it is below 25 mph, UNLESS a law enforcement officer directs otherwise.
  - C48 (PASS-MOVE-02): WHEN approaching to pass a tow truck or Texas Department of Transportation vehicle stopped on the road AND that vehicle's lights are on or flashing, the DRIVER MUST reduce speed to 20 mph below the speed limit or move out of the closest lane if the road has multiple lanes traveling in the same direction.
  - C49 (PASS-MOVE-03): WHEN approaching to pass a utility service vehicle or other highway construction or maintenance vehicle not listed in the move-over alternative AND that vehicle is stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the speed limit.
- **PASS-BEING-08** (condition; conditions and exceptions): C44 covers only "trying to pass"; gold also covers trying to "enter the DRIVER's lane".
  - gold: WHEN another DRIVER is trying to pass or enter the DRIVER's lane, the DRIVER MUST NOT intentionally slow down, slam on the brakes, or speed up to keep that DRIVER from passing or entering.
  - C44 (PASS-BEING-05): WHEN another driver is trying to pass, the DRIVER MUST NOT intentionally slow down, slam on the brakes, or speed up to keep the other driver from passing.
- **PASS-BEING-09** (condition; conditions and exceptions): C12 applies "on a HIGHWAY"; gold limits it to "driving on a FREEWAY".
  - gold: WHEN driving on a FREEWAY in any lane except the right lane used for slower traffic, the DRIVER SHOULD be prepared to move to another lane to allow faster traffic to pass.
  - C12 (PASS-LANE-05): WHEN traveling on a HIGHWAY in a lane other than the right lane used for slower traffic, the DRIVER SHOULD be prepared to move to another lane to allow faster traffic to pass.
- **PASS-BEING-10** (strength; strength): C60 says truck driver "MUST signal"; gold says "SHOULD signal".
  - gold: WHEN having passed another vehicle AND returning to that vehicle's lane, the DRIVER of a TRUCK SHOULD signal.
  - C60 (PASS-TRUCK-09): WHEN preparing to return to the passed vehicle's lane after overtaking, the DRIVER of a large truck or truck-tractor combination MUST signal the return before changing lanes.

## Conflicting extracted rules (0)


## Missing gold rules (3)

- PASS-GEN-01: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.

## Duplicates (1)

- C37 (PASS-PROC-12): WHEN a signaled lane change for overtaking is complete AND the turn signal is still on, the DRIVER MUST turn off the turn signal. — repeats the signal-off step already in C35

## Out of scope (8)

- C8 (PASS-LANE-01): WHEN a sign directs slower traffic to stay in the right-hand lane AND the DRIVER is traveling slower than other vehicles on the road, the DRIVER MUST stay in the right-hand lane. — slower traffic keep right sign; lane choice by speed without passing
- C10 (PASS-LANE-03): WHEN driving slower than other traffic on a HIGHWAY with four or more lanes, the DRIVER MUST keep in the right-hand lane. — lane choice by speed, not passing
- C17 (PASS-MARK-05): WHEN a pass would involve crossing a single solid white line, the DRIVER SHOULD NOT cross that line, UNLESS crossing the line cannot be avoided. — white lines between same-direction lanes are out of scope per notes
- C18 (PASS-MARK-06): WHEN the road's left edge is marked by a solid yellow line, the DRIVER MUST NOT drive to the left of that line to pass another vehicle. — left-edge yellow line is out of scope per notes
- C19 (PASS-MARK-07): WHEN a pass would involve crossing double solid white lines, the DRIVER MUST NOT cross those lines. — double white lines are out of scope per notes
- C27 (PASS-PROC-02): WHEN signaling a lane change to pass another vehicle, the DRIVER MAY use turn signal lights or hand and arm signals. — hand-and-arm signals are human-only actions
- C28 (PASS-PROC-03): WHEN using a hand and arm signal for a passing lane change, the DRIVER MUST extend the hand and arm well out of the car window. — hand-and-arm signals are human-only actions
- C71 (PASS-BIKE-03): WHEN the lane is too narrow for a car and bicycle to share safely side by side, the CYCLIST SHOULD take the full lane whether riding single file or two abreast. — cyclist lane position not tied to passing

## Extra (no gold equivalent) (6)

- C20 (PASS-LEFT-01): WHEN signs or pavement markings prohibit driving on the left side of the road, the DRIVER MUST NOT drive on the left side of the road to OVERTAKE.
- C45 (PASS-BUS-01): WHEN near a school bus while approaching to pass or passing it, the DRIVER MUST drive with care.
- C51 (PASS-RACE-01): WHEN on a public road, the DRIVER MUST NOT participate in a RACE to outgain or outdistance another vehicle or to prevent another vehicle from passing.
- C66 (PASS-MOTO-01): WHEN entering or leaving a traffic lane to pass, the DRIVER MUST make a visual check for motorcycles in the mirrors and areas outside mirror coverage before changing lanes.
- C67 (PASS-MOTO-02): WHEN passing a motorcycle AND road, weather, or traffic conditions may cause the rider to change speed or lane position suddenly, the DRIVER MUST expect such changes and allow room for them.
- C69 (PASS-BIKE-01): WHEN preparing to turn right with bicycle traffic traveling alongside or ahead in the same direction, the DRIVER of a motor vehicle SHOULD slow down and merge with the bicycle traffic for a safe turn rather than passing and turning directly across its path.

## Covered gold rules (45)

- PASS-GEN-02 ← C29
- PASS-GEN-03 ← C26
- PASS-GEN-04 ← C30
- PASS-GEN-05 ← C31
- PASS-GEN-06 ← C36
- PASS-GEN-07 ← C25
- PASS-GEN-08 ← C9
- PASS-PROC-01 ← C32
- PASS-PROC-02 ← C32
- PASS-PROC-03 ← C32
- PASS-PROC-04 ← C33
- PASS-PROC-05 ← C33
- PASS-PROC-06 ← C34
- PASS-PROC-07 ← C35
- PASS-LOC-01 ← C21
- PASS-LOC-02 ← C22
- PASS-LOC-03 ← C23
- PASS-LOC-04 ← C24
- PASS-MARK-01 ← C14, C15
- PASS-MARK-03 ← C16
- PASS-SIGN-01 ← C7
- PASS-SIGN-02 ← C1, C2, C3, C4, C5, C6
- PASS-SIDE-01 ← C38
- PASS-SIDE-02 ← C38
- PASS-SIDE-03 ← C39
- PASS-USER-01 ← C46
- PASS-USER-02 ← C46
- PASS-USER-03 ← C50
- PASS-USER-04 ← C52
- PASS-USER-05 ← C53
- PASS-USER-06 ← C55
- PASS-USER-07 ← C56
- PASS-USER-08 ← C57
- PASS-USER-10 ← C61
- PASS-USER-11 ← C62
- PASS-USER-13 ← C68
- PASS-USER-14 ← C70
- PASS-USER-17 ← C62
- PASS-BEING-01 ← C40
- PASS-BEING-02 ← C41
- PASS-BEING-03 ← C42
- PASS-BEING-04 ← C43
- PASS-BEING-05 ← C58
- PASS-BEING-06 ← C59
- PASS-BEING-07 ← C54

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| OVERTAKE | PASS |
| BLIND SPOT | BLIND SPOT |
| HIGHWAY | HIGHWAY |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| NO-PASSING ZONE | NO-PASSING ZONE |
| RACE | (no gold equivalent) |
| YIELD | (no gold equivalent) |
