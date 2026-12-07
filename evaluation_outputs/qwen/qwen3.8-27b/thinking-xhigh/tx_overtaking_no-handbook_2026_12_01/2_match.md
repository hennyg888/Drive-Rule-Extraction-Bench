# Semantic match: tx_overtaking_no-handbook_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/tx_overtaking_no-handbook_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | tx · overtaking · no-handbook |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-063022-eval-match-all-tx-overtaking` |
| Gold rules | 8 covered, 8 partial, 42 missing |
| Extracted rules (32) | 21 match, 2 conflict, 0 duplicate, 0 out of scope, 9 extra |

## Partial gold rules (8)

- **PASS-PROC-05** (condition; conditions and exceptions): C3 requires completing "before reaching the approaching vehicle"; gold requires returning before it "comes within 200 feet".
  - gold: WHEN passing on a two-lane road, the PASSER MUST be sure there is enough time and space to overtake the car ahead and return to the right lane before an approaching car comes within 200 feet of the PASSER.
  - C3 (PASS-GEN-03): WHEN a vehicle is approaching from the opposite direction AND the DRIVER intends to pass another vehicle in the same direction, the DRIVER MUST NOT pass the vehicle UNLESS the pass can be completed before reaching the approaching vehicle.
- **PASS-PROC-06** (exception; conditions and exceptions): C6/C8 lack the gold exception "UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped".
  - gold: WHEN passing on a two-lane road, the PASSER MUST pass on the left and not return to the right lane until the overtaken vehicle is safely cleared and visible in the rearview mirror, UNLESS passing on a paved shoulder when the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
  - C6 (PASS-SIDE-01): WHEN the DRIVER passes a vehicle proceeding in the same direction on a highway with one lane for each direction, the DRIVER MUST pass the vehicle on the left.
  - C8 (PASS-PROC-01): WHEN the DRIVER is completing a pass AND the DRIVER is returning to the original lane, the DRIVER MUST NOT return to the original lane until the vehicle being passed can be seen in the rearview mirror.
- **PASS-LOC-02** (condition; conditions and exceptions): C16 uses "within 200 feet of an intersection"; gold says "within 100 feet of or crossing an intersection".
  - gold: WHEN within 100 feet of or crossing an intersection or railroad crossing, the DRIVER MUST NOT drive on the left side of the road.
  - C16 (PASS-LOC-01): WHEN the DRIVER is within 200 feet of an intersection, the DRIVER MUST NOT pass another vehicle.
  - C17 (PASS-LOC-02): WHEN the DRIVER is within 100 feet of a railroad crossing, the DRIVER MUST NOT pass another vehicle.
- **PASS-LOC-03** (condition; conditions and exceptions): C18 limits to "hill or curve where the view is less than 500 feet"; gold covers "any other place where vision is limited".
  - gold: WHEN on a hill, curve, or any other place where vision is limited, the DRIVER MUST NOT drive on the left side of the road.
  - C18 (PASS-LOC-03): WHEN the DRIVER is on a hill or curve where the view is less than 500 feet, the DRIVER MUST NOT pass another vehicle.
- **PASS-LOC-05** (action; faithfulness): C4 only forbids passing in a left turn lane; gold also forbids using it "as a through-traffic lane".
  - gold: WHEN on a road with a CENTER LEFT-TURN LANE, the DRIVER MUST NOT use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane.
  - C4 (PASS-GEN-04): WHEN the DRIVER is in a LEFT TURN LANE, the DRIVER MUST NOT pass another vehicle.
- **PASS-USER-01** (exception; conditions and exceptions): Candidates exempt oncoming drivers on any "DIVIDED HIGHWAY"; gold exempts only "different road" or "CONTROLLED-ACCESS HIGHWAY" loading zone.
  - gold: WHEN approaching a school bus from either direction AND the bus is displaying alternately flashing red lights, the DRIVER MUST stop, UNLESS the school bus is on a different road OR the DRIVER is on a CONTROLLED-ACCESS HIGHWAY where the bus is stopped in a loading zone and pedestrians are not permitted to cross.
  - C22 (PASS-USER-01): WHEN a SCHOOL BUS is stopped with flashing red lights and an extended stop-sign arm AND the DRIVER is approaching from behind the SCHOOL BUS, the DRIVER MUST stop and remain stopped until the red lights stop flashing and the stop-sign arm is withdrawn.
  - C24 (PASS-USER-03): WHEN a SCHOOL BUS is stopped with flashing red lights and an extended stop-sign arm AND the DRIVER is approaching from the front of the SCHOOL BUS on a highway that is not a DIVIDED HIGHWAY, the DRIVER MUST stop and remain stopped until the red lights stop flashing and the stop-sign arm is withdrawn.
