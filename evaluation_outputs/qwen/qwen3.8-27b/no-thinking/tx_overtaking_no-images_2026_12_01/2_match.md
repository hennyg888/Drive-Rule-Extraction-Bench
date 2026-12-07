# Semantic match: tx_overtaking_no-images_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 25 covered, 14 partial, 19 missing |
| Extracted rules (56) | 50 match, 0 conflict, 3 duplicate, 2 out of scope, 1 extra |

## Partial gold rules (14)

- **PASS-GEN-04** (strength; strength): C8 says "SHOULD tap the horn"; gold says "MUST tap the horn".
  - gold: WHEN passing AND it is necessary to avoid surprising or to alert the DRIVER ahead, the PASSER MUST tap the horn.
  - C8 (OVRT-PROC-03): WHEN necessary to avoid surprising the driver ahead, the PASSER SHOULD tap the horn.
- **PASS-PROC-06** (exception; conditions and exceptions): C16 says "MUST pass on the left" without exception; gold adds "UNLESS passing on a paved shoulder" for slowing, disabled or left-turning vehicles.
  - gold: WHEN passing on a two-lane road, the PASSER MUST pass on the left and not return to the right lane until the overtaken vehicle is safely cleared and visible in the rearview mirror, UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C16 (OVRT-PROC-11): WHEN passing on a two-lane road, the PASSER MUST pass on the left.
  - C17 (OVRT-PROC-12): WHEN passing on a two-lane road, the PASSER MUST NOT return to the right lane until the PASSED VEHICLE has been safely cleared.
  - C18 (OVRT-PROC-13): WHEN passing on a two-lane road, the PASSER MUST wait until the PASSED VEHICLE can be seen in the rearview mirror before returning to the right lane.
- **PASS-PROC-07** (exception; conditions and exceptions): C19/C20 have no exception; gold adds "UNLESS the PASSER passed on a paved shoulder".
  - gold: WHEN the PASSER has overtaken the vehicle being passed on a two-lane road, the PASSER MUST turn on the right turn signal, return to the right lane, and turn the signal off after the lane change is completed, UNLESS the PASSER passed on a paved shoulder a vehicle that was slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C19 (OVRT-PROC-14): WHEN returning to the right lane after passing, the PASSER MUST turn on the right turn signal.
  - C20 (OVRT-PROC-15): WHEN completing the lane change back to the right lane, the PASSER MUST turn the signal off.
- **PASS-MARK-02** (condition; conditions and exceptions): C34 bans passing only for "solid yellow line on the driver's side"; gold also bans crossing when "crossing it is not safe".
  - gold: WHEN on a two-lane road with two-way traffic AND either the center line on the DRIVER's side is a SOLID YELLOW LINE or crossing it is not safe, the DRIVER MUST NOT cross the center line to pass.
  - C34 (OVRT-MARK-03): WHEN a solid yellow line is on the driver's side of the road, the DRIVER MUST NOT pass another vehicle.
  - C33 (OVRT-MARK-02): WHEN the center line is a solid yellow line, the DRIVER MUST NOT cross the line.
- **PASS-SIDE-01** (strength; strength): C21-C23 say "MAY pass on the right"; gold says "MAY ONLY pass on the right", forbidding it otherwise.
  - gold: WHEN conditions permit doing so safely AND the road is one-way or is both clear of parked vehicles and other lane obstructions and wide enough for two or more lanes in each direction, the PASSER MAY ONLY pass on the right in a traffic lane.
  - C21 (OVRT-SIDE-01): WHEN conditions permit passing on the right safely, the PASSER MAY pass on the right.
  - C22 (OVRT-SIDE-02): WHEN the road is clear of parked vehicles or other lane obstructions AND the road is wide enough for two or more lanes in each direction, the PASSER MAY pass on the right.
  - C23 (OVRT-SIDE-03): WHEN driving on a one-way road, the PASSER MAY pass on the right.
- **PASS-SIDE-02** (strength; strength): C24 says "MAY pass on a paved shoulder"; gold says "MAY ONLY pass on a paved shoulder".
  - gold: WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on a paved shoulder.
  - C24 (OVRT-SIDE-04): WHEN the PASSED VEHICLE is slowing or stopped on the main traveled portion of the highway OR the PASSED VEHICLE is disabled OR the PASSED VEHICLE is preparing to make a left turn, the PASSER MAY pass on a paved shoulder.
