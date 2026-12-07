# Semantic match: mto_overtaking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/mto_overtaking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | mto · overtaking · no-images |
| Gold set | `gold_set/mto/overtaking/gold_set.json` (77 rules) |
| Scope notes | `gold_set/mto/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 63 covered, 4 partial, 10 missing |
| Extracted rules (74) | 58 match, 0 conflict, 1 duplicate, 5 out of scope, 10 extra |

## Partial gold rules (4)

- **PASS-GEN-05** (exception; conditions and exceptions): C27 has no exception; gold adds "UNLESS the DRIVER is driving a truck on a road that has a TRUCK PASSING LANE".
  - gold: WHEN driving on a multi-lane FREEWAY AND passing traffic moving slower than the speed limit, the DRIVER MUST use the far left lane, and not stay in that lane after passing, UNLESS the DRIVER is driving a truck on a road that has a TRUCK PASSING LANE.
  - C27 (PASS-LANE-06): WHEN driving on a multi-lane FREEWAY, the DRIVER MUST drive in the right-hand lane when possible, use the far left lane to pass traffic moving slower than the speed limit and leave that lane after passing.
- **PASS-SIGN-03** (strength; strength): C25 says slower drivers "MAY move into the right-hand lane"; gold says "MUST keep to the right lane, UNLESS ... passing".
  - gold: WHEN on a two-lane section where a PASSING LANE is provided AND a keep-right-except-to-pass sign is posted, the DRIVER MUST keep to the right lane, UNLESS the DRIVER is passing.
  - C25 (PASS-LANE-04): WHEN a special passing or climbing lane section is reached, the DRIVER MAY move into the right-hand lane if slower, or pass safely in the left lane if faster.
- **PASS-SIGN-04** (strength; strength): C26 says "MAY begin to merge safely"; gold says "MUST merge safely with traffic in the left-hand lane".
  - gold: WHEN in the right-hand lane of a PASSING LANE section AND a sign warns that the lane is ending, the DRIVER MUST merge safely with traffic in the left-hand lane.
  - C26 (PASS-LANE-05): WHEN in the right-hand lane of a passing or climbing lane section AND a sign warns that the lane is ending, the DRIVER MAY begin to merge safely with traffic in the left-hand lane.
- **PASS-USER-25** (condition; conditions and exceptions): C50 applies only "approaching a SCHOOL BUS from behind"; gold also requires stopping when approaching from the front on roads with no MEDIAN STRIP.
  - gold: WHEN approaching a stopped SCHOOL BUS that has its overhead red lights flashing or its stop arm activated AND the DRIVER is coming from behind the bus or the road has no MEDIAN STRIP, the DRIVER MUST stop, at least 20 metres away when coming from behind the bus or at a safe distance for children to get off the bus and cross the road when approaching from the front, and not proceed until the bus moves or the red lights have stopped flashing and the stop arm has folded away.
  - C50 (PASS-BUS-02): WHEN approaching a SCHOOL BUS from behind with overhead red lights flashing or its stop arm activated, the DRIVER MUST stop at least 20 metres behind the bus instead of passing it.
  - C51 (PASS-BUS-03): WHEN stopped behind a SCHOOL BUS for its flashing red lights or activated stop arm, the DRIVER MUST remain stopped until the bus moves, the lights stop flashing and the stop arm folds away.

## Conflicting extracted rules (0)


## Missing gold rules (10)

- PASS-GEN-06: WHEN following another vehicle AND considering changing lanes to go around it, the DRIVER SHOULD consider staying behind it for a few seconds rather than going around it.
- PASS-NIGHT-02: WHEN passing at night, the DRIVER SHOULD be very careful.
- PASS-SIGN-01: WHEN on a road posted with a do-not-pass sign, the DRIVER MUST NOT pass.
- PASS-SIGN-02: WHEN following a pilot vehicle or pace vehicle bearing a do-not-pass 'When Flashing' sign AND the sign is flashing, the DRIVER MUST NOT pass that vehicle.
- PASS-SIGN-05: WHEN a hazard marker sign is posted at a hazard close to the edge of the road, the DRIVER MAY pass the hazard on the side shown by the sign's downward lines.
- PASS-SIDE-05: WHEN passing another vehicle, the DRIVER SHOULD pass on the left of the vehicle being passed, UNLESS passing a STREETCAR AND not driving on a one-way road.
- PASS-USER-09: WHEN preparing to pass a LONG COMMERCIAL VEHICLE on the highway, the DRIVER SHOULD anticipate its extended length and limited speed.
- PASS-USER-19: WHEN approaching, in the DRIVER's direction of travel, an EMERGENCY VEHICLE stopped with its red, or red and blue, lights flashing OR a tow truck stopped with its amber lights flashing, the DRIVER MUST brake early and gradually.
- PASS-USER-23: WHEN an animal is on or near the road, the DRIVER MUST slow down and pass carefully.
- PASS-BEING-03: WHEN another vehicle is passing or trying to pass the DRIVER's vehicle, the DRIVER MUST NOT drive so as to prevent the other vehicle from passing.

## Duplicates (1)

- C61 (PASS-NIGHT-03): WHEN a pass is needed at night AND the way is clear, the PASSER MUST signal, check the mirrors and the BLIND SPOT, then pull out to pass. — repeats C3's signal, mirror and blind-spot checks for the night case

## Out of scope (5)

- C39 (PASS-USER-07): WHEN a large vehicle ahead is making a right turn and space opens up in the right lane, the DRIVER MUST stay well back instead of moving up into that space until the vehicle has completely cleared the lane. — moving up beside a large vehicle turning, not overtaking; scope notes exclude it
- C40 (PASS-USER-08): WHEN a large vehicle ahead is making a left turn on an expressway off-ramp with two left-turn lanes, the DRIVER MUST stay well back instead of driving up into the left lane until the vehicle has cleared the turn. — moving up beside a large vehicle turning, not overtaking; scope notes exclude it
- C57 (PASS-BEING-06): WHEN about to turn AND another vehicle could overtake during the turn, the DRIVER MUST check the BLIND SPOT before starting the turn. — blind-spot check before turning; scope notes exclude it
- C58 (PASS-BEING-07): WHEN pulling over for a roadside stop AND traffic or pedestrians may overtake on the right, the DRIVER MUST check the right BLIND SPOT just before pulling over. — blind-spot check before pulling over; scope notes exclude it
- C65 (PASS-WORK-03): WHEN slowing to pass a stopped emergency vehicle flashing red or red and blue lights or a stopped tow truck flashing amber lights in the same direction of travel, the DRIVER of a manual-transmission vehicle SHOULD use the brakes rather than downshifting so the rear brake lights indicate the reduction in speed. — about manual gear downshifting, a human-only task

## Extra (no gold equivalent) (10)

- C2 (PASS-GEN-02): WHEN considering going around a vehicle ahead, the DRIVER SHOULD NOT make unnecessary lane changes or weave from lane to lane.
- C5 (PASS-PROC-03): WHEN making a LANE CHANGE into the passing lane, the PASSER MUST steer gradually to the centre of the new lane without slowing down, maintaining speed or gently increasing it.
- C10 (PASS-PROC-08): WHEN a LANE CHANGE during a PASS is complete, the PASSER MUST turn off the signal as soon as the lane change is complete.
- C14 (PASS-LOC-04): WHEN circulating in a roundabout, the DRIVER MUST NOT change lanes to pass another vehicle.
- C18 (PASS-LOC-08): WHEN driving in a construction zone, the DRIVER MUST NOT change lanes to pass.
- C49 (PASS-BUS-01): WHEN approaching a SCHOOL BUS from behind AND its overhead amber lights are flashing, the DRIVER MUST slow down and prepare to stop.
- C55 (PASS-BEING-04): WHEN parked at the side of the roadway and about to open a door, the DRIVER MUST look behind and check mirrors and BLIND SPOTs for a passing cyclist before opening the door, ensuring it will not endanger a person or vehicle or interfere with traffic.
- C56 (PASS-BEING-05): WHEN stopped behind another vehicle at an intersection, the DRIVER MUST leave enough space to pull out and pass without backing up.
- C68 (PASS-WX-02): WHEN driving in blowing snow or a whiteout, the DRIVER SHOULD NOT pass another vehicle.
- C74 (PASS-TOW-05): WHEN recovering the position of a trailer pushed sideways by the wake behind a large truck or bus that has passed, the DRIVER MAY increase speed slightly to help regain position.

## Covered gold rules (63)

- PASS-GEN-01 ← C1
- PASS-GEN-02 ← C1
- PASS-GEN-03 ← C1
- PASS-GEN-04 ← C22
- PASS-GEN-07 ← C23
- PASS-PROC-01 ← C3, C4
- PASS-PROC-02 ← C7
- PASS-PROC-03 ← C3
- PASS-PROC-04 ← C8
- PASS-PROC-05 ← C8
- PASS-PROC-06 ← C6
- PASS-PROC-07 ← C9
- PASS-NIGHT-01 ← C59
- PASS-NIGHT-03 ← C60
- PASS-NIGHT-04 ← C62
- PASS-LOC-01 ← C12
- PASS-LOC-02 ← C16
- PASS-LOC-03 ← C17
- PASS-LOC-04 ← C11
- PASS-LOC-05 ← C13
- PASS-LOC-06 ← C29
- PASS-LOC-07 ← C28
- PASS-LOC-08 ← C15
- PASS-MARK-01 ← C20
- PASS-MARK-02 ← C21
- PASS-SIDE-01 ← C30
- PASS-SIDE-02 ← C31
- PASS-SIDE-03 ← C32
- PASS-SIDE-04 ← C19
- PASS-USER-01 ← C35
- PASS-USER-02 ← C37
- PASS-USER-03 ← C37
- PASS-USER-04 ← C46
- PASS-USER-05 ← C43
- PASS-USER-06 ← C43
- PASS-USER-07 ← C38
- PASS-USER-08 ← C38
- PASS-USER-10 ← C41
- PASS-USER-11 ← C42
- PASS-USER-12 ← C42
- PASS-USER-13 ← C44
- PASS-USER-14 ← C48
- PASS-USER-15 ← C45
- PASS-USER-16 ← C47
- PASS-USER-17 ← C33
- PASS-USER-18 ← C64
- PASS-USER-20 ← C66
- PASS-USER-21 ← C63
- PASS-USER-22 ← C63
- PASS-USER-24 ← C36
- PASS-WX-01 ← C67
- PASS-WX-02 ← C67
- PASS-WX-03 ← C69
- PASS-BEING-01 ← C53
- PASS-BEING-02 ← C52
- PASS-BEING-04 ← C54
- PASS-BEING-05 ← C54
- PASS-BEING-06 ← C24
- PASS-BEING-07 ← C34
- PASS-TOW-01 ← C70
- PASS-TOW-02 ← C71
- PASS-TOW-03 ← C72
- PASS-TOW-04 ← C73

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| LANE CHANGE | (no gold equivalent) |
| BLIND SPOT | BLIND SPOT |
| CYCLIST | CYCLIST |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| SOLID LINE | SOLID LINE |
| BROKEN LINE | BROKEN LINE |
| FREEWAY | FREEWAY |
| SCHOOL BUS | SCHOOL BUS |
| MEDIAN STRIP | MEDIAN STRIP |
