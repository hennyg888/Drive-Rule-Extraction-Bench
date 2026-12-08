# Semantic match: mto_overtaking_full-corpus_2026_11_23

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/mto_overtaking_full-corpus_2026_11_23.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Gold set | `gold_set/mto/overtaking/gold_set.json` (77 rules) |
| Scope notes | `gold_set/mto/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261208-142032-eval-match-7-extractions` |
| Gold rules | 63 covered, 5 partial, 9 missing |
| Extracted rules (77) | 62 match, 0 conflict, 3 duplicate, 6 out of scope, 6 extra |

## Partial gold rules (5)

- **PASS-GEN-05** (exception; conditions and exceptions): C24 has no exception; gold adds "UNLESS the DRIVER is driving a truck on a road that has a TRUCK PASSING LANE".
  - gold: WHEN driving on a multi-lane FREEWAY AND passing traffic moving slower than the speed limit, the DRIVER MUST use the far left lane, and not stay in that lane after passing, UNLESS the DRIVER is driving a truck on a road that has a TRUCK PASSING LANE.
  - C24 (PASS-LANE-04): WHEN driving on a multilane FREEWAY, the DRIVER MUST use the left lanes to PASS traffic travelling below the speed limit, avoid remaining in the far left lane after passing, and return to the right-hand lane when possible.
- **PASS-SIDE-04** (actor; scope): C27 applies to "the DRIVER taking the Level Two road test"; gold applies to every DRIVER.
  - gold: WHEN driving through an intersection AND the DRIVER's lane is blocked by a vehicle turning left or a vehicle edging into the intersection from the right, the DRIVER MUST slow down or stop and not pull out to go around the vehicle.
  - C27 (PASS-LANE-07): WHEN driving through an intersection AND the lane is blocked by a left-turning vehicle or a vehicle edging in from the right, the DRIVER taking the Level Two road test MUST slow down or stop instead of pulling out to go around the vehicle.
- **PASS-USER-04** (condition; conditions and exceptions): C38 applies "WHEN overtaking a motorcycle, bicycle..." generally; gold only when the rider "has pulled to the left or right side of its lane".
  - gold: WHEN a motorcycle, bicycle, limited-speed motorcycle or moped has pulled to the left or right side of its lane AND the DRIVER wants to pass it, the DRIVER MUST pass by changing lanes, not within the same lane.
  - C38 (PASS-BIKE-07): WHEN overtaking a motorcycle, bicycle, limited-speed motorcycle or moped, the DRIVER MUST change lanes to PASS rather than passing in the same lane.
- **PASS-USER-10** (condition; conditions and exceptions): C43 covers only "farm machinery displaying a SLOW-MOVING VEHICLE SIGN"; gold covers "farm machinery or another vehicle displaying" the sign.
  - gold: WHEN behind farm machinery or another vehicle displaying a SLOW-MOVING VEHICLE SIGN, the DRIVER MUST NOT pass, UNLESS it is safe to do so.
  - C43 (PASS-USER-05): WHEN approaching farm machinery displaying a SLOW-MOVING VEHICLE SIGN, the DRIVER MUST slow down, proceed cautiously, stay well back and wait until it is safe to PASS.
- **PASS-USER-25** (exception; conditions and exceptions): C54 releases only when bus "has moved AND" lights stopped AND arm folded; gold releases "until the bus moves or" lights stop and arm folds.
  - gold: WHEN approaching a stopped SCHOOL BUS that has its overhead red lights flashing or its stop arm activated AND the DRIVER is coming from behind the bus or the road has no MEDIAN STRIP, the DRIVER MUST stop, at least 20 metres away when coming from behind the bus or at a safe distance for children to get off the bus and cross the road when approaching from the front, and not proceed until the bus moves or the red lights have stopped flashing and the stop arm has folded away.
  - C52 (PASS-BUS-02): WHEN approaching a school bus from behind AND the bus has flashing overhead red lights or an activated stop arm, the DRIVER MUST stop at least 20 metres behind the bus.
  - C53 (PASS-BUS-03): WHEN approaching a school bus from the front AND the bus has flashing overhead red lights or an activated stop arm, the DRIVER MUST stop at a safe distance so children can get off the bus and cross in front of the vehicle, UNLESS a MEDIAN separates the driver's roadway from the bus.
  - C54 (PASS-BUS-04): WHEN stopped as required for a school bus with flashing overhead red lights or an activated stop arm, the DRIVER MUST NOT proceed, UNLESS the bus has moved AND its overhead red lights have stopped flashing AND its stop arm is no longer activated.