- **PASS-USER-05** (strength; strength): C39 says "SHOULD flash headlights"; gold says "MUST let the DRIVER of the TRUCK know... by flashing".
  - gold: WHEN passing a TRUCK, the PASSER MUST let the DRIVER of the TRUCK know of the PASS by flashing the headlights.
  - C39 (OVRT-USER-03): WHEN passing a truck, the PASSER SHOULD flash headlights to let the truck driver know you are passing.
- **PASS-USER-06** (strength; strength): C40/C41 say "SHOULD complete the pass"; gold says "MUST complete the PASS as quickly as possible".
  - gold: WHEN passing a TRUCK, the PASSER MUST complete the PASS as quickly as possible and not stay alongside the TRUCK.
  - C40 (OVRT-USER-04): WHEN passing a truck, the PASSER SHOULD complete the pass as quickly as possible.
  - C41 (OVRT-USER-05): WHEN passing a truck, the PASSER SHOULD NOT stay alongside the other vehicle.
- **PASS-USER-08** (strength; strength): C44 says "SHOULD maintain speed"; gold says "MUST maintain speed".
  - gold: WHEN having passed a TRUCK, the PASSER MUST maintain speed.
  - C44 (OVRT-USER-08): WHEN after passing a truck, the PASSER SHOULD maintain speed.
- **PASS-USER-09** (condition; conditions and exceptions): C53 covers only "single-lane construction zone"; gold also covers "trying to reach an exit or turn" ahead of a truck or bus.
  - gold: WHEN trying to reach an exit or turn, or a single-lane construction zone, ahead of a TRUCK or bus, the DRIVER MUST either slow down and exit, or stay behind the TRUCK or bus, and not cut into the open space in front of it.
  - C52 (OVRT-USER-16): WHEN approaching a truck or bus, the DRIVER MUST NOT cut in front of the truck.
  - C53 (OVRT-USER-17): WHEN trying to beat a truck to a single-lane construction zone, the DRIVER MUST slow down and exit or stay behind the truck.
- **PASS-USER-10** (strength; strength): C49 says "SHOULD NOT pass the truck on the right"; gold says "MUST NOT pass the TRUCK on the right".
  - gold: WHEN there is a possibility a TRUCK ahead might make a right turn, the DRIVER MUST NOT pass the TRUCK on the right.
  - C49 (OVRT-USER-13): WHEN there is a possibility the truck might make a right turn, the PASSER SHOULD NOT pass the truck on the right.
- **PASS-BEING-03** (strength; strength): C28 says "SHOULD safely move as far to the right"; gold says "MUST safely move".
  - gold: WHEN being passed on the left AND the lanes are not marked, the DRIVER MUST safely move as far to the right as possible.
  - C28 (OVRT-BEING-03): WHEN being passed on the left AND the lanes are not marked, the DRIVER of the PASSED VEHICLE SHOULD safely move as far to the right as possible.
- **PASS-BEING-04** (strength; strength): C29 says "SHOULD make it as safe and easy"; gold says "MUST make it as safe and easy".
  - gold: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST make it as safe and easy as possible for the PASSER to pass.
  - C29 (OVRT-BEING-04): WHEN another vehicle is passing, the DRIVER of the PASSED VEHICLE SHOULD make it as safe and easy as possible for the other driver to pass.
- **PASS-BEING-05** (strength; strength): C45 says "SHOULD keep to the far side"; gold says "MUST keep to the side... farther from the passing TRUCK".
  - gold: WHEN a TRUCK is passing the DRIVER's vehicle, the DRIVER MUST keep to the side of the DRIVER's lane farther from the passing TRUCK.
  - C45 (OVRT-USER-09): WHEN a truck is passing, the DRIVER of the PASSED VEHICLE SHOULD keep to the far side of the lane.

## Conflicting extracted rules (0)


## Missing gold rules (19)

