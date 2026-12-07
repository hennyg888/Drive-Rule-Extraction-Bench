# Semantic match: mto_overtaking_full-corpus_2026_11_23

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/mto_overtaking_full-corpus_2026_11_23.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Gold set | `gold_set/mto/overtaking/gold_set.json` (77 rules) |
| Scope notes | `gold_set/mto/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 66 covered, 4 partial, 7 missing |
| Extracted rules (75) | 59 match, 0 conflict, 2 duplicate, 9 out of scope, 5 extra |

## Partial gold rules (4)

- **PASS-GEN-05** (exception; conditions and exceptions): C5 has no exception; gold adds "UNLESS the DRIVER is driving a truck on a road that has a TRUCK PASSING LANE".
  - gold: WHEN driving on a multi-lane FREEWAY AND passing traffic moving slower than the speed limit, the DRIVER MUST use the far left lane, and not stay in that lane after passing, UNLESS the DRIVER is driving a truck on a road that has a TRUCK PASSING LANE.
  - C5 (PASS-LANE-05): WHEN driving on a multi-lane FREEWAY, the DRIVER MUST keep right when possible, use the left lanes for passing, and leave the far left lane after passing traffic moving slower than the speed limit.
- **PASS-SIDE-04** (actor; scope): C31 limits actor to "the DRIVER taking the Level Two road test"; gold applies to every DRIVER.
  - gold: WHEN driving through an intersection AND the DRIVER's lane is blocked by a vehicle turning left or a vehicle edging into the intersection from the right, the DRIVER MUST slow down or stop and not pull out to go around the vehicle.
  - C31 (PASS-LOC-14): WHEN going through an intersection AND the driver's lane is blocked by a vehicle turning left or edging into the intersection from the right, the DRIVER taking the Level Two road test MUST slow down or stop rather than pull out to pass the vehicle.
- **PASS-USER-09** (strength; strength): C55 says "MUST ... allow for its extended length"; gold says "SHOULD anticipate its extended length".
  - gold: WHEN preparing to pass a LONG COMMERCIAL VEHICLE on the highway, the DRIVER SHOULD anticipate its extended length and limited speed.
  - C55 (PASS-USER-18): WHEN preparing to pass a LONG COMMERCIAL VEHICLE on a highway, the DRIVER MUST recognize its rear placard and allow for its extended length and limited speed when judging the pass.
- **PASS-USER-10** (condition; conditions and exceptions): C46 covers only "farm machinery displaying a SLOW-MOVING VEHICLE SIGN"; gold includes "or another vehicle displaying" the sign.
  - gold: WHEN behind farm machinery or another vehicle displaying a SLOW-MOVING VEHICLE SIGN, the DRIVER MUST NOT pass, UNLESS it is safe to do so.
  - C46 (PASS-USER-09): WHEN approaching farm machinery displaying a SLOW-MOVING VEHICLE SIGN from behind, the DRIVER MUST slow down, use caution, stay well back, and wait until it is safe to pass.

## Conflicting extracted rules (0)


## Missing gold rules (7)

- PASS-GEN-06: WHEN following another vehicle AND considering changing lanes to go around it, the DRIVER SHOULD consider staying behind it for a few seconds rather than going around it.
- PASS-GEN-07: WHEN on a road that has a TRUCK PASSING LANE, the DRIVER of a truck MUST use the TRUCK PASSING LANE for passing and not drive in the far left lane.
- PASS-NIGHT-02: WHEN passing at night, the DRIVER SHOULD be very careful.
- PASS-SIGN-05: WHEN a hazard marker sign is posted at a hazard close to the edge of the road, the DRIVER MAY pass the hazard on the side shown by the sign's downward lines.
- PASS-SIDE-05: WHEN passing another vehicle, the DRIVER SHOULD pass on the left of the vehicle being passed, UNLESS passing a STREETCAR AND not driving on a one-way road.
- PASS-USER-23: WHEN an animal is on or near the road, the DRIVER MUST slow down and pass carefully.
- PASS-USER-24: WHEN passing a CYCLIST AND it is possible to change lanes, the DRIVER SHOULD change lanes to pass.

## Duplicates (2)

- C26 (PASS-LOC-09): WHEN driving in blowing snow OR driving in a WHITEOUT, the DRIVER SHOULD NOT pass other vehicles. — weaker SHOULD NOT version of the blowing-snow no-passing rule matched by C27
- C29 (PASS-LOC-12): WHEN between a sign reading “No passing here to crossing” and the PEDESTRIAN CROSSOVER it identifies, the DRIVER MUST NOT pass another vehicle. — repeats C19's no-passing near crossover via the sign

## Out of scope (9)

- C7 (PASS-PROC-02): WHEN signalling a lane change to pass or return after passing AND the vehicle turn signals are not working, the DRIVER MUST signal with the left arm straight out for a move left or with the left arm extended and bent upward at a right angle for a move right. — hand-and-arm signals are a human-only action
- C43 (PASS-USER-06): WHEN a large vehicle ahead swings left to make a right turn AND space opens to its right, the DRIVER MUST NOT move up into the space on its right before the large vehicle has completely cleared the lane. — moving up beside a turning large vehicle without overtaking, out of scope per notes
- C44 (PASS-USER-07): WHEN a large vehicle ahead is turning left AND an adjacent left-turn lane is available on its left, the DRIVER MUST NOT move up into the lane to its left before the large vehicle has cleared the turn. — moving up beside a turning large vehicle without overtaking, out of scope per notes
- C53 (PASS-USER-16): WHEN slowing to pass a stopped emergency vehicle flashing red or red and blue lights OR slowing to pass a stopped tow truck flashing amber lights, the DRIVER of a manual-transmission vehicle SHOULD use the brakes rather than downshifting to show the reduction in speed with the brake lights. — about manual-transmission downshifting, a human gear-shifting task
- C67 (PASS-BEING-04): WHEN parked beside the roadway and about to open a vehicle door next to traffic, the DRIVER MUST NOT open the door, UNLESS the DRIVER has looked behind and checked mirrors and blind spots for passing cyclists and other traffic AND opening the door will not endanger anyone or interfere with traffic. — opening a parked vehicle's door, not overtaking
- C68 (PASS-BEING-05): WHEN opening the driver's door of a parked vehicle next to traffic, the DRIVER SHOULD use the right hand to open the door so that the movement prompts a shoulder check. — hand used to open door, a human-only action
- C69 (PASS-BEING-06): WHEN a parked vehicle door must be opened next to traffic to load or unload passengers, the DRIVER MUST keep the door open only long enough to load or unload the passengers. — keeping a parked vehicle's door open, not overtaking
- C70 (PASS-BEING-07): WHEN preparing to turn at an intersection AND another vehicle could overtake during the turn, the DRIVER taking the Level Two road test MUST check the blind spot before starting the turn. — blind-spot check before turning, out of scope per notes
- C71 (PASS-BEING-08): WHEN preparing to pull over for a roadside stop AND traffic or pedestrians could overtake on the right, the DRIVER taking the Level Two road test MUST check the right blind spot just before pulling over. — blind-spot check before pulling over, out of scope per notes

## Extra (no gold equivalent) (5)

- C11 (PASS-PROC-06): WHEN a lane change made to pass or return after passing is complete, the DRIVER MUST make sure the turn signal is off.
- C24 (PASS-LOC-07): WHEN driving through a construction zone, the DRIVER MUST NOT change lanes to overtake another vehicle.
- C45 (PASS-USER-08): WHEN approaching a vehicle displaying a SLOW-MOVING VEHICLE SIGN from behind, the DRIVER MUST watch for the slow-moving vehicle and reduce speed as necessary.
- C56 (PASS-BUS-01): WHEN approaching in the lane adjacent to a BUS BAY AND the municipal bus in the bay flashes its left-turn signal to re-enter traffic, the DRIVER MUST yield and allow the bus to re-enter the traffic lane.
- C57 (PASS-BUS-02): WHEN approaching a SCHOOL BUS from the rear or front AND its overhead amber lights are flashing, the DRIVER MUST slow down and prepare to stop, UNLESS approaching from the front on the opposite side of a MEDIAN.

## Covered gold rules (66)

- PASS-GEN-01 ← C8
- PASS-GEN-02 ← C8
- PASS-GEN-03 ← C8
- PASS-GEN-04 ← C1
- PASS-PROC-01 ← C9
- PASS-PROC-02 ← C12
- PASS-PROC-03 ← C9
- PASS-PROC-04 ← C13
- PASS-PROC-05 ← C13
- PASS-PROC-06 ← C13, C10
- PASS-PROC-07 ← C14
- PASS-NIGHT-01 ← C6, C16
- PASS-NIGHT-03 ← C16
- PASS-NIGHT-04 ← C17
- PASS-LOC-01 ← C19
- PASS-LOC-02 ← C22
- PASS-LOC-03 ← C23
- PASS-LOC-04 ← C18
- PASS-LOC-05 ← C20
- PASS-LOC-06 ← C35
- PASS-LOC-07 ← C34
- PASS-LOC-08 ← C21
- PASS-MARK-01 ← C32
- PASS-MARK-02 ← C33
- PASS-SIGN-01 ← C28
- PASS-SIGN-02 ← C30
- PASS-SIGN-03 ← C3
- PASS-SIGN-04 ← C4
- PASS-SIDE-01 ← C36
- PASS-SIDE-02 ← C37
- PASS-SIDE-03 ← C62
- PASS-USER-01 ← C39
- PASS-USER-02 ← C40
- PASS-USER-03 ← C41
- PASS-USER-04 ← C50
- PASS-USER-05 ← C48
- PASS-USER-06 ← C48
- PASS-USER-07 ← C42
- PASS-USER-08 ← C42
- PASS-USER-11 ← C47
- PASS-USER-12 ← C47
- PASS-USER-13 ← C49
- PASS-USER-14 ← C49
- PASS-USER-15 ← C15
- PASS-USER-16 ← C63
- PASS-USER-17 ← C61
- PASS-USER-18 ← C52
- PASS-USER-19 ← C52
- PASS-USER-20 ← C54
- PASS-USER-21 ← C51
- PASS-USER-22 ← C51
- PASS-USER-25 ← C58, C59, C60
- PASS-WX-01 ← C25
- PASS-WX-02 ← C25
- PASS-WX-03 ← C27
- PASS-BEING-01 ← C65
- PASS-BEING-02 ← C64
- PASS-BEING-03 ← C64
- PASS-BEING-04 ← C66
- PASS-BEING-05 ← C66
- PASS-BEING-06 ← C2
- PASS-BEING-07 ← C38
- PASS-TOW-01 ← C72
- PASS-TOW-02 ← C73
- PASS-TOW-03 ← C74
- PASS-TOW-04 ← C75

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| FREEWAY | FREEWAY |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| MEDIAN | MEDIAN STRIP |
| SCHOOL BUS | SCHOOL BUS |
| BUS BAY | (no gold equivalent) |
| SLOW-MOVING VEHICLE SIGN | SLOW-MOVING VEHICLE SIGN |
| LONG COMMERCIAL VEHICLE | LONG COMMERCIAL VEHICLE |
| WHITEOUT | (no gold equivalent) |
