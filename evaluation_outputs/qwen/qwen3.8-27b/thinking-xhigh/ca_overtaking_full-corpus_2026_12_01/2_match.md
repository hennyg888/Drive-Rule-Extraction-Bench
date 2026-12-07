# Semantic match: ca_overtaking_full-corpus_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_overtaking_full-corpus_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Gold set | `gold_set/ca/overtaking/gold_set.json` (52 rules) |
| Scope notes | `gold_set/ca/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 26 covered, 11 partial, 15 missing |
| Extracted rules (45) | 40 match, 0 conflict, 0 duplicate, 1 out of scope, 4 extra |

## Partial gold rules (11)

- **PASS-GEN-05** (condition; conditions and exceptions): C1 applies whenever the driver "plans to pass"; gold limits it to "driving on a multilane road".
  - gold: WHEN driving on a multilane road AND intending to pass, the PASSER SHOULD use the PASSING LANE to pass.
  - C1 (PASS-GEN-01): WHEN the DRIVER plans to pass a vehicle, the DRIVER SHOULD use the left lane.
- **PASS-MARK-01** (condition; conditions and exceptions): C11 requires "a single solid yellow line"; gold applies to any "solid yellow line" on the driver's side.
  - gold: WHEN there is only one lane of traffic going the DRIVER's direction AND a solid yellow line is on the DRIVER's side of the road, the DRIVER MUST NOT pass a vehicle in front.
  - C11 (PASS-MARK-01): WHEN there is a single solid yellow line on the DRIVER's side of the road AND there is only one lane of traffic in the DRIVER's direction, the DRIVER MUST NOT pass the vehicle in front of the DRIVER.
- **PASS-MARK-02** (exception; conditions and exceptions): C12 has no exceptions; gold allows crossing for "HOV carpool lane", construction signs, or left turns/U-turns.
  - gold: WHEN the road has double solid yellow lines, the DRIVER MUST stay to the right of the double solid yellow lines and not pass over them, UNLESS in a high-occupancy vehicle carpool lane with a designated entrance on the left OR instructed by construction or other signs to drive on the other side of the road because the DRIVER's side is closed or blocked OR turning left across a single set of double yellow lines to enter or exit a driveway or private road or make a U-turn.
  - C12 (PASS-MARK-02): WHEN there are double solid yellow lines at the center of the road, the DRIVER MUST NOT pass over the double solid yellow lines.
- **PASS-SIDE-01** (condition; conditions and exceptions): C22 omits the case "overtaking a LIGHT RAIL VEHICLE" from the situations where passing on the right is allowed.
  - gold: WHEN an open highway has two or more lanes going in the PASSER's direction OR the DRIVER ahead is turning left and the PASSER can safely pass on the right OR the PASSER is on a one-way street OR the PASSER is overtaking a LIGHT RAIL VEHICLE, the PASSER MAY ONLY pass on the right.
  - C22 (PASS-SIDE-01): WHEN an open highway has two or more lanes going in the DRIVER's direction OR the vehicle ahead is turning left AND it is safe to pass on the right OR the road is a one-way street, the DRIVER MAY ONLY pass a vehicle on the right.
- **PASS-USER-02** (exception; conditions and exceptions): C25 has no exception; gold adds "UNLESS the LARGE VEHICLE is signaling a left turn".
  - gold: WHEN passing a LARGE VEHICLE, the PASSER MUST pass on the left side, UNLESS the LARGE VEHICLE is signaling a left turn.
  - C25 (PASS-USER-02): WHEN the DRIVER passes a LARGE VEHICLE, the DRIVER MUST pass it on the left side.
- **PASS-USER-04** (strength; strength): C28 says "MAY pass it at no more than 10 mph"; gold says "MAY ONLY pass it at no more than 10 mph".
  - gold: WHEN a bus or LIGHT RAIL VEHICLE is stopped at a SAFETY ZONE or traffic light, the DRIVER MAY ONLY pass it at no more than 10 mph.
  - C28 (PASS-USER-05): WHEN a bus OR a streetcar OR a trolley is stopped at a SAFETY ZONE or a traffic light, the DRIVER MAY pass it at no more than 10 mph.
- **PASS-USER-07** (strength; strength): C32 says "SHOULD change to another lane ... and return"; gold says "MUST pass safely, then return".
  - gold: WHEN passing a BICYCLIST in the travel lane by changing to another lane, the PASSER MUST pass safely, then return to the original lane.
  - C32 (PASS-USER-09): WHEN a BICYCLIST is in the travel lane AND the DRIVER passes the BICYCLIST, the DRIVER SHOULD change to another lane to pass and return to the original lane after passing.
- **PASS-USER-11** (strength; strength): C37 says "SHOULD let the oncoming vehicles pass first"; gold says "MUST slow down, let the oncoming vehicle pass".
  - gold: WHEN on a two-lane road with an oncoming vehicle to the left AND a BICYCLIST ahead to the right, the DRIVER MUST slow down, let the oncoming vehicle pass, then move left to allow plenty of space (at least three feet) to pass the BICYCLIST, and not drive between the vehicle and the BICYCLIST.
  - C37 (PASS-USER-14): WHEN the DRIVER is on a two-lane road with a BICYCLIST ahead and a steady flow of oncoming vehicles, the DRIVER SHOULD let the oncoming vehicles pass first and then pass the BICYCLIST with at least three feet of space, using as much of the left lane as is safe.
- **PASS-USER-12** (strength; strength): C37 says "SHOULD ... using as much of the left lane as is safe"; gold says "MUST use as much of the left lane".
  - gold: WHEN passing a BICYCLIST on a two-lane road AND there is a steady flow of oncoming vehicles, the PASSER MUST use as much of the left lane as the PASSER safely can.
  - C37 (PASS-USER-14): WHEN the DRIVER is on a two-lane road with a BICYCLIST ahead and a steady flow of oncoming vehicles, the DRIVER SHOULD let the oncoming vehicles pass first and then pass the BICYCLIST with at least three feet of space, using as much of the left lane as is safe.
- **PASS-BEING-06** (strength; strength): C40 says "SHOULD move to one side of the lane"; gold says "MUST move to one side".
  - gold: WHEN a MOTORCYCLIST is passing the DRIVER's vehicle AND it is possible, the DRIVER MUST move to one side of the DRIVER's own lane to give the MOTORCYCLIST more room to pass.
  - C40 (PASS-BEING-03): WHEN a MOTORCYCLIST is behind the DRIVER's vehicle, the DRIVER SHOULD move to one side of the lane when possible to give the MOTORCYCLIST more room to pass.
- **PASS-BEING-10** (exception; conditions and exceptions): C39 has no exception; gold adds "UNLESS the passing vehicle is a motorcycle AND it is possible to move".
  - gold: WHEN another vehicle is passing the DRIVER OR signals that it plans to pass the DRIVER, the DRIVER MUST maintain lane position, UNLESS the passing vehicle is a motorcycle AND it is possible to move to one side of the lane.
  - C39 (PASS-BEING-02): WHEN a vehicle is passing the DRIVER's vehicle OR signals that it plans to pass, the DRIVER MUST allow the vehicle to pass and maintain the DRIVER's lane position and speed.

## Conflicting extracted rules (0)


## Missing gold rules (15)

- PASS-MARK-04: WHEN there are double solid white lines next to the DRIVER's lane, the DRIVER MUST NOT cross them to pass.
- PASS-LOC-04: WHEN a vehicle is stopped at a CROSSWALK, the DRIVER MUST NOT pass the stopped vehicle.
- PASS-USER-01: WHEN following a LARGE VEHICLE AND before starting to pass it, the DRIVER MUST look at its turn signals.
- PASS-USER-13: WHEN behind a BICYCLIST in a travel lane who is not able to be passed, the DRIVER SHOULD follow at a safe distance.
- PASS-USER-14: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS passing a vehicle or another bicycle going in the same direction.
- PASS-USER-15: WHEN a vehicle's emergency flashers are seen ahead, the DRIVER MUST slow down and, when going past the vehicle, pass carefully.
- PASS-USER-16: WHEN approaching a stationary EMERGENCY VEHICLE with flashing emergency signal lights (hazard lights) OR a stationary tow truck displaying flashing amber warning lights OR a stopped road work vehicle displaying emergency flashing or amber warning lights, the DRIVER MUST move over and slow down.
- PASS-USER-17: WHEN a TRAFFIC BREAK is in progress ahead, the DRIVER SHOULD NOT drive past the patrol vehicle.
- PASS-USER-18: WHEN approaching or passing a SAFETY ZONE, the DRIVER MUST NOT drive through the SAFETY ZONE.
- PASS-USER-20: WHEN a school bus ahead or approaching is flashing its red lights, the DRIVER MUST stop and remain stopped, not driving past the bus, until the children are safely across and the lights stop flashing, UNLESS the school bus is on the other side of a divided or multilane highway with two or more lanes in each direction.
- PASS-USER-21: WHEN returning to the lane in front of a LARGE VEHICLE after passing it, the PASSER MUST NOT move in front of it and then suddenly slow down or stop, or change lanes directly in front of it to reach an exit or turn.
- PASS-BEING-02: WHEN driving on a two-lane road with a TURNOUT AND cars are behind the DRIVER AND the DRIVER is slower than the cars behind, the DRIVER MUST merge into the TURNOUT to allow the cars behind to pass.
- PASS-BEING-05: WHEN a tailgater is behind the DRIVER, the DRIVER MUST create more space in front, maintain course and speed, then, when safe to do so, merge right into another lane and allow the tailgater to pass.
- PASS-BEING-08: WHEN an EMERGENCY VEHICLE using a siren and red lights approaches, the DRIVER MUST drive to the right edge of the road and stop until every EMERGENCY VEHICLE has passed, UNLESS the DRIVER is in an INTERSECTION.
- PASS-BEING-09: WHEN the DRIVER is in an INTERSECTION AND the DRIVER sees an EMERGENCY VEHICLE using a siren and red lights, the DRIVER MUST continue through the INTERSECTION, then drive to the right as soon as it is safe and stop until every EMERGENCY VEHICLE has passed.

## Duplicates (0)

None.

## Out of scope (1)

- C43 (PASS-BEING-06): WHEN the DRIVER chooses to drive slower than other traffic, the DRIVER MUST drive in the right lane. — slower traffic keeping right is out of scope per scope notes

## Extra (no gold equivalent) (4)

- C13 (PASS-MARK-03): WHEN the center of the road is marked by two sets of double solid yellow lines spaced two or more feet apart, the DRIVER MUST NOT drive on or over the line barrier to pass a vehicle, UNLESS the DRIVER is at a designated opening.
- C30 (PASS-USER-07): WHEN the DRIVER shares the road with a MOTORCYCLIST, the DRIVER SHOULD give the MOTORCYCLIST the full lane whenever possible.
- C35 (PASS-USER-12): WHEN the DRIVER merges toward the curb or into a BIKE LANE to pass a BICYCLIST, the DRIVER MUST NOT merge, UNLESS it is safe.
- C44 (PASS-BEING-07): WHEN a TAILGATER is behind the DRIVER, the DRIVER SHOULD maintain the DRIVER's course and speed and, when safe, merge right to allow the TAILGATER to pass.

## Covered gold rules (26)

- PASS-GEN-01 ← C2
- PASS-GEN-02 ← C3
- PASS-GEN-03 ← C4
- PASS-GEN-04 ← C8
- PASS-MARK-03 ← C14
- PASS-LOC-01 ← C5
- PASS-LOC-02 ← C6
- PASS-LOC-03 ← C7
- PASS-LOC-05 ← C45
- PASS-LOC-06 ← C15
- PASS-LOC-07 ← C16
- PASS-PROC-01 ← C17, C18, C19, C20, C21
- PASS-PROC-02 ← C9
- PASS-SIDE-02 ← C23
- PASS-USER-03 ← C26, C27
- PASS-USER-05 ← C29
- PASS-USER-06 ← C31
- PASS-USER-08 ← C33, C24
- PASS-USER-09 ← C34
- PASS-USER-10 ← C36
- PASS-USER-19 ← C24
- PASS-COND-01 ← C10
- PASS-BEING-01 ← C39
- PASS-BEING-03 ← C38
- PASS-BEING-04 ← C42
- PASS-BEING-07 ← C41

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| MOTORCYCLIST | MOTORCYCLIST |
| LARGE VEHICLE | LARGE VEHICLE |
| TAILGATER | (no gold equivalent) |
| SAFETY ZONE | SAFETY ZONE |
| DO NOT PASS SIGN | (no gold equivalent) |
| BIKE LANE | (no gold equivalent) |
