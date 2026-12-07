# Semantic match: ca_overtaking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/ca_overtaking_no-images_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | ca · overtaking · no-images |
| Gold set | `gold_set/ca/overtaking/gold_set.json` (52 rules) |
| Scope notes | `gold_set/ca/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 7 covered, 6 partial, 39 missing |
| Extracted rules (21) | 21 match, 0 conflict, 0 duplicate, 0 out of scope, 0 extra |

## Partial gold rules (6)

- **PASS-GEN-05** (strength; strength): C10 says "MUST use the PASSING LANE" on multilane roads; gold says "SHOULD use the PASSING LANE".
  - gold: WHEN driving on a multilane road AND intending to pass, the PASSER SHOULD use the PASSING LANE to pass.
  - C10 (PASS-LANE-02): WHEN on a multilane road, the DRIVER MUST use the PASSING LANE to pass other vehicles.
  - C9 (PASS-LANE-01): WHEN the DRIVER wants to pass, the DRIVER SHOULD use the left lane.
- **PASS-MARK-01** (condition; conditions and exceptions): C6 adds "a single solid yellow line marks the center"; gold applies to any "solid yellow line is on the DRIVER's side".
  - gold: WHEN there is only one lane of traffic going the DRIVER's direction AND a solid yellow line is on the DRIVER's side of the road, the DRIVER MUST NOT pass a vehicle in front.
  - C6 (PASS-MARK-01): WHEN a single solid yellow line marks the center of a road with two way traffic AND there is only one lane of traffic going the DRIVER's direction AND the solid yellow line is on the DRIVER's side, the DRIVER MUST NOT pass a vehicle in front.
- **PASS-MARK-02** (exception; conditions and exceptions): C7 exception limited to "construction signs"; gold says "construction or other signs" because the side is closed or blocked.
  - gold: WHEN the road has double solid yellow lines, the DRIVER MUST stay to the right of the double solid yellow lines and not pass over them, UNLESS in a high-occupancy vehicle carpool lane with a designated entrance on the left OR instructed by construction or other signs to drive on the other side of the road because the DRIVER's side is closed or blocked OR turning left across a single set of double yellow lines to enter or exit a driveway or private road or make a U-turn.
  - C7 (PASS-MARK-02): WHEN double solid yellow lines are present, the DRIVER MUST NOT pass over the double solid yellow lines, UNLESS the DRIVER is in a high occupancy vehicle carpool lane with a designated entrance on the left OR instructed by construction signs to drive on the other side OR turning left across a single set of double yellow lines to enter or exit a driveway or private road or make a U-turn.
- **PASS-MARK-03** (condition; conditions and exceptions): C8 allows passing whenever a broken yellow line is present; gold adds "AND it is safe".
  - gold: WHEN a broken yellow line is next to the PASSER's driving lane AND it is safe, the PASSER MAY pass.
  - C8 (PASS-MARK-03): WHEN a broken yellow line is next to the PASSER's driving lane, the PASSER MAY pass.
- **PASS-SIDE-01** (strength; strength): C16-C18 say "MAY pass on the right"; gold says "MAY ONLY pass on the right", forbidding it in other cases.
  - gold: WHEN an open highway has two or more lanes going in the PASSER's direction OR the DRIVER ahead is turning left and the PASSER can safely pass on the right OR the PASSER is on a one-way street OR the PASSER is overtaking a LIGHT RAIL VEHICLE, the PASSER MAY ONLY pass on the right.
  - C16 (PASS-SIDE-01): WHEN an open highway has two or more lanes going in the PASSER's direction, the PASSER MAY pass on the right.
  - C17 (PASS-SIDE-02): WHEN the driver ahead is turning left AND the PASSER can safely pass on the right, the PASSER MAY pass on the right.
  - C18 (PASS-SIDE-03): WHEN the PASSER is on a one way street, the PASSER MAY pass on the right.
- **PASS-BEING-01** (condition; conditions and exceptions): C21 requires maintaining speed only when "a vehicle is passing"; gold also when it "signals that it plans to pass".
  - gold: WHEN another vehicle is passing the DRIVER OR signals that it plans to pass the DRIVER, the DRIVER MUST allow the vehicle to pass and maintain speed.
  - C20 (PASS-BEING-01): WHEN a vehicle is passing the DRIVER or signals intent to pass, the DRIVER MUST allow the vehicle to pass.
  - C21 (PASS-BEING-02): WHEN a vehicle is passing the DRIVER, the DRIVER MUST maintain lane position and speed.

## Conflicting extracted rules (0)


## Missing gold rules (39)

- PASS-GEN-02: WHEN planning to pass on a road with a hill or curve ahead, the PASSER SHOULD NOT pass, UNLESS the hill or curve is at least one-third of a mile ahead.
- PASS-GEN-03: WHEN about to pass, the PASSER MUST look ahead for road conditions that may cause other vehicles to move into the PASSER's lane.
- PASS-MARK-04: WHEN there are double solid white lines next to the DRIVER's lane, the DRIVER MUST NOT cross them to pass.
- PASS-LOC-04: WHEN a vehicle is stopped at a CROSSWALK, the DRIVER MUST NOT pass the stopped vehicle.
- PASS-LOC-05: WHEN travelling in a ROUNDABOUT, the DRIVER MUST NOT pass.
- PASS-LOC-06: WHEN on a road with a CENTER LEFT TURN LANE, the DRIVER MUST NOT use the CENTER LEFT TURN LANE to pass.
- PASS-LOC-07: WHEN a do-not-pass sign is posted for the PASSER's direction of travel, the PASSER MUST NOT pass.
- PASS-SIDE-02: WHEN the DRIVER ahead is signaling a left turn, the PASSER MUST NOT pass on the left.
- PASS-USER-01: WHEN following a LARGE VEHICLE AND before starting to pass it, the DRIVER MUST look at its turn signals.
- PASS-USER-02: WHEN passing a LARGE VEHICLE, the PASSER MUST pass on the left side, UNLESS the LARGE VEHICLE is signaling a left turn.
- PASS-USER-03: WHEN passing a LARGE VEHICLE, the PASSER MUST move ahead of it after passing and not drive next to it longer than needed.
- PASS-USER-04: WHEN a bus or LIGHT RAIL VEHICLE is stopped at a SAFETY ZONE or traffic light, the DRIVER MAY ONLY pass it at no more than 10 mph.
- PASS-USER-05: WHEN overtaking a LIGHT RAIL VEHICLE, whether it is moving or standing, the PASSER MUST NOT pass it on the left side, UNLESS the tracks are so close to the right side that the PASSER's vehicle cannot pass on the right OR the PASSER is on a one-way street OR a traffic officer directs the PASSER to pass on the left.
- PASS-USER-06: WHEN a MOTORCYCLIST is in the same lane as the DRIVER, the DRIVER MUST NOT try to pass the motorcycle in that lane.
- PASS-USER-07: WHEN passing a BICYCLIST in the travel lane by changing to another lane, the PASSER MUST pass safely, then return to the original lane.
- PASS-USER-08: WHEN about to pass a BICYCLIST AND the PASSER cannot change lanes, the PASSER MUST allow at least three feet between the vehicle and the BICYCLIST, and not pass until three feet of clearance can be given.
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
- PASS-USER-19: WHEN passing a BICYCLIST, the PASSER MUST leave space between the vehicle and the BICYCLIST.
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
- PASS-BEING-10: WHEN another vehicle is passing the DRIVER OR signals that it plans to pass the DRIVER, the DRIVER MUST maintain lane position, UNLESS the passing vehicle is a motorcycle AND it is possible to move to one side of the lane.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (7)

- PASS-GEN-01 ← C1
- PASS-GEN-04 ← C5
- PASS-LOC-01 ← C2
- PASS-LOC-02 ← C3
- PASS-LOC-03 ← C4
- PASS-PROC-01 ← C11, C12, C13, C14, C15
- PASS-PROC-02 ← C19

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| DRIVER | DRIVER |
| PASSING LANE | PASSING LANE |