## Conflicting extracted rules (0)


## Missing gold rules (9)

- PASS-GEN-02: WHEN the DRIVER is in doubt about whether a PASS can be made safely, the DRIVER MUST NOT pass.
- PASS-GEN-06: WHEN following another vehicle AND considering changing lanes to go around it, the DRIVER SHOULD consider staying behind it for a few seconds rather than going around it.
- PASS-NIGHT-01: WHEN using headlights AND less than 60 metres behind another vehicle, the DRIVER MUST use low-beam headlights, UNLESS the DRIVER has pulled out and is moving alongside the vehicle being passed.
- PASS-NIGHT-02: WHEN passing at night, the DRIVER SHOULD be very careful.
- PASS-LOC-08: WHEN in or near an intersection, the DRIVER MUST NOT change lanes to pass.
- PASS-SIGN-05: WHEN a hazard marker sign is posted at a hazard close to the edge of the road, the DRIVER MAY pass the hazard on the side shown by the sign's downward lines.
- PASS-SIDE-05: WHEN passing another vehicle, the DRIVER SHOULD pass on the left of the vehicle being passed, UNLESS passing a STREETCAR AND not driving on a one-way road.
- PASS-USER-23: WHEN an animal is on or near the road, the DRIVER MUST slow down and pass carefully.
- PASS-BEING-03: WHEN another vehicle is passing or trying to pass the DRIVER's vehicle, the DRIVER MUST NOT drive so as to prevent the other vehicle from passing.

## Duplicates (3)

- C14 (PASS-LOC-06): WHEN between a sign reading “No Passing Here to Crossing” and the PEDESTRIAN CROSSOVER it marks, the DRIVER MUST NOT PASS another vehicle. — repeats the crossover no-passing rule of C10 via its sign
- C26 (PASS-LANE-06): WHEN travelling more slowly than other traffic on a multilane road with a slower-traffic-keep-right sign, the DRIVER MUST keep to the right-hand lane. — repeats the keep-right rule of C1 for slow traffic
- C70 (PASS-HAZ-13): WHEN driving in blowing snow or a whiteout, the DRIVER SHOULD NOT PASS another vehicle. — weaker SHOULD NOT wording of the whiteout no-passing rule matched by C71

## Out of scope (6)

- C40 (PASS-USER-02): WHEN a large vehicle ahead is making a right turn, the DRIVER MUST stay well back until it has completely cleared the lane rather than advancing into the space that opens to its right. — moving up beside a large vehicle turning, not overtaking, per scope notes
- C41 (PASS-USER-03): WHEN a large vehicle ahead is making a left turn where two left-turn lanes are available, the DRIVER MUST stay well back until it has cleared the turn rather than advancing into the lane to its left. — moving up beside a large vehicle turning, not overtaking, per scope notes
- C47 (PASS-USER-09): WHEN parked beside the roadway AND about to open a vehicle door, the DRIVER MUST look behind and check the mirrors and the relevant BLIND SPOT for passing cyclists, and open the door only if it will not endanger anyone or interfere with traffic. — opening a parked vehicle's door is a task outside driving, not overtaking
- C48 (PASS-USER-10): WHEN opening the driver's door of a parked vehicle beside traffic, the DRIVER SHOULD use the right hand to open the door so that the motion prompts a shoulder check. — which hand opens the door is a human-only task
- C49 (PASS-USER-11): WHEN a vehicle door must be opened next to traffic, the DRIVER MUST keep it open only long enough to load or unload passengers. — door opening while parked, not overtaking
- C66 (PASS-HAZ-09): WHEN slowing to pass a stopped emergency vehicle flashing red or red-and-blue lights or a stopped tow truck flashing amber lights on the same side of the road in the direction of travel, the DRIVER of a manual-transmission vehicle SHOULD use the brakes rather than downshifting so the brake lights come on. — about manual gear downshifting, a human-only task

## Extra (no gold equivalent) (6)

