# Semantic match: tx_overtaking_no-images_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 23 covered, 10 partial, 25 missing |
| Extracted rules (34) | 32 match, 0 conflict, 0 duplicate, 1 out of scope, 1 extra |

## Partial gold rules (10)

- **PASS-GEN-01** (strength; strength): C2 says "SHOULD be patient and wait"; gold says "MUST be patient and wait".
  - gold: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
  - C2 (PASS-GEN-02): WHEN considering a PASS, the PASSER SHOULD be patient and wait until the time is right.
- **PASS-GEN-07** (exception; conditions and exceptions): C1 exempts any time "performing a PASS"; gold exempts only "passing another vehicle on a two- or three-lane street".
  - gold: WHEN driving on a road, the DRIVER MUST keep to the right side of the road, UNLESS passing another vehicle on a two- or three-lane street OR driving on a one-way street OR the right side of the road is blocked.
  - C1 (PASS-GEN-01): WHEN the DRIVER is not performing a PASS AND is not driving on a one-way street AND the right side of the road is not blocked, the DRIVER MUST keep to the right side of the road.
- **PASS-PROC-06** (exception; conditions and exceptions): C16 has no exception; gold adds "UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped".
  - gold: WHEN passing on a two-lane road, the PASSER MUST pass on the left and not return to the right lane until the overtaken vehicle is safely cleared and visible in the rearview mirror, UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C16 (PASS-PROC-03): WHEN executing a PASS on a two-lane road, the PASSER MUST pass on the left and not return to the right lane until the PASSING VEHICLE is safely cleared and visible in the rearview mirror.
- **PASS-PROC-07** (exception; conditions and exceptions): C17 has no exception; gold adds "UNLESS the PASSER passed on a paved shoulder".
  - gold: WHEN the PASSER has overtaken the vehicle being passed on a two-lane road, the PASSER MUST turn on the right turn signal, return to the right lane, and turn the signal off after the lane change is completed, UNLESS the PASSER passed on a paved shoulder a vehicle that was slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C17 (PASS-PROC-04): WHEN returning to the right lane after a PASS, the PASSER MUST turn on the right turn signal and turn the signal off after the lane change is complete.
- **PASS-MARK-02** (condition; conditions and exceptions): C12 bans passing only with "a solid yellow line on the DRIVER's side"; gold also bans when "crossing it is not safe".
  - gold: WHEN on a two-lane road with two-way traffic AND either the center line on the DRIVER's side is a SOLID YELLOW LINE or crossing it is not safe, the DRIVER MUST NOT cross the center line to pass.
  - C12 (PASS-LOC-06): WHEN there is a solid yellow line on the DRIVER's side of the road, the DRIVER MUST NOT pass.
- **PASS-MARK-03** (condition; conditions and exceptions): C13 applies "WHEN there is a double yellow line" anywhere; gold limits to "a multi-lane HIGHWAY".
  - gold: WHEN on a multi-lane HIGHWAY with a DOUBLE YELLOW LINE, the DRIVER MUST NOT cross the DOUBLE YELLOW LINE to pass.
  - C13 (PASS-LOC-07): WHEN there is a double yellow line, the DRIVER MUST NOT cross the line to pass.
- **PASS-SIDE-01** (strength; granularity): C18-C20 give separate "MAY pass on the right" permissions; gold says "MAY ONLY pass on the right" when safe and road conditions all hold.
  - gold: WHEN conditions permit doing so safely AND the road is one-way or is both clear of parked vehicles and other lane obstructions and wide enough for two or more lanes in each direction, the PASSER MAY ONLY pass on the right in a traffic lane.
  - C18 (PASS-SIDE-01): WHEN conditions permit the PASSER to do so safely, the PASSER MAY pass on the right.
  - C19 (PASS-SIDE-02): WHEN the road is clear of parked vehicles or other lane obstructions AND is wide enough for two or more lanes in each direction, the PASSER MAY pass on the right.
  - C20 (PASS-SIDE-03): WHEN the PASSER is on a one-way road, the PASSER MAY pass on the right.
- **PASS-SIDE-02** (strength; strength): C21 says "MAY pass on a paved shoulder" without safety condition; gold says "MAY ONLY pass on a paved shoulder" when safe.
  - gold: WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on a paved shoulder.
  - C21 (PASS-SIDE-04): WHEN the PASSING VEHICLE is slowing, stopped on the main traveled portion of the highway, disabled, or preparing to make a left turn, the PASSER MAY pass on a paved shoulder.
- **PASS-USER-09** (condition; conditions and exceptions): C34 applies "WHEN passing a truck or bus"; gold applies when "trying to reach an exit or turn, or a single-lane construction zone".
  - gold: WHEN trying to reach an exit or turn, or a single-lane construction zone, ahead of a TRUCK or bus, the DRIVER MUST either slow down and exit, or stay behind the TRUCK or bus, and not cut into the open space in front of it.
  - C34 (PASS-TRUK-05): WHEN passing a truck or bus, the PASSER MUST NOT cut in front of the vehicle.
- **PASS-BEING-04** (strength; strength): C27 says "SHOULD make it as safe and easy as possible"; gold says "MUST make it as safe and easy".
  - gold: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST make it as safe and easy as possible for the PASSER to pass.
  - C27 (PASS-BEING-04): WHEN another vehicle is passing, the DRIVER of the PASSING VEHICLE SHOULD make it as safe and easy as possible for the other driver to pass.

