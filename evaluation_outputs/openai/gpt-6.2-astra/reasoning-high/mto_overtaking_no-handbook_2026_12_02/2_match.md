# Semantic match: mto_overtaking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/mto_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | mto · overtaking · no-handbook |
| Gold set | `gold_set/mto/overtaking/gold_set.json` (77 rules) |
| Scope notes | `gold_set/mto/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 24 covered, 14 partial, 39 missing |
| Extracted rules (62) | 41 match, 0 conflict, 0 duplicate, 1 out of scope, 20 extra |

## Partial gold rules (14)

- **PASS-GEN-01** (condition; conditions and exceptions): C2 requires only "ROADWAY ... safely free of approaching traffic"; gold requires being "sure the PASS can be made without danger" generally.
  - gold: WHEN considering whether to overtake and pass another vehicle, the DRIVER MUST NOT begin the PASS, UNLESS the DRIVER is sure the PASS can be made without danger to the DRIVER or others.
  - C2 (PASS-GEN-02): WHEN intending to pass a vehicle on the left, the PASSER MUST NOT pass or attempt to pass, UNLESS the ROADWAY in front of and to the left of the vehicle being passed is safely free of approaching traffic AND the ROADWAY to the left of the PASSER is safely free of overtaking traffic.
- **PASS-PROC-01** (condition; conditions and exceptions): C8 signals only "another vehicle's operation may be affected"; gold says "MUST use the left-turn signal" on every pass.
  - gold: WHEN about to change lanes to pass, the PASSER MUST use the left-turn signal, check the mirrors and BLIND SPOT and check that the way is clear ahead and behind.
  - C7 (PASS-PROC-02): WHEN about to change lanes to pass or to return after passing, the PASSER MUST check the mirrors and look over the shoulder into the BLIND SPOT on the side of the move for other road users.
  - C8 (PASS-PROC-03): WHEN moving out to pass or moving back after passing AND another vehicle's operation may be affected, the PASSER MUST signal the intended movement before making it.
- **PASS-PROC-03** (condition; conditions and exceptions): C8 limits signalling to when "another vehicle's operation may be affected"; gold says "MUST NOT change lanes, UNLESS ... signalled".
  - gold: WHEN making a PASS, the PASSER MUST NOT change lanes, UNLESS the PASSER has signalled.
  - C8 (PASS-PROC-03): WHEN moving out to pass or moving back after passing AND another vehicle's operation may be affected, the PASSER MUST signal the intended movement before making it.
- **PASS-PROC-04** (condition; conditions and exceptions): C8 requires the return signal only when "another vehicle's operation may be affected"; gold requires it always.
  - gold: WHEN the PASSER has overtaken the vehicle being passed, the PASSER MUST signal the intention to move back into the lane the PASS started from.
  - C8 (PASS-PROC-03): WHEN moving out to pass or moving back after passing AND another vehicle's operation may be affected, the PASSER MUST signal the intended movement before making it.
- **PASS-LOC-02** (condition; conditions and exceptions): C16 adds "AND the view is obstructed"; gold bans passing left of centre within 30 metres of a bridge unconditionally.
  - gold: WHEN within 30 metres of a bridge, viaduct or tunnel, the DRIVER MUST NOT pass to the left of the centreline.
  - C16 (PASS-LOC-03): WHEN approaching within 30 metres of a bridge, viaduct or tunnel on a two-way ROADWAY AND the view is obstructed, the PASSER MUST NOT drive left of centre into the opposing traffic lane to pass.
- **PASS-LOC-04** (condition; conditions and exceptions): C20 limits to a vehicle stopped "to let a pedestrian cross"; gold covers any "vehicle is stopped at a CROSSWALK".
  - gold: WHEN a vehicle is stopped at a CROSSWALK, the DRIVER MUST NOT pass that vehicle.
  - C20 (PASS-LOC-07): WHEN a vehicle ahead has stopped at a CROSSWALK to let a pedestrian cross, the DRIVER MUST NOT pass the stopped vehicle.
- **PASS-SIDE-05** (exception; conditions and exceptions): C1 exempts whenever "passing on the right is permitted"; gold advises the left except only for a streetcar on a two-way road.
  - gold: WHEN passing another vehicle, the DRIVER SHOULD pass on the left of the vehicle being passed, UNLESS passing a STREETCAR AND not driving on a one-way road.
  - C1 (PASS-GEN-01): WHEN overtaking another vehicle or a person on horseback, the PASSER MUST turn out to the left far enough to avoid a collision, UNLESS passing on the right is permitted or required.
- **PASS-USER-04** (actor; scope): C42 covers only "a motorcycle or moped"; gold also includes bicycles and limited-speed motorcycles pulled to the lane side.
  - gold: WHEN a motorcycle, bicycle, limited-speed motorcycle or moped has pulled to the left or right side of its lane AND the DRIVER wants to pass it, the DRIVER MUST pass by changing lanes, not within the same lane.
  - C42 (PASS-USER-01): WHEN overtaking a motorcycle or moped, the PASSER driving a motor vehicle MUST NOT try to pass by sharing the rider's lane.
- **PASS-USER-09** (condition; conditions and exceptions): C44 says "allow extra time and distance to clear its full length" for any long vehicle; gold also anticipates LCV "limited speed".
  - gold: WHEN preparing to pass a LONG COMMERCIAL VEHICLE on the highway, the DRIVER SHOULD anticipate its extended length and limited speed.
  - C44 (PASS-USER-03): WHEN planning to pass a long vehicle or vehicle combination, the PASSER SHOULD allow extra time and distance to clear its full length.
- **PASS-USER-13** (strength; strength): C56 says "SHOULD NOT try to pass the working plow"; gold says "MUST NOT pass it under any conditions".
  - gold: WHEN behind a moving SNOW PLOW, the DRIVER MUST NOT pass it under any conditions.
  - C56 (PASS-SERV-01): WHEN following a snowplow working on the road, the PASSER SHOULD NOT try to pass the working plow.
- **PASS-USER-14** (exception; conditions and exceptions): C57 allows passing "UNLESS the traffic lane ... is entirely clear"; gold says "MUST NOT try to pass between them" without exception.
  - gold: WHEN on a FREEWAY where several SNOW PLOWS are staggered across the road, the DRIVER MUST NOT try to pass between them.
  - C57 (PASS-SERV-02): WHEN the posted speed limit is 80 kilometres per hour or more AND snowplows are working in ECHELON FORMATION, the PASSER MUST NOT overtake a plow in the formation, UNLESS the traffic lane used to pass is entirely clear of every part of the plow including its attachments AND the pass can be made safely.
- **PASS-USER-17** (strength; strength): C52 says "MAY pass ... at a reasonable speed"; gold says "MUST pass at a reasonable speed and be prepared".
  - gold: WHEN passing a safety island or area set aside for STREETCAR passengers at a STREETCAR stop, the DRIVER MUST pass at a reasonable speed and be prepared for pedestrians to make sudden or unexpected moves.
  - C52 (PASS-TRAN-03): WHEN overtaking a streetcar stopped beside a SAFETY ISLAND, the DRIVER MAY pass the island and streetcar at a reasonable speed with due caution for passengers.
- **PASS-USER-25** (condition; conditions and exceptions): C54 applies only "approaching from behind"; gold also requires stopping when approaching from the front on roads without a median.
  - gold: WHEN approaching a stopped SCHOOL BUS that has its overhead red lights flashing or its stop arm activated AND the DRIVER is coming from behind the bus or the road has no MEDIAN STRIP, the DRIVER MUST stop, at least 20 metres away when coming from behind the bus or at a safe distance for children to get off the bus and cross the road when approaching from the front, and not proceed until the bus moves or the red lights have stopped flashing and the stop arm has folded away.
  - C54 (PASS-TRAN-05): WHEN approaching from behind a stopped school bus displaying flashing overhead red lights or an activated stop arm, the DRIVER MUST stop at least 20 metres behind the bus and not proceed until it moves or both the overhead red lights have stopped flashing and the stop arm is no longer activated.
- **PASS-BEING-01** (exception; conditions and exceptions): C60 adds "UNLESS driving in a marked lane"; gold requires moving right and letting faster traffic pass without that exception.
  - gold: WHEN faster traffic wants to pass, the DRIVER being passed MUST move to the right and let it pass in safety.
  - C60 (PASS-BEING-01): WHEN overtaken by a faster vehicle or a person on horseback, the DRIVER MUST turn out to the right and allow the overtaking road user to pass, UNLESS driving in a marked lane on a ROADWAY divided into clearly marked lanes for traffic.

## Conflicting extracted rules (0)


## Missing gold rules (39)

- PASS-GEN-02: WHEN the DRIVER is in doubt about whether a PASS can be made safely, the DRIVER MUST NOT pass.
- PASS-GEN-04: WHEN driving on a road, the DRIVER MUST keep to the right of the road, or in the right-hand lane on a multi-lane road, UNLESS preparing to turn left OR passing another vehicle.
- PASS-GEN-05: WHEN driving on a multi-lane FREEWAY AND passing traffic moving slower than the speed limit, the DRIVER MUST use the far left lane, and not stay in that lane after passing, UNLESS the DRIVER is driving a truck on a road that has a TRUCK PASSING LANE.
- PASS-GEN-06: WHEN following another vehicle AND considering changing lanes to go around it, the DRIVER SHOULD consider staying behind it for a few seconds rather than going around it.
- PASS-GEN-07: WHEN on a road that has a TRUCK PASSING LANE, the DRIVER of a truck MUST use the TRUCK PASSING LANE for passing and not drive in the far left lane.
- PASS-PROC-02: WHEN preparing to pass a vehicle, the PASSER MUST watch for bicycles and small vehicles that may be hidden from view in front of the vehicle being passed, vehicles that may be turning left in front of the PASSER, and vehicles or pedestrians entering the road from another road or driveway.
- PASS-PROC-06: WHEN moving back in front of the passed vehicle, the PASSER MUST NOT cut off the vehicle by suddenly moving in front of it.
- PASS-NIGHT-02: WHEN passing at night, the DRIVER SHOULD be very careful.
- PASS-NIGHT-03: WHEN passing at night AND approaching the vehicle to be passed from behind, the PASSER MUST switch the headlights to low beams.
- PASS-NIGHT-04: WHEN passing at night AND moving alongside the vehicle being passed, the PASSER MUST switch on the high-beam headlights, UNLESS an oncoming vehicle is within 150 metres.
- PASS-LOC-08: WHEN in or near an intersection, the DRIVER MUST NOT change lanes to pass.
- PASS-SIGN-02: WHEN following a pilot vehicle or pace vehicle bearing a do-not-pass 'When Flashing' sign AND the sign is flashing, the DRIVER MUST NOT pass that vehicle.
- PASS-SIGN-04: WHEN in the right-hand lane of a PASSING LANE section AND a sign warns that the lane is ending, the DRIVER MUST merge safely with traffic in the left-hand lane.
- PASS-SIGN-05: WHEN a hazard marker sign is posted at a hazard close to the edge of the road, the DRIVER MAY pass the hazard on the side shown by the sign's downward lines.
- PASS-SIDE-04: WHEN driving through an intersection AND the DRIVER's lane is blocked by a vehicle turning left or a vehicle edging into the intersection from the right, the DRIVER MUST slow down or stop and not pull out to go around the vehicle.
- PASS-USER-03: WHEN overtaking a CYCLIST AND the DRIVER feels the horn must be used, the DRIVER MUST tap the horn quickly and lightly while still some distance away from the CYCLIST.
- PASS-USER-05: WHEN making a left turn behind a motorcycle, bicycle, limited-speed motorcycle or moped, the DRIVER MUST NOT pull up beside it to make the left turn at the same time.
- PASS-USER-06: WHEN the DRIVER has turned left behind a motorcycle, bicycle, limited-speed motorcycle or moped (the smaller vehicle) and is still behind it, the DRIVER MUST NOT pass the smaller vehicle, UNLESS the smaller vehicle has moved right.
- PASS-USER-07: WHEN passing a LARGE VEHICLE, the PASSER MUST NOT cut in closely in front of it.
- PASS-USER-08: WHEN passing a LARGE VEHICLE, the PASSER MUST allow more room in front of the LARGE VEHICLE than when passing a smaller vehicle, before returning to the original lane.
- PASS-USER-10: WHEN behind farm machinery or another vehicle displaying a SLOW-MOVING VEHICLE SIGN, the DRIVER MUST NOT pass, UNLESS it is safe to do so.
- PASS-USER-11: WHEN behind a HORSE-DRAWN VEHICLE, the DRIVER MUST NOT pass, UNLESS it is safe to do so.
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

## Out of scope (1)

- C46 (PASS-USER-05): WHEN a large vehicle ahead swings left to make a right turn, the PASSER MUST NOT try to pass between its right side and the curb or edge of the ROADWAY. — moving up beside a large vehicle turning wide, which scope notes put out of scope

## Extra (no gold equivalent) (20)

- C4 (PASS-GEN-04): WHEN overtaking another vehicle, the PASSER MUST NOT exceed the applicable speed limit to make the pass.
- C5 (PASS-GEN-05): WHEN travelling more slowly than the normal speed of traffic AND making a lawful pass of a vehicle going in the same direction, the DRIVER MAY leave the right-hand lane or the right-hand edge of the ROADWAY for the pass.
- C6 (PASS-PROC-01): WHEN following a vehicle in preparation for a pass, the PASSER SHOULD stay far enough back to see past the vehicle and assess traffic ahead.
- C9 (PASS-PROC-04): WHEN on a ROADWAY divided into clearly marked lanes, the PASSER MUST NOT move from a lane to make or finish a pass before ascertaining that the move can be made safely.
- C13 (PASS-PROC-08): WHEN the speed limit exceeds 60 kilometres per hour AND overtaking and passing another motor vehicle, the DRIVER of a commercial motor vehicle MAY come within the otherwise required 60-metre following distance to make the pass.
- C17 (PASS-LOC-04): WHEN on a two-way ROADWAY approaching within 30 metres of a level railway crossing or traversing the crossing, the PASSER MUST NOT drive left of centre into the opposing traffic lane to pass.
- C21 (PASS-LOC-08): WHEN approaching an intersection where a vehicle could enter the passing path or turn across it, the PASSER SHOULD NOT attempt a pass.
- C23 (PASS-MARK-02): WHEN a passing-permitted sign marks the end of a no-passing restriction AND the pass is otherwise lawful and safe, the PASSER MAY pass beyond the sign.
- C27 (PASS-MARK-06): WHEN a two-way highway has three marked lanes AND the centre lane is available for overtaking AND the ROADWAY is clearly visible AND the centre lane is clear of traffic within a reasonable distance, the PASSER MAY use the centre lane to pass.
- C30 (PASS-MARK-09): WHEN a lane is reserved by signs for specified vehicles at the time of the pass AND the PASSER's vehicle is not authorized to use it, the PASSER MUST NOT enter the reserved lane to overtake.
- C31 (PASS-MARK-10): WHEN a striped buffer separates a freeway high-occupancy vehicle lane from other traffic, the PASSER MUST NOT cross the buffer to start or finish a pass.
- C39 (PASS-CYCL-03): WHEN a narrow lane or opposing traffic leaves too little room to pass a CYCLIST safely, the PASSER MUST slow down and wait behind the bicycle until there is room to pass safely.
- C40 (PASS-CYCL-04): WHEN a CYCLIST is ahead AND the DRIVER intends to turn right immediately across the CYCLIST's path, the DRIVER MUST NOT overtake the CYCLIST just before the turn.
- C43 (PASS-USER-02): WHEN overtaking a large truck or bus on a multi-lane road, the PASSER SHOULD pass on the left whenever possible.
- C45 (PASS-USER-04): WHEN passing a large truck or bus, the PASSER MUST NOT linger beside it in the driver's BLIND SPOT.
- C48 (PASS-USER-07): WHEN overtaking a horse AND the horse appears frightened or the rider or person in charge signals to stop, the DRIVER of a motor vehicle MUST stop and remain stopped until the horse has passed or is under control.
- C49 (PASS-USER-08): WHEN overtaking slow-moving farm equipment, the PASSER SHOULD check its full width and watch for a left turn into a field or driveway before moving out.
- C53 (PASS-TRAN-04): WHEN coming up behind a school bus displaying flashing overhead amber lights, the DRIVER MUST slow down and prepare to stop behind the bus.
- C55 (PASS-TRAN-06): WHEN approaching from behind a transit bus displaying the prescribed yield-to-bus sign AND the bus signals its intention to leave a bus bay and enter the traffic lane, the DRIVER MUST yield to the bus rather than overtaking in a way that blocks its entry.
- C62 (PASS-BEING-03): WHEN overtaken by a faster vehicle or a person on horseback, the CYCLIST MUST turn out to the right and allow the overtaking road user to pass.

## Covered gold rules (24)

- PASS-GEN-03 ← C3
- PASS-PROC-05 ← C10
- PASS-PROC-07 ← C11
- PASS-NIGHT-01 ← C12
- PASS-LOC-01 ← C18, C19
- PASS-LOC-03 ← C14, C15
- PASS-LOC-05 ← C26
- PASS-LOC-06 ← C35
- PASS-LOC-07 ← C35
- PASS-MARK-01 ← C24
- PASS-MARK-02 ← C25
- PASS-SIGN-01 ← C22
- PASS-SIGN-03 ← C28, C29
- PASS-SIDE-01 ← C32, C33, C34, C50
- PASS-SIDE-02 ← C36
- PASS-SIDE-03 ← C50
- PASS-USER-01 ← C37
- PASS-USER-02 ← C41
- PASS-USER-12 ← C47
- PASS-USER-16 ← C51
- PASS-USER-18 ← C58
- PASS-USER-20 ← C59
- PASS-USER-24 ← C38
- PASS-BEING-02 ← C61

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| CYCLIST | CYCLIST |
| ROADWAY | (no gold equivalent) |
| BLIND SPOT | BLIND SPOT |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| CROSSWALK | CROSSWALK |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| SAFETY ISLAND | (no gold equivalent) |
| ECHELON FORMATION | (no gold equivalent) |
