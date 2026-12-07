# Semantic match: tx_overtaking_full-corpus_2026_11_29

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/tx_overtaking_full-corpus_2026_11_29.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 18 covered, 8 partial, 32 missing |
| Extracted rules (27) | 27 match, 0 conflict, 0 duplicate, 0 out of scope, 0 extra |

## Partial gold rules (8)

- **PASS-GEN-04** (strength; strength): C8 says "SHOULD tap the horn"; gold says "MUST tap the horn".
  - gold: WHEN passing AND it is necessary to avoid surprising or to alert the DRIVER ahead, the PASSER MUST tap the horn.
  - C8 (PASS-PROC-03): WHEN necessary to avoid surprising the driver ahead, the PASSER SHOULD tap the horn.
- **PASS-GEN-06** (strength; strength): C23 says "SHOULD NOT drive or linger" in blind spot; gold says "MUST either complete the PASS or slow down".
  - gold: WHEN passing another vehicle, the PASSER MUST either complete the PASS or slow down out of the other DRIVER's BLIND SPOT, and not drive or linger in it.
  - C23 (PASS-BLIND-01): WHEN passing, the PASSER SHOULD NOT drive or linger in the other driver's blind spot.
- **PASS-PROC-06** (action; faithfulness): C12 only says "MUST NOT return... until cleared"; gold also requires "MUST pass on the left".
  - gold: WHEN passing on a two-lane road, the PASSER MUST pass on the left and not return to the right lane until the overtaken vehicle is safely cleared and visible in the rearview mirror, UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C12 (PASS-PROC-07): WHEN passing on the left, the PASSER MUST NOT return to the right lane until the overtaken vehicle is safely cleared AND the overtaken vehicle can be seen in the rearview mirror.
- **PASS-PROC-07** (action; faithfulness): C13 only says "turn on the right turn signal"; gold adds "return to the right lane, and turn the signal off".
  - gold: WHEN the PASSER has overtaken the vehicle being passed on a two-lane road, the PASSER MUST turn on the right turn signal, return to the right lane, and turn the signal off after the lane change is completed, UNLESS the PASSER passed on a paved shoulder a vehicle that was slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C13 (PASS-PROC-08): WHEN returning to the right lane after a PASS, the PASSER MUST turn on the right turn signal.
- **PASS-MARK-02** (condition; conditions and exceptions): C1 covers "solid lane lines" but omits gold's "or crossing it is not safe" condition.
  - gold: WHEN on a two-lane road with two-way traffic AND either the center line on the DRIVER's side is a SOLID YELLOW LINE or crossing it is not safe, the DRIVER MUST NOT cross the center line to pass.
  - C1 (PASS-LOC-01): WHEN pavement markings or signs prohibit driving on the left, such as in a NO PASSING ZONE or where there are solid lane lines, the DRIVER MUST NOT drive on the left side of the road.
- **PASS-SIDE-01** (strength; strength): C14–C16 say "MAY pass on the right" under separate conditions; gold says "MAY ONLY pass on the right" when safe AND road qualifies.
  - gold: WHEN conditions permit doing so safely AND the road is one-way or is both clear of parked vehicles and other lane obstructions and wide enough for two or more lanes in each direction, the PASSER MAY ONLY pass on the right in a traffic lane.
  - C14 (PASS-SIDE-01): WHEN conditions permit to do so safely, the PASSER MAY pass on the right.
  - C15 (PASS-SIDE-02): WHEN the road is clear of parked vehicles or other lane obstructions AND is wide enough for two or more lanes in each direction, the PASSER MAY pass on the right.
  - C16 (PASS-SIDE-03): WHEN the driver is on a one-way road, the PASSER MAY pass on the right.
- **PASS-SIDE-02** (strength; strength): C17 says "MAY pass on a paved shoulder"; gold says "MAY ONLY pass on a paved shoulder".
  - gold: WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on a paved shoulder.
  - C17 (PASS-SIDE-04): WHEN the vehicle being passed is slowing or stopped on the main traveled portion of the highway, disabled, or preparing to make a left turn, the PASSER MAY pass on a paved shoulder.
- **PASS-USER-05** (strength; strength): C25 says "SHOULD let the truck driver know"; gold says "MUST let the DRIVER of the TRUCK know".
  - gold: WHEN passing a TRUCK, the PASSER MUST let the DRIVER of the TRUCK know of the PASS by flashing the headlights.
  - C25 (PASS-USER-02): WHEN passing a truck, the PASSER SHOULD let the truck driver know you are passing by flashing headlights, especially at night.

## Conflicting extracted rules (0)


## Missing gold rules (32)