## Conflicting extracted rules (0)


## Missing gold rules (25)

- PASS-GEN-08: WHEN on a roadway with more than one lane in the same direction AND a 'Left Lane for Passing Only' sign is posted, the DRIVER MUST NOT travel in the farthest left lane, UNLESS passing.
- PASS-GEN-09: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
- PASS-PROC-01: WHEN preparing to pass on a two-lane road, the PASSER MUST keep enough distance from the car in front to see ahead clearly.
- PASS-PROC-04: WHEN preparing to pass on a two-lane road, the PASSER MUST check well ahead for signs and pavement markings of a NO-PASSING ZONE and check for oncoming traffic in the left lane.
- PASS-LOC-05: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
- PASS-MARK-01: WHEN the line the PASSER would cross to pass another vehicle is a BROKEN LINE AND it is safe, the PASSER MAY cross it, UNLESS a SOLID YELLOW LINE is on the PASSER's side of the center line.
- PASS-SIGN-02: WHEN passing a warning sign for a reverse curve, sharp turn, gradual curve, reverse sharp turn, sharp curve chevron, or winding road, the DRIVER MUST NOT pass other vehicles in the curve or winding section ahead.
- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.
- PASS-USER-01: WHEN approaching a school bus from either direction AND the bus is displaying alternately flashing red lights, the DRIVER MUST stop, UNLESS the school bus is on a different road OR the DRIVER is on a CONTROLLED-ACCESS HIGHWAY where the bus is stopped in a loading zone and pedestrians are not permitted to cross.
- PASS-USER-02: WHEN the DRIVER has stopped for a school bus displaying alternately flashing red lights, the DRIVER MUST NOT pass the school bus, UNLESS the school bus has resumed motion OR the DRIVER of the school bus signals the DRIVER to proceed OR the red lights are no longer flashing.
- PASS-USER-03: WHEN approaching a mail, delivery, or trash-collection vehicle stopped in the roadway, the DRIVER MUST proceed with caution and, if possible, change lanes before safely passing the vehicle.
- PASS-USER-06: WHEN passing a TRUCK, the PASSER MUST complete the PASS as quickly as possible and not stay alongside the TRUCK.
- PASS-USER-08: WHEN having passed a TRUCK, the PASSER MUST maintain speed.
- PASS-USER-11: WHEN a TRUCK is preparing to back or is backing from the road into a loading area, the DRIVER MUST wait for the TRUCK to complete its maneuver before trying to pass.
- PASS-USER-12: WHEN passing the vehicle of a DRIVER who seems to be distracted, the PASSER SHOULD be very careful.
- PASS-USER-13: WHEN near a MOTORCYCLE in a traffic lane, the DRIVER MUST allow the MOTORCYCLE a full lane width, and not attempt to share the lane with it.
- PASS-USER-14: WHEN overtaking and passing another vehicle proceeding in the same direction, the CYCLIST MAY ride away from the right curb or edge of the road and take the full lane.
- PASS-USER-15: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
- PASS-USER-16: WHEN the road has one lane in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
- PASS-USER-17: WHEN a TRUCK is preparing to back up, the DRIVER MUST NOT cross behind the TRUCK.
- PASS-BEING-07: WHEN being passed by another vehicle, the DRIVER of a TRUCK SHOULD stay to the side of the lane farther from the passing vehicle.
- PASS-BEING-08: WHEN another DRIVER is trying to pass or enter the DRIVER's lane, the DRIVER MUST NOT intentionally slow down, slam on the brakes, or speed up to keep that DRIVER from passing or entering.
- PASS-BEING-09: WHEN driving on a FREEWAY in any lane except the right lane used for slower traffic, the DRIVER SHOULD be prepared to move to another lane to allow faster traffic to pass.
- PASS-BEING-10: WHEN having passed another vehicle AND returning to that vehicle's lane, the DRIVER of a TRUCK SHOULD signal.

## Duplicates (0)

None.

## Out of scope (1)

- C33 (PASS-TRUK-04): WHEN meeting a truck coming from the opposite direction, the DRIVER MUST keep as far to the side as possible. — about meeting an oncoming truck, not passing or being passed

## Extra (no gold equivalent) (1)

- C31 (PASS-TRUK-02): WHEN passing a truck on a level highway, the PASSER SHOULD allow three to five seconds longer than when passing a car.

## Covered gold rules (23)

- PASS-GEN-02 ← C3
- PASS-GEN-03 ← C4
- PASS-GEN-04 ← C5
- PASS-GEN-05 ← C6
- PASS-GEN-06 ← C29
- PASS-PROC-02 ← C14
- PASS-PROC-03 ← C14
- PASS-PROC-05 ← C15
- PASS-LOC-01 ← C8
- PASS-LOC-02 ← C9
- PASS-LOC-03 ← C10
- PASS-LOC-04 ← C11
- PASS-SIGN-01 ← C7
- PASS-SIDE-03 ← C22
- PASS-USER-04 ← C30
- PASS-USER-05 ← C30
- PASS-USER-07 ← C32
- PASS-USER-10 ← C23
- PASS-BEING-01 ← C24
- PASS-BEING-02 ← C25
- PASS-BEING-03 ← C26
- PASS-BEING-05 ← C28
- PASS-BEING-06 ← C28

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| PASSING VEHICLE | (no gold equivalent) |
| BLIND SPOT | BLIND SPOT |
