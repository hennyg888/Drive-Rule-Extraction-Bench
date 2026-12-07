# Semantic match: tx_overtaking_no-images_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 10 covered, 13 partial, 35 missing |
| Extracted rules (28) | 27 match, 0 conflict, 0 duplicate, 0 out of scope, 1 extra |

## Partial gold rules (13)

- **PASS-GEN-02** (strength; strength): C9 says "SHOULD make certain the way is clear"; gold says "MUST make certain the way is clear".
  - gold: WHEN about to pass, the PASSER MUST make certain the way is clear.
  - C9 (PASS-PROC-03): WHEN the PASSER intends to pass, the PASSER SHOULD make certain the way is clear.
- **PASS-GEN-04** (strength; strength): C15 says "SHOULD tap the horn"; gold says "MUST tap the horn".
  - gold: WHEN passing AND it is necessary to avoid surprising or to alert the DRIVER ahead, the PASSER MUST tap the horn.
  - C15 (PASS-PROC-09): WHEN passing, the PASSER SHOULD tap the horn when necessary to alert the driver ahead.
- **PASS-GEN-06** (strength; strength): C17 says "SHOULD NOT drive or linger"; gold says "MUST either complete the PASS or slow down" out of the blind spot.
  - gold: WHEN passing another vehicle, the PASSER MUST either complete the PASS or slow down out of the other DRIVER's BLIND SPOT, and not drive or linger in it.
  - C17 (PASS-PROC-11): WHEN passing, the PASSER SHOULD NOT drive or linger in the other driver's blind spot.
- **PASS-PROC-04** (strength; strength): C10 says "SHOULD check well ahead"; gold says "MUST check well ahead".
  - gold: WHEN preparing to pass on a two-lane road, the PASSER MUST check well ahead for signs and pavement markings of a NO-PASSING ZONE and check for oncoming traffic in the left lane.
  - C10 (PASS-PROC-04): WHEN the PASSER intends to pass on a two lane road, the PASSER SHOULD check well ahead for signs and pavement markings for no passing zones and check for oncoming traffic in the left lane.
- **PASS-PROC-05** (strength; strength): C11 says "SHOULD be sure" of time and space; gold says "MUST be sure".
  - gold: WHEN passing on a two-lane road, the PASSER MUST be sure there is enough time and space to overtake the car ahead and return to the right lane before an approaching car comes within 200 feet of the PASSER.
  - C11 (PASS-PROC-05): WHEN the PASSER intends to pass, the PASSER SHOULD be sure the PASSER has enough time and space to overtake the vehicle ahead and return to the right lane before an approaching car comes within 200 feet.
- **PASS-PROC-06** (exception; conditions and exceptions): C7/C12 lack gold's exception "UNLESS passing on a paved shoulder" for slowing, disabled or left-turning vehicles.
  - gold: WHEN passing on a two-lane road, the PASSER MUST pass on the left and not return to the right lane until the overtaken vehicle is safely cleared and visible in the rearview mirror, UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C7 (PASS-PROC-01): WHEN passing another vehicle on a two lane road, the PASSER MUST pass on the left.
  - C12 (PASS-PROC-06): WHEN the PASSER has completed a pass, the PASSER MUST NOT return to the right lane before the overtaken vehicle is visible in the PASSER's rearview mirror.
- **PASS-PROC-07** (exception; conditions and exceptions): C13/C14 lack gold's exception "UNLESS the PASSER passed on a paved shoulder".
  - gold: WHEN the PASSER has overtaken the vehicle being passed on a two-lane road, the PASSER MUST turn on the right turn signal, return to the right lane, and turn the signal off after the lane change is completed, UNLESS the PASSER passed on a paved shoulder a vehicle that was slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C13 (PASS-PROC-07): WHEN the PASSER returns to the right lane after a pass, the PASSER MUST turn on the right turn signal.
  - C14 (PASS-PROC-08): WHEN the PASSER has completed a lane change after passing, the PASSER MUST turn the signal off.
- **PASS-MARK-02** (condition; conditions and exceptions): C5 bans passing only for "SOLID YELLOW LINE"; gold also bans crossing when "crossing it is not safe".
  - gold: WHEN on a two-lane road with two-way traffic AND either the center line on the DRIVER's side is a SOLID YELLOW LINE or crossing it is not safe, the DRIVER MUST NOT cross the center line to pass.
  - C5 (PASS-LOC-05): WHEN a SOLID YELLOW LINE is on the PASSER's side of the road, the PASSER MUST NOT pass another vehicle.
- **PASS-MARK-03** (condition; conditions and exceptions): C6 applies when "the road has a double yellow line"; gold limits it to "a multi-lane HIGHWAY".
  - gold: WHEN on a multi-lane HIGHWAY with a DOUBLE YELLOW LINE, the DRIVER MUST NOT cross the DOUBLE YELLOW LINE to pass.
  - C6 (PASS-LOC-06): WHEN the road has a double yellow line, the PASSER MUST NOT cross the line to pass.
- **PASS-SIDE-01** (strength; strength): C18-C20 say "MAY pass on the right"; gold says "MAY ONLY pass on the right" under combined conditions.
  - gold: WHEN conditions permit doing so safely AND the road is one-way or is both clear of parked vehicles and other lane obstructions and wide enough for two or more lanes in each direction, the PASSER MAY ONLY pass on the right in a traffic lane.
  - C18 (PASS-RIGHT-01): WHEN conditions permit passing on the right safely, the PASSER MAY pass on the right.
  - C19 (PASS-RIGHT-02): WHEN the road is clear of parked vehicles or other lane obstructions AND is wide enough for two or more lanes in each direction, the PASSER MAY pass on the right.
  - C20 (PASS-RIGHT-03): WHEN the PASSER is on a one way road, the PASSER MAY pass on the right.
