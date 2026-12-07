# Semantic match: tx_overtaking_full-corpus_2026_11_29

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/tx_overtaking_full-corpus_2026_11_29.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 9 covered, 11 partial, 38 missing |
| Extracted rules (12) | 11 match, 0 conflict, 0 duplicate, 1 out of scope, 0 extra |

## Partial gold rules (11)

- **PASS-GEN-02** (condition; conditions and exceptions): C3 limits it to "preparing to pass on a two-lane road"; gold applies "WHEN about to pass" generally.
  - gold: WHEN about to pass, the PASSER MUST make certain the way is clear.
  - C3 (OVRT-PROC-01): WHEN preparing to pass on a two-lane road, the PASSER MUST make certain the way is clear AND check the rearview mirror, side mirrors, and blind spot AND turn on the left turn signal.
- **PASS-GEN-03** (condition; conditions and exceptions): C3 requires the signal only "on a two-lane road"; gold applies "WHEN changing lanes to pass" on any road.
  - gold: WHEN changing lanes to pass, the PASSER MUST give the proper signal before changing lanes.
  - C3 (OVRT-PROC-01): WHEN preparing to pass on a two-lane road, the PASSER MUST make certain the way is clear AND check the rearview mirror, side mirrors, and blind spot AND turn on the left turn signal.
- **PASS-GEN-06** (strength; strength): C9 says "SHOULD NOT linger in the other driver's BLIND SPOT"; gold says "MUST either complete the PASS or slow down".
  - gold: WHEN passing another vehicle, the PASSER MUST either complete the PASS or slow down out of the other DRIVER's BLIND SPOT, and not drive or linger in it.
  - C9 (OVRT-SPOT-01): WHEN passing another vehicle, the PASSER SHOULD NOT linger in the other driver's BLIND SPOT.
- **PASS-GEN-07** (condition; conditions and exceptions): C1 applies only "WHEN driving on a two-lane road"; gold applies "WHEN driving on a road" generally.
  - gold: WHEN driving on a road, the DRIVER MUST keep to the right side of the road, UNLESS passing another vehicle on a two- or three-lane street OR driving on a one-way street OR the right side of the road is blocked.
  - C1 (OVRT-GEN-01): WHEN driving on a two-lane road, the DRIVER MUST keep to the right side of the road, UNLESS passing another vehicle OR driving on a one-way street OR the right side of the road is blocked.
- **PASS-PROC-06** (exception; conditions and exceptions): C4 has no exception; gold adds "UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped".
  - gold: WHEN passing on a two-lane road, the PASSER MUST pass on the left and not return to the right lane until the overtaken vehicle is safely cleared and visible in the rearview mirror, UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C4 (OVRT-PROC-02): WHEN passing on a two-lane road, the PASSER MUST have enough time and space to overtake the PASSED VEHICLE and return to the right lane before an approaching car comes within 200 feet AND wait until the PASSED VEHICLE is visible in the rearview mirror before returning to the right lane.
- **PASS-LOC-02** (condition; conditions and exceptions): C2 says "within 100 feet of an intersection OR crossing a railroad crossing"; gold covers "within 100 feet of or crossing" both.
  - gold: WHEN within 100 feet of or crossing an intersection or railroad crossing, the DRIVER MUST NOT drive on the left side of the road.
  - C2 (OVRT-LOC-01): WHEN in a NO PASSING ZONE OR within 100 feet of an intersection OR crossing a railroad crossing OR on a hill or curve with limited vision OR within 100 feet of a bridge, viaduct, or tunnel OR on a road with two or more lanes in each direction, the DRIVER MUST NOT drive on the left side of the road to pass.