- C42 (PASS-USER-04): WHEN approaching in the lane adjacent to a municipal transit bus stopped at a dedicated bus stop AND the bus signals its intent to re-enter that lane, the DRIVER MUST yield to the bus and allow it to re-enter traffic.
- C51 (PASS-BUS-01): WHEN approaching a school bus with its overhead amber lights flashing, the DRIVER MUST slow down and prepare to stop, UNLESS approaching the bus from the front on the opposite side of a MEDIAN.
- C61 (PASS-HAZ-04): WHEN a fire vehicle responding to an alarm has passed and is travelling ahead, the DRIVER MUST NOT follow within 150 metres of the fire vehicle.
- C62 (PASS-HAZ-05): WHEN an emergency vehicle approaches from any direction with flashing red or red-and-blue lights or a sounding siren or bell, the DRIVER MUST stop immediately as near as practical to the right-hand curb or roadway edge, keeping parallel to the roadway and clear of intersections, ramps and the shoulder, UNLESS on a one-way road or divided highway with more than two traffic lanes, in which case stop at the closest curb or roadway edge OR an enforcement officer is directing the driver where to stop.
- C63 (PASS-HAZ-06): WHEN stopped to let an approaching emergency vehicle pass, the DRIVER MUST wait for it to pass, watch for additional responding emergency vehicles, verify that the way is clear and signal before merging back into traffic.
- C77 (PASS-TOW-05): WHEN recovering after air turbulence from a truck or bus that has passed pushes the trailer sideways, the DRIVER towing a trailer SHOULD consider increasing speed slightly to help restore the vehicle and trailer's position.

## Covered gold rules (63)

- PASS-GEN-01 ← C2
- PASS-GEN-03 ← C2
- PASS-GEN-04 ← C1
- PASS-GEN-07 ← C25
- PASS-PROC-01 ← C3
- PASS-PROC-02 ← C4
- PASS-PROC-03 ← C3
- PASS-PROC-04 ← C5
- PASS-PROC-05 ← C5
- PASS-PROC-06 ← C5
- PASS-PROC-07 ← C6
- PASS-NIGHT-03 ← C7
- PASS-NIGHT-04 ← C8
- PASS-LOC-01 ← C10
- PASS-LOC-02 ← C11
- PASS-LOC-03 ← C12
- PASS-LOC-04 ← C9
- PASS-LOC-05 ← C21
- PASS-LOC-06 ← C18
- PASS-LOC-07 ← C17
- PASS-MARK-01 ← C15
- PASS-MARK-02 ← C16
- PASS-SIGN-01 ← C13
- PASS-SIGN-02 ← C72
- PASS-SIGN-03 ← C22
- PASS-SIGN-04 ← C23
- PASS-SIDE-01 ← C19
- PASS-SIDE-02 ← C20
- PASS-SIDE-03 ← C55
- PASS-USER-01 ← C33
- PASS-USER-02 ← C35
- PASS-USER-03 ← C36
- PASS-USER-05 ← C37
- PASS-USER-06 ← C37
- PASS-USER-07 ← C39
- PASS-USER-08 ← C39
- PASS-USER-09 ← C50
- PASS-USER-11 ← C44
- PASS-USER-12 ← C45
- PASS-USER-13 ← C58
- PASS-USER-14 ← C59
- PASS-USER-15 ← C46
- PASS-USER-16 ← C56
- PASS-USER-17 ← C57
- PASS-USER-18 ← C64
- PASS-USER-19 ← C65
- PASS-USER-20 ← C67, C68
- PASS-USER-21 ← C60
- PASS-USER-22 ← C60
- PASS-USER-24 ← C34
- PASS-WX-01 ← C69
- PASS-WX-02 ← C69
- PASS-WX-03 ← C71
- PASS-BEING-01 ← C28
- PASS-BEING-02 ← C29
- PASS-BEING-04 ← C30
- PASS-BEING-05 ← C30
- PASS-BEING-06 ← C31
- PASS-BEING-07 ← C32
- PASS-TOW-01 ← C73
- PASS-TOW-02 ← C74
- PASS-TOW-03 ← C75
- PASS-TOW-04 ← C76

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PASS | PASS |
| BLIND SPOT | BLIND SPOT |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| MEDIAN | MEDIAN STRIP |
| FREEWAY | FREEWAY |
| SHARROW | (no gold equivalent) |
| SLOW-MOVING VEHICLE SIGN | SLOW-MOVING VEHICLE SIGN |
| LONG COMMERCIAL VEHICLE | LONG COMMERCIAL VEHICLE |
