# Semantic match: ca_overtaking_full-corpus_2026_11_18

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_overtaking_full-corpus_2026_11_18.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Gold set | `gold_set/ca/overtaking/gold_set.json` (52 rules) |
| Scope notes | `gold_set/ca/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261206-153723-eval-match-all` |
| Gold rules | 36 covered, 7 partial, 9 missing |
| Extracted rules (42) | 41 match, 0 conflict, 0 duplicate, 0 out of scope, 1 extra |

## Partial gold rules (7)

- **PASS-MARK-01** (condition; conditions and exceptions): C6 narrows to "a single solid yellow line"; gold applies to any "solid yellow line" on the driver's side.
  - gold: WHEN there is only one lane of traffic going the DRIVER's direction AND a solid yellow line is on the DRIVER's side of the road, the DRIVER MUST NOT pass a vehicle in front.
  - C6 (PASS-MARK-01): WHEN there is only one lane of traffic going the DRIVER's direction AND a single solid yellow line is on the DRIVER's side of the road, the DRIVER MUST NOT PASS a vehicle in front.
- **PASS-MARK-03** (strength; strength): C8 says "MAY ONLY PASS", forbidding passing elsewhere; gold says "MAY pass" and does not restrict passing elsewhere.
  - gold: WHEN a broken yellow line is next to the PASSER's driving lane AND it is safe, the PASSER MAY pass.
  - C8 (PASS-MARK-03): WHEN a broken yellow line is next to the PASSER's driving lane AND it is safe, the PASSER MAY ONLY PASS.
- **PASS-SIDE-01** (condition; conditions and exceptions): C16 omits the case "overtaking a LIGHT RAIL VEHICLE" from the cases where passing on the right is allowed.
  - gold: WHEN an open highway has two or more lanes going in the PASSER's direction OR the DRIVER ahead is turning left and the PASSER can safely pass on the right OR the PASSER is on a one-way street OR the PASSER is overtaking a LIGHT RAIL VEHICLE, the PASSER MAY ONLY pass on the right.
  - C16 (PASS-SIDE-01): WHEN an open highway has two or more lanes going in the PASSER's direction OR the driver ahead is turning left AND the PASSER can safely PASS on the right OR the PASSER is on a one-way street, the PASSER MAY ONLY PASS on the right.
- **PASS-USER-02** (exception; conditions and exceptions): C19 has no exception; gold adds "UNLESS the LARGE VEHICLE is signaling a left turn".
  - gold: WHEN passing a LARGE VEHICLE, the PASSER MUST pass on the left side, UNLESS the LARGE VEHICLE is signaling a left turn.
  - C19 (PASS-USER-02): WHEN passing a LARGE VEHICLE, the PASSER MUST PASS on the left side.
- **PASS-USER-04** (strength; strength): C21 says "MAY PASS it at no more than 10 mph"; gold says "MAY ONLY pass it at no more than 10 mph".
  - gold: WHEN a bus or LIGHT RAIL VEHICLE is stopped at a SAFETY ZONE or traffic light, the DRIVER MAY ONLY pass it at no more than 10 mph.
  - C21 (PASS-USER-04): WHEN a bus, streetcar, or trolley is stopped at a SAFETY ZONE or traffic light, the DRIVER MAY PASS it at no more than 10 mph.
- **PASS-BEING-02** (condition; conditions and exceptions): C37 drops the condition "the DRIVER is slower than the cars behind"; it applies whenever "cars are behind the DRIVER".
  - gold: WHEN driving on a two-lane road with a TURNOUT AND cars are behind the DRIVER AND the DRIVER is slower than the cars behind, the DRIVER MUST merge into the TURNOUT to allow the cars behind to pass.
  - C37 (PASS-BEING-02): WHEN driving on a two-lane road with a TURNOUT AND cars are behind the DRIVER, the DRIVER MUST merge into the TURNOUT to allow the cars behind to PASS.
- **PASS-BEING-10** (exception; conditions and exceptions): C36 says "maintain lane position" without exception; gold adds "UNLESS the passing vehicle is a motorcycle" and moving aside is possible.
  - gold: WHEN another vehicle is passing the DRIVER OR signals that it plans to pass the DRIVER, the DRIVER MUST maintain lane position, UNLESS the passing vehicle is a motorcycle AND it is possible to move to one side of the lane.
  - C36 (PASS-BEING-01): WHEN a vehicle is passing the DRIVER OR signals that it plans to PASS, the DRIVER being passed MUST allow the vehicle to PASS and maintain lane position and speed.

