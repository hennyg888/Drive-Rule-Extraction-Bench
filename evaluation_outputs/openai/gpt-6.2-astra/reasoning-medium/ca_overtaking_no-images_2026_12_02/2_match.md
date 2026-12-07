# Semantic match: ca_overtaking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/ca_overtaking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | ca · overtaking · no-images |
| Gold set | `gold_set/ca/overtaking/gold_set.json` (52 rules) |
| Scope notes | `gold_set/ca/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 40 covered, 6 partial, 6 missing |
| Extracted rules (51) | 45 match, 0 conflict, 0 duplicate, 1 out of scope, 5 extra |

## Partial gold rules (6)

- **PASS-MARK-02** (condition; conditions and exceptions): C2 only forbids crossing "to pass"; gold requires to "stay to the right of the double solid yellow lines and not pass over them" generally.
  - gold: WHEN the road has double solid yellow lines, the DRIVER MUST stay to the right of the double solid yellow lines and not pass over them, UNLESS in a high-occupancy vehicle carpool lane with a designated entrance on the left OR instructed by construction or other signs to drive on the other side of the road because the DRIVER's side is closed or blocked OR turning left across a single set of double yellow lines to enter or exit a driveway or private road or make a U-turn.
  - C2 (PASS-MARK-02): WHEN double solid yellow lines separate the PASSER from the intended passing path, the PASSER MUST NOT cross the lines to pass.
- **PASS-SIDE-01** (condition; conditions and exceptions): C21 lists three cases; gold adds "the PASSER is overtaking a LIGHT RAIL VEHICLE" as a case allowing passing on the right.
  - gold: WHEN an open highway has two or more lanes going in the PASSER's direction OR the DRIVER ahead is turning left and the PASSER can safely pass on the right OR the PASSER is on a one-way street OR the PASSER is overtaking a LIGHT RAIL VEHICLE, the PASSER MAY ONLY pass on the right.
  - C21 (PASS-SIDE-01): WHEN an open highway has at least two lanes going in the PASSER's direction OR the driver ahead is turning left and the PASSER can safely pass on the right OR the road is a one-way street, the PASSER MAY ONLY pass on the right.
- **PASS-USER-02** (exception; conditions and exceptions): C33 says "MUST pass on the left" with no exception; gold adds "UNLESS the LARGE VEHICLE is signaling a left turn".
  - gold: WHEN passing a LARGE VEHICLE, the PASSER MUST pass on the left side, UNLESS the LARGE VEHICLE is signaling a left turn.
  - C33 (PASS-TRUCK-04): WHEN passing a large vehicle or truck, the PASSER MUST pass on the left, stay alongside no longer than needed, and move ahead of it after passing.
- **PASS-USER-04** (strength; strength): C35 says "MAY pass it at no more than 10 mph"; gold says "MAY ONLY pass it at no more than 10 mph".
  - gold: WHEN a bus or LIGHT RAIL VEHICLE is stopped at a SAFETY ZONE or traffic light, the DRIVER MAY ONLY pass it at no more than 10 mph.
  - C35 (PASS-RAIL-02): WHEN a bus, streetcar, or trolley is stopped at a SAFETY ZONE or traffic light, the PASSER MAY pass it at no more than 10 mph.
- **PASS-USER-11** (exception; conditions and exceptions): C47 adds "UNLESS there is a steady flow of oncoming vehicles"; gold has no such exception.
  - gold: WHEN on a two-lane road with an oncoming vehicle to the left AND a BICYCLIST ahead to the right, the DRIVER MUST slow down, let the oncoming vehicle pass, then move left to allow plenty of space (at least three feet) to pass the BICYCLIST, and not drive between the vehicle and the BICYCLIST.
  - C47 (PASS-BIKE-08): WHEN on a two-lane road with an oncoming vehicle to the left and a CYCLIST ahead to the right, the PASSER MUST slow down, let the oncoming vehicle pass, then move left to pass the CYCLIST with at least three feet of space, UNLESS there is a steady flow of oncoming vehicles.
- **PASS-BEING-02** (condition; conditions and exceptions): C23 applies "when letting cars behind pass"; gold applies when "the DRIVER is slower than the cars behind".
  - gold: WHEN driving on a two-lane road with a TURNOUT AND cars are behind the DRIVER AND the DRIVER is slower than the cars behind, the DRIVER MUST merge into the TURNOUT to allow the cars behind to pass.
  - C23 (PASS-BEING-01): WHEN letting cars behind pass on a two-lane road with a turnout area or lane, the DRIVER MUST merge into the turnout area or lane.

## Conflicting extracted rules (0)


## Missing gold rules (6)

- PASS-LOC-07: WHEN a do-not-pass sign is posted for the PASSER's direction of travel, the PASSER MUST NOT pass.
- PASS-USER-13: WHEN behind a BICYCLIST in a travel lane who is not able to be passed, the DRIVER SHOULD follow at a safe distance.
- PASS-USER-14: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS passing a vehicle or another bicycle going in the same direction.
- PASS-USER-16: WHEN approaching a stationary EMERGENCY VEHICLE with flashing emergency signal lights (hazard lights) OR a stationary tow truck displaying flashing amber warning lights OR a stopped road work vehicle displaying emergency flashing or amber warning lights, the DRIVER MUST move over and slow down.
- PASS-BEING-08: WHEN an EMERGENCY VEHICLE using a siren and red lights approaches, the DRIVER MUST drive to the right edge of the road and stop until every EMERGENCY VEHICLE has passed, UNLESS the DRIVER is in an INTERSECTION.
- PASS-BEING-09: WHEN the DRIVER is in an INTERSECTION AND the DRIVER sees an EMERGENCY VEHICLE using a siren and red lights, the DRIVER MUST continue through the INTERSECTION, then drive to the right as soon as it is safe and stop until every EMERGENCY VEHICLE has passed.

## Duplicates (0)

None.

## Out of scope (1)

- C45 (PASS-BIKE-06): WHEN preparing to turn near a CYCLIST and merging toward the curb or into the bike lane, the DRIVER MUST merge safely behind the CYCLIST rather than cutting ahead. — about merging behind a cyclist to turn, a lane change not made for passing

## Extra (no gold equivalent) (5)

- C3 (PASS-MARK-03): WHEN two sets of solid double yellow lines are spaced at least two feet apart, the PASSER MUST NOT drive on or over the barrier to pass, UNLESS at a designated opening.
- C8 (PASS-LANE-03): WHEN a bicycle lane runs alongside traffic, the PASSER in a motor vehicle MUST NOT use the bicycle lane to overtake.
- C37 (PASS-MOTO-01): WHEN a motorcycle is sharing the lane, the DRIVER MAY share the lane with the motorcycle.
- C38 (PASS-MOTO-02): WHEN sharing the road with a motorcycle, the DRIVER MUST give the motorcycle the full lane whenever possible.
- C41 (PASS-BIKE-02): WHEN traveling slower than the flow of traffic AND passing a vehicle or another bicycle traveling in the same direction, the CYCLIST MAY move away from the right curb or edge of the road to pass.

## Covered gold rules (40)

- PASS-GEN-01 ← C9
- PASS-GEN-02 ← C10
- PASS-GEN-03 ← C11
- PASS-GEN-04 ← C15
- PASS-GEN-05 ← C6
- PASS-MARK-01 ← C1
- PASS-MARK-03 ← C4
- PASS-MARK-04 ← C5
- PASS-LOC-01 ← C12
- PASS-LOC-02 ← C13
- PASS-LOC-03 ← C14
- PASS-LOC-04 ← C18
- PASS-LOC-05 ← C17
- PASS-LOC-06 ← C7
- PASS-PROC-01 ← C20
- PASS-PROC-02 ← C16
- PASS-SIDE-02 ← C22
- PASS-USER-01 ← C31
- PASS-USER-03 ← C33
- PASS-USER-05 ← C36
- PASS-USER-06 ← C39
- PASS-USER-07 ← C42
- PASS-USER-08 ← C43
- PASS-USER-09 ← C44
- PASS-USER-10 ← C46
- PASS-USER-12 ← C48
- PASS-USER-15 ← C51
- PASS-USER-17 ← C50
- PASS-USER-18 ← C34
- PASS-USER-19 ← C40, C42
- PASS-USER-20 ← C49
- PASS-USER-21 ← C30, C32
- PASS-COND-01 ← C19
- PASS-BEING-01 ← C25
- PASS-BEING-03 ← C24
- PASS-BEING-04 ← C28
- PASS-BEING-05 ← C29
- PASS-BEING-06 ← C26
- PASS-BEING-07 ← C27
- PASS-BEING-10 ← C25, C26

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| CYCLIST | BICYCLIST |
| PASSING LANE | PASSING LANE |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| BLIND SPOT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| ROUNDABOUT | ROUNDABOUT |
| TRAFFIC BREAK | TRAFFIC BREAK |
| TAILGATER | (no gold equivalent) |
