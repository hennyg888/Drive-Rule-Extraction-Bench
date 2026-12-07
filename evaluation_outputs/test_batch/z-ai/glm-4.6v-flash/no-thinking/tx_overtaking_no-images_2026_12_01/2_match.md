# Semantic match: tx_overtaking_no-images_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-145306-eval-match-all` |
| Gold rules | 3 covered, 8 partial, 47 missing |
| Extracted rules (7) | 6 match, 0 conflict, 0 duplicate, 0 out of scope, 1 extra |

## Partial gold rules (8)

- **PASS-GEN-04** (condition; conditions and exceptions): C5 lists "tap horn" as an always-step; gold requires it only when "necessary to avoid surprising or to alert the DRIVER ahead".
  - gold: WHEN passing AND it is necessary to avoid surprising or to alert the DRIVER ahead, the PASSER MUST tap the horn.
  - C5 (PASS-PROC-01): WHEN on a two-lane road, the PASSER MUST follow steps: keep distance, check mirrors, signal, tap horn, pass left, return right, signal off.
- **PASS-PROC-01** (action; granularity): C5 says only "keep distance"; gold says "enough distance from the car in front to see ahead clearly".
  - gold: WHEN preparing to pass on a two-lane road, the PASSER MUST keep enough distance from the car in front to see ahead clearly.
  - C5 (PASS-PROC-01): WHEN on a two-lane road, the PASSER MUST follow steps: keep distance, check mirrors, signal, tap horn, pass left, return right, signal off.
- **PASS-PROC-02** (action; granularity): C5 says "check mirrors"; gold also requires to "look over the shoulder into the BLIND SPOT".
  - gold: WHEN preparing to pass on a two-lane road, the PASSER MUST check the rearview mirror and side mirrors and look over the shoulder into the BLIND SPOT to make sure the roadway is clear and no other vehicles are passing the PASSER's vehicle.
  - C5 (PASS-PROC-01): WHEN on a two-lane road, the PASSER MUST follow steps: keep distance, check mirrors, signal, tap horn, pass left, return right, signal off.
- **PASS-LOC-02** (action; faithfulness): C2 says "MUST NOT pass any vehicle"; gold says "MUST NOT drive on the left side of the road".
  - gold: WHEN within 100 feet of or crossing an intersection or railroad crossing, the DRIVER MUST NOT drive on the left side of the road.
  - C2 (PASS-LOC-02): WHEN within 100 feet of an intersection or railroad crossing, the PASSER MUST NOT pass any vehicle.
- **PASS-LOC-03** (condition; conditions and exceptions): C3 lists only "hill, curve"; gold adds "any other place where vision is limited".
  - gold: WHEN on a hill, curve, or any other place where vision is limited, the DRIVER MUST NOT drive on the left side of the road.
  - C3 (PASS-LOC-03): WHEN on a hill, curve, or bridge, the PASSER MUST NOT pass any vehicle.
- **PASS-LOC-04** (condition; conditions and exceptions): C3 says "on a ... bridge"; gold says "within 100 feet of a bridge, viaduct, or tunnel".
  - gold: WHEN within 100 feet of a bridge, viaduct, or tunnel, the DRIVER MUST NOT drive on the left side of the road.
  - C3 (PASS-LOC-03): WHEN on a hill, curve, or bridge, the PASSER MUST NOT pass any vehicle.
- **PASS-SIDE-01** (condition; conditions and exceptions): C4 requires clear AND wide AND "one-way"; gold allows "one-way or ... clear ... and wide enough".
  - gold: WHEN conditions permit doing so safely AND the road is one-way or is both clear of parked vehicles and other lane obstructions and wide enough for two or more lanes in each direction, the PASSER MAY ONLY pass on the right in a traffic lane.
  - C4 (PASS-SIDE-01): WHEN the road is clear of parked vehicles or other lane obstructions AND is wide enough for two or more lanes in each direction AND you are on a one-way road OR you may pass on a paved shoulder when the vehicle you are passing is slowing or stopped on the main traveled portion of the highway, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on the right.
