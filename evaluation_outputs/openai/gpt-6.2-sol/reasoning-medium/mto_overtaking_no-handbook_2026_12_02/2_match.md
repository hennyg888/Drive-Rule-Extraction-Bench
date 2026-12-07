# Semantic match: mto_overtaking_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/mto_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | mto · overtaking · no-handbook |
| Gold set | `gold_set/mto/overtaking/gold_set.json` (77 rules) |
| Scope notes | `gold_set/mto/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 21 covered, 8 partial, 48 missing |
| Extracted rules (37) | 27 match, 0 conflict, 1 duplicate, 0 out of scope, 9 extra |

## Partial gold rules (8)

- **PASS-GEN-03** (condition; conditions and exceptions): C2 applies only when the pass requires driving "left of the centre"; gold applies to every PASS: "enough space and time to complete".
  - gold: WHEN about to begin a PASS, the PASSER MUST be sure there is enough space and time to complete the PASS safely.
  - C2 (PASS-GEN-02): WHEN overtaking another vehicle would require driving to the left of the centre of the ROADWAY, the DRIVER MUST NOT drive left of centre unless the ROADWAY is clear of oncoming traffic for a sufficient distance to complete the pass safely.
- **PASS-LOC-02** (condition; conditions and exceptions): C11 adds "AND the driver's view is obstructed"; gold bans passing left of centre within 30 metres of a bridge without that condition.
  - gold: WHEN within 30 metres of a bridge, viaduct or tunnel, the DRIVER MUST NOT pass to the left of the centreline.
  - C11 (PASS-LOC-03): WHEN approaching within 30 metres of a bridge, viaduct or tunnel on a two-way ROADWAY AND the driver's view is obstructed, the DRIVER MUST NOT drive left of the centre of the ROADWAY to pass.
- **PASS-LOC-04** (condition; scope): C13 covers only a vehicle "stopped at a PEDESTRIAN CROSSOVER"; gold covers any vehicle "stopped at a CROSSWALK".
  - gold: WHEN a vehicle is stopped at a CROSSWALK, the DRIVER MUST NOT pass that vehicle.
  - C13 (PASS-LOC-05): WHEN approaching from behind a vehicle stopped at a PEDESTRIAN CROSSOVER, the DRIVER MUST NOT overtake the stopped vehicle.
- **PASS-SIDE-01** (condition; conditions and exceptions): C19 omits gold's "OR overtaking a STREETCAR" from the situations where passing on the right is allowed.
  - gold: WHEN on a multi-lane road OR on a one-way road OR overtaking a STREETCAR OR overtaking a left-turning vehicle, the DRIVER MAY pass on the right.
  - C19 (PASS-SIDE-01): WHEN the vehicle being overtaken is making or about to make a left turn OR the highway has unobstructed pavement wide enough for two or more lines of vehicles in each direction OR the highway is designated for one-way traffic, the DRIVER MAY ONLY overtake and pass on the right when the movement can be made safely.
- **PASS-USER-13** (strength; strength): C33 says "SHOULD NOT pass the snow plow"; gold says "MUST NOT pass it under any conditions".
  - gold: WHEN behind a moving SNOW PLOW, the DRIVER MUST NOT pass it under any conditions.
  - C33 (PASS-USER-13): WHEN following a snow plow that is clearing the road, the DRIVER SHOULD NOT pass the snow plow.
- **PASS-USER-14** (exception; conditions and exceptions): C32 adds "UNLESS the entire lane used to pass is clear"; gold says "MUST NOT try to pass between them" without exception.
  - gold: WHEN on a FREEWAY where several SNOW PLOWS are staggered across the road, the DRIVER MUST NOT try to pass between them.
  - C32 (PASS-USER-12): WHEN approaching snow plows working in ECHELON FORMATION from behind on a multi-lane highway with a posted speed limit of 80 kilometres per hour or more, the DRIVER of a motor vehicle MUST NOT overtake a snow plow in the formation, UNLESS the entire lane used to pass is clear of every part of the snow plow and its equipment.
- **PASS-USER-17** (strength; strength): C29 says "MAY pass the streetcar with caution and at a reasonable speed"; gold says "MUST pass at a reasonable speed".
  - gold: WHEN passing a safety island or area set aside for STREETCAR passengers at a STREETCAR stop, the DRIVER MUST pass at a reasonable speed and be prepared for pedestrians to make sudden or unexpected moves.
  - C29 (PASS-USER-09): WHEN a streetcar is stopped to take on or discharge passengers AND a SAFETY ZONE is provided AND the pass is otherwise lawful, the DRIVER MAY pass the streetcar with caution and at a reasonable speed.
- **PASS-USER-25** (condition; conditions and exceptions): C25 covers only "approaching ... from behind"; gold also requires stopping when approaching from the front on roads without a MEDIAN STRIP.
  - gold: WHEN approaching a stopped SCHOOL BUS that has its overhead red lights flashing or its stop arm activated AND the DRIVER is coming from behind the bus or the road has no MEDIAN STRIP, the DRIVER MUST stop, at least 20 metres away when coming from behind the bus or at a safe distance for children to get off the bus and cross the road when approaching from the front, and not proceed until the bus moves or the red lights have stopped flashing and the stop arm has folded away.
  - C25 (PASS-USER-05): WHEN approaching a stopped SCHOOL BUS from behind AND the bus is displaying flashing overhead red lights or an actuated stop arm, the DRIVER MUST stop at least 20 metres behind the bus and remain stopped until the bus moves or its red lights stop flashing and its stop arm is no longer actuated.

## Conflicting extracted rules (0)


## Missing gold rules (48)

- PASS-GEN-02: WHEN the DRIVER is in doubt about whether a PASS can be made safely, the DRIVER MUST NOT pass.
- PASS-GEN-04: WHEN driving on a road, the DRIVER MUST keep to the right of the road, or in the right-hand lane on a multi-lane road, UNLESS preparing to turn left OR passing another vehicle.
- PASS-GEN-05: WHEN driving on a multi-lane FREEWAY AND passing traffic moving slower than the speed limit, the DRIVER MUST use the far left lane, and not stay in that lane after passing, UNLESS the DRIVER is driving a truck on a road that has a TRUCK PASSING LANE.
- PASS-GEN-06: WHEN following another vehicle AND considering changing lanes to go around it, the DRIVER SHOULD consider staying behind it for a few seconds rather than going around it.
- PASS-GEN-07: WHEN on a road that has a TRUCK PASSING LANE, the DRIVER of a truck MUST use the TRUCK PASSING LANE for passing and not drive in the far left lane.
- PASS-PROC-02: WHEN preparing to pass a vehicle, the PASSER MUST watch for bicycles and small vehicles that may be hidden from view in front of the vehicle being passed, vehicles that may be turning left in front of the PASSER, and vehicles or pedestrians entering the road from another road or driveway.
- PASS-PROC-06: WHEN moving back in front of the passed vehicle, the PASSER MUST NOT cut off the vehicle by suddenly moving in front of it.
- PASS-PROC-07: WHEN the vehicle being passed speeds up, the PASSER MUST go back to the original lane and not race it.
- PASS-NIGHT-01: WHEN using headlights AND less than 60 metres behind another vehicle, the DRIVER MUST use low-beam headlights, UNLESS the DRIVER has pulled out and is moving alongside the vehicle being passed.
- PASS-NIGHT-02: WHEN passing at night, the DRIVER SHOULD be very careful.
- PASS-NIGHT-03: WHEN passing at night AND approaching the vehicle to be passed from behind, the PASSER MUST switch the headlights to low beams.
- PASS-NIGHT-04: WHEN passing at night AND moving alongside the vehicle being passed, the PASSER MUST switch on the high-beam headlights, UNLESS an oncoming vehicle is within 150 metres.
- PASS-LOC-05: WHEN on a road with a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use the TWO-WAY LEFT-TURN LANE for passing.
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
- PASS-USER-04: WHEN a motorcycle, bicycle, limited-speed motorcycle or moped has pulled to the left or right side of its lane AND the DRIVER wants to pass it, the DRIVER MUST pass by changing lanes, not within the same lane.
- PASS-USER-05: WHEN making a left turn behind a motorcycle, bicycle, limited-speed motorcycle or moped, the DRIVER MUST NOT pull up beside it to make the left turn at the same time.
- PASS-USER-06: WHEN the DRIVER has turned left behind a motorcycle, bicycle, limited-speed motorcycle or moped (the smaller vehicle) and is still behind it, the DRIVER MUST NOT pass the smaller vehicle, UNLESS the smaller vehicle has moved right.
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

## Duplicates (1)

- C6 (PASS-PROC-03): WHEN moving from one lane to another to begin or finish a pass AND the operation of another vehicle may be affected, the DRIVER MUST give the appropriate signal before moving. — narrower restatement of C7's signalling duty

## Out of scope (0)

None.

## Extra (no gold equivalent) (9)

- C1 (PASS-GEN-01): WHEN overtaking another vehicle travelling in the same direction, the DRIVER MUST turn out to the left far enough to avoid a collision with the vehicle being overtaken, UNLESS passing on the right is permitted.
- C3 (PASS-GEN-03): WHEN overtaking another vehicle, the DRIVER MUST NOT exceed the applicable speed limit.
- C10 (PASS-LOC-02): WHEN approaching within 30 metres of a level railway crossing on a two-way ROADWAY, the DRIVER MUST NOT drive left of the centre of the ROADWAY to pass.
- C17 (PASS-MARK-04): WHEN using the centre lane of a two-way ROADWAY divided into three marked lanes to overtake another vehicle, the DRIVER MUST NOT use that lane for the pass, UNLESS the ROADWAY is clearly visible and the centre lane is clear of traffic within a safe distance OR signs allocate the centre lane exclusively to traffic travelling in the driver's direction.
- C18 (PASS-MARK-05): WHEN a high-occupancy vehicle lane is separated from the adjacent lane by a marked buffer zone, the DRIVER MUST NOT cross the buffer zone to enter or leave the high-occupancy vehicle lane while passing.
- C23 (PASS-USER-03): WHEN approaching a CYCLIST from behind AND there is not enough room to pass safely, the DRIVER of a motor vehicle MUST slow down and remain behind the CYCLIST until a safe pass is possible.
- C24 (PASS-USER-04): WHEN approaching a SCHOOL BUS from behind AND its overhead amber lights are flashing, the DRIVER MUST slow down and prepare to stop.
- C26 (PASS-USER-06): WHEN approaching from behind in the lane adjacent to a BUS BAY AND a bus displaying a YIELD-TO-BUS SIGN signals that it is leaving the BUS BAY to enter that lane, the DRIVER MUST yield the right of way to the bus.
- C34 (PASS-USER-14): WHEN passing a large truck or bus, the DRIVER SHOULD NOT linger alongside it in an area where its driver cannot see the passing vehicle.

## Covered gold rules (21)

- PASS-GEN-01 ← C5
- PASS-PROC-01 ← C4, C7, C5
- PASS-PROC-03 ← C7
- PASS-PROC-04 ← C7
- PASS-PROC-05 ← C8
- PASS-LOC-01 ← C12
- PASS-LOC-03 ← C9
- PASS-LOC-06 ← C20
- PASS-LOC-07 ← C20
- PASS-MARK-01 ← C15
- PASS-MARK-02 ← C16
- PASS-SIGN-01 ← C14
- PASS-SIDE-03 ← C27
- PASS-USER-01 ← C21
- PASS-USER-07 ← C35
- PASS-USER-16 ← C28
- PASS-USER-18 ← C30
- PASS-USER-20 ← C31
- PASS-USER-24 ← C22
- PASS-BEING-01 ← C36
- PASS-BEING-02 ← C37

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| ROADWAY | (no gold equivalent) |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| CYCLIST | CYCLIST |
| SAFETY ZONE | (no gold equivalent) |
| SCHOOL BUS | SCHOOL BUS |
| BUS BAY | (no gold equivalent) |
| YIELD-TO-BUS SIGN | (no gold equivalent) |
| DO NOT PASS SIGN | (no gold equivalent) |
| ECHELON FORMATION | (no gold equivalent) |
