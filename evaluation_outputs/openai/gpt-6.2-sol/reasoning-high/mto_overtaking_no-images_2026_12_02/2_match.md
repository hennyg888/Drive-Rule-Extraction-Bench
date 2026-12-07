# Semantic match: mto_overtaking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/mto_overtaking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | mto · overtaking · no-images |
| Gold set | `gold_set/mto/overtaking/gold_set.json` (77 rules) |
| Scope notes | `gold_set/mto/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 61 covered, 9 partial, 7 missing |
| Extracted rules (92) | 62 match, 0 conflict, 1 duplicate, 10 out of scope, 19 extra |

## Partial gold rules (9)

- **PASS-GEN-05** (exception; conditions and exceptions): C28 has no exception; gold adds "UNLESS the DRIVER is driving a truck on a road that has a TRUCK PASSING LANE".
  - gold: WHEN driving on a multi-lane FREEWAY AND passing traffic moving slower than the speed limit, the DRIVER MUST use the far left lane, and not stay in that lane after passing, UNLESS the DRIVER is driving a truck on a road that has a TRUCK PASSING LANE.
  - C28 (PASS-SIDE-07): WHEN using the far-left lane on a multi-lane FREEWAY, the DRIVER MUST use it to pass traffic moving slower than the speed limit rather than stay in it after passing, and drive in the right-hand lane when possible.
- **PASS-NIGHT-04** (exception; conditions and exceptions): C63 adds "OR other conditions call for low beams" and "the way is clear"; gold exception is only "oncoming vehicle is within 150 metres".
  - gold: WHEN passing at night AND moving alongside the vehicle being passed, the PASSER MUST switch on the high-beam headlights, UNLESS an oncoming vehicle is within 150 metres.
  - C63 (PASS-WEAT-05): WHEN moving alongside a vehicle during a night pass AND the way is clear, the DRIVER MUST switch on high beams, UNLESS an oncoming vehicle is within 150 metres OR other conditions call for low beams.
  - C59 (PASS-WEAT-01): WHEN overtaking with high beams on AND an oncoming vehicle is within 150 metres, the DRIVER MUST switch to low beams.
- **PASS-SIGN-03** (actor; scope): C22 binds only "the DRIVER travelling more slowly"; gold says any DRIVER "MUST keep to the right lane, UNLESS the DRIVER is passing".
  - gold: WHEN on a two-lane section where a PASSING LANE is provided AND a keep-right-except-to-pass sign is posted, the DRIVER MUST keep to the right lane, UNLESS the DRIVER is passing.
  - C22 (PASS-SIDE-01): WHEN a special passing or climbing lane is available, the DRIVER travelling more slowly than other traffic MUST keep or move into the right-hand lane to let faster vehicles pass in the left lane.
- **PASS-SIDE-04** (actor; scope): C19 binds only "the DRIVER taking the Level Two road test"; gold binds every DRIVER.
  - gold: WHEN driving through an intersection AND the DRIVER's lane is blocked by a vehicle turning left or a vehicle edging into the intersection from the right, the DRIVER MUST slow down or stop and not pull out to go around the vehicle.
  - C19 (PASS-LOC-09): WHEN driving through an intersection AND a vehicle turning left or edging into the intersection from the right is blocking the lane, the DRIVER taking the Level Two road test MUST slow down or stop instead of pulling out to go around the blocking vehicle.
- **PASS-USER-04** (condition; conditions and exceptions): C47 applies whenever passing these vehicles; gold only when the rider "has pulled to the left or right side of its lane".
  - gold: WHEN a motorcycle, bicycle, limited-speed motorcycle or moped has pulled to the left or right side of its lane AND the DRIVER wants to pass it, the DRIVER MUST pass by changing lanes, not within the same lane.
  - C47 (PASS-USER-18): WHEN passing a motorcycle, bicycle, limited-speed motorcycle or moped, the DRIVER MUST change lanes to pass instead of passing in the same lane.
- **PASS-USER-19** (condition; conditions and exceptions): C81 requires braking early only "when slowing and moving over"; gold applies whenever "approaching" the stopped vehicle.
  - gold: WHEN approaching, in the DRIVER's direction of travel, an EMERGENCY VEHICLE stopped with its red, or red and blue, lights flashing OR a tow truck stopped with its amber lights flashing, the DRIVER MUST brake early and gradually.
  - C81 (PASS-RESP-15): WHEN slowing and moving over to pass a stopped EMERGENCY VEHICLE flashing red or red and blue lights or a stopped tow truck flashing amber lights in the same direction of travel, the DRIVER MUST check surrounding traffic and road conditions, brake early and gradually, signal before moving over, then recheck mirrors and shoulder-check the BLIND SPOT before changing lanes well in advance when safe.
- **PASS-USER-24** (strength; strength): C47 says "MUST change lanes to pass"; gold says "SHOULD change lanes to pass" when possible.
  - gold: WHEN passing a CYCLIST AND it is possible to change lanes, the DRIVER SHOULD change lanes to pass.
  - C47 (PASS-USER-18): WHEN passing a motorcycle, bicycle, limited-speed motorcycle or moped, the DRIVER MUST change lanes to pass instead of passing in the same lane.
- **PASS-USER-25** (condition; conditions and exceptions): C41 covers only "approaching a stopped SCHOOL BUS from behind"; gold also requires stopping when approaching from the front on roads without a median.
  - gold: WHEN approaching a stopped SCHOOL BUS that has its overhead red lights flashing or its stop arm activated AND the DRIVER is coming from behind the bus or the road has no MEDIAN STRIP, the DRIVER MUST stop, at least 20 metres away when coming from behind the bus or at a safe distance for children to get off the bus and cross the road when approaching from the front, and not proceed until the bus moves or the red lights have stopped flashing and the stop arm has folded away.
  - C41 (PASS-USER-12): WHEN approaching a stopped SCHOOL BUS from behind AND the bus is displaying either flashing overhead red lights or an activated stop arm, the DRIVER MUST stop at least 20 metres from the bus.
  - C42 (PASS-USER-13): WHEN stopped behind a SCHOOL BUS for its flashing overhead red lights or activated stop arm, the DRIVER MUST NOT proceed, UNLESS the bus has moved AND its overhead red lights have stopped flashing AND its stop arm is no longer activated.
- **PASS-BEING-03** (strength; strength): C58 says "SHOULD NOT drive so as to prevent"; gold says "MUST NOT drive so as to prevent".
  - gold: WHEN another vehicle is passing or trying to pass the DRIVER's vehicle, the DRIVER MUST NOT drive so as to prevent the other vehicle from passing.
  - C58 (PASS-BEING-08): WHEN another vehicle is trying to pass, the DRIVER of a motor vehicle SHOULD NOT drive so as to prevent it from passing.

## Conflicting extracted rules (0)


## Missing gold rules (7)

- PASS-GEN-06: WHEN following another vehicle AND considering changing lanes to go around it, the DRIVER SHOULD consider staying behind it for a few seconds rather than going around it.
- PASS-SIGN-01: WHEN on a road posted with a do-not-pass sign, the DRIVER MUST NOT pass.
- PASS-SIGN-02: WHEN following a pilot vehicle or pace vehicle bearing a do-not-pass 'When Flashing' sign AND the sign is flashing, the DRIVER MUST NOT pass that vehicle.
- PASS-SIGN-05: WHEN a hazard marker sign is posted at a hazard close to the edge of the road, the DRIVER MAY pass the hazard on the side shown by the sign's downward lines.
- PASS-SIDE-05: WHEN passing another vehicle, the DRIVER SHOULD pass on the left of the vehicle being passed, UNLESS passing a STREETCAR AND not driving on a one-way road.
- PASS-USER-09: WHEN preparing to pass a LONG COMMERCIAL VEHICLE on the highway, the DRIVER SHOULD anticipate its extended length and limited speed.
- PASS-USER-23: WHEN an animal is on or near the road, the DRIVER MUST slow down and pass carefully.

## Duplicates (1)

- C88 (PASS-TEST-03): WHEN a lane change to pass has been signalled, the DRIVER taking the Level Two road test MUST check the BLIND SPOT again before starting to move into the other lane. — repeats the blind-spot check already in C3

## Out of scope (10)

- C4 (PASS-PROC-02): WHEN signalling a lane change to pass or to return after passing AND the turn signals and brake lights are not working, the DRIVER MUST use a hand and arm signal. — hand-and-arm signals are human-only actions
- C35 (PASS-USER-06): WHEN following a large commercial vehicle that is making a right turn, the DRIVER MUST stay well back until it has completely cleared the lane rather than move up into the space opening on its right. — moving up beside a turning large vehicle, not overtaking
- C36 (PASS-USER-07): WHEN a large commercial vehicle ahead is making a left turn at an expressway off-ramp with two left-turn lanes, the DRIVER MUST stay well back until it has cleared the turn rather than drive up into the left lane alongside it. — moving up beside a turning large vehicle, not overtaking
- C51 (PASS-BEING-01): WHEN about to open a vehicle door next to the roadway, the DRIVER of a parked vehicle MUST look behind and check mirrors and BLIND SPOT areas for passing cyclists and other traffic, and open the door only if it will not endanger anyone or interfere with traffic. — opening a parked vehicle's door, not overtaking
- C52 (PASS-BEING-02): WHEN opening the driver's door next to traffic, the DRIVER of a parked vehicle SHOULD use the right hand to open the door so as to make a shoulder check for passing traffic. — hand used to open a door is a human-only action
- C53 (PASS-BEING-03): WHEN a vehicle door must be opened next to traffic, the DRIVER of a parked vehicle MUST keep it open only long enough to load or unload passengers. — door opening while parked, not overtaking
- C79 (PASS-RESP-13): WHEN slowing to pass a stopped EMERGENCY VEHICLE flashing red or red and blue lights or a stopped tow truck flashing amber lights in the same direction of travel, the DRIVER of a vehicle with manual transmission SHOULD use the brakes rather than downshift so that the rear brake lights come on. — manual gear shifting is a human-only action
- C87 (PASS-TEST-02): WHEN about to start a turn AND another vehicle could overtake during the turn, the DRIVER taking the Level Two road test MUST check the BLIND SPOT before starting the turn. — blind-spot check before turning is out of scope per scope notes
- C90 (PASS-TEST-05): WHEN changing lanes to pass another vehicle, the DRIVER taking the Level Two road test MUST keep both hands on the steering wheel, UNLESS a disability prevents using both hands. — hand positions on the wheel are human-only
- C91 (PASS-TEST-06): WHEN about to pull over for a roadside stop AND traffic or pedestrians could overtake on the right, the DRIVER taking the Level Two road test MUST check the right BLIND SPOT just before pulling over. — blind-spot check before pulling over is out of scope per scope notes

## Extra (no gold equivalent) (19)

- C5 (PASS-PROC-03): WHEN changing lanes to pass, the DRIVER MUST steer gradually into the new lane while maintaining speed or gently increasing it without exceeding the speed limit.
- C10 (PASS-PROC-08): WHEN changing lanes to pass or return after a pass on a FREEWAY AND travelling more slowly than a vehicle in the lane being entered, the DRIVER MUST NOT cut in front of the faster vehicle.
- C14 (PASS-LOC-04): WHEN circulating in a ROUNDABOUT, the DRIVER MUST NOT change lanes to pass another vehicle.
- C18 (PASS-LOC-08): WHEN driving in a construction zone, the DRIVER MUST NOT change lanes to pass another vehicle.
- C37 (PASS-USER-08): WHEN approaching in the lane adjacent to a BUS BAY AND a municipal bus in the BUS BAY is flashing its left-turn signal to leave, the DRIVER MUST allow the bus to re-enter traffic.
- C40 (PASS-USER-11): WHEN approaching a SCHOOL BUS from behind AND its overhead amber lights are flashing, the DRIVER MUST slow down and prepare to stop.
- C66 (PASS-WEAT-08): WHEN driving in fog, blowing snow or a whiteout AND another vehicle is following too closely, the DRIVER MUST NOT speed up to get away from that vehicle.
- C67 (PASS-RESP-01): WHEN in a ROUNDABOUT AND an EMERGENCY VEHICLE is approaching from behind, the DRIVER MUST leave at the intended exit and continue beyond the traffic island before pulling over.
- C68 (PASS-RESP-02): WHEN approaching but not yet in a ROUNDABOUT AND an EMERGENCY VEHICLE is approaching from behind, the DRIVER MUST pull over to the right if possible and wait until the EMERGENCY VEHICLE has passed.
- C71 (PASS-RESP-05): WHEN an EMERGENCY VEHICLE approaches from behind with either flashing red lights, flashing red and blue lights, a sounding siren or a sounding bell, the DRIVER MUST bring the vehicle to an immediate stop as near as practical to the right-hand curb or edge of the roadway without moving onto the shoulder, using the closest curb or roadway edge instead on a one-way road or a divided highway with more than two lanes of traffic.
- C72 (PASS-RESP-06): WHEN pulling over to let an approaching EMERGENCY VEHICLE pass from behind, the DRIVER MUST check traffic in front, on both sides and behind, signal well in advance, allow other vehicles to pull over, adjust speed to traffic on the side being entered, and brake gradually to a safe stop without sudden steering or excessive braking.
- C73 (PASS-RESP-07): WHEN stopping to let an approaching EMERGENCY VEHICLE pass from behind, the DRIVER SHOULD stop parallel to the roadway and clear of intersections and highway entrance or exit ramps.
- C74 (PASS-RESP-08): WHEN in an intersection preparing to turn AND an EMERGENCY VEHICLE is approaching from behind, the DRIVER SHOULD abandon the turn, proceed straight to clear the intersection when safe, then pull right and stop.
- C75 (PASS-RESP-09): WHEN pulled over to let an EMERGENCY VEHICLE pass, the DRIVER MUST wait for it to pass, watch for additional emergency vehicles, and check that the way is clear and signal before merging back into traffic.
- C76 (PASS-RESP-10): WHEN following a fire vehicle that has passed and is responding to an alarm, the DRIVER MUST NOT follow within 150 metres of it.
- C77 (PASS-RESP-11): WHEN a firefighter or volunteer medical responder approaches from behind in a personal vehicle displaying a flashing green light in response to an emergency, the DRIVER MUST yield the right-of-way to let the responder pass.
- C86 (PASS-TEST-01): WHEN stopped behind another vehicle at an intersection, the DRIVER taking the Level Two road test MUST leave enough space to pull out and pass it without backing up.
- C89 (PASS-TEST-04): WHEN changing lanes to pass another vehicle, the DRIVER taking the Level Two road test MUST adjust speed to match traffic in the new lane, move smoothly and gradually into its centre, and turn off the signal as soon as the lane change is complete.
- C92 (PASS-TEST-07): WHEN stopped behind a vehicle during the business or residential driving task, the DRIVER taking the Level Two road test MUST leave enough space to see its rear wheels or to pull around it without backing up.

## Covered gold rules (61)

- PASS-GEN-01 ← C2
- PASS-GEN-02 ← C2
- PASS-GEN-03 ← C2
- PASS-GEN-04 ← C1
- PASS-GEN-07 ← C29
- PASS-PROC-01 ← C3
- PASS-PROC-02 ← C7
- PASS-PROC-03 ← C3
- PASS-PROC-04 ← C8
- PASS-PROC-05 ← C8
- PASS-PROC-06 ← C6
- PASS-PROC-07 ← C9
- PASS-NIGHT-01 ← C60, C62
- PASS-NIGHT-02 ← C61
- PASS-NIGHT-03 ← C62
- PASS-LOC-01 ← C12
- PASS-LOC-02 ← C16
- PASS-LOC-03 ← C17
- PASS-LOC-04 ← C11
- PASS-LOC-05 ← C13
- PASS-LOC-06 ← C25
- PASS-LOC-07 ← C24
- PASS-LOC-08 ← C15
- PASS-MARK-01 ← C20
- PASS-MARK-02 ← C21
- PASS-SIGN-04 ← C23
- PASS-SIDE-01 ← C26
- PASS-SIDE-02 ← C27
- PASS-SIDE-03 ← C48
- PASS-USER-01 ← C31
- PASS-USER-02 ← C32
- PASS-USER-03 ← C33
- PASS-USER-05 ← C43
- PASS-USER-06 ← C44
- PASS-USER-07 ← C34
- PASS-USER-08 ← C34
- PASS-USER-10 ← C38
- PASS-USER-11 ← C39
- PASS-USER-12 ← C39
- PASS-USER-13 ← C45
- PASS-USER-14 ← C45
- PASS-USER-15 ← C46
- PASS-USER-16 ← C49
- PASS-USER-17 ← C50
- PASS-USER-18 ← C78
- PASS-USER-20 ← C80, C81
- PASS-USER-21 ← C69
- PASS-USER-22 ← C70
- PASS-WX-01 ← C64
- PASS-WX-02 ← C64
- PASS-WX-03 ← C65
- PASS-BEING-01 ← C55
- PASS-BEING-02 ← C54
- PASS-BEING-04 ← C56
- PASS-BEING-05 ← C56
- PASS-BEING-06 ← C57
- PASS-BEING-07 ← C30
- PASS-TOW-01 ← C82
- PASS-TOW-02 ← C83
- PASS-TOW-03 ← C84
- PASS-TOW-04 ← C85

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| BLIND SPOT | BLIND SPOT |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
| FREEWAY | FREEWAY |
| BUS BAY | (no gold equivalent) |
| SCHOOL BUS | SCHOOL BUS |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