- **PASS-SIDE-02** (condition; granularity): C4 merges the shoulder case into "pass on the right" without "conditions permit doing so safely"; gold permits "pass on a paved shoulder" only.
  - gold: WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on a paved shoulder.
  - C4 (PASS-SIDE-01): WHEN the road is clear of parked vehicles or other lane obstructions AND is wide enough for two or more lanes in each direction AND you are on a one-way road OR you may pass on a paved shoulder when the vehicle you are passing is slowing or stopped on the main traveled portion of the highway, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on the right.

## Conflicting extracted rules (0)


## Missing gold rules (47)

- PASS-GEN-01: WHEN it is not safe to pass, the DRIVER MUST be patient and wait until the time is right before passing.
- PASS-GEN-02: WHEN about to pass, the PASSER MUST make certain the way is clear.
- PASS-GEN-03: WHEN changing lanes to pass, the PASSER MUST give the proper signal before changing lanes.
- PASS-GEN-05: WHEN returning to the original lane after a PASS, the PASSER SHOULD NOT cut in too quickly.
- PASS-GEN-07: WHEN driving on a road, the DRIVER MUST keep to the right side of the road, UNLESS passing another vehicle on a two- or three-lane street OR driving on a one-way street OR the right side of the road is blocked.
- PASS-GEN-08: WHEN on a roadway with more than one lane in the same direction AND a 'Left Lane for Passing Only' sign is posted, the DRIVER MUST NOT travel in the farthest left lane, UNLESS passing.
- PASS-GEN-09: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
- PASS-PROC-04: WHEN preparing to pass on a two-lane road, the PASSER MUST check well ahead for signs and pavement markings of a NO-PASSING ZONE and check for oncoming traffic in the left lane.
- PASS-PROC-05: WHEN passing on a two-lane road, the PASSER MUST be sure there is enough time and space to overtake the car ahead and return to the right lane before an approaching car comes within 200 feet of the PASSER.
- PASS-PROC-06: WHEN passing on a two-lane road, the PASSER MUST pass on the left and not return to the right lane until the overtaken vehicle is safely cleared and visible in the rearview mirror, UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
- PASS-PROC-07: WHEN the PASSER has overtaken the vehicle being passed on a two-lane road, the PASSER MUST turn on the right turn signal, return to the right lane, and turn the signal off after the lane change is completed, UNLESS the PASSER passed on a paved shoulder a vehicle that was slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
- PASS-LOC-01: WHEN there are two or more traffic lanes in each direction, the DRIVER MUST NOT drive on the left side of the road.
- PASS-LOC-05: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
- PASS-MARK-01: WHEN the line the PASSER would cross to pass another vehicle is a BROKEN LINE AND it is safe, the PASSER MAY cross it, UNLESS a SOLID YELLOW LINE is on the PASSER's side of the center line.
- PASS-MARK-02: WHEN on a two-lane road with two-way traffic AND either the center line on the DRIVER's side is a SOLID YELLOW LINE or crossing it is not safe, the DRIVER MUST NOT cross the center line to pass.
- PASS-MARK-03: WHEN on a multi-lane HIGHWAY with a DOUBLE YELLOW LINE, the DRIVER MUST NOT cross the DOUBLE YELLOW LINE to pass.
- PASS-SIGN-01: WHEN in a NO-PASSING ZONE marked for the DRIVER's direction by a 'No Passing Zone' pennant sign or a 'Do Not Pass' sign, the DRIVER MUST NOT pass other vehicles.
- PASS-SIGN-02: WHEN passing a warning sign for a reverse curve, sharp turn, gradual curve, reverse sharp turn, sharp curve chevron, or winding road, the DRIVER MUST NOT pass other vehicles in the curve or winding section ahead.
- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.
- PASS-SIDE-03: WHEN passing on the right, the PASSER MUST NOT drive off the paved portion of the HIGHWAY.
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
- PASS-BEING-01: WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST NOT increase speed.
- PASS-BEING-03: WHEN being passed on the left AND the lanes are not marked, the DRIVER MUST safely move as far to the right as possible.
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

## Extra (no gold equivalent) (1)

- C1 (PASS-LOC-01): WHEN within 30 metres of a PEDESTRIAN CROSSOVER, the PASSER MUST NOT pass any vehicle.

## Covered gold rules (3)

- PASS-GEN-06 ← C7
- PASS-PROC-03 ← C5
- PASS-BEING-02 ← C6

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PASSER | PASSER |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| NO PASSING ZONE | NO-PASSING ZONE |
