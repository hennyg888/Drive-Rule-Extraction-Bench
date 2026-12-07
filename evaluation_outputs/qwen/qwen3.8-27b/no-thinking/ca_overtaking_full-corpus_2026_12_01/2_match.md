# Semantic match: ca_overtaking_full-corpus_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/ca_overtaking_full-corpus_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Gold set | `gold_set/ca/overtaking/gold_set.json` (52 rules) |
| Scope notes | `gold_set/ca/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 17 covered, 2 partial, 33 missing |
| Extracted rules (19) | 19 match, 0 conflict, 0 duplicate, 0 out of scope, 0 extra |

## Partial gold rules (2)

- **PASS-SIDE-01** (condition; conditions and exceptions): C11 lists three cases for "MAY ONLY PASS on the right"; gold adds "OR the PASSER is overtaking a LIGHT RAIL VEHICLE".
  - gold: WHEN an open highway has two or more lanes going in the PASSER's direction OR the DRIVER ahead is turning left and the PASSER can safely pass on the right OR the PASSER is on a one-way street OR the PASSER is overtaking a LIGHT RAIL VEHICLE, the PASSER MAY ONLY pass on the right.
  - C11 (OVRT-SIDE-01): WHEN an open highway has two or more lanes going in the DRIVER's direction OR the driver ahead is turning left and the DRIVER can safely pass on the right OR the DRIVER is on a one-way street, the DRIVER MAY ONLY PASS on the right.
- **PASS-BEING-10** (exception; conditions and exceptions): C15 says "maintain lane position" with no exception; gold adds "UNLESS the passing vehicle is a motorcycle".
  - gold: WHEN another vehicle is passing the DRIVER OR signals that it plans to pass the DRIVER, the DRIVER MUST maintain lane position, UNLESS the passing vehicle is a motorcycle AND it is possible to move to one side of the lane.
  - C15 (OVRT-BEING-01): WHEN a vehicle is passing the DRIVER OR signals that they plan on passing, the DRIVER MUST allow the vehicle to pass AND maintain lane position AND maintain speed.

## Conflicting extracted rules (0)


## Missing gold rules (33)

- PASS-GEN-02: WHEN planning to pass on a road with a hill or curve ahead, the PASSER SHOULD NOT pass, UNLESS the hill or curve is at least one-third of a mile ahead.
- PASS-GEN-05: WHEN driving on a multilane road AND intending to pass, the PASSER SHOULD use the PASSING LANE to pass.
- PASS-MARK-04: WHEN there are double solid white lines next to the DRIVER's lane, the DRIVER MUST NOT cross them to pass.
- PASS-LOC-04: WHEN a vehicle is stopped at a CROSSWALK, the DRIVER MUST NOT pass the stopped vehicle.
- PASS-LOC-05: WHEN travelling in a ROUNDABOUT, the DRIVER MUST NOT pass.
- PASS-LOC-06: WHEN on a road with a CENTER LEFT TURN LANE, the DRIVER MUST NOT use the CENTER LEFT TURN LANE to pass.
- PASS-LOC-07: WHEN a do-not-pass sign is posted for the PASSER's direction of travel, the PASSER MUST NOT pass.
- PASS-USER-01: WHEN following a LARGE VEHICLE AND before starting to pass it, the DRIVER MUST look at its turn signals.
- PASS-USER-02: WHEN passing a LARGE VEHICLE, the PASSER MUST pass on the left side, UNLESS the LARGE VEHICLE is signaling a left turn.
- PASS-USER-03: WHEN passing a LARGE VEHICLE, the PASSER MUST move ahead of it after passing and not drive next to it longer than needed.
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
- PASS-USER-19: WHEN passing a BICYCLIST, the PASSER MUST leave space between the vehicle and the BICYCLIST.
- PASS-USER-20: WHEN a school bus ahead or approaching is flashing its red lights, the DRIVER MUST stop and remain stopped, not driving past the bus, until the children are safely across and the lights stop flashing, UNLESS the school bus is on the other side of a divided or multilane highway with two or more lanes in each direction.
- PASS-USER-21: WHEN returning to the lane in front of a LARGE VEHICLE after passing it, the PASSER MUST NOT move in front of it and then suddenly slow down or stop, or change lanes directly in front of it to reach an exit or turn.
- PASS-COND-01: WHEN driving in heavy fog or smoke, the DRIVER SHOULD NOT cross lanes or pass traffic, UNLESS absolutely necessary.
- PASS-BEING-02: WHEN driving on a two-lane road with a TURNOUT AND cars are behind the DRIVER AND the DRIVER is slower than the cars behind, the DRIVER MUST merge into the TURNOUT to allow the cars behind to pass.
- PASS-BEING-04: WHEN another DRIVER is close behind the DRIVER's vehicle AND that other DRIVER wishes to drive faster, the DRIVER MUST move to the right.
- PASS-BEING-05: WHEN a tailgater is behind the DRIVER, the DRIVER MUST create more space in front, maintain course and speed, then, when safe to do so, merge right into another lane and allow the tailgater to pass.
- PASS-BEING-06: WHEN a MOTORCYCLIST is passing the DRIVER's vehicle AND it is possible, the DRIVER MUST move to one side of the DRIVER's own lane to give the MOTORCYCLIST more room to pass.
- PASS-BEING-07: WHEN vehicles are following the BICYCLIST AND it is safe, the BICYCLIST SHOULD move to a position that allows vehicles to pass.
- PASS-BEING-08: WHEN an EMERGENCY VEHICLE using a siren and red lights approaches, the DRIVER MUST drive to the right edge of the road and stop until every EMERGENCY VEHICLE has passed, UNLESS the DRIVER is in an INTERSECTION.
- PASS-BEING-09: WHEN the DRIVER is in an INTERSECTION AND the DRIVER sees an EMERGENCY VEHICLE using a siren and red lights, the DRIVER MUST continue through the INTERSECTION, then drive to the right as soon as it is safe and stop until every EMERGENCY VEHICLE has passed.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (17)

- PASS-GEN-01 ← C2
- PASS-GEN-03 ← C3
- PASS-GEN-04 ← C6
- PASS-MARK-01 ← C8
- PASS-MARK-02 ← C9
- PASS-MARK-03 ← C1, C10
- PASS-LOC-01 ← C7
- PASS-LOC-02 ← C4
- PASS-LOC-03 ← C5
- PASS-PROC-01 ← C13
- PASS-PROC-02 ← C14
- PASS-SIDE-02 ← C12
- PASS-USER-04 ← C19
- PASS-USER-05 ← C18
- PASS-USER-08 ← C17
- PASS-BEING-01 ← C15
- PASS-BEING-03 ← C16

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| TURNOUT AREA | TURNOUT |