- **PASS-USER-02** (exception; conditions and exceptions): C23/C25 omit gold exceptions "school bus has resumed motion" and "DRIVER of the school bus signals the DRIVER to proceed".
  - gold: WHEN the DRIVER has stopped for a school bus displaying alternately flashing red lights, the DRIVER MUST NOT pass the school bus, UNLESS the school bus has resumed motion OR the DRIVER of the school bus signals the DRIVER to proceed OR the red lights are no longer flashing.
  - C23 (PASS-USER-02): WHEN a SCHOOL BUS is stopped with flashing red lights and an extended stop-sign arm AND the DRIVER is approaching from behind the SCHOOL BUS, the DRIVER MUST NOT pass the SCHOOL BUS UNLESS the red lights have stopped flashing AND the stop-sign arm has been withdrawn.
  - C25 (PASS-USER-04): WHEN a SCHOOL BUS is stopped with flashing red lights and an extended stop-sign arm AND the DRIVER is approaching from the front of the SCHOOL BUS on a highway that is not a DIVIDED HIGHWAY, the DRIVER MUST NOT pass the SCHOOL BUS UNLESS the red lights have stopped flashing AND the stop-sign arm has been withdrawn.
- **PASS-BEING-03** (condition; conditions and exceptions): C30 applies to any pass, "keep to the right"; gold applies when "lanes are not marked" and requires moving "as far to the right as possible".
  - gold: WHEN being passed on the left AND the lanes are not marked, the DRIVER MUST safely move as far to the right as possible.
  - C30 (PASS-BEING-01): WHEN another vehicle is passing the DRIVER's vehicle, the DRIVER MUST keep to the right until the pass is complete.

## Conflicting extracted rules (2)

- **C5 (PASS-GEN-05): WHEN passing another vehicle would require driving on the shoulder of the highway, the DRIVER MUST NOT pass the vehicle by driving on the shoulder.** (action; faithfulness): C5 says "MUST NOT pass the vehicle by driving on the shoulder"; gold says PASSER "MAY ONLY pass on a paved shoulder" in listed cases.
  - gold PASS-SIDE-02: WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on a paved shoulder.
- **C26 (PASS-USER-05): WHEN a SCHOOL BUS is stopped with flashing red lights and an extended stop-sign arm AND the DRIVER is approaching from the front of the SCHOOL BUS on a DIVIDED HIGHWAY AND the pass can be completed safely, the DRIVER MAY pass the SCHOOL BUS.** (exception; conditions and exceptions): C26 says oncoming driver on a "DIVIDED HIGHWAY" "MAY pass"; gold requires stopping from either direction except on a different road or controlled-access loading zone.
  - gold PASS-USER-01: WHEN approaching a school bus from either direction AND the bus is displaying alternately flashing red lights, the DRIVER MUST stop, UNLESS the school bus is on a different road OR the DRIVER is on a CONTROLLED-ACCESS HIGHWAY where the bus is stopped in a loading zone and pedestrians are not permitted to cross.

## Missing gold rules (42)

- PASS-GEN-02: WHEN about to pass, the PASSER MUST make certain the way is clear.
- PASS-GEN-04: WHEN passing AND it is necessary to avoid surprising or to alert the DRIVER ahead, the PASSER MUST tap the horn.
- PASS-GEN-05: WHEN returning to the original lane after a PASS, the PASSER SHOULD NOT cut in too quickly.
- PASS-GEN-06: WHEN passing another vehicle, the PASSER MUST either complete the PASS or slow down out of the other DRIVER's BLIND SPOT, and not drive or linger in it.
- PASS-GEN-07: WHEN driving on a road, the DRIVER MUST keep to the right side of the road, UNLESS passing another vehicle on a two- or three-lane street OR driving on a one-way street OR the right side of the road is blocked.
- PASS-GEN-08: WHEN on a roadway with more than one lane in the same direction AND a 'Left Lane for Passing Only' sign is posted, the DRIVER MUST NOT travel in the farthest left lane, UNLESS passing.
- PASS-GEN-09: WHEN passing other vehicles on a multi-lane FREEWAY, the PASSER MUST use the middle or left lane.
- PASS-PROC-01: WHEN preparing to pass on a two-lane road, the PASSER MUST keep enough distance from the car in front to see ahead clearly.
- PASS-PROC-02: WHEN preparing to pass on a two-lane road, the PASSER MUST check the rearview mirror and side mirrors and look over the shoulder into the BLIND SPOT to make sure the roadway is clear and no other vehicles are passing the PASSER's vehicle.
- PASS-PROC-03: WHEN preparing to pass on a two-lane road, the PASSER MUST turn on the left turn signal to alert DRIVERS behind.
- PASS-PROC-04: WHEN preparing to pass on a two-lane road, the PASSER MUST check well ahead for signs and pavement markings of a NO-PASSING ZONE and check for oncoming traffic in the left lane.
- PASS-PROC-07: WHEN the PASSER has overtaken the vehicle being passed on a two-lane road, the PASSER MUST turn on the right turn signal, return to the right lane, and turn the signal off after the lane change is completed, UNLESS the PASSER passed on a paved shoulder a vehicle that was slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn.
- PASS-LOC-01: WHEN there are two or more traffic lanes in each direction, the DRIVER MUST NOT drive on the left side of the road.
- PASS-LOC-04: WHEN within 100 feet of a bridge, viaduct, or tunnel, the DRIVER MUST NOT drive on the left side of the road.
- PASS-SIGN-02: WHEN passing a warning sign for a reverse curve, sharp turn, gradual curve, reverse sharp turn, sharp curve chevron, or winding road, the DRIVER MUST NOT pass other vehicles in the curve or winding section ahead.
- PASS-SIGN-03: WHEN a sign shows two arrows pointing down to the left and right at a traffic island or obstruction, the DRIVER MAY pass on either side of the traffic island or obstruction.
- PASS-SIGN-04: WHEN a barricade or vertical panel has diagonal stripes sloping downward to one side, the DRIVER SHOULD bear to the side to which the stripes slope downward.
- PASS-SIDE-02: WHEN conditions permit doing so safely AND the vehicle being passed is slowing or stopped on the main traveled portion of the HIGHWAY, disabled, or preparing to make a left turn, the PASSER MAY ONLY pass on a paved shoulder.
- PASS-SIDE-03: WHEN passing on the right, the PASSER MUST NOT drive off the paved portion of the HIGHWAY.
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