- PASS-GEN-01: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
- PASS-GEN-07: WHEN driving on a road, the DRIVER MUST keep to the right side of the road, UNLESS passing another vehicle on a two- or three-lane street OR driving on a one-way street OR the right side of the road is blocked.
- PASS-GEN-08: WHEN on a roadway with more than one lane in the same direction AND a 'Left Lane for Passing Only' sign is posted, the DRIVER MUST NOT travel in the farthest left lane, UNLESS passing.
- PASS-GEN-09: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
- PASS-PROC-02: WHEN preparing to pass on a two-lane road, the PASSER MUST check the rearview mirror and side mirrors and look over the shoulder into the BLIND SPOT to make sure the roadway is clear and no other vehicles are passing the PASSER's vehicle.
- PASS-PROC-03: WHEN preparing to pass on a two-lane road, the PASSER MUST turn on the left turn signal to alert DRIVERS behind.
- PASS-PROC-04: WHEN preparing to pass on a two-lane road, the PASSER MUST check well ahead for signs and pavement markings of a NO-PASSING ZONE and check for oncoming traffic in the left lane.
- PASS-LOC-05: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
- PASS-MARK-01: WHEN the line the PASSER would cross to pass another vehicle is a BROKEN LINE AND it is safe, the PASSER MAY cross it, UNLESS a SOLID YELLOW LINE is on the PASSER's side of the center line.
- PASS-MARK-03: WHEN on a multi-lane HIGHWAY with a DOUBLE YELLOW LINE, the DRIVER MUST NOT cross the DOUBLE YELLOW LINE to pass.
- PASS-SIGN-02: WHEN passing a warning sign for a reverse curve, sharp turn, gradual curve, reverse sharp turn, sharp curve chevron, or winding road, the DRIVER MUST NOT pass other vehicles in the curve or winding section ahead.
- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.
- PASS-USER-01: WHEN approaching a school bus from either direction AND the bus is displaying alternately flashing red lights, the DRIVER MUST stop, UNLESS the school bus is on a different road OR the DRIVER is on a CONTROLLED-ACCESS HIGHWAY where the bus is stopped in a loading zone and pedestrians are not permitted to cross.
- PASS-USER-02: WHEN the DRIVER has stopped for a school bus displaying alternately flashing red lights, the DRIVER MUST NOT pass the school bus, UNLESS the school bus has resumed motion OR the DRIVER of the school bus signals the DRIVER to proceed OR the red lights are no longer flashing.
- PASS-USER-03: WHEN approaching a mail, delivery, or trash-collection vehicle stopped in the roadway, the DRIVER MUST proceed with caution and, if possible, change lanes before safely passing the vehicle.
- PASS-USER-08: WHEN having passed a TRUCK, the PASSER MUST maintain speed.
- PASS-USER-09: WHEN trying to reach an exit or turn, or a single-lane construction zone, ahead of a TRUCK or bus, the DRIVER MUST either slow down and exit, or stay behind the TRUCK or bus, and not cut into the open space in front of it.
- PASS-USER-10: WHEN there is a possibility a TRUCK ahead might make a right turn, the DRIVER MUST NOT pass the TRUCK on the right.
- PASS-USER-11: WHEN a TRUCK is preparing to back or is backing from the road into a loading area, the DRIVER MUST wait for the TRUCK to complete its maneuver before trying to pass.
- PASS-USER-12: WHEN passing the vehicle of a DRIVER who seems to be distracted, the PASSER SHOULD be very careful.
- PASS-USER-13: WHEN near a MOTORCYCLE in a traffic lane, the DRIVER MUST allow the MOTORCYCLE a full lane width, and not attempt to share the lane with it.
- PASS-USER-14: WHEN overtaking and passing another vehicle proceeding in the same direction, the CYCLIST MAY ride away from the right curb or edge of the road and take the full lane.
- PASS-USER-15: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
- PASS-USER-16: WHEN the road has one lane in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing, the DRIVER MUST reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph, UNLESS a law enforcement officer directs otherwise.
- PASS-USER-17: WHEN a TRUCK is preparing to back up, the DRIVER MUST NOT cross behind the TRUCK.
- PASS-BEING-05: WHEN a TRUCK is passing the DRIVER's vehicle, the DRIVER MUST keep to the side of the DRIVER's lane farther from the passing TRUCK.
- PASS-BEING-06: WHEN a TRUCK is passing the DRIVER's vehicle, the DRIVER SHOULD slightly reduce speed.
- PASS-BEING-07: WHEN being passed by another vehicle, the DRIVER of a TRUCK SHOULD stay to the side of the lane farther from the passing vehicle.
- PASS-BEING-08: WHEN another DRIVER is trying to pass or enter the DRIVER's lane, the DRIVER MUST NOT intentionally slow down, slam on the brakes, or speed up to keep that DRIVER from passing or entering.
- PASS-BEING-09: WHEN driving on a FREEWAY in any lane except the right lane used for slower traffic, the DRIVER SHOULD be prepared to move to another lane to allow faster traffic to pass.
- PASS-BEING-10: WHEN having passed another vehicle AND returning to that vehicle's lane, the DRIVER of a TRUCK SHOULD signal.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (18)

- PASS-GEN-02 ← C6
- PASS-GEN-03 ← C7
- PASS-GEN-05 ← C9
- PASS-PROC-01 ← C10
- PASS-PROC-05 ← C11
- PASS-LOC-01 ← C2
- PASS-LOC-02 ← C3
- PASS-LOC-03 ← C4
- PASS-LOC-04 ← C5
- PASS-SIGN-01 ← C1
- PASS-SIDE-03 ← C18
- PASS-USER-04 ← C24
- PASS-USER-06 ← C27
- PASS-USER-07 ← C26
- PASS-BEING-01 ← C19
- PASS-BEING-02 ← C20
- PASS-BEING-03 ← C21
- PASS-BEING-04 ← C22

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| NO PASSING ZONE | NO-PASSING ZONE |
| Curb | (no gold equivalent) |