- **PASS-LOC-03** (condition; conditions and exceptions): C2 says "hill or curve with limited vision"; gold adds "or any other place where vision is limited".
  - gold: WHEN on a hill, curve, or any other place where vision is limited, the DRIVER MUST NOT drive on the left side of the road.
  - C2 (OVRT-LOC-01): WHEN in a NO PASSING ZONE OR within 100 feet of an intersection OR crossing a railroad crossing OR on a hill or curve with limited vision OR within 100 feet of a bridge, viaduct, or tunnel OR on a road with two or more lanes in each direction, the DRIVER MUST NOT drive on the left side of the road to pass.
- **PASS-MARK-02** (condition; conditions and exceptions): C2 bans passing in a NO PASSING ZONE (solid yellow); gold also bans crossing when "crossing it is not safe".
  - gold: WHEN on a two-lane road with two-way traffic AND either the center line on the DRIVER's side is a SOLID YELLOW LINE or crossing it is not safe, the DRIVER MUST NOT cross the center line to pass.
  - C2 (OVRT-LOC-01): WHEN in a NO PASSING ZONE OR within 100 feet of an intersection OR crossing a railroad crossing OR on a hill or curve with limited vision OR within 100 feet of a bridge, viaduct, or tunnel OR on a road with two or more lanes in each direction, the DRIVER MUST NOT drive on the left side of the road to pass.
- **PASS-SIDE-01** (condition; conditions and exceptions): C5 allows passing on the right whenever "conditions permit safe passage"; gold MAY ONLY when road is one-way or multi-lane unobstructed.
  - gold: WHEN conditions permit doing so safely AND the road is one-way or is both clear of parked vehicles and other lane obstructions and wide enough for two or more lanes in each direction, the PASSER MAY ONLY pass on the right in a traffic lane.
  - C5 (OVRT-SIDE-01): WHEN conditions permit safe passage on the right, the DRIVER MAY pass on the right.
- **PASS-USER-06** (strength; strength): C10 says "SHOULD complete the pass as quickly as possible"; gold says "MUST complete the PASS as quickly as possible".
  - gold: WHEN passing a TRUCK, the PASSER MUST complete the PASS as quickly as possible and not stay alongside the TRUCK.
  - C10 (OVRT-TRUCK-01): WHEN passing a truck, the PASSER SHOULD complete the pass as quickly as possible AND not stay alongside the truck.
- **PASS-BEING-03** (strength; strength): C8 says "SHOULD safely move as far to the right"; gold says "MUST safely move as far to the right".
  - gold: WHEN being passed on the left AND the lanes are not marked, the DRIVER MUST safely move as far to the right as possible.
  - C8 (OVRT-BEING-02): WHEN being passed on the left on unmarked lanes, the DRIVER SHOULD safely move as far to the right as possible.

## Conflicting extracted rules (0)


## Missing gold rules (38)