## Out of scope (0)

None.

## Extra (no gold equivalent) (9)

- C9 (PASS-PROC-02): WHEN the DRIVER is passing another vehicle, the DRIVER MUST NOT stop the vehicle in the passing lane UNLESS an emergency requires stopping.
- C13 (PASS-MARK-04): WHEN the lane line to the left of the DRIVER's lane is a SOLID WHITE LINE, the DRIVER MUST NOT pass a vehicle by crossing the SOLID WHITE LINE.
- C19 (PASS-LOC-04): WHEN the DRIVER is within 100 feet of the nearest end of an overhead or stand-mounted traffic signal or stop sign, the DRIVER MUST NOT pass another vehicle.
- C20 (PASS-LOC-05): WHEN a vehicle is stopped at a crosswalk or sidewalk crossing to yield the right-of-way to a pedestrian, the DRIVER MUST NOT pass the vehicle.
- C21 (PASS-LOC-06): WHEN a vehicle is stopped at a railroad crossing, the DRIVER MUST NOT pass the vehicle.
- C27 (PASS-USER-06): WHEN the DRIVER of a motor vehicle overtakes and passes a BICYCLIST proceeding in the same direction, the DRIVER of a motor vehicle MUST keep at least 3 feet between the vehicle and the BICYCLIST.
- C28 (PASS-USER-07): WHEN the DRIVER of a motor vehicle overtakes and passes a BICYCLIST proceeding in the same direction, the DRIVER of a motor vehicle MUST NOT resume travel in the same lane as the BICYCLIST until the pass is complete.
- C29 (PASS-USER-08): WHEN a BICYCLIST is proceeding in a BICYCLE LANE AND the DRIVER of a motor vehicle intends to pass the BICYCLIST in that BICYCLE LANE, the DRIVER of a motor vehicle MUST NOT pass the BICYCLIST in the BICYCLE LANE.
- C32 (PASS-BEING-03): WHEN the highway has more than one lane for traffic moving in the same direction as the DRIVER, the DRIVER MUST keep to the rightmost lane UNLESS the DRIVER is passing another vehicle OR the DRIVER is preparing to turn left OR the rightmost lane is closed.

## Covered gold rules (8)

- PASS-GEN-01 ← C1
- PASS-GEN-03 ← C2
- PASS-MARK-01 ← C12, C14
- PASS-MARK-02 ← C10, C1
- PASS-MARK-03 ← C11
- PASS-SIGN-01 ← C15
- PASS-SIDE-01 ← C7
- PASS-BEING-01 ← C31

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| SCHOOL BUS | (no gold equivalent) |
| BICYCLIST | CYCLIST |
| BICYCLE LANE | (no gold equivalent) |
| LEFT TURN LANE | (no gold equivalent) |
| NO PASSING ZONE | NO-PASSING ZONE |
| CENTER LINE | (no gold equivalent) |
| SOLID YELLOW LINE | SOLID YELLOW LINE |
| BROKEN YELLOW LINE | (no gold equivalent) |
| DOUBLE SOLID YELLOW LINE | DOUBLE YELLOW LINE |
| SOLID WHITE LINE | (no gold equivalent) |
| BROKEN WHITE LINE | (no gold equivalent) |
| DIVIDED HIGHWAY | (no gold equivalent) |
