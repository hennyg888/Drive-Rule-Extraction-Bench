# Semantic match: mto_overtaking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/mto_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | mto · overtaking · no-handbook |
| Gold set | `gold_set/mto/overtaking/gold_set.json` (77 rules) |
| Scope notes | `gold_set/mto/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 22 covered, 11 partial, 44 missing |
| Extracted rules (43) | 35 match, 0 conflict, 0 duplicate, 0 out of scope, 8 extra |

## Partial gold rules (11)

- **PASS-GEN-01** (condition; conditions and exceptions): C1 bars passes that "interfere with the safe operation" of other vehicles; gold requires being sure of no "danger to the DRIVER or others".
  - gold: WHEN considering whether to overtake and pass another vehicle, the DRIVER MUST NOT begin the PASS, UNLESS the DRIVER is sure the PASS can be made without danger to the DRIVER or others.
  - C1 (PASS-GEN-01): WHEN a pass would interfere with the safe operation of an approaching vehicle OR a pass would interfere with the safe operation of the vehicle being overtaken, the DRIVER MUST NOT pass or attempt to pass the vehicle ahead.
- **PASS-GEN-03** (condition; conditions and exceptions): C7 applies only to a pass "that requires entering a lane used by oncoming traffic"; gold applies to every PASS.
  - gold: WHEN about to begin a PASS, the PASSER MUST be sure there is enough space and time to complete the PASS safely.
  - C7 (PASS-PROC-04): WHEN considering a pass that requires entering a lane used by oncoming traffic, the DRIVER MUST make sure there is enough clear road ahead to complete the pass and return safely before meeting oncoming traffic.
- **PASS-PROC-01** (condition; conditions and exceptions): C6 requires signalling only when "the movement may affect another vehicle"; gold says the PASSER "MUST use the left-turn signal" always.
  - gold: WHEN about to change lanes to pass, the PASSER MUST use the left-turn signal, check the mirrors and BLIND SPOT and check that the way is clear ahead and behind.
  - C4 (PASS-PROC-01): WHEN preparing to change lanes to overtake another vehicle, the DRIVER MUST check the mirrors and the blind spot on the side of the intended lane change.
  - C5 (PASS-PROC-02): WHEN changing lanes to begin or finish a pass, the DRIVER MUST first make sure the lane change can be made in safety.
  - C6 (PASS-PROC-03): WHEN changing lanes to begin or finish a pass AND the movement may affect another vehicle, the DRIVER MUST signal the intended movement before changing lanes in a manner plainly visible to the other driver.
- **PASS-PROC-03** (condition; conditions and exceptions): C6 requires a signal only "AND the movement may affect another vehicle"; gold forbids changing lanes unless signalled, without that condition.
  - gold: WHEN making a PASS, the PASSER MUST NOT change lanes, UNLESS the PASSER has signalled.
  - C6 (PASS-PROC-03): WHEN changing lanes to begin or finish a pass AND the movement may affect another vehicle, the DRIVER MUST signal the intended movement before changing lanes in a manner plainly visible to the other driver.
- **PASS-LOC-02** (condition; conditions and exceptions): C12 adds "AND the driver's view is obstructed"; gold bans passing left of centre within 30 metres without that condition.
  - gold: WHEN within 30 metres of a bridge, viaduct or tunnel, the DRIVER MUST NOT pass to the left of the centreline.
  - C12 (PASS-LOC-03): WHEN approaching within 30 metres of a bridge, viaduct or tunnel on a two-way ROADWAY AND the driver's view is obstructed, the DRIVER MUST NOT drive to the left of the centre of the ROADWAY to pass.
- **PASS-LOC-04** (condition; conditions and exceptions): C15 covers a vehicle "stopped to let pedestrians cross"; gold covers any vehicle "stopped at a CROSSWALK".
  - gold: WHEN a vehicle is stopped at a CROSSWALK, the DRIVER MUST NOT pass that vehicle.
  - C15 (PASS-LOC-06): WHEN a vehicle ahead has stopped to let pedestrians cross, the DRIVER MUST NOT pass the stopped vehicle.
  - C14 (PASS-LOC-05): WHEN approaching a vehicle stopped at a PEDESTRIAN CROSSOVER AND a pedestrian is crossing within it, the DRIVER MUST NOT overtake the stopped vehicle.
- **PASS-SIDE-05** (exception; conditions and exceptions): C2 exempts any case where "a pass on the right is permitted by law"; gold's only exception is "passing a STREETCAR".
  - gold: WHEN passing another vehicle, the DRIVER SHOULD pass on the left of the vehicle being passed, UNLESS passing a STREETCAR AND not driving on a one-way road.
  - C2 (PASS-GEN-02): WHEN overtaking another vehicle OR overtaking an EQUESTRIAN travelling in the same direction, the DRIVER MUST turn out to the left as far as necessary to avoid a collision, UNLESS a pass on the right is permitted by law.
- **PASS-USER-02** (strength; strength): C27 says "SHOULD NOT sound the horn unnecessarily"; gold says "MUST NOT sound the horn unnecessarily".
  - gold: WHEN overtaking a CYCLIST, the DRIVER MUST NOT sound the horn unnecessarily.
  - C27 (PASS-CYCL-03): WHEN approaching a CYCLIST to overtake, the DRIVER of a motor vehicle SHOULD NOT sound the horn unnecessarily.
- **PASS-USER-04** (actor; scope): C28 covers only "a motorcycle or moped"; gold also includes bicycles and limited-speed motorcycles that have pulled to one side.
  - gold: WHEN a motorcycle, bicycle, limited-speed motorcycle or moped has pulled to the left or right side of its lane AND the DRIVER wants to pass it, the DRIVER MUST pass by changing lanes, not within the same lane.
  - C28 (PASS-USER-01): WHEN overtaking a motorcycle or moped, the DRIVER MUST NOT pass by sharing its lane.
- **PASS-USER-25** (condition; conditions and exceptions): C33 applies only "approaching a stopped school bus from the rear"; gold also requires stopping when approaching from the front on roads without a MEDIAN STRIP.
  - gold: WHEN approaching a stopped SCHOOL BUS that has its overhead red lights flashing or its stop arm activated AND the DRIVER is coming from behind the bus or the road has no MEDIAN STRIP, the DRIVER MUST stop, at least 20 metres away when coming from behind the bus or at a safe distance for children to get off the bus and cross the road when approaching from the front, and not proceed until the bus moves or the red lights have stopped flashing and the stop arm has folded away.
  - C33 (PASS-BUS-02): WHEN approaching a stopped school bus from the rear AND at least one of its overhead red signal lights and its stop arm is activated, the DRIVER or STREETCAR OPERATOR MUST stop at least 20 metres before reaching the bus and remain stopped until the bus moves or both the overhead red lights have stopped flashing and the stop arm is no longer extended.
- **PASS-BEING-01** (exception; conditions and exceptions): C42 adds "UNLESS the ROADWAY is divided into clearly marked lanes"; gold has no exception to "move to the right and let it pass".
  - gold: WHEN faster traffic wants to pass, the DRIVER being passed MUST move to the right and let it pass in safety.
  - C42 (PASS-BEING-01): WHEN being overtaken on the left by a faster vehicle or EQUESTRIAN on a highway, the DRIVER MUST turn out to the right and allow the overtaking vehicle or EQUESTRIAN to pass, UNLESS the ROADWAY is divided into clearly marked lanes AND the overtaking vehicle or EQUESTRIAN is using a different lane.

## Conflicting extracted rules (0)


## Missing gold rules (44)

- PASS-GEN-02: WHEN the DRIVER is in doubt about whether a PASS can be made safely, the DRIVER MUST NOT pass.
- PASS-GEN-04: WHEN driving on a road, the DRIVER MUST keep to the right of the road, or in the right-hand lane on a multi-lane road, UNLESS preparing to turn left OR passing another vehicle.
- PASS-GEN-05: WHEN driving on a multi-lane FREEWAY AND passing traffic moving slower than the speed limit, the DRIVER MUST use the far left lane, and not stay in that lane after passing, UNLESS the DRIVER is driving a truck on a road that has a TRUCK PASSING LANE.
- PASS-GEN-06: WHEN following another vehicle AND considering changing lanes to go around it, the DRIVER SHOULD consider staying behind it for a few seconds rather than going around it.
- PASS-GEN-07: WHEN on a road that has a TRUCK PASSING LANE, the DRIVER of a truck MUST use the TRUCK PASSING LANE for passing and not drive in the far left lane.
- PASS-PROC-02: WHEN preparing to pass a vehicle, the PASSER MUST watch for bicycles and small vehicles that may be hidden from view in front of the vehicle being passed, vehicles that may be turning left in front of the PASSER, and vehicles or pedestrians entering the road from another road or driveway.
- PASS-PROC-07: WHEN the vehicle being passed speeds up, the PASSER MUST go back to the original lane and not race it.
- PASS-NIGHT-01: WHEN using headlights AND less than 60 metres behind another vehicle, the DRIVER MUST use low-beam headlights, UNLESS the DRIVER has pulled out and is moving alongside the vehicle being passed.
- PASS-NIGHT-02: WHEN passing at night, the DRIVER SHOULD be very careful.
- PASS-NIGHT-03: WHEN passing at night AND approaching the vehicle to be passed from behind, the PASSER MUST switch the headlights to low beams.
- PASS-NIGHT-04: WHEN passing at night AND moving alongside the vehicle being passed, the PASSER MUST switch on the high-beam headlights, UNLESS an oncoming vehicle is within 150 metres.
- PASS-LOC-08: WHEN in or near an intersection, the DRIVER MUST NOT change lanes to pass.
- PASS-SIGN-02: WHEN following a pilot vehicle or pace vehicle bearing a do-not-pass 'When Flashing' sign AND the sign is flashing, the DRIVER MUST NOT pass that vehicle.
- PASS-SIGN-03: WHEN on a two-lane section where a PASSING LANE is provided AND a keep-right-except-to-pass sign is posted, the DRIVER MUST keep to the right lane, UNLESS the DRIVER is passing.
- PASS-SIGN-04: WHEN in the right-hand lane of a PASSING LANE section AND a sign warns that the lane is ending, the DRIVER MUST merge safely with traffic in the left-hand lane.
- PASS-SIGN-05: WHEN a hazard marker sign is posted at a hazard close to the edge of the road, the DRIVER MAY pass the hazard on the side shown by the sign's downward lines.
- PASS-SIDE-02: WHEN driving in the leftmost lane with a slower vehicle in front, the DRIVER MUST wait for the slower vehicle to move to the right and not suddenly change lanes to pass on the right.
- PASS-SIDE-04: WHEN driving through an intersection AND the DRIVER's lane is blocked by a vehicle turning left or a vehicle edging into the intersection from the right, the DRIVER MUST slow down or stop and not pull out to go around the vehicle.
- PASS-USER-03: WHEN overtaking a CYCLIST AND the DRIVER feels the horn must be used, the DRIVER MUST tap the horn quickly and lightly while still some distance away from the CYCLIST.
- PASS-USER-05: WHEN making a left turn behind a motorcycle, bicycle, limited-speed motorcycle or moped, the DRIVER MUST NOT pull up beside it to make the left turn at the same time.
- PASS-USER-06: WHEN the DRIVER has turned left behind a motorcycle, bicycle, limited-speed motorcycle or moped (the smaller vehicle) and is still behind it, the DRIVER MUST NOT pass the smaller vehicle, UNLESS the smaller vehicle has moved right.
- PASS-USER-07: WHEN passing a LARGE VEHICLE, the PASSER MUST NOT cut in closely in front of it.
- PASS-USER-08: WHEN passing a LARGE VEHICLE, the PASSER MUST allow more room in front of the LARGE VEHICLE than when passing a smaller vehicle, before returning to the original lane.
- PASS-USER-09: WHEN preparing to pass a LONG COMMERCIAL VEHICLE on the highway, the DRIVER SHOULD anticipate its extended length and limited speed.
- PASS-USER-10: WHEN behind farm machinery or another vehicle displaying a SLOW-MOVING VEHICLE SIGN, the DRIVER MUST NOT pass, UNLESS it is safe to do so.
- PASS-USER-11: WHEN behind a HORSE-DRAWN VEHICLE, the DRIVER MUST NOT pass, UNLESS it is safe to do so.
- PASS-USER-12: WHEN passing a HORSE-DRAWN VEHICLE, the PASSER MUST leave as much distance as possible between the PASSER's vehicle and the HORSE-DRAWN VEHICLE.
- PASS-USER-15: WHEN passing parked vehicles, the DRIVER MUST watch carefully for people suddenly opening doors or for doors opened to load and unload.
- PASS-USER-19: WHEN approaching, in the DRIVER's direction of travel, an EMERGENCY VEHICLE stopped with its red, or red and blue, lights flashing OR a tow truck stopped with its amber lights flashing, the DRIVER MUST brake early and gradually.
- PASS-USER-21: WHEN approaching workers or vehicles on the road that pose a hazard, such as roadside assistance vehicles, disabled vehicles, surveyors, road maintenance workers or utility workers, the DRIVER MUST slow down and pass with caution.
- PASS-USER-22: WHEN passing workers or vehicles on the road that pose a hazard, such as roadside assistance vehicles, disabled vehicles, surveyors, road maintenance workers or utility workers, AND it is safe to do so, the DRIVER MUST move over a lane to increase the space between the vehicle and the hazard.
- PASS-USER-23: WHEN an animal is on or near the road, the DRIVER MUST slow down and pass carefully.
- PASS-WX-01: WHEN driving in fog, the DRIVER MUST NOT pass other vehicles.
- PASS-WX-02: WHEN driving in fog, the DRIVER MUST NOT speed up to pass a vehicle moving slowly.
- PASS-WX-03: WHEN driving in blowing snow OR a whiteout, the DRIVER MUST NOT attempt to pass a vehicle moving slowly.
- PASS-BEING-03: WHEN another vehicle is passing or trying to pass the DRIVER's vehicle, the DRIVER MUST NOT drive so as to prevent the other vehicle from passing.
- PASS-BEING-04: WHEN on an undivided road AND the PASSER has pulled into the opposite lane, the DRIVER being passed MUST pay attention to oncoming traffic and move closer to the right side of the lane.
- PASS-BEING-05: WHEN on an undivided road AND the PASSER has pulled into the opposite lane, the DRIVER being passed MUST be prepared to slow down to let the PASSER get in front more quickly.
- PASS-BEING-06: WHEN driving in the TRUCK PASSING LANE AND a truck wants to pass, the DRIVER MUST move into the lane to the right of the TRUCK PASSING LANE as soon as possible.
- PASS-BEING-07: WHEN travelling slower than other traffic AND the lane is too narrow to be shared safely, the CYCLIST or rider of a moped MAY use any part of the lane to discourage passing.
- PASS-TOW-01: WHEN about to pass another vehicle, the DRIVER towing a trailer MUST make sure there is enough time and room to complete the PASS.
- PASS-TOW-02: WHEN returning to the original lane after passing, the DRIVER towing a trailer MUST allow more room than when not towing before moving back and not cut back into the lane too soon.
- PASS-TOW-03: WHEN holding up a line of traffic, the DRIVER towing a trailer MUST signal, pull over and let the other vehicles pass.
- PASS-TOW-04: WHEN a large bus or truck passes the DRIVER AND its wind pushes the trailer to the side, the DRIVER towing a trailer MUST carefully steer the vehicle and trailer back into position and not brake.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (8)

- C3 (PASS-GEN-03): WHEN overtaking or attempting to overtake another vehicle, the DRIVER MUST NOT exceed the applicable speed limit.
- C11 (PASS-LOC-02): WHEN approaching within 30 metres of a level railway crossing on a two-way ROADWAY, the DRIVER MUST NOT drive to the left of the centre of the ROADWAY to pass.
- C19 (PASS-MARK-04): WHEN a two-way ROADWAY is divided into three clearly marked lanes AND the centre lane is available for passing AND the centre lane is clear of traffic within a safe distance, the DRIVER MAY use the centre lane while overtaking and passing another vehicle.
- C29 (PASS-USER-02): WHEN passing a large commercial vehicle, the DRIVER MUST NOT linger alongside it in the other driver's blind spot.
- C30 (PASS-USER-03): WHEN a large commercial vehicle ahead is making or preparing to make a right turn, the DRIVER MUST NOT pass between that vehicle and the right curb or edge of the ROADWAY.
- C31 (PASS-USER-04): WHEN overtaking a horse or other animal being ridden, led or driven on a highway, the DRIVER of a motor vehicle MUST take every reasonable precaution to avoid frightening the animal and protect the person riding, leading or driving it.
- C32 (PASS-BUS-01): WHEN approaching in the lane adjacent to a BUS BAY AND a bus displaying the prescribed yield-to-bus sign signals its intention to re-enter that lane from the BUS BAY, the DRIVER MUST yield the right of way to the bus before passing it.
- C34 (PASS-BUS-03): WHEN approaching a school bus from behind AND its overhead amber signal lights are flashing, the DRIVER MUST slow down and prepare to stop.

## Covered gold rules (22)

- PASS-PROC-04 ← C6, C9
- PASS-PROC-05 ← C9
- PASS-PROC-06 ← C8
- PASS-LOC-01 ← C13
- PASS-LOC-03 ← C10
- PASS-LOC-05 ← C20
- PASS-LOC-06 ← C24
- PASS-LOC-07 ← C24
- PASS-MARK-01 ← C17
- PASS-MARK-02 ← C18
- PASS-SIGN-01 ← C16
- PASS-SIDE-01 ← C21, C22, C23, C35
- PASS-SIDE-03 ← C35
- PASS-USER-01 ← C25
- PASS-USER-13 ← C41
- PASS-USER-14 ← C40
- PASS-USER-16 ← C36
- PASS-USER-17 ← C37
- PASS-USER-18 ← C38
- PASS-USER-20 ← C39
- PASS-USER-24 ← C26
- PASS-BEING-02 ← C43

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| EQUESTRIAN | (no gold equivalent) |
| STREETCAR OPERATOR | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| BUS BAY | (no gold equivalent) |
| SAFETY ISLAND | (no gold equivalent) |
| ECHELON FORMATION | (no gold equivalent) |
