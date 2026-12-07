# Semantic match: ca_overtaking_no-images_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_overtaking_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · overtaking · no-images |
| Gold set | `gold_set/ca/overtaking/gold_set.json` (52 rules) |
| Scope notes | `gold_set/ca/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 25 covered, 11 partial, 16 missing |
| Extracted rules (50) | 42 match, 0 conflict, 0 duplicate, 5 out of scope, 3 extra |

## Partial gold rules (11)

- **PASS-MARK-01** (condition; conditions and exceptions): C1 limited to a "SINGLE SOLID YELLOW LINE"; gold applies to any "solid yellow line" on the driver's side.
  - gold: WHEN there is only one lane of traffic going the DRIVER's direction AND a solid yellow line is on the DRIVER's side of the road, the DRIVER MUST NOT pass a vehicle in front.
  - C1 (PASS-MARK-01): WHEN there is a SINGLE SOLID YELLOW LINE on the DRIVER's side of the road AND there is only one lane of traffic going in the DRIVER's direction, the DRIVER MUST NOT pass a vehicle in front of the DRIVER.
- **PASS-MARK-02** (exception; conditions and exceptions): C2 "MUST NOT pass over" has no exceptions; gold excepts HOV lane entrance, construction signs, and left turns/U-turns.
  - gold: WHEN the road has double solid yellow lines, the DRIVER MUST stay to the right of the double solid yellow lines and not pass over them, UNLESS in a high-occupancy vehicle carpool lane with a designated entrance on the left OR instructed by construction or other signs to drive on the other side of the road because the DRIVER's side is closed or blocked OR turning left across a single set of double yellow lines to enter or exit a driveway or private road or make a U-turn.
  - C2 (PASS-MARK-02): WHEN there are DOUBLE SOLID YELLOW LINES on the road, the DRIVER MUST NOT pass over the DOUBLE SOLID YELLOW LINES.
- **PASS-SIDE-01** (condition; conditions and exceptions): C20 omits the case "overtaking a LIGHT RAIL VEHICLE" among the situations where passing on the right is allowed.
  - gold: WHEN an open highway has two or more lanes going in the PASSER's direction OR the DRIVER ahead is turning left and the PASSER can safely pass on the right OR the PASSER is on a one-way street OR the PASSER is overtaking a LIGHT RAIL VEHICLE, the PASSER MAY ONLY pass on the right.
  - C20 (PASS-SIDE-01): WHEN an open highway has two or more lanes going in the DRIVER's direction OR the driver ahead of the DRIVER is turning left and the DRIVER can safely pass on the right OR the DRIVER is on a one-way street, the DRIVER MAY ONLY pass a vehicle on the right.
- **PASS-USER-02** (exception; conditions and exceptions): C31 has no exception; gold adds "UNLESS the LARGE VEHICLE is signaling a left turn".
  - gold: WHEN passing a LARGE VEHICLE, the PASSER MUST pass on the left side, UNLESS the LARGE VEHICLE is signaling a left turn.
  - C31 (PASS-LGV-04): WHEN the DRIVER passes a LARGE VEHICLE, the DRIVER MUST pass the LARGE VEHICLE on the left side.
- **PASS-USER-04** (strength; strength): C33 says "MAY pass it at no more than 10 mph"; gold says "MAY ONLY pass it at no more than 10 mph".
  - gold: WHEN a bus or LIGHT RAIL VEHICLE is stopped at a SAFETY ZONE or traffic light, the DRIVER MAY ONLY pass it at no more than 10 mph.
  - C33 (PASS-BUS-01): WHEN a bus, streetcar, or trolley is stopped at a safety zone or traffic light, the DRIVER MAY pass it at no more than 10 mph.
- **PASS-USER-11** (strength; strength): C49 says "SHOULD slow down and let the oncoming vehicle pass"; gold says "MUST slow down".
  - gold: WHEN on a two-lane road with an oncoming vehicle to the left AND a BICYCLIST ahead to the right, the DRIVER MUST slow down, let the oncoming vehicle pass, then move left to allow plenty of space (at least three feet) to pass the BICYCLIST, and not drive between the vehicle and the BICYCLIST.
  - C49 (PASS-CYCL-12): WHEN the DRIVER is on a two-lane road with an oncoming vehicle to the left and a BICYCLIST ahead to the right, the DRIVER SHOULD slow down and let the oncoming vehicle pass before passing the BICYCLIST, and then pass the BICYCLIST with at least 3 feet of space.
- **PASS-USER-12** (strength; strength): C50 says "SHOULD use as much of the left lane"; gold says "MUST use as much of the left lane".
  - gold: WHEN passing a BICYCLIST on a two-lane road AND there is a steady flow of oncoming vehicles, the PASSER MUST use as much of the left lane as the PASSER safely can.
  - C50 (PASS-CYCL-13): WHEN there is a steady flow of oncoming vehicles AND the DRIVER is passing a BICYCLIST, the DRIVER SHOULD use as much of the left lane as safely possible to pass the BICYCLIST.
- **PASS-BEING-02** (condition; conditions and exceptions): C4 lacks the condition that the driver is slower than "cars behind"; gold requires the DRIVER to be slower.
  - gold: WHEN driving on a two-lane road with a TURNOUT AND cars are behind the DRIVER AND the DRIVER is slower than the cars behind, the DRIVER MUST merge into the TURNOUT to allow the cars behind to pass.
  - C4 (PASS-TURN-01): WHEN the road is a two-lane road with a TURNOUT AREA or lane, the DRIVER MUST merge into the TURNOUT AREA or lane to allow cars behind to pass.
- **PASS-BEING-06** (strength; strength): C37 says "SHOULD move to one side of the lane"; gold says "MUST move to one side".
  - gold: WHEN a MOTORCYCLIST is passing the DRIVER's vehicle AND it is possible, the DRIVER MUST move to one side of the DRIVER's own lane to give the MOTORCYCLIST more room to pass.
  - C37 (PASS-MOTO-03): WHEN a MOTORCYCLIST is passing the DRIVER, the DRIVER SHOULD move to one side of the lane to give the MOTORCYCLIST more room to pass, when possible.
- **PASS-BEING-07** (condition; conditions and exceptions): C38 conditions on "traveling slower than the flow of traffic"; gold conditions on "vehicles are following the BICYCLIST".
  - gold: WHEN vehicles are following the BICYCLIST AND it is safe, the BICYCLIST SHOULD move to a position that allows vehicles to pass.
  - C38 (PASS-CYCL-01): WHEN a BICYCLIST is traveling slower than the flow of traffic AND it is safe, the BICYCLIST SHOULD move to a position that allows vehicles to pass.
- **PASS-BEING-10** (exception; conditions and exceptions): C23 says "maintain the lane position" with no exception; gold adds "UNLESS the passing vehicle is a motorcycle".
  - gold: WHEN another vehicle is passing the DRIVER OR signals that it plans to pass the DRIVER, the DRIVER MUST maintain lane position, UNLESS the passing vehicle is a motorcycle AND it is possible to move to one side of the lane.
  - C23 (PASS-BEING-01): WHEN a vehicle is passing the DRIVER or signals that it plans on passing, the DRIVER MUST allow the vehicle to pass, maintain the lane position and the speed.

## Conflicting extracted rules (0)


## Missing gold rules (16)

- PASS-GEN-05: WHEN driving on a multilane road AND intending to pass, the PASSER SHOULD use the PASSING LANE to pass.
- PASS-MARK-04: WHEN there are double solid white lines next to the DRIVER's lane, the DRIVER MUST NOT cross them to pass.
- PASS-LOC-06: WHEN on a road with a CENTER LEFT TURN LANE, the DRIVER MUST NOT use the CENTER LEFT TURN LANE to pass.
- PASS-LOC-07: WHEN a do-not-pass sign is posted for the PASSER's direction of travel, the PASSER MUST NOT pass.
- PASS-USER-01: WHEN following a LARGE VEHICLE AND before starting to pass it, the DRIVER MUST look at its turn signals.
- PASS-USER-13: WHEN behind a BICYCLIST in a travel lane who is not able to be passed, the DRIVER SHOULD follow at a safe distance.
- PASS-USER-14: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS passing a vehicle or another bicycle going in the same direction.
- PASS-USER-15: WHEN a vehicle's emergency flashers are seen ahead, the DRIVER MUST slow down and, when going past the vehicle, pass carefully.
- PASS-USER-16: WHEN approaching a stationary EMERGENCY VEHICLE with flashing emergency signal lights (hazard lights) OR a stationary tow truck displaying flashing amber warning lights OR a stopped road work vehicle displaying emergency flashing or amber warning lights, the DRIVER MUST move over and slow down.
- PASS-USER-17: WHEN a TRAFFIC BREAK is in progress ahead, the DRIVER SHOULD NOT drive past the patrol vehicle.
- PASS-USER-18: WHEN approaching or passing a SAFETY ZONE, the DRIVER MUST NOT drive through the SAFETY ZONE.
- PASS-USER-20: WHEN a school bus ahead or approaching is flashing its red lights, the DRIVER MUST stop and remain stopped, not driving past the bus, until the children are safely across and the lights stop flashing, UNLESS the school bus is on the other side of a divided or multilane highway with two or more lanes in each direction.
- PASS-COND-01: WHEN driving in heavy fog or smoke, the DRIVER SHOULD NOT cross lanes or pass traffic, UNLESS absolutely necessary.
- PASS-BEING-05: WHEN a tailgater is behind the DRIVER, the DRIVER MUST create more space in front, maintain course and speed, then, when safe to do so, merge right into another lane and allow the tailgater to pass.
- PASS-BEING-08: WHEN an EMERGENCY VEHICLE using a siren and red lights approaches, the DRIVER MUST drive to the right edge of the road and stop until every EMERGENCY VEHICLE has passed, UNLESS the DRIVER is in an INTERSECTION.
- PASS-BEING-09: WHEN the DRIVER is in an INTERSECTION AND the DRIVER sees an EMERGENCY VEHICLE using a siren and red lights, the DRIVER MUST continue through the INTERSECTION, then drive to the right as soon as it is safe and stop until every EMERGENCY VEHICLE has passed.

## Duplicates (0)

None.

## Out of scope (5)

- C25 (PASS-BEING-03): WHEN the DRIVER chooses to drive slower than other traffic, the DRIVER MUST drive in the right lane. — slower traffic keeping right is out of scope per scope notes
- C26 (PASS-BEING-04): WHEN the DRIVER is driving too slowly, the DRIVER SHOULD NOT block normal and reasonable traffic flow. — about slow driving blocking traffic, slower-traffic subject out of scope
- C45 (PASS-CYCL-08): WHEN the DRIVER is preparing to make a turn and a BICYCLIST is ahead, the DRIVER MUST merge safely behind the BICYCLIST. — about turning behind a bicyclist, not passing
- C46 (PASS-CYCL-09): WHEN the DRIVER is preparing to make a turn, the DRIVER MUST NOT enter a BICYCLE LANE more than 200 feet before starting the turn. — about entering a bike lane to turn, not passing
- C47 (PASS-CYCL-10): WHEN the DRIVER changes lanes or enters traffic, the DRIVER MUST check for BICYCLISTS. — general lane changes and entering traffic, not passing

## Extra (no gold equivalent) (3)

- C27 (PASS-BEING-05): WHEN a tailgater is behind the DRIVER, the DRIVER SHOULD maintain the course and speed and, when safe, merge right to change lanes and allow the tailgater to pass.
- C35 (PASS-MOTO-01): WHEN the DRIVER is passing a motorcycle, the DRIVER SHOULD give the motorcycle the full lane whenever possible.
- C44 (PASS-CYCL-07): WHEN the DRIVER passes a BICYCLIST, the DRIVER MUST merge toward the curb or into a BICYCLE LANE only when it is safe.

## Covered gold rules (25)

- PASS-GEN-01 ← C6
- PASS-GEN-02 ← C7
- PASS-GEN-03 ← C8
- PASS-GEN-04 ← C9
- PASS-MARK-03 ← C3
- PASS-LOC-01 ← C10
- PASS-LOC-02 ← C11
- PASS-LOC-03 ← C12
- PASS-LOC-04 ← C14
- PASS-LOC-05 ← C13
- PASS-PROC-01 ← C15, C16, C17, C18, C19
- PASS-PROC-02 ← C22
- PASS-SIDE-02 ← C21
- PASS-USER-03 ← C32, C30
- PASS-USER-05 ← C34
- PASS-USER-06 ← C36
- PASS-USER-07 ← C39
- PASS-USER-08 ← C41, C42
- PASS-USER-09 ← C43
- PASS-USER-10 ← C48
- PASS-USER-19 ← C40
- PASS-USER-21 ← C28, C29
- PASS-BEING-01 ← C23
- PASS-BEING-03 ← C5
- PASS-BEING-04 ← C24

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| MOTORCYCLIST | MOTORCYCLIST |
| LARGE VEHICLE | LARGE VEHICLE |
| PASSING LANE | PASSING LANE |
| BICYCLE LANE | (no gold equivalent) |
| TURNOUT AREA | TURNOUT |
| SINGLE SOLID YELLOW LINE | (no gold equivalent) |
| DOUBLE SOLID YELLOW LINES | (no gold equivalent) |
| BROKEN YELLOW LINE | (no gold equivalent) |
