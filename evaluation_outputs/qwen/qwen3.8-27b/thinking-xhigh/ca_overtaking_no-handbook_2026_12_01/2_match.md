# Semantic match: ca_overtaking_no-handbook_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_overtaking_no-handbook_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Gold set | `gold_set/ca/overtaking/gold_set.json` (52 rules) |
| Scope notes | `gold_set/ca/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 3 covered, 6 partial, 43 missing |
| Extracted rules (20) | 10 match, 1 conflict, 0 duplicate, 1 out of scope, 8 extra |

## Partial gold rules (6)

- **PASS-MARK-01** (condition; conditions and exceptions): C10 applies to any "solid yellow centerline"; gold limits it to "only one lane of traffic going the DRIVER's direction".
  - gold: WHEN there is only one lane of traffic going the DRIVER's direction AND a solid yellow line is on the DRIVER's side of the road, the DRIVER MUST NOT pass a vehicle in front.
  - C10 (PASS-MARK-01): WHEN the yellow centerline adjacent to the DRIVER's lane is solid, the DRIVER MUST NOT pass another vehicle.
- **PASS-LOC-01** (exception; conditions and exceptions): C9 lifts the ban with "clear view of the highway ahead for 200 feet"; gold bans whenever the PASSER "cannot see if other traffic is approaching".
  - gold: WHEN approaching a hill or curve AND the PASSER cannot see if other traffic is approaching, the PASSER MUST NOT pass.
  - C9 (PASS-LOC-05): WHEN the DRIVER is on the crest of a hill OR within 100 feet of the crest of a hill OR on a curve OR on the approach to a curve, the DRIVER MUST NOT pass another vehicle UNLESS the DRIVER has a clear view of the highway ahead for 200 feet AND the pass can be made without interference with oncoming traffic.
- **PASS-PROC-01** (strength; strength): C18 and C20 say "SHOULD check mirrors and blind spots" and "SHOULD pass at a speed greater"; gold says MUST.
  - gold: WHEN going to pass on an open highway, the PASSER MUST signal the plan to pass, look over the shoulder to check blind spots, move into the lane used for passing, speed up to pass the vehicle, then signal and return to the original lane.
  - C17 (PASS-PROC-01): WHEN the DRIVER is about to change lanes to pass OR return after passing, the DRIVER MUST signal the lane change.
  - C18 (PASS-PROC-02): WHEN the DRIVER is preparing to change lanes to pass, the DRIVER SHOULD check mirrors and blind spots before changing lanes.
  - C20 (PASS-PROC-04): WHEN the DRIVER is passing another vehicle, the DRIVER SHOULD pass at a speed greater than the vehicle being passed and complete the pass as soon as safely possible.
- **PASS-USER-08** (condition; conditions and exceptions): C13 applies to any pass of a bicycle; gold applies "when the PASSER cannot change lanes".
  - gold: WHEN about to pass a BICYCLIST AND the PASSER cannot change lanes, the PASSER MUST allow at least three feet between the vehicle and the BICYCLIST, and not pass until three feet of clearance can be given.
  - C13 (PASS-USER-01): WHEN the DRIVER is passing a bicycle proceeding in the same direction, the DRIVER of a vehicle MUST keep a safe distance of at least 3 feet between the vehicle and the bicycle UNLESS the bicycle is in a designated bicycle lane AND the DRIVER is in a lane other than the bicycle lane.
- **PASS-BEING-01** (action; faithfulness): C15 only says "MUST NOT increase speed"; gold says "allow the vehicle to pass and maintain speed".
  - gold: WHEN another vehicle is passing the DRIVER OR signals that it plans to pass the DRIVER, the DRIVER MUST allow the vehicle to pass and maintain speed.
  - C15 (PASS-BEING-02): WHEN a vehicle is being passed, the DRIVER of the vehicle being passed MUST NOT increase speed until the passing vehicle has completely passed.
- **PASS-BEING-10** (condition; conditions and exceptions): C14 applies only "on a two-lane highway" when passed on the left; gold requires maintaining lane position whenever being passed.
  - gold: WHEN another vehicle is passing the DRIVER OR signals that it plans to pass the DRIVER, the DRIVER MUST maintain lane position, UNLESS the passing vehicle is a motorcycle AND it is possible to move to one side of the lane.
  - C14 (PASS-BEING-01): WHEN a vehicle is being passed on the left on a two-lane highway, the DRIVER of the vehicle being passed MUST keep to the right until the passing vehicle has completely passed.

## Conflicting extracted rules (1)

- **C3 (PASS-SIDE-01): WHEN the road has fewer than two lanes in the same direction AND the DRIVER is passing a vehicle proceeding in the same direction AND no sign or pavement marking indicates a no-passing zone, the DRIVER MUST pass on the left UNLESS the vehicle being passed is giving a signal indicating an intention to turn right AND the pass is made with due caution and at a speed no greater than is reasonable and prudent.** (action; faithfulness): C3 requires passing "on the left" unless the vehicle signals a "right" turn; gold forbids passing on the left when the driver ahead signals a left turn.
  - gold PASS-SIDE-01: WHEN an open highway has two or more lanes going in the PASSER's direction OR the DRIVER ahead is turning left and the PASSER can safely pass on the right OR the PASSER is on a one-way street OR the PASSER is overtaking a LIGHT RAIL VEHICLE, the PASSER MAY ONLY pass on the right.
  - gold PASS-SIDE-02: WHEN the DRIVER ahead is signaling a left turn, the PASSER MUST NOT pass on the left.

## Missing gold rules (43)

- PASS-GEN-01: WHEN approaching an oncoming vehicle or BICYCLIST OR a hill, curve, INTERSECTION, or road obstruction, the PASSER MUST judge whether there is enough space to pass.
- PASS-GEN-02: WHEN planning to pass on a road with a hill or curve ahead, the PASSER SHOULD NOT pass, UNLESS the hill or curve is at least one-third of a mile ahead.
- PASS-GEN-03: WHEN about to pass, the PASSER MUST look ahead for road conditions that may cause other vehicles to move into the PASSER's lane.
- PASS-GEN-04: WHEN considering a PASS, the PASSER MUST NOT pass, UNLESS there is enough space to return to the PASSER's original lane.
- PASS-GEN-05: WHEN driving on a multilane road AND intending to pass, the PASSER SHOULD use the PASSING LANE to pass.
- PASS-MARK-02: WHEN the road has double solid yellow lines, the DRIVER MUST stay to the right of the double solid yellow lines and not pass over them, UNLESS in a high-occupancy vehicle carpool lane with a designated entrance on the left OR instructed by construction or other signs to drive on the other side of the road because the DRIVER's side is closed or blocked OR turning left across a single set of double yellow lines to enter or exit a driveway or private road or make a U-turn.
- PASS-MARK-04: WHEN there are double solid white lines next to the DRIVER's lane, the DRIVER MUST NOT cross them to pass.
- PASS-LOC-02: WHEN within 100 feet of an INTERSECTION, bridge, tunnel, railroad crossing, or other hazardous area, the PASSER MUST NOT pass.
- PASS-LOC-03: WHEN at crossroads or driveways, the PASSER MUST NOT pass.
- PASS-LOC-04: WHEN a vehicle is stopped at a CROSSWALK, the DRIVER MUST NOT pass the stopped vehicle.
- PASS-LOC-05: WHEN travelling in a ROUNDABOUT, the DRIVER MUST NOT pass.
- PASS-LOC-06: WHEN on a road with a CENTER LEFT TURN LANE, the DRIVER MUST NOT use the CENTER LEFT TURN LANE to pass.
- PASS-PROC-02: WHEN passing, the PASSER MUST NOT drive off the paved or main-traveled part of the road to pass.
- PASS-SIDE-01: WHEN an open highway has two or more lanes going in the PASSER's direction OR the DRIVER ahead is turning left and the PASSER can safely pass on the right OR the PASSER is on a one-way street OR the PASSER is overtaking a LIGHT RAIL VEHICLE, the PASSER MAY ONLY pass on the right.
- PASS-SIDE-02: WHEN the DRIVER ahead is signaling a left turn, the PASSER MUST NOT pass on the left.
- PASS-USER-01: WHEN following a LARGE VEHICLE AND before starting to pass it, the DRIVER MUST look at its turn signals.
- PASS-USER-02: WHEN passing a LARGE VEHICLE, the PASSER MUST pass on the left side, UNLESS the LARGE VEHICLE is signaling a left turn.
- PASS-USER-03: WHEN passing a LARGE VEHICLE, the PASSER MUST move ahead of it after passing and not drive next to it longer than needed.
- PASS-USER-04: WHEN a bus or LIGHT RAIL VEHICLE is stopped at a SAFETY ZONE or traffic light, the DRIVER MAY ONLY pass it at no more than 10 mph.
- PASS-USER-05: WHEN overtaking a LIGHT RAIL VEHICLE, whether it is moving or standing, the PASSER MUST NOT pass it on the left side, UNLESS the tracks are so close to the right side that the PASSER's vehicle cannot pass on the right OR the PASSER is on a one-way street OR a traffic officer directs the PASSER to pass on the left.
- PASS-USER-06: WHEN a MOTORCYCLIST is in the same lane as the DRIVER, the DRIVER MUST NOT try to pass the motorcycle in that lane.
- PASS-USER-07: WHEN passing a BICYCLIST in the travel lane by changing to another lane, the PASSER MUST pass safely, then return to the original lane.
- PASS-USER-09: WHEN passing a BICYCLIST, the PASSER MUST give the BICYCLIST enough space so the BICYCLIST is not forced into parked vehicles or open vehicle doors.
- PASS-USER-10: WHEN approaching or passing a BICYCLIST on a two-lane road, the DRIVER SHOULD be careful.
- PASS-USER-11: WHEN on a two-lane road with an oncoming vehicle to the left AND a BICYCLIST ahead to the right, the DRIVER MUST slow down, let the oncoming vehicle pass, then move left to allow plenty of space (at least three feet) to pass the BICYCLIST, and not drive between the vehicle and the BICYCLIST.
- PASS-USER-12: WHEN passing a BICYCLIST on a two-lane road AND there is a steady flow of oncoming vehicles, the PASSER MUST use as much of the left lane as the PASSER safely can.
- PASS-USER-13: WHEN behind a BICYCLIST in a travel lane who is not able to be passed, the DRIVER SHOULD follow at a safe distance.
- PASS-USER-14: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS passing a vehicle or another bicycle going in the same direction.
- PASS-USER-15: WHEN a vehicle's emergency flashers are seen ahead, the DRIVER MUST slow down and, when going past the vehicle, pass carefully.
- PASS-USER-16: WHEN approaching a stationary EMERGENCY VEHICLE with flashing emergency signal lights (hazard lights) OR a stationary tow truck displaying flashing amber warning lights OR a stopped road work vehicle displaying emergency flashing or amber warning lights, the DRIVER MUST move over and slow down.
- PASS-USER-17: WHEN a TRAFFIC BREAK is in progress ahead, the DRIVER SHOULD NOT drive past the patrol vehicle.
- PASS-USER-18: WHEN approaching or passing a SAFETY ZONE, the DRIVER MUST NOT drive through the SAFETY ZONE.
- PASS-USER-20: WHEN a school bus ahead or approaching is flashing its red lights, the DRIVER MUST stop and remain stopped, not driving past the bus, until the children are safely across and the lights stop flashing, UNLESS the school bus is on the other side of a divided or multilane highway with two or more lanes in each direction.
- PASS-USER-21: WHEN returning to the lane in front of a LARGE VEHICLE after passing it, the PASSER MUST NOT move in front of it and then suddenly slow down or stop, or change lanes directly in front of it to reach an exit or turn.
- PASS-COND-01: WHEN driving in heavy fog or smoke, the DRIVER SHOULD NOT cross lanes or pass traffic, UNLESS absolutely necessary.
- PASS-BEING-02: WHEN driving on a two-lane road with a TURNOUT AND cars are behind the DRIVER AND the DRIVER is slower than the cars behind, the DRIVER MUST merge into the TURNOUT to allow the cars behind to pass.
- PASS-BEING-03: WHEN driving slowly on a two-lane road where passing is unsafe AND five or more vehicles are following the DRIVER, the DRIVER MUST use a TURNOUT to let the other vehicles pass.
- PASS-BEING-04: WHEN another DRIVER is close behind the DRIVER's vehicle AND that other DRIVER wishes to drive faster, the DRIVER MUST move to the right.
- PASS-BEING-05: WHEN a tailgater is behind the DRIVER, the DRIVER MUST create more space in front, maintain course and speed, then, when safe to do so, merge right into another lane and allow the tailgater to pass.
- PASS-BEING-06: WHEN a MOTORCYCLIST is passing the DRIVER's vehicle AND it is possible, the DRIVER MUST move to one side of the DRIVER's own lane to give the MOTORCYCLIST more room to pass.
- PASS-BEING-07: WHEN vehicles are following the BICYCLIST AND it is safe, the BICYCLIST SHOULD move to a position that allows vehicles to pass.
- PASS-BEING-08: WHEN an EMERGENCY VEHICLE using a siren and red lights approaches, the DRIVER MUST drive to the right edge of the road and stop until every EMERGENCY VEHICLE has passed, UNLESS the DRIVER is in an INTERSECTION.
- PASS-BEING-09: WHEN the DRIVER is in an INTERSECTION AND the DRIVER sees an EMERGENCY VEHICLE using a siren and red lights, the DRIVER MUST continue through the INTERSECTION, then drive to the right as soon as it is safe and stop until every EMERGENCY VEHICLE has passed.

## Duplicates (0)

None.

## Out of scope (1)

- C16 (PASS-LANE-01): WHEN the DRIVER is on a highway with two or more lanes in the same direction AND the leftmost lane is not being used by all traffic, the DRIVER of a vehicle MUST NOT drive in the leftmost lane UNLESS the DRIVER is passing, entering the highway, or preparing to turn left. — about slower traffic keeping out of the left lane, out of scope per notes

## Extra (no gold equivalent) (8)

- C1 (PASS-GEN-01): WHEN passing another vehicle cannot be done with reasonable safety, the DRIVER MUST NOT pass another vehicle.
- C2 (PASS-GEN-02): WHEN oncoming traffic is in the lane the DRIVER would use to pass, the DRIVER MUST NOT pass another vehicle.
- C4 (PASS-SIDE-02): WHEN the road has two or more lanes in the same direction AND no sign or pavement marking indicates a no-passing zone, the DRIVER MUST NOT pass on the right UNLESS the pass is made with due caution and at a speed no greater than is reasonable and prudent.
- C5 (PASS-LOC-01): WHEN a crossing is in progress at a crosswalk AND passing would require driving on the left of the center of the roadway, the DRIVER MUST NOT pass another vehicle.
- C6 (PASS-LOC-02): WHEN the DRIVER is in a crosswalk, the DRIVER MUST NOT pass another vehicle.
- C7 (PASS-LOC-03): WHEN the DRIVER is on or approaching a railroad grade crossing AND visibility is less than 200 feet, the DRIVER MUST NOT pass another vehicle UNLESS the road is a divided highway.
- C8 (PASS-LOC-04): WHEN the DRIVER is at an intersection, the DRIVER MUST NOT pass another vehicle UNLESS the intersection is in the same general direction AND the pass can be made without interference with traffic lawfully using the intersection.
- C19 (PASS-PROC-03): WHEN the DRIVER is finishing a pass, the DRIVER SHOULD return to the original lane only when the vehicle passed is visible in the rearview mirror and there is safe space.

## Covered gold rules (3)

- PASS-MARK-03 ← C11
- PASS-LOC-07 ← C12
- PASS-USER-19 ← C13

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