- PASS-GEN-01: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
- PASS-GEN-07: WHEN driving on a road, the DRIVER MUST keep to the right side of the road, UNLESS passing another vehicle on a two- or three-lane street OR driving on a one-way street OR the right side of the road is blocked.
- PASS-GEN-08: WHEN on a roadway with more than one lane in the same direction AND a 'Left Lane for Passing Only' sign is posted, the DRIVER MUST NOT travel in the farthest left lane, UNLESS passing.
- PASS-GEN-09: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
- PASS-LOC-05: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
- PASS-SIGN-02: WHEN passing a warning sign for a reverse curve, sharp turn, gradual curve, reverse sharp turn, sharp curve chevron, or winding road, the DRIVER MUST NOT pass other vehicles in the curve or winding section ahead.
- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.
- PASS-USER-01: WHEN approaching a school bus from either direction AND the bus is displaying alternately flashing red lights, the DRIVER MUST stop, UNLESS the school bus is on a different road OR the DRIVER is on a CONTROLLED-ACCESS HIGHWAY where the bus is stopped in a loading zone and pedestrians are not permitted to cross.
- PASS-USER-02: WHEN the DRIVER has stopped for a school bus displaying alternately flashing red lights, the DRIVER MUST NOT pass the school bus, UNLESS the school bus has resumed motion OR the DRIVER of the school bus signals the DRIVER to proceed OR the red lights are no longer flashing.
- PASS-USER-03: WHEN approaching a mail, delivery, or trash-collection vehicle stopped in the roadway, the DRIVER MUST proceed with caution and, if possible, change lanes before safely passing the vehicle.
- PASS-USER-12: WHEN passing the vehicle of a DRIVER who seems to be distracted, the PASSER SHOULD be very careful.
- PASS-USER-14: WHEN overtaking and passing another vehicle proceeding in the same direction, the CYCLIST MAY ride away from the right curb or edge of the road and take the full lane.
- PASS-USER-15: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
- PASS-USER-16: WHEN the road has one lane in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
- PASS-BEING-07: WHEN being passed by another vehicle, the DRIVER of a TRUCK SHOULD stay to the side of the lane farther from the passing vehicle.
- PASS-BEING-08: WHEN another DRIVER is trying to pass or enter the DRIVER's lane, the DRIVER MUST NOT intentionally slow down, slam on the brakes, or speed up to keep that DRIVER from passing or entering.
- PASS-BEING-09: WHEN driving on a FREEWAY in any lane except the right lane used for slower traffic, the DRIVER SHOULD be prepared to move to another lane to allow faster traffic to pass.
- PASS-BEING-10: WHEN having passed another vehicle AND returning to that vehicle's lane, the DRIVER of a TRUCK SHOULD signal.

## Duplicates (3)

- C15 (OVRT-PROC-10): WHEN passing on a two-lane road AND necessary to alert the driver ahead, the PASSER SHOULD tap the horn. — repeats C8's horn tap for the two-lane procedure
- C35 (OVRT-MARK-04): WHEN broken or dashed lines are present, the DRIVER MAY pass or change lanes UNLESS it is not safe. — repeats C32's permission to cross a broken line when safe
- C47 (OVRT-USER-11): WHEN a truck is passing, the DRIVER of the PASSED VEHICLE MUST NOT speed up. — repeats C26's ban on speeding up when being passed, for trucks

## Out of scope (2)

- C48 (OVRT-USER-12): WHEN meeting a truck coming from the opposite direction, the DRIVER SHOULD keep as far to the side as possible. — about meeting oncoming trucks, not passing
- C56 (OVRT-USER-20): WHEN following a motorcycle, the DRIVER SHOULD allow more following distance, at least four to six seconds. — about following distance behind motorcycles, not passing

## Extra (no gold equivalent) (1)

- C42 (OVRT-USER-06): WHEN after passing a truck, the PASSER SHOULD wait for the truck driver to flash lights indicating it is clear before pulling back in.

## Covered gold rules (25)

- PASS-GEN-02 ← C6
- PASS-GEN-03 ← C7
- PASS-GEN-05 ← C9
- PASS-GEN-06 ← C30, C31
- PASS-PROC-01 ← C12
- PASS-PROC-02 ← C10
- PASS-PROC-03 ← C11
- PASS-PROC-04 ← C13
- PASS-PROC-05 ← C14
- PASS-LOC-01 ← C2
- PASS-LOC-02 ← C3
- PASS-LOC-03 ← C4
- PASS-LOC-04 ← C5
- PASS-MARK-01 ← C32, C34
- PASS-MARK-03 ← C36
- PASS-SIGN-01 ← C1
- PASS-SIDE-03 ← C25
- PASS-USER-04 ← C37, C38
- PASS-USER-07 ← C43
- PASS-USER-11 ← C51
- PASS-USER-13 ← C54, C55
- PASS-USER-17 ← C50
- PASS-BEING-01 ← C26
- PASS-BEING-02 ← C27
- PASS-BEING-06 ← C46

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PASSER | PASSER |
| PASSED VEHICLE | (no gold equivalent) |