## Conflicting extracted rules (0)


## Missing gold rules (9)

- PASS-MARK-04: WHEN there are double solid white lines next to the DRIVER's lane, the DRIVER MUST NOT cross them to pass.
- PASS-LOC-06: WHEN on a road with a CENTER LEFT TURN LANE, the DRIVER MUST NOT use the CENTER LEFT TURN LANE to pass.
- PASS-LOC-07: WHEN a do-not-pass sign is posted for the PASSER's direction of travel, the PASSER MUST NOT pass.
- PASS-USER-14: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS passing a vehicle or another bicycle going in the same direction.
- PASS-USER-18: WHEN approaching or passing a SAFETY ZONE, the DRIVER MUST NOT drive through the SAFETY ZONE.
- PASS-USER-20: WHEN a school bus ahead or approaching is flashing its red lights, the DRIVER MUST stop and remain stopped, not driving past the bus, until the children are safely across and the lights stop flashing, UNLESS the school bus is on the other side of a divided or multilane highway with two or more lanes in each direction.
- PASS-USER-21: WHEN returning to the lane in front of a LARGE VEHICLE after passing it, the PASSER MUST NOT move in front of it and then suddenly slow down or stop, or change lanes directly in front of it to reach an exit or turn.
- PASS-BEING-08: WHEN an EMERGENCY VEHICLE using a siren and red lights approaches, the DRIVER MUST drive to the right edge of the road and stop until every EMERGENCY VEHICLE has passed, UNLESS the DRIVER is in an INTERSECTION.
- PASS-BEING-09: WHEN the DRIVER is in an INTERSECTION AND the DRIVER sees an EMERGENCY VEHICLE using a siren and red lights, the DRIVER MUST continue through the INTERSECTION, then drive to the right as soon as it is safe and stop until every EMERGENCY VEHICLE has passed.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (1)

- C31 (PASS-USER-14): WHEN passing a vehicle or another bicycle going in the same direction, the BICYCLIST travelling slower than the flow of traffic MAY ride away from the right curb or edge of the road.

## Covered gold rules (36)

- PASS-GEN-01 ← C1
- PASS-GEN-02 ← C2
- PASS-GEN-03 ← C3
- PASS-GEN-04 ← C4
- PASS-GEN-05 ← C5
- PASS-MARK-02 ← C7
- PASS-LOC-01 ← C9
- PASS-LOC-02 ← C10
- PASS-LOC-03 ← C11
- PASS-LOC-04 ← C12
- PASS-LOC-05 ← C13
- PASS-PROC-01 ← C14
- PASS-PROC-02 ← C15
- PASS-SIDE-02 ← C17
- PASS-USER-01 ← C18
- PASS-USER-03 ← C20
- PASS-USER-05 ← C22
- PASS-USER-06 ← C23
- PASS-USER-07 ← C24
- PASS-USER-08 ← C25
- PASS-USER-09 ← C26
- PASS-USER-10 ← C27
- PASS-USER-11 ← C28
- PASS-USER-12 ← C29
- PASS-USER-13 ← C30
- PASS-USER-15 ← C32
- PASS-USER-16 ← C33
- PASS-USER-17 ← C34
- PASS-USER-19 ← C24, C25
- PASS-COND-01 ← C35
- PASS-BEING-01 ← C36
- PASS-BEING-03 ← C38
- PASS-BEING-04 ← C39
- PASS-BEING-05 ← C40
- PASS-BEING-06 ← C41
- PASS-BEING-07 ← C42

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| MOTORCYCLIST | MOTORCYCLIST |
| PASSING LANE | PASSING LANE |
| TURNOUT | TURNOUT |
| CROSSWALK | CROSSWALK |
| INTERSECTION | INTERSECTION |
| ROUNDABOUT | ROUNDABOUT |
| SAFETY ZONE | SAFETY ZONE |
| LARGE VEHICLE | LARGE VEHICLE |
| LIGHT RAIL VEHICLE | LIGHT RAIL VEHICLE |
| TRAFFIC BREAK | TRAFFIC BREAK |
