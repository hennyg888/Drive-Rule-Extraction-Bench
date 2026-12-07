# Semantic match: mto_overtaking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/mto_overtaking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | mto · overtaking · no-images |
| Gold set | `gold_set/mto/overtaking/gold_set.json` (77 rules) |
| Scope notes | `gold_set/mto/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 58 covered, 10 partial, 9 missing |
| Extracted rules (70) | 58 match, 0 conflict, 1 duplicate, 6 out of scope, 5 extra |

## Partial gold rules (10)

- **PASS-GEN-05** (action; faithfulness): C4 only says "MUST NOT stay in the far left lane after passing"; gold also requires "MUST use the far left lane" to pass.
  - gold: WHEN driving on a multi-lane FREEWAY AND passing traffic moving slower than the speed limit, the DRIVER MUST use the far left lane, and not stay in that lane after passing, UNLESS the DRIVER is driving a truck on a road that has a TRUCK PASSING LANE.
  - C4 (PASS-GEN-04): WHEN using the far left lane of a multilane FREEWAY to pass traffic moving slower than the speed limit, the DRIVER MUST NOT stay in the far left lane after passing.
- **PASS-NIGHT-01** (condition; conditions and exceptions): C54 applies only when "approaching a vehicle from behind at night to pass it"; gold applies whenever "less than 60 metres behind another vehicle".
  - gold: WHEN using headlights AND less than 60 metres behind another vehicle, the DRIVER MUST use low-beam headlights, UNLESS the DRIVER has pulled out and is moving alongside the vehicle being passed.
  - C54 (PASS-NIGHT-02): WHEN approaching a vehicle from behind at night to pass it, the DRIVER MUST switch to low beams as you approach and use low beams when less than 60 metres behind, UNLESS already passing the vehicle.
- **PASS-LOC-03** (condition; conditions and exceptions): C17 bars passing "approaching the crest of a hill" without the visibility qualifier; gold requires obstructed view and insufficient distance for both.
  - gold: WHEN there is not enough clear distance ahead to pass in safety AND the view of oncoming traffic is obstructed AND the DRIVER is approaching the crest of a hill or is on a curve, the DRIVER MUST NOT attempt to pass.
  - C17 (PASS-LOC-06): WHEN approaching the crest of a hill OR on a curve where the view of oncoming traffic is obstructed and there is not enough clear distance ahead to pass safely, the DRIVER MUST NOT attempt to pass.
- **PASS-SIGN-03** (strength; strength): C64 says slower vehicle "SHOULD move into the right-hand lane"; gold says "MUST keep to the right lane" where the sign is posted.
  - gold: WHEN on a two-lane section where a PASSING LANE is provided AND a keep-right-except-to-pass sign is posted, the DRIVER MUST keep to the right lane, UNLESS the DRIVER is passing.
  - C64 (PASS-BEING-06): WHEN a special passing or climbing lane is available, the DRIVER of a slower vehicle SHOULD move into the right-hand lane so faster vehicles can pass in the left lane.
- **PASS-SIGN-04** (strength; strength): C65 says "SHOULD begin to merge safely"; gold says "MUST merge safely with traffic in the left-hand lane".
  - gold: WHEN in the right-hand lane of a PASSING LANE section AND a sign warns that the lane is ending, the DRIVER MUST merge safely with traffic in the left-hand lane.
  - C65 (PASS-BEING-07): WHEN in the right-hand passing or climbing lane AND a sign warns that the lane is ending, the DRIVER SHOULD begin to merge safely with traffic in the left-hand lane.
- **PASS-SIDE-04** (actor; scope): C19 binds only "the DRIVER taking the Level Two road test"; gold binds every DRIVER.
  - gold: WHEN driving through an intersection AND the DRIVER's lane is blocked by a vehicle turning left or a vehicle edging into the intersection from the right, the DRIVER MUST slow down or stop and not pull out to go around the vehicle.
  - C19 (PASS-LOC-08): WHEN driving through an intersection AND the lane is blocked by a vehicle turning left or edging into the intersection from the right, the DRIVER taking the Level Two road test MUST slow down or stop instead of pulling out to go around the vehicle.
- **PASS-USER-04** (condition; conditions and exceptions): C40 applies to all passing of these vehicles; gold applies when the rider "has pulled to the left or right side of its lane".
  - gold: WHEN a motorcycle, bicycle, limited-speed motorcycle or moped has pulled to the left or right side of its lane AND the DRIVER wants to pass it, the DRIVER MUST pass by changing lanes, not within the same lane.
  - C40 (PASS-USER-13): WHEN passing a motorcycle, bicycle, limited-speed motorcycle or moped, the DRIVER MUST change lanes rather than pass within the same lane.
- **PASS-USER-19** (condition; conditions and exceptions): C52 says "continue slowing gradually" only "when moving over"; gold requires to "brake early and gradually" whenever approaching.
  - gold: WHEN approaching, in the DRIVER's direction of travel, an EMERGENCY VEHICLE stopped with its red, or red and blue, lights flashing OR a tow truck stopped with its amber lights flashing, the DRIVER MUST brake early and gradually.
  - C52 (PASS-WORK-06): WHEN moving over to pass a stopped emergency vehicle flashing red or red-and-blue lights or a stopped tow truck flashing amber lights, the DRIVER MUST look ahead and to both sides, check the mirrors, slow with surrounding traffic, signal, recheck the mirrors and blind spots for vehicles moving into or approaching the lane too fast, change lanes well in advance when safe, and then continue slowing gradually when safe.
- **PASS-USER-24** (strength; strength): C40 says "MUST change lanes" always; gold says "SHOULD change lanes" when "it is possible".
  - gold: WHEN passing a CYCLIST AND it is possible to change lanes, the DRIVER SHOULD change lanes to pass.
  - C40 (PASS-USER-13): WHEN passing a motorcycle, bicycle, limited-speed motorcycle or moped, the DRIVER MUST change lanes rather than pass within the same lane.
- **PASS-USER-25** (exception; conditions and exceptions): C46 releases only when "the bus moves AND" lights stop AND arm folds; gold releases when "the bus moves or" lights stop and arm folds.
  - gold: WHEN approaching a stopped SCHOOL BUS that has its overhead red lights flashing or its stop arm activated AND the DRIVER is coming from behind the bus or the road has no MEDIAN STRIP, the DRIVER MUST stop, at least 20 metres away when coming from behind the bus or at a safe distance for children to get off the bus and cross the road when approaching from the front, and not proceed until the bus moves or the red lights have stopped flashing and the stop arm has folded away.
  - C44 (PASS-BUS-03): WHEN approaching a stopped school bus from behind AND either its overhead red lights are flashing or its stop arm is activated, the DRIVER MUST stop at least 20 metres from the bus.
  - C45 (PASS-BUS-04): WHEN approaching a stopped school bus from the front AND either its overhead red lights are flashing or its stop arm is activated, the DRIVER MUST stop at a safe distance for children to get off and cross the road in front of the vehicle, UNLESS the road has a MEDIAN.
  - C46 (PASS-BUS-05): WHEN stopped for a school bus because its overhead red lights were flashing or its stop arm was activated, the DRIVER MUST NOT proceed, UNLESS the bus moves AND its overhead red lights have stopped flashing AND its stop arm is no longer activated.

## Conflicting extracted rules (0)


## Missing gold rules (9)

- PASS-GEN-06: WHEN following another vehicle AND considering changing lanes to go around it, the DRIVER SHOULD consider staying behind it for a few seconds rather than going around it.
- PASS-NIGHT-02: WHEN passing at night, the DRIVER SHOULD be very careful.
- PASS-SIGN-01: WHEN on a road posted with a do-not-pass sign, the DRIVER MUST NOT pass.
- PASS-SIGN-02: WHEN following a pilot vehicle or pace vehicle bearing a do-not-pass 'When Flashing' sign AND the sign is flashing, the DRIVER MUST NOT pass that vehicle.
- PASS-SIGN-05: WHEN a hazard marker sign is posted at a hazard close to the edge of the road, the DRIVER MAY pass the hazard on the side shown by the sign's downward lines.
- PASS-SIDE-05: WHEN passing another vehicle, the DRIVER SHOULD pass on the left of the vehicle being passed, UNLESS passing a STREETCAR AND not driving on a one-way road.
- PASS-USER-09: WHEN preparing to pass a LONG COMMERCIAL VEHICLE on the highway, the DRIVER SHOULD anticipate its extended length and limited speed.
- PASS-USER-23: WHEN an animal is on or near the road, the DRIVER MUST slow down and pass carefully.
- PASS-BEING-03: WHEN another vehicle is passing or trying to pass the DRIVER's vehicle, the DRIVER MUST NOT drive so as to prevent the other vehicle from passing.

## Duplicates (1)

- C57 (PASS-WX-02): WHEN driving in blowing snow or a whiteout, the DRIVER SHOULD NOT pass other vehicles. — weaker SHOULD NOT repeat of the blowing-snow no-passing rule matched by C58

## Out of scope (6)

- C3 (PASS-GEN-03): WHEN driving on a FREEWAY, the DRIVER MUST keep to the right-hand lane when possible and leave the left lanes clear for passing. — general lane-use advice to keep right when possible, out of scope per notes
- C5 (PASS-PROC-01): WHEN signalling a lane change to overtake or return after overtaking AND the turn signals and brake lights are not working, the DRIVER MUST use hand and arm signals. — hand-and-arm signals are human-only actions
- C33 (PASS-USER-06): WHEN a large vehicle ahead is turning right AND its wide turn opens space in the right lane, the DRIVER MUST NOT move up into the opened space, UNLESS the large vehicle has completely cleared the lane. — moving up beside a turning large vehicle, not overtaking, per scope notes
- C34 (PASS-USER-07): WHEN a large vehicle ahead is making a left turn where there are two left-turn lanes, the DRIVER MUST NOT drive up into the left lane alongside it, UNLESS the large vehicle has cleared the left turn. — moving up beside a turning large vehicle, not overtaking, per scope notes
- C50 (PASS-WORK-04): WHEN slowing to pass a stopped emergency vehicle flashing red or red-and-blue lights or a stopped tow truck flashing amber lights in the same direction of travel, the DRIVER of a vehicle with manual transmission SHOULD use the brakes rather than downshift so the rear brake lights illuminate. — about manual transmission downshifting, a human-only task
- C66 (PASS-BEING-08): WHEN about to turn at an intersection AND another vehicle could overtake during the turn, the DRIVER taking the Level Two road test MUST check the blind spot before starting to turn. — blind-spot check before turning, out of scope per notes

## Extra (no gold equivalent) (5)

- C7 (PASS-PROC-03): WHEN changing lanes to overtake another vehicle, the DRIVER MUST steer gradually into the new lane while maintaining speed or gently increasing it without exceeding the speed limit.
- C11 (PASS-PROC-07): WHEN changing lanes on a FREEWAY to pass or to return after passing, the DRIVER of a slower-moving vehicle MUST NOT cut in front of a faster-moving vehicle.
- C18 (PASS-LOC-07): WHEN driving in a construction zone, the DRIVER MUST NOT change lanes to pass another vehicle.
- C42 (PASS-BUS-01): WHEN approaching in the lane adjacent to a municipal bus bay AND the bus in the bay begins flashing its left-turn signals, the DRIVER MUST allow the bus to re-enter traffic.
- C43 (PASS-BUS-02): WHEN approaching a school bus from either direction AND its overhead amber lights are flashing, the DRIVER MUST slow down and prepare to stop, UNLESS the road has a MEDIAN AND the driver is approaching from the front of the bus.

## Covered gold rules (58)

- PASS-GEN-01 ← C2
- PASS-GEN-02 ← C2
- PASS-GEN-03 ← C2
- PASS-GEN-04 ← C1
- PASS-GEN-07 ← C27
- PASS-PROC-01 ← C6
- PASS-PROC-02 ← C8
- PASS-PROC-03 ← C6
- PASS-PROC-04 ← C9
- PASS-PROC-05 ← C9
- PASS-PROC-06 ← C9
- PASS-PROC-07 ← C10
- PASS-NIGHT-03 ← C54
- PASS-NIGHT-04 ← C55, C53
- PASS-LOC-01 ← C13
- PASS-LOC-02 ← C16
- PASS-LOC-04 ← C12
- PASS-LOC-05 ← C14
- PASS-LOC-06 ← C23
- PASS-LOC-07 ← C22
- PASS-LOC-08 ← C15
- PASS-MARK-01 ← C20
- PASS-MARK-02 ← C21
- PASS-SIDE-01 ← C24
- PASS-SIDE-02 ← C25
- PASS-SIDE-03 ← C26
- PASS-USER-01 ← C29
- PASS-USER-02 ← C30
- PASS-USER-03 ← C31
- PASS-USER-05 ← C37
- PASS-USER-06 ← C37
- PASS-USER-07 ← C32
- PASS-USER-08 ← C32
- PASS-USER-10 ← C35
- PASS-USER-11 ← C36
- PASS-USER-12 ← C36
- PASS-USER-13 ← C38
- PASS-USER-14 ← C38
- PASS-USER-15 ← C39
- PASS-USER-16 ← C41
- PASS-USER-17 ← C28
- PASS-USER-18 ← C49
- PASS-USER-20 ← C51, C52
- PASS-USER-21 ← C47
- PASS-USER-22 ← C48
- PASS-WX-01 ← C56
- PASS-WX-02 ← C56
- PASS-WX-03 ← C58
- PASS-BEING-01 ← C61
- PASS-BEING-02 ← C60
- PASS-BEING-04 ← C62
- PASS-BEING-05 ← C62
- PASS-BEING-06 ← C63
- PASS-BEING-07 ← C59
- PASS-TOW-01 ← C67
- PASS-TOW-02 ← C68
- PASS-TOW-03 ← C69
- PASS-TOW-04 ← C70

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| MEDIAN | MEDIAN STRIP |
| FREEWAY | FREEWAY |
