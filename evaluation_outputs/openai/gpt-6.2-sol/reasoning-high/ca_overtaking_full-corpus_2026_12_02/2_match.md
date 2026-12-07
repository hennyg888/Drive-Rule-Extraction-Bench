# Semantic match: ca_overtaking_full-corpus_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/ca_overtaking_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Gold set | `gold_set/ca/overtaking/gold_set.json` (52 rules) |
| Scope notes | `gold_set/ca/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 40 covered, 11 partial, 1 missing |
| Extracted rules (63) | 52 match, 0 conflict, 0 duplicate, 2 out of scope, 9 extra |

## Partial gold rules (11)

- **PASS-MARK-01** (condition; conditions and exceptions): C1 limits to "a single solid yellow center line"; gold applies to any "solid yellow line is on the DRIVER's side".
  - gold: WHEN there is only one lane of traffic going the DRIVER's direction AND a solid yellow line is on the DRIVER's side of the road, the DRIVER MUST NOT pass a vehicle in front.
  - C1 (PASS-MARK-01): WHEN there is only one lane in the driver's direction AND a single solid yellow center line is on the driver's side of the road, the DRIVER MUST NOT pass the vehicle ahead.
- **PASS-MARK-02** (condition; conditions and exceptions): C2 only forbids crossing "to pass"; gold requires staying right and "not pass over them" generally, with listed exceptions.
  - gold: WHEN the road has double solid yellow lines, the DRIVER MUST stay to the right of the double solid yellow lines and not pass over them, UNLESS in a high-occupancy vehicle carpool lane with a designated entrance on the left OR instructed by construction or other signs to drive on the other side of the road because the DRIVER's side is closed or blocked OR turning left across a single set of double yellow lines to enter or exit a driveway or private road or make a U-turn.
  - C2 (PASS-MARK-02): WHEN overtaking another vehicle would require crossing double solid yellow lines, the DRIVER MUST NOT cross the lines to pass.
- **PASS-SIDE-01** (condition; conditions and exceptions): C26 omits gold's case "the PASSER is overtaking a LIGHT RAIL VEHICLE" from the MAY ONLY pass-on-right conditions.
  - gold: WHEN an open highway has two or more lanes going in the PASSER's direction OR the DRIVER ahead is turning left and the PASSER can safely pass on the right OR the PASSER is on a one-way street OR the PASSER is overtaking a LIGHT RAIL VEHICLE, the PASSER MAY ONLY pass on the right.
  - C26 (PASS-SIDE-01): WHEN an open highway has 2 or more lanes in the driver's direction OR the driver ahead is turning left and it is safe to pass on the right OR the road is a one-way street, the DRIVER MAY ONLY pass on the right.
- **PASS-USER-02** (exception; conditions and exceptions): C31 "MUST pass on its left" has no exception; gold adds "UNLESS the LARGE VEHICLE is signaling a left turn".
  - gold: WHEN passing a LARGE VEHICLE, the PASSER MUST pass on the left side, UNLESS the LARGE VEHICLE is signaling a left turn.
  - C31 (PASS-LARGE-04): WHEN overtaking a large vehicle or truck, the DRIVER MUST pass on its left.
- **PASS-USER-04** (strength; strength): C34 says "MAY pass it at no more than 10 mph"; gold says "MAY ONLY pass it at no more than 10 mph".
  - gold: WHEN a bus or LIGHT RAIL VEHICLE is stopped at a SAFETY ZONE or traffic light, the DRIVER MAY ONLY pass it at no more than 10 mph.
  - C34 (PASS-TRANS-02): WHEN a bus, streetcar, or trolley is stopped at a SAFETY ZONE or traffic light, the DRIVER MAY pass it at no more than 10 mph.
- **PASS-USER-11** (exception; conditions and exceptions): C50 adds "UNLESS there is a steady flow of oncoming vehicles"; gold has no such exception.
  - gold: WHEN on a two-lane road with an oncoming vehicle to the left AND a BICYCLIST ahead to the right, the DRIVER MUST slow down, let the oncoming vehicle pass, then move left to allow plenty of space (at least three feet) to pass the BICYCLIST, and not drive between the vehicle and the BICYCLIST.
  - C50 (PASS-BIKE-09): WHEN preparing to overtake a CYCLIST ahead on the right on a two-lane road AND a vehicle is approaching in the opposite lane, the DRIVER MUST slow down, let the oncoming vehicle pass, then move left to pass the CYCLIST with at least 3 feet of clearance, UNLESS there is a steady flow of oncoming vehicles.
- **PASS-USER-14** (action; faithfulness): C43 only states the permission when passing; gold's main duty "MUST ride as close as possible to the right curb" is only implied.
  - gold: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS passing a vehicle or another bicycle going in the same direction.
  - C43 (PASS-BIKE-02): WHEN traveling slower than the flow of traffic AND passing a vehicle or another bicycle traveling in the same direction, the CYCLIST MAY ride farther from the right curb or edge of the road than the keep-right rule otherwise allows.
- **PASS-USER-18** (condition; conditions and exceptions): C33 limits to "passing a bus, streetcar, or trolley beside a SAFETY ZONE"; gold applies "WHEN approaching or passing a SAFETY ZONE".
  - gold: WHEN approaching or passing a SAFETY ZONE, the DRIVER MUST NOT drive through the SAFETY ZONE.
  - C33 (PASS-TRANS-01): WHEN passing a bus, streetcar, or trolley beside a SAFETY ZONE, the DRIVER MUST NOT drive through the SAFETY ZONE.
- **PASS-BEING-02** (condition; conditions and exceptions): C52 drops gold's condition "the DRIVER is slower than the cars behind", applying whenever a turnout would let cars pass.
  - gold: WHEN driving on a two-lane road with a TURNOUT AND cars are behind the DRIVER AND the DRIVER is slower than the cars behind, the DRIVER MUST merge into the TURNOUT to allow the cars behind to pass.
  - C52 (PASS-BEING-01): WHEN driving on a two-lane road with a TURNOUT AND using it would allow following cars to pass, the DRIVER MUST merge into the TURNOUT to let the following cars pass.
- **PASS-BEING-08** (condition; conditions and exceptions): C56 limits to an emergency vehicle that "approaches from behind"; gold applies whenever it "approaches".
  - gold: WHEN an EMERGENCY VEHICLE using a siren and red lights approaches, the DRIVER MUST drive to the right edge of the road and stop until every EMERGENCY VEHICLE has passed, UNLESS the DRIVER is in an INTERSECTION.
  - C56 (PASS-BEING-05): WHEN an emergency vehicle using a siren and red lights approaches from behind, the DRIVER MUST yield by driving to the right edge of the road and stopping there until the emergency vehicles have passed, UNLESS already in an intersection, in which event continue through it and then pull to the right and stop as soon as it is safe.
- **PASS-BEING-10** (exception; conditions and exceptions): C54 "maintain lane position" lacks gold's "UNLESS the passing vehicle is a motorcycle AND it is possible to move".
  - gold: WHEN another vehicle is passing the DRIVER OR signals that it plans to pass the DRIVER, the DRIVER MUST maintain lane position, UNLESS the passing vehicle is a motorcycle AND it is possible to move to one side of the lane.
  - C54 (PASS-BEING-03): WHEN another vehicle is passing the driver's vehicle OR another vehicle signals an intent to pass it, the DRIVER MUST allow the other vehicle to pass and maintain lane position and speed.

## Conflicting extracted rules (0)


## Missing gold rules (1)

- PASS-USER-16: WHEN approaching a stationary EMERGENCY VEHICLE with flashing emergency signal lights (hazard lights) OR a stationary tow truck displaying flashing amber warning lights OR a stopped road work vehicle displaying emergency flashing or amber warning lights, the DRIVER MUST move over and slow down.

## Duplicates (0)

None.

## Out of scope (2)

- C55 (PASS-BEING-04): WHEN traveling slower than other traffic AND a SLOWER TRAFFIC KEEP RIGHT SIGN applies, the DRIVER MUST keep right. — slower traffic keeping right is out of scope per scope notes
- C58 (PASS-BEING-07): WHEN choosing to drive slower than other traffic on a road with a right lane available, the DRIVER MUST drive in the right lane. — slower traffic keeping right is out of scope per scope notes

## Extra (no gold equivalent) (9)

- C3 (PASS-MARK-03): WHEN overtaking would require driving on or across two sets of solid double yellow lines spaced 2 feet or more apart, the DRIVER MUST NOT drive on or across the barrier, UNLESS using a designated opening.
- C7 (PASS-MARK-07): WHEN overtaking another road user, the DRIVER MUST NOT drive in a bicycle lane to make the pass.
- C9 (PASS-PROC-02): WHEN planning a freeway lane change to pass another vehicle or return after passing, the DRIVER SHOULD signal at least 5 seconds before changing lanes.
- C15 (PASS-PROC-08): WHEN overtaking another vehicle, the DRIVER SHOULD NOT linger directly alongside it.
- C16 (PASS-PROC-09): WHEN overtaking another vehicle, the DRIVER MUST NOT stay in the other driver's BLIND SPOTS.
- C36 (PASS-TRANS-04): WHEN coming up behind a school bus flashing its yellow lights, the DRIVER MUST slow down and prepare to stop.
- C38 (PASS-MOTO-01): WHEN overtaking traffic on a motorcycle, the DRIVER of a motorcycle MAY share lanes with other vehicles by LANE SPLITTING.
- C39 (PASS-MOTO-02): WHEN maneuvering to pass a motorcycle AND giving the motorcycle the full lane is possible, the DRIVER MUST give the motorcycle the full lane.
- C60 (PASS-HAZ-01): WHEN overtaking would interfere with a funeral procession, the DRIVER MUST NOT make the pass.

## Covered gold rules (40)

- PASS-GEN-01 ← C12
- PASS-GEN-02 ← C17
- PASS-GEN-03 ← C13
- PASS-GEN-04 ← C21
- PASS-GEN-05 ← C10
- PASS-MARK-03 ← C4
- PASS-MARK-04 ← C5
- PASS-LOC-01 ← C18
- PASS-LOC-02 ← C19
- PASS-LOC-03 ← C20
- PASS-LOC-04 ← C25
- PASS-LOC-05 ← C24
- PASS-LOC-06 ← C6
- PASS-LOC-07 ← C23
- PASS-PROC-01 ← C14, C8, C11
- PASS-PROC-02 ← C22
- PASS-SIDE-02 ← C27
- PASS-USER-01 ← C29
- PASS-USER-03 ← C32
- PASS-USER-05 ← C35
- PASS-USER-06 ← C40
- PASS-USER-07 ← C46
- PASS-USER-08 ← C47, C42
- PASS-USER-09 ← C48
- PASS-USER-10 ← C49
- PASS-USER-12 ← C51
- PASS-USER-13 ← C44
- PASS-USER-15 ← C63
- PASS-USER-17 ← C62
- PASS-USER-19 ← C46, C42
- PASS-USER-20 ← C37
- PASS-USER-21 ← C28, C30
- PASS-COND-01 ← C61
- PASS-BEING-01 ← C54
- PASS-BEING-03 ← C53
- PASS-BEING-04 ← C57
- PASS-BEING-05 ← C59
- PASS-BEING-06 ← C41
- PASS-BEING-07 ← C45
- PASS-BEING-09 ← C56

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| BLIND SPOTS | (no gold equivalent) |
| PASSING LANE | PASSING LANE |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| TURNOUT | TURNOUT |
| CROSSWALK | CROSSWALK |
| DO NOT PASS SIGN | (no gold equivalent) |
| SLOWER TRAFFIC KEEP RIGHT SIGN | (no gold equivalent) |
| SAFETY ZONE | SAFETY ZONE |
| LANE SPLITTING | (no gold equivalent) |