- **PASS-SIDE-02** (strength; strength): C21 says "MAY pass the vehicle on a paved shoulder"; gold says "MAY ONLY pass on a paved shoulder".
  - gold: WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on a paved shoulder.
  - C21 (PASS-RIGHT-04): WHEN the vehicle being passed is slowing or stopped on the main traveled portion of the highway OR is disabled OR is preparing to make a left turn, the PASSER MAY pass the vehicle on a paved shoulder.
- **PASS-BEING-03** (strength; strength): C25 says "SHOULD safely move as far to the right"; gold says "MUST safely move".
  - gold: WHEN being passed on the left AND the lanes are not marked, the DRIVER MUST safely move as far to the right as possible.
  - C25 (PASS-BEING-03): WHEN another vehicle is passing the DRIVER on the left AND the lanes are not marked, the DRIVER SHOULD safely move as far to the right as possible.
- **PASS-BEING-04** (strength; strength): C26 says "SHOULD make it as safe and easy"; gold says "MUST make it as safe and easy".
  - gold: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST make it as safe and easy as possible for the PASSER to pass.
  - C26 (PASS-BEING-04): WHEN another vehicle is passing the DRIVER, the DRIVER SHOULD make it as safe and easy as possible for the other driver to pass.

## Conflicting extracted rules (0)


## Missing gold rules (35)

- PASS-GEN-01: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
- PASS-GEN-07: WHEN driving on a road, the DRIVER MUST keep to the right side of the road, UNLESS passing another vehicle on a two- or three-lane street OR driving on a one-way street OR the right side of the road is blocked.
- PASS-GEN-08: WHEN on a roadway with more than one lane in the same direction AND a 'Left Lane for Passing Only' sign is posted, the DRIVER MUST NOT travel in the farthest left lane, UNLESS passing.
- PASS-GEN-09: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
- PASS-PROC-01: WHEN preparing to pass on a two-lane road, the PASSER MUST keep enough distance from the car in front to see ahead clearly.
- PASS-PROC-02: WHEN preparing to pass on a two-lane road, the PASSER MUST check the rearview mirror and side mirrors and look over the shoulder into the BLIND SPOT to make sure the roadway is clear and no other vehicles are passing the PASSER's vehicle.
- PASS-PROC-03: WHEN preparing to pass on a two-lane road, the PASSER MUST turn on the left turn signal to alert DRIVERS behind.
- PASS-LOC-01: WHEN there are two or more traffic lanes in each direction, the DRIVER MUST NOT drive on the left side of the road.
- PASS-LOC-05: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
- PASS-SIGN-02: WHEN passing a warning sign for a reverse curve, sharp turn, gradual curve, reverse sharp turn, sharp curve chevron, or winding road, the DRIVER MUST NOT pass other vehicles in the curve or winding section ahead.
- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.
- PASS-USER-01: WHEN approaching a school bus from either direction AND the bus is displaying alternately flashing red lights, the DRIVER MUST stop, UNLESS the school bus is on a different road OR the DRIVER is on a CONTROLLED-ACCESS HIGHWAY where the bus is stopped in a loading zone and pedestrians are not permitted to cross.
- PASS-USER-02: WHEN the DRIVER has stopped for a school bus displaying alternately flashing red lights, the DRIVER MUST NOT pass the school bus, UNLESS the school bus has resumed motion OR the DRIVER of the school bus signals the DRIVER to proceed OR the red lights are no longer flashing.
- PASS-USER-03: WHEN approaching a mail, delivery, or trash-collection vehicle stopped in the roadway, the DRIVER MUST proceed with caution and, if possible, change lanes before safely passing the vehicle.
- PASS-USER-04: WHEN about to pass a TRUCK, the PASSER MUST NOT move into the passing lane before checking front and rear, mirrors and BLIND SPOTS, and confirming the lane is clear and the road is a legal passing zone.
- PASS-USER-05: WHEN passing a TRUCK, the PASSER MUST let the DRIVER of the TRUCK know of the PASS by flashing the headlights.
- PASS-USER-06: WHEN passing a TRUCK, the PASSER MUST complete the PASS as quickly as possible and not stay alongside the TRUCK.
- PASS-USER-07: WHEN passing a TRUCK, the PASSER MUST NOT move back into the lane in front of the TRUCK, UNLESS the entire front of the TRUCK can be seen in the rearview mirror.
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

## Extra (no gold equivalent) (1)

- C28 (PASS-MARK-02): WHEN on a two lane rural road with two way traffic, the DRIVER MUST keep to the right of the yellow center line.

## Covered gold rules (10)

- PASS-GEN-03 ← C8
- PASS-GEN-05 ← C16
- PASS-LOC-02 ← C2
- PASS-LOC-03 ← C3
- PASS-LOC-04 ← C4
- PASS-MARK-01 ← C27, C5
- PASS-SIGN-01 ← C1
- PASS-SIDE-03 ← C22
- PASS-BEING-01 ← C23
- PASS-BEING-02 ← C24

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PASSER | PASSER |
| PASS | PASS |
| NO PASSING ZONE | NO-PASSING ZONE |
| BROKEN LINE | BROKEN LINE |
| SOLID YELLOW LINE | SOLID YELLOW LINE |
