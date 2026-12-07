# Semantic match: tx_overtaking_no-images_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 11 covered, 9 partial, 38 missing |
| Extracted rules (25) | 22 match, 0 conflict, 0 duplicate, 0 out of scope, 3 extra |

## Partial gold rules (9)

- **PASS-GEN-06** (strength; strength): C25 says "SHOULD NOT drive or linger"; gold says "MUST ... not drive or linger in it".
  - gold: WHEN passing another vehicle, the PASSER MUST either complete the PASS or slow down out of the other DRIVER's BLIND SPOT, and not drive or linger in it.
  - C25 (PASS-BEING-04): WHEN passing another vehicle, the PASSER SHOULD NOT drive or linger in the other driver's blind spot.
- **PASS-PROC-04** (action; faithfulness): C13 only says "check well ahead for signs and pavement markings"; gold also requires "check for oncoming traffic in the left lane".
  - gold: WHEN preparing to pass on a two-lane road, the PASSER MUST check well ahead for signs and pavement markings of a NO-PASSING ZONE and check for oncoming traffic in the left lane.
  - C13 (PASS-PROC-03): WHEN about to pass, the PASSER MUST check well ahead for signs and pavement markings for NO PASSING ZONE.
- **PASS-PROC-06** (exception; conditions and exceptions): C15 "MUST pass on the left" has no exception; gold adds "UNLESS passing on a paved shoulder" for slowing/disabled/left-turning vehicles.
  - gold: WHEN passing on a two-lane road, the PASSER MUST pass on the left and not return to the right lane until the overtaken vehicle is safely cleared and visible in the rearview mirror, UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C15 (PASS-PROC-05): WHEN passing on a two-lane road, the PASSER MUST pass on the left.
  - C16 (PASS-PROC-06): WHEN returning to the right lane after passing, the PASSER MUST wait until the overtaken vehicle can be seen in the rearview mirror.
- **PASS-PROC-07** (action; faithfulness): C17 omits gold's "turn the signal off after the lane change is completed".
  - gold: WHEN the PASSER has overtaken the vehicle being passed on a two-lane road, the PASSER MUST turn on the right turn signal, return to the right lane, and turn the signal off after the lane change is completed, UNLESS the PASSER passed on a paved shoulder a vehicle that was slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C17 (PASS-PROC-07): WHEN returning to the right lane after passing, the PASSER MUST turn on right turn signal and return to the right lane.
- **PASS-MARK-02** (condition; conditions and exceptions): C8 bans crossing only when "a solid yellow line is on the DRIVER's side"; gold also bans it when "crossing it is not safe".
  - gold: WHEN on a two-lane road with two-way traffic AND either the center line on the DRIVER's side is a SOLID YELLOW LINE or crossing it is not safe, the DRIVER MUST NOT cross the center line to pass.
  - C8 (PASS-MARK-01): WHEN a solid yellow line is on the DRIVER's side of the road, the DRIVER MUST NOT cross the line to pass.
- **PASS-SIGN-01** (condition; conditions and exceptions): C6 applies only when "a Do Not Pass sign is posted"; gold also includes the "'No Passing Zone' pennant sign".
  - gold: WHEN in a NO-PASSING ZONE marked for the DRIVER's direction by a 'No Passing Zone' pennant sign or a 'Do Not Pass' sign, the DRIVER MUST NOT pass other vehicles.
  - C6 (PASS-LOC-06): WHEN a Do Not Pass sign is posted, the DRIVER MUST NOT pass another vehicle.
- **PASS-SIDE-01** (strength; strength): C18/C19 say "MAY pass on the right"; gold says "MAY ONLY pass on the right", forbidding it otherwise.
  - gold: WHEN conditions permit doing so safely AND the road is one-way or is both clear of parked vehicles and other lane obstructions and wide enough for two or more lanes in each direction, the PASSER MAY ONLY pass on the right in a traffic lane.
  - C18 (PASS-SIDE-01): WHEN on a one-way road, the PASSER MAY pass on the right.
  - C19 (PASS-SIDE-02): WHEN the road is clear of parked vehicles or other lane obstructions and is wide enough for two or more lanes in each direction, the PASSER MAY pass on the right.
- **PASS-SIDE-02** (strength; strength): C20 says "MAY pass on a paved shoulder"; gold says "MAY ONLY pass on a paved shoulder" in these cases.
  - gold: WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on a paved shoulder.
  - C20 (PASS-SIDE-03): WHEN a vehicle ahead is slowing or stopped on the main traveled portion, disabled, or preparing to make a left turn, the PASSER MAY pass on a paved shoulder.
- **PASS-BEING-03** (strength; strength): C24 says "SHOULD safely move as far to the right"; gold says "MUST safely move".
  - gold: WHEN being passed on the left AND the lanes are not marked, the DRIVER MUST safely move as far to the right as possible.
  - C24 (PASS-BEING-03): WHEN being passed on the left and lanes are not marked, the DRIVER SHOULD safely move as far to the right as possible.

## Conflicting extracted rules (0)


## Missing gold rules (38)

- PASS-GEN-01: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
- PASS-GEN-02: WHEN about to pass, the PASSER MUST make certain the way is clear.
- PASS-GEN-04: WHEN passing AND it is necessary to avoid surprising or to alert the DRIVER ahead, the PASSER MUST tap the horn.
- PASS-GEN-05: WHEN returning to the original lane after a PASS, the PASSER SHOULD NOT cut in too quickly.
- PASS-GEN-07: WHEN driving on a road, the DRIVER MUST keep to the right side of the road, UNLESS passing another vehicle on a two- or three-lane street OR driving on a one-way street OR the right side of the road is blocked.
- PASS-GEN-08: WHEN on a roadway with more than one lane in the same direction AND a 'Left Lane for Passing Only' sign is posted, the DRIVER MUST NOT travel in the farthest left lane, UNLESS passing.
- PASS-GEN-09: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
- PASS-PROC-01: WHEN preparing to pass on a two-lane road, the PASSER MUST keep enough distance from the car in front to see ahead clearly.
- PASS-PROC-03: WHEN preparing to pass on a two-lane road, the PASSER MUST turn on the left turn signal to alert DRIVERS behind.
- PASS-LOC-05: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
- PASS-MARK-03: WHEN on a multi-lane HIGHWAY with a DOUBLE YELLOW LINE, the DRIVER MUST NOT cross the DOUBLE YELLOW LINE to pass.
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
- PASS-BEING-04: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST make it as safe and easy as possible for the PASSER to pass.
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

## Extra (no gold equivalent) (3)

- C1 (PASS-LOC-01): WHEN pavement markings or signs prohibit driving on the left, the DRIVER MUST NOT drive on the left side of the road.
- C7 (PASS-LOC-07): WHEN a Do Not Cross Yellow Lines sign is posted, the DRIVER MUST NOT pass another vehicle.
- C10 (PASS-MARK-03): WHEN on a two-lane rural road with two-way traffic, the DRIVER MUST keep to the right of the yellow center line.

## Covered gold rules (11)

- PASS-GEN-03 ← C11
- PASS-PROC-02 ← C12
- PASS-PROC-05 ← C14
- PASS-LOC-01 ← C5
- PASS-LOC-02 ← C2
- PASS-LOC-03 ← C3
- PASS-LOC-04 ← C4
- PASS-MARK-01 ← C9, C8
- PASS-SIDE-03 ← C21
- PASS-BEING-01 ← C22
- PASS-BEING-02 ← C23

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| NO PASSING ZONE | NO-PASSING ZONE |