- PASS-GEN-01: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
- PASS-GEN-04: WHEN passing AND it is necessary to avoid surprising or to alert the DRIVER ahead, the PASSER MUST tap the horn.
- PASS-GEN-05: WHEN returning to the original lane after a PASS, the PASSER SHOULD NOT cut in too quickly.
- PASS-GEN-08: WHEN on a roadway with more than one lane in the same direction AND a 'Left Lane for Passing Only' sign is posted, the DRIVER MUST NOT travel in the farthest left lane, UNLESS passing.
- PASS-GEN-09: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
- PASS-PROC-01: WHEN preparing to pass on a two-lane road, the PASSER MUST keep enough distance from the car in front to see ahead clearly.
- PASS-PROC-04: WHEN preparing to pass on a two-lane road, the PASSER MUST check well ahead for signs and pavement markings of a NO-PASSING ZONE and check for oncoming traffic in the left lane.
- PASS-PROC-07: WHEN the PASSER has overtaken the vehicle being passed on a two-lane road, the PASSER MUST turn on the right turn signal, return to the right lane, and turn the signal off after the lane change is completed, UNLESS the PASSER passed on a paved shoulder a vehicle that was slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
- PASS-LOC-05: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
- PASS-MARK-01: WHEN the line the PASSER would cross to pass another vehicle is a BROKEN LINE AND it is safe, the PASSER MAY cross it, UNLESS a SOLID YELLOW LINE is on the PASSER's side of the center line.
- PASS-MARK-03: WHEN on a multi-lane HIGHWAY with a DOUBLE YELLOW LINE, the DRIVER MUST NOT cross the DOUBLE YELLOW LINE to pass.
- PASS-SIGN-02: WHEN passing a warning sign for a reverse curve, sharp turn, gradual curve, reverse sharp turn, sharp curve chevron, or winding road, the DRIVER MUST NOT pass other vehicles in the curve or winding section ahead.
- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.
- PASS-SIDE-02: WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on a paved shoulder.
- PASS-USER-01: WHEN approaching a school bus from either direction AND the bus is displaying alternately flashing red lights, the DRIVER MUST stop, UNLESS the school bus is on a different road OR the DRIVER is on a CONTROLLED-ACCESS HIGHWAY where the bus is stopped in a loading zone and pedestrians are not permitted to cross.
- PASS-USER-02: WHEN the DRIVER has stopped for a school bus displaying alternately flashing red lights, the DRIVER MUST NOT pass the school bus, UNLESS the school bus has resumed motion OR the DRIVER of the school bus signals the DRIVER to proceed OR the red lights are no longer flashing.
- PASS-USER-03: WHEN approaching a mail, delivery, or trash-collection vehicle stopped in the roadway, the DRIVER MUST proceed with caution and, if possible, change lanes before safely passing the vehicle.
- PASS-USER-04: WHEN about to pass a TRUCK, the PASSER MUST NOT move into the passing lane before checking front and rear, mirrors and BLIND SPOTS, and confirming the lane is clear and the road is a legal passing zone.
- PASS-USER-05: WHEN passing a TRUCK, the PASSER MUST let the DRIVER of the TRUCK know of the PASS by flashing the headlights.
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
- PASS-BEING-02: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST stay in the DRIVER's lane.
- PASS-BEING-04: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST make it as safe and easy as possible for the PASSER to pass.
- PASS-BEING-05: WHEN a TRUCK is passing the DRIVER's vehicle, the DRIVER MUST keep to the side of the DRIVER's lane farther from the passing TRUCK.
- PASS-BEING-06: WHEN a TRUCK is passing the DRIVER's vehicle, the DRIVER SHOULD slightly reduce speed.
- PASS-BEING-07: WHEN being passed by another vehicle, the DRIVER of a TRUCK SHOULD stay to the side of the lane farther from the passing vehicle.
- PASS-BEING-08: WHEN another DRIVER is trying to pass or enter the DRIVER's lane, the DRIVER MUST NOT intentionally slow down, slam on the brakes, or speed up to keep that DRIVER from passing or entering.
- PASS-BEING-09: WHEN driving on a FREEWAY in any lane except the right lane used for slower traffic, the DRIVER SHOULD be prepared to move to another lane to allow faster traffic to pass.
- PASS-BEING-10: WHEN having passed another vehicle AND returning to that vehicle's lane, the DRIVER of a TRUCK SHOULD signal.

## Duplicates (0)

None.

## Out of scope (1)

- C12 (OVRT-MOTO-01): WHEN following a motorcycle, the DRIVER SHOULD allow at least four to six seconds of following distance. — about following distance behind a motorcycle, not passing

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (9)

- PASS-PROC-02 ← C3
- PASS-PROC-03 ← C3
- PASS-PROC-05 ← C4
- PASS-LOC-01 ← C2
- PASS-LOC-04 ← C2
- PASS-SIGN-01 ← C2
- PASS-SIDE-03 ← C6
- PASS-USER-07 ← C11
- PASS-BEING-01 ← C7

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| PASSED VEHICLE | (no gold equivalent) |
| NO PASSING ZONE | NO-PASSING ZONE |
| BLIND SPOT | BLIND SPOT |
