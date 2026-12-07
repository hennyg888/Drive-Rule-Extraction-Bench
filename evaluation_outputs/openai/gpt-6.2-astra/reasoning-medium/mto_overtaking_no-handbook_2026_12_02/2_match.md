# Semantic match: mto_overtaking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/mto_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | mto · overtaking · no-handbook |
| Gold set | `gold_set/mto/overtaking/gold_set.json` (77 rules) |
| Scope notes | `gold_set/mto/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 19 covered, 14 partial, 44 missing |
| Extracted rules (45) | 32 match, 0 conflict, 0 duplicate, 0 out of scope, 13 extra |

## Partial gold rules (14)

- **PASS-GEN-01** (condition; conditions and exceptions): C1 allows passing when roadway is "safely free from approaching traffic"; gold requires being "sure the PASS can be made without danger" overall.
  - gold: WHEN considering whether to overtake and pass another vehicle, the DRIVER MUST NOT begin the PASS, UNLESS the DRIVER is sure the PASS can be made without danger to the DRIVER or others.
  - C1 (PASS-GEN-01): WHEN considering passing a vehicle on its left, the PASSER MUST NOT pass or attempt to pass it, UNLESS the ROADWAY in front of and to the left of that vehicle is safely free from approaching traffic AND the ROADWAY to the left of the PASSER is safely free from overtaking traffic.
- **PASS-PROC-01** (condition; conditions and exceptions): C7 requires signalling only when "the movement may affect the operation of another vehicle"; gold always requires "use the left-turn signal".
  - gold: WHEN about to change lanes to pass, the PASSER MUST use the left-turn signal, check the mirrors and BLIND SPOT and check that the way is clear ahead and behind.
  - C1 (PASS-GEN-01): WHEN considering passing a vehicle on its left, the PASSER MUST NOT pass or attempt to pass it, UNLESS the ROADWAY in front of and to the left of that vehicle is safely free from approaching traffic AND the ROADWAY to the left of the PASSER is safely free from overtaking traffic.
  - C6 (PASS-PROC-02): WHEN about to change lanes to pass or return after passing, the PASSER MUST check the mirrors and look over the shoulder on the side of the lane change to check the BLIND SPOT.
  - C7 (PASS-PROC-03): WHEN moving out to pass or moving back after a pass AND the movement may affect the operation of another vehicle, the PASSER MUST signal the intended movement before making it.
- **PASS-PROC-03** (condition; conditions and exceptions): C7 signals only when "the movement may affect the operation of another vehicle"; gold says never change lanes "UNLESS the PASSER has signalled".
  - gold: WHEN making a PASS, the PASSER MUST NOT change lanes, UNLESS the PASSER has signalled.
  - C7 (PASS-PROC-03): WHEN moving out to pass or moving back after a pass AND the movement may affect the operation of another vehicle, the PASSER MUST signal the intended movement before making it.
- **PASS-PROC-04** (condition; conditions and exceptions): C7 limits signalling back to when it "may affect the operation of another vehicle"; gold always requires signalling the move back.
  - gold: WHEN the PASSER has overtaken the vehicle being passed, the PASSER MUST signal the intention to move back into the lane the PASS started from.
  - C7 (PASS-PROC-03): WHEN moving out to pass or moving back after a pass AND the movement may affect the operation of another vehicle, the PASSER MUST signal the intended movement before making it.
- **PASS-LOC-02** (condition; conditions and exceptions): C12 adds "AND the view is obstructed"; gold bans passing left of centreline within 30 metres of a bridge, viaduct or tunnel unconditionally.
  - gold: WHEN within 30 metres of a bridge, viaduct or tunnel, the DRIVER MUST NOT pass to the left of the centreline.
  - C12 (PASS-LOC-02): WHEN approaching within 30 metres of a bridge, viaduct or tunnel on a two-way ROADWAY AND the view is obstructed, the PASSER MUST NOT drive left of the centre of the ROADWAY to pass.
- **PASS-LOC-03** (condition; conditions and exceptions): C11 omits gold's condition "not enough clear distance ahead to pass in safety", applying whenever the view is obstructed.
  - gold: WHEN there is not enough clear distance ahead to pass in safety AND the view of oncoming traffic is obstructed AND the DRIVER is approaching the crest of a hill or is on a curve, the DRIVER MUST NOT attempt to pass.
  - C11 (PASS-LOC-01): WHEN approaching the crest of a grade or on a curve on a two-way ROADWAY AND the view is obstructed so that an approaching vehicle could present a hazard, the PASSER MUST NOT drive left of the centre of the ROADWAY to pass.
- **PASS-LOC-04** (condition; conditions and exceptions): C15 covers a vehicle "stopped at a PEDESTRIAN CROSSOVER"; gold covers any vehicle "stopped at a CROSSWALK".
  - gold: WHEN a vehicle is stopped at a CROSSWALK, the DRIVER MUST NOT pass that vehicle.
  - C15 (PASS-LOC-05): WHEN approaching from behind a vehicle stopped at a PEDESTRIAN CROSSOVER, the DRIVER MUST NOT overtake and pass the stopped vehicle.
- **PASS-MARK-01** (condition; conditions and exceptions): C18 applies only when "the centre line" is solid; gold applies to any "SOLID LINE at the left of the DRIVER's lane".
  - gold: WHEN there is a SOLID LINE at the left of the DRIVER's lane, the DRIVER SHOULD NOT pass.
  - C18 (PASS-MARK-02): WHEN the centre line immediately to the left of the lane is solid, the PASSER SHOULD NOT cross the line to pass.
- **PASS-SIDE-03** (exception; conditions and exceptions): C36 adds exception "the location of the tracks prevents passing on the right"; gold's only exception is "driving on a one-way road".
  - gold: WHEN passing a STREETCAR, the DRIVER MUST pass on the right, UNLESS driving on a one-way road.
  - C36 (PASS-TRAM-01): WHEN overtaking a streetcar travelling in the same direction, the DRIVER MUST NOT pass on its left, UNLESS travelling on a one-way street OR the location of the tracks prevents passing on the right.
- **PASS-USER-04** (condition; scope): C28 applies only to "a motorcycle"; gold covers motorcycles, bicycles, limited-speed motorcycles and mopeds pulled to one side.
  - gold: WHEN a motorcycle, bicycle, limited-speed motorcycle or moped has pulled to the left or right side of its lane AND the DRIVER wants to pass it, the DRIVER MUST pass by changing lanes, not within the same lane.
  - C28 (PASS-USER-04): WHEN overtaking a motorcycle, the DRIVER of a motor vehicle MUST NOT share the motorcycle's lane to pass it.
- **PASS-USER-13** (strength; strength): C40 says "SHOULD NOT try to pass"; gold says "MUST NOT pass it under any conditions".
  - gold: WHEN behind a moving SNOW PLOW, the DRIVER MUST NOT pass it under any conditions.
  - C40 (PASS-PLOW-02): WHEN following a working snowplow, the DRIVER SHOULD NOT try to pass it.
- **PASS-USER-14** (condition; conditions and exceptions): C39 adds "posted speed limit is 80 km/h or higher"; gold bans passing between staggered plows on any FREEWAY.
  - gold: WHEN on a FREEWAY where several SNOW PLOWS are staggered across the road, the DRIVER MUST NOT try to pass between them.
  - C39 (PASS-PLOW-01): WHEN snowplows are clearing a multi-lane highway in echelon formation AND the posted speed limit is 80 km/h or higher, the DRIVER of a motor vehicle MUST NOT overtake and pass a snowplow in the formation, UNLESS the entire pass can be made safely in a lane that is entirely free of every part of the snowplows.
- **PASS-USER-25** (condition; conditions and exceptions): C34 covers only "coming from behind"; gold also requires drivers approaching from the front to stop on roads with no MEDIAN STRIP.
  - gold: WHEN approaching a stopped SCHOOL BUS that has its overhead red lights flashing or its stop arm activated AND the DRIVER is coming from behind the bus or the road has no MEDIAN STRIP, the DRIVER MUST stop, at least 20 metres away when coming from behind the bus or at a safe distance for children to get off the bus and cross the road when approaching from the front, and not proceed until the bus moves or the red lights have stopped flashing and the stop arm has folded away.
  - C34 (PASS-BUS-02): WHEN coming from behind a stopped school bus displaying flashing overhead red lights or an activated stop arm, the DRIVER MUST stop at least 20 metres behind the bus and remain stopped until the bus moves or its red lights have stopped flashing and its stop arm is retracted.
- **PASS-BEING-05** (condition; conditions and exceptions): C45 applies whenever a passer "needs space to get back"; gold limits it to "an undivided road AND the PASSER has pulled into the opposite lane".
  - gold: WHEN on an undivided road AND the PASSER has pulled into the opposite lane, the DRIVER being passed MUST be prepared to slow down to let the PASSER get in front more quickly.
  - C45 (PASS-BEING-04): WHEN another vehicle is passing AND it needs space to get back into the lane ahead, the DRIVER MUST slow down if necessary to let the vehicle back in.

## Conflicting extracted rules (0)


## Missing gold rules (44)

- PASS-GEN-04: WHEN driving on a road, the DRIVER MUST keep to the right of the road, or in the right-hand lane on a multi-lane road, UNLESS preparing to turn left OR passing another vehicle.
- PASS-GEN-05: WHEN driving on a multi-lane FREEWAY AND passing traffic moving slower than the speed limit, the DRIVER MUST use the far left lane, and not stay in that lane after passing, UNLESS the DRIVER is driving a truck on a road that has a TRUCK PASSING LANE.
- PASS-GEN-06: WHEN following another vehicle AND considering changing lanes to go around it, the DRIVER SHOULD consider staying behind it for a few seconds rather than going around it.
- PASS-GEN-07: WHEN on a road that has a TRUCK PASSING LANE, the DRIVER of a truck MUST use the TRUCK PASSING LANE for passing and not drive in the far left lane.
- PASS-PROC-02: WHEN preparing to pass a vehicle, the PASSER MUST watch for bicycles and small vehicles that may be hidden from view in front of the vehicle being passed, vehicles that may be turning left in front of the PASSER, and vehicles or pedestrians entering the road from another road or driveway.
- PASS-PROC-06: WHEN moving back in front of the passed vehicle, the PASSER MUST NOT cut off the vehicle by suddenly moving in front of it.
- PASS-PROC-07: WHEN the vehicle being passed speeds up, the PASSER MUST go back to the original lane and not race it.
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
- PASS-SIDE-05: WHEN passing another vehicle, the DRIVER SHOULD pass on the left of the vehicle being passed, UNLESS passing a STREETCAR AND not driving on a one-way road.
- PASS-USER-02: WHEN overtaking a CYCLIST, the DRIVER MUST NOT sound the horn unnecessarily.
- PASS-USER-03: WHEN overtaking a CYCLIST AND the DRIVER feels the horn must be used, the DRIVER MUST tap the horn quickly and lightly while still some distance away from the CYCLIST.
- PASS-USER-05: WHEN making a left turn behind a motorcycle, bicycle, limited-speed motorcycle or moped, the DRIVER MUST NOT pull up beside it to make the left turn at the same time.
- PASS-USER-06: WHEN the DRIVER has turned left behind a motorcycle, bicycle, limited-speed motorcycle or moped (the smaller vehicle) and is still behind it, the DRIVER MUST NOT pass the smaller vehicle, UNLESS the smaller vehicle has moved right.
- PASS-USER-07: WHEN passing a LARGE VEHICLE, the PASSER MUST NOT cut in closely in front of it.
- PASS-USER-08: WHEN passing a LARGE VEHICLE, the PASSER MUST allow more room in front of the LARGE VEHICLE than when passing a smaller vehicle, before returning to the original lane.
- PASS-USER-10: WHEN behind farm machinery or another vehicle displaying a SLOW-MOVING VEHICLE SIGN, the DRIVER MUST NOT pass, UNLESS it is safe to do so.
- PASS-USER-11: WHEN behind a HORSE-DRAWN VEHICLE, the DRIVER MUST NOT pass, UNLESS it is safe to do so.
- PASS-USER-15: WHEN passing parked vehicles, the DRIVER MUST watch carefully for people suddenly opening doors or for doors opened to load and unload.
- PASS-USER-18: WHEN approaching, in the DRIVER's direction of travel, an EMERGENCY VEHICLE stopped with its red, or red and blue, lights flashing OR a tow truck stopped with its amber lights flashing, the DRIVER MUST reduce speed, assessing the speed of the surrounding traffic and the condition of the roadway, and proceed with caution.
- PASS-USER-19: WHEN approaching, in the DRIVER's direction of travel, an EMERGENCY VEHICLE stopped with its red, or red and blue, lights flashing OR a tow truck stopped with its amber lights flashing, the DRIVER MUST brake early and gradually.
- PASS-USER-20: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching, in the DRIVER's direction of travel, either an EMERGENCY VEHICLE stopped with its red, or red and blue, lights flashing or a tow truck stopped with its amber lights flashing, the DRIVER MUST move into a lane away from the EMERGENCY VEHICLE or tow truck, well in advance, signalling and checking mirrors and BLIND SPOTS, UNLESS it is not safe to do so.
- PASS-USER-21: WHEN approaching workers or vehicles on the road that pose a hazard, such as roadside assistance vehicles, disabled vehicles, surveyors, road maintenance workers or utility workers, the DRIVER MUST slow down and pass with caution.
- PASS-USER-22: WHEN passing workers or vehicles on the road that pose a hazard, such as roadside assistance vehicles, disabled vehicles, surveyors, road maintenance workers or utility workers, AND it is safe to do so, the DRIVER MUST move over a lane to increase the space between the vehicle and the hazard.
- PASS-USER-23: WHEN an animal is on or near the road, the DRIVER MUST slow down and pass carefully.
- PASS-WX-01: WHEN driving in fog, the DRIVER MUST NOT pass other vehicles.
- PASS-WX-02: WHEN driving in fog, the DRIVER MUST NOT speed up to pass a vehicle moving slowly.
- PASS-WX-03: WHEN driving in blowing snow OR a whiteout, the DRIVER MUST NOT attempt to pass a vehicle moving slowly.
- PASS-BEING-03: WHEN another vehicle is passing or trying to pass the DRIVER's vehicle, the DRIVER MUST NOT drive so as to prevent the other vehicle from passing.
- PASS-BEING-04: WHEN on an undivided road AND the PASSER has pulled into the opposite lane, the DRIVER being passed MUST pay attention to oncoming traffic and move closer to the right side of the lane.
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

## Extra (no gold equivalent) (13)

- C2 (PASS-GEN-02): WHEN overtaking a vehicle or a person on horseback, the DRIVER of a motor vehicle MUST turn out to the left far enough to avoid a collision, UNLESS passing on the right is permitted.
- C3 (PASS-GEN-03): WHEN passing another vehicle, the PASSER MUST NOT exceed the applicable speed limit to complete the pass.
- C5 (PASS-PROC-01): WHEN following a vehicle in preparation for a pass, the DRIVER MUST NOT follow so closely that the vehicle blocks the view of the road ahead.
- C8 (PASS-PROC-04): WHEN the way is clear to pass, the PASSER MUST move out smoothly and pass without remaining in the other driver's BLIND SPOT.
- C10 (PASS-PROC-06): WHEN the pass is complete AND it is safe to return to the right-hand lane, the PASSER MUST move back to the right and cancel the turn signal.
- C13 (PASS-LOC-03): WHEN approaching within 30 metres of a level railway crossing on a two-way ROADWAY, the PASSER MUST NOT drive left of the centre of the ROADWAY to pass.
- C20 (PASS-MARK-04): WHEN a high-occupancy vehicle lane is separated from the other lanes by a marked buffer zone, the PASSER MUST NOT cross the buffer zone to pass or to return after passing.
- C27 (PASS-USER-03): WHEN approaching a CYCLIST from behind AND intending to turn right across the CYCLIST's path immediately ahead, the DRIVER MUST NOT overtake the CYCLIST and cut across the CYCLIST's path.
- C30 (PASS-USER-06): WHEN a large vehicle ahead is turning right AND space opens between the vehicle and the right curb, the PASSER MUST NOT try to pass between the turning vehicle and the curb.
- C32 (PASS-USER-08): WHEN passing a horse or horse-drawn vehicle, the DRIVER MUST NOT sound the horn or race the engine.
- C33 (PASS-BUS-01): WHEN approaching from behind a school bus displaying flashing overhead amber lights, the DRIVER MUST slow down and prepare to stop rather than start a pass.
- C35 (PASS-BUS-03): WHEN approaching from behind a transit bus displaying the prescribed yield-to-bus sign AND its driver signals an intention to leave a bus bay and enter the traffic lane, the DRIVER MUST yield to the bus instead of passing in a way that prevents its entry.
- C44 (PASS-BEING-03): WHEN overtaken by a vehicle or a person on horseback travelling at a greater speed, the CYCLIST MUST turn out to the right and allow the PASSER to pass.

## Covered gold rules (19)

- PASS-GEN-02 ← C4
- PASS-GEN-03 ← C4
- PASS-PROC-05 ← C9
- PASS-NIGHT-01 ← C41
- PASS-LOC-01 ← C14
- PASS-LOC-05 ← C19
- PASS-LOC-06 ← C24
- PASS-LOC-07 ← C24
- PASS-MARK-02 ← C17
- PASS-SIGN-01 ← C16
- PASS-SIDE-01 ← C21, C22, C23, C36
- PASS-USER-01 ← C25
- PASS-USER-09 ← C29
- PASS-USER-12 ← C31
- PASS-USER-16 ← C37
- PASS-USER-17 ← C38
- PASS-USER-24 ← C26
- PASS-BEING-01 ← C42
- PASS-BEING-02 ← C43

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| CYCLIST | CYCLIST |
| ROADWAY | (no gold equivalent) |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| SAFETY ZONE | (no gold equivalent) |
| BLIND SPOT | BLIND SPOT |
| MEDIAN | MEDIAN STRIP |
