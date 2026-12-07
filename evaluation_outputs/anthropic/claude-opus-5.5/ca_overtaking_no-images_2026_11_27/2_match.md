# Semantic match: ca_overtaking_no-images_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_overtaking_no-images_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · overtaking · no-images |
| Gold set | `gold_set/ca/overtaking/gold_set.json` (52 rules) |
| Scope notes | `gold_set/ca/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 39 covered, 9 partial, 4 missing |
| Extracted rules (46) | 46 match, 0 conflict, 0 duplicate, 0 out of scope, 0 extra |

## Partial gold rules (9)

- **PASS-MARK-01** (condition; conditions and exceptions): C10 applies only to a "SINGLE SOLID YELLOW LINE"; gold applies to any "solid yellow line" on the driver's side.
  - gold: WHEN there is only one lane of traffic going the DRIVER's direction AND a solid yellow line is on the DRIVER's side of the road, the DRIVER MUST NOT pass a vehicle in front.
  - C10 (PASS-MARK-01): WHEN there is only one lane of traffic going in the DRIVER's direction AND a SINGLE SOLID YELLOW LINE is on the DRIVER's side of the road, the DRIVER MUST NOT PASS a vehicle in front.
- **PASS-MARK-02** (condition; conditions and exceptions): C11 applies only "WHEN passing"; gold requires staying right of double solid yellow lines generally, with listed exceptions.
  - gold: WHEN the road has double solid yellow lines, the DRIVER MUST stay to the right of the double solid yellow lines and not pass over them, UNLESS in a high-occupancy vehicle carpool lane with a designated entrance on the left OR instructed by construction or other signs to drive on the other side of the road because the DRIVER's side is closed or blocked OR turning left across a single set of double yellow lines to enter or exit a driveway or private road or make a U-turn.
  - C11 (PASS-MARK-02): WHEN passing AND DOUBLE SOLID YELLOW LINES mark the road, the PASSER MUST NOT pass over the DOUBLE SOLID YELLOW LINES.
- **PASS-SIDE-01** (condition; conditions and exceptions): C22 omits the case "overtaking a LIGHT RAIL VEHICLE" from the cases where passing on the right is allowed.
  - gold: WHEN an open highway has two or more lanes going in the PASSER's direction OR the DRIVER ahead is turning left and the PASSER can safely pass on the right OR the PASSER is on a one-way street OR the PASSER is overtaking a LIGHT RAIL VEHICLE, the PASSER MAY ONLY pass on the right.
  - C22 (PASS-SIDE-01): WHEN an open highway has two or more lanes going in the PASSER's direction OR the driver ahead is turning left and the PASSER can safely PASS on the right OR the PASSER is on a one-way street, the PASSER MAY ONLY PASS on the right.
- **PASS-USER-02** (exception; conditions and exceptions): C24 has no exception; gold adds "UNLESS the LARGE VEHICLE is signaling a left turn".
  - gold: WHEN passing a LARGE VEHICLE, the PASSER MUST pass on the left side, UNLESS the LARGE VEHICLE is signaling a left turn.
  - C24 (PASS-SIDE-03): WHEN passing a LARGE VEHICLE, the PASSER MUST PASS on the left side of the LARGE VEHICLE.
- **PASS-USER-13** (condition; conditions and exceptions): C31 applies to a bicyclist "travelling slower than the flow of traffic"; gold applies to one "not able to be passed".
  - gold: WHEN behind a BICYCLIST in a travel lane who is not able to be passed, the DRIVER SHOULD follow at a safe distance.
  - C31 (PASS-USER-06): WHEN behind a BICYCLIST travelling slower than the flow of traffic in the travel lane, the DRIVER SHOULD follow at a safe distance.
- **PASS-USER-21** (action; faithfulness): C29 only forbids "suddenly slow down or stop"; gold also forbids "change lanes directly in front of it to reach an exit or turn".
  - gold: WHEN returning to the lane in front of a LARGE VEHICLE after passing it, the PASSER MUST NOT move in front of it and then suddenly slow down or stop, or change lanes directly in front of it to reach an exit or turn.
  - C29 (PASS-USER-04): WHEN moving in front of a LARGE VEHICLE, the DRIVER MUST NOT suddenly slow down or stop.
- **PASS-BEING-02** (condition; conditions and exceptions): C41 applies whenever "vehicles are behind"; gold requires "the DRIVER is slower than the cars behind".
  - gold: WHEN driving on a two-lane road with a TURNOUT AND cars are behind the DRIVER AND the DRIVER is slower than the cars behind, the DRIVER MUST merge into the TURNOUT to allow the cars behind to pass.
  - C41 (PASS-BEING-02): WHEN on a two-lane road with a TURNOUT AND vehicles are behind the DRIVER, the DRIVER MUST merge into the TURNOUT to allow the vehicles behind to PASS.
- **PASS-BEING-07** (condition; conditions and exceptions): C46 applies when "riding in a travel lane slower than traffic"; gold requires "vehicles are following the BICYCLIST".
  - gold: WHEN vehicles are following the BICYCLIST AND it is safe, the BICYCLIST SHOULD move to a position that allows vehicles to pass.
  - C46 (PASS-BEING-07): WHEN riding in a travel lane slower than traffic AND it is safe, the BICYCLIST SHOULD move to a position that allows vehicles to PASS.
- **PASS-BEING-10** (exception; conditions and exceptions): C40 has no exception; gold adds "UNLESS the passing vehicle is a motorcycle AND it is possible to move to one side".
  - gold: WHEN another vehicle is passing the DRIVER OR signals that it plans to pass the DRIVER, the DRIVER MUST maintain lane position, UNLESS the passing vehicle is a motorcycle AND it is possible to move to one side of the lane.
  - C40 (PASS-BEING-01): WHEN a vehicle is passing the DRIVER OR signals that it plans to PASS, the DRIVER MUST allow the vehicle to PASS and maintain lane position and speed.

## Conflicting extracted rules (0)


## Missing gold rules (4)

- PASS-LOC-07: WHEN a do-not-pass sign is posted for the PASSER's direction of travel, the PASSER MUST NOT pass.
- PASS-USER-20: WHEN a school bus ahead or approaching is flashing its red lights, the DRIVER MUST stop and remain stopped, not driving past the bus, until the children are safely across and the lights stop flashing, UNLESS the school bus is on the other side of a divided or multilane highway with two or more lanes in each direction.
- PASS-BEING-08: WHEN an EMERGENCY VEHICLE using a siren and red lights approaches, the DRIVER MUST drive to the right edge of the road and stop until every EMERGENCY VEHICLE has passed, UNLESS the DRIVER is in an INTERSECTION.
- PASS-BEING-09: WHEN the DRIVER is in an INTERSECTION AND the DRIVER sees an EMERGENCY VEHICLE using a siren and red lights, the DRIVER MUST continue through the INTERSECTION, then drive to the right as soon as it is safe and stop until every EMERGENCY VEHICLE has passed.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (39)

- PASS-GEN-01 ← C1
- PASS-GEN-02 ← C2
- PASS-GEN-03 ← C3
- PASS-GEN-04 ← C18
- PASS-GEN-05 ← C4
- PASS-MARK-03 ← C12
- PASS-MARK-04 ← C13
- PASS-LOC-01 ← C15
- PASS-LOC-02 ← C16
- PASS-LOC-03 ← C17
- PASS-LOC-04 ← C19
- PASS-LOC-05 ← C8
- PASS-LOC-06 ← C14
- PASS-PROC-01 ← C20
- PASS-PROC-02 ← C5
- PASS-SIDE-02 ← C23
- PASS-USER-01 ← C21
- PASS-USER-03 ← C28
- PASS-USER-04 ← C26
- PASS-USER-05 ← C25
- PASS-USER-06 ← C30
- PASS-USER-07 ← C32
- PASS-USER-08 ← C33
- PASS-USER-09 ← C34
- PASS-USER-10 ← C35
- PASS-USER-11 ← C36
- PASS-USER-12 ← C37
- PASS-USER-14 ← C38
- PASS-USER-15 ← C7
- PASS-USER-16 ← C39
- PASS-USER-17 ← C9
- PASS-USER-18 ← C27
- PASS-USER-19 ← C32, C33
- PASS-COND-01 ← C6
- PASS-BEING-01 ← C40
- PASS-BEING-03 ← C42
- PASS-BEING-04 ← C43
- PASS-BEING-05 ← C44
- PASS-BEING-06 ← C45

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| PASSING LANE | PASSING LANE |
| SINGLE SOLID YELLOW LINE | (no gold equivalent) |
| DOUBLE SOLID YELLOW LINES | (no gold equivalent) |
| BROKEN YELLOW LINE | (no gold equivalent) |
| DOUBLE SOLID WHITE LINES | (no gold equivalent) |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| TURNOUT | TURNOUT |
| ROUNDABOUT | ROUNDABOUT |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| TRAFFIC BREAK | TRAFFIC BREAK |
| LARGE VEHICLE | LARGE VEHICLE |
