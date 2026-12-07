# Semantic match: mto_overtaking_no-handbook_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/mto_overtaking_no-handbook_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | mto · overtaking · no-handbook |
| Gold set | `gold_set/mto/overtaking/gold_set.json` (77 rules) |
| Scope notes | `gold_set/mto/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 16 covered, 12 partial, 49 missing |
| Extracted rules (37) | 27 match, 1 conflict, 0 duplicate, 0 out of scope, 9 extra |

## Partial gold rules (12)

- **PASS-GEN-01** (exception; conditions and exceptions): C1 allows passing when roadway is "safely free from approaching traffic"; gold requires being sure the pass is "without danger" generally.
  - gold: WHEN considering whether to overtake and pass another vehicle, the DRIVER MUST NOT begin the PASS, UNLESS the DRIVER is sure the PASS can be made without danger to the DRIVER or others.
  - C1 (PASS-GEN-01): WHEN intending to pass another vehicle going in the same direction, the DRIVER MUST NOT pass or attempt to pass, UNLESS the ROADWAY in front of and to the left of the vehicle to be passed is safely free from approaching traffic AND the ROADWAY to the left of the DRIVER is safely free from overtaking traffic.
- **PASS-GEN-04** (condition; conditions and exceptions): C36 applies only "when travelling at less than the normal speed"; gold applies whenever "driving on a road".
  - gold: WHEN driving on a road, the DRIVER MUST keep to the right of the road, or in the right-hand lane on a multi-lane road, UNLESS preparing to turn left OR passing another vehicle.
  - C36 (PASS-BEING-05): WHEN travelling at less than the normal speed of traffic at that time and place, the DRIVER MUST drive in the right-hand lane then available for traffic, or as close as practicable to the right-hand curb or edge of the roadway, where practicable.
- **PASS-LOC-02** (condition; conditions and exceptions): C9 adds "view is obstructed so as to create a potential hazard"; gold bans passing "within 30 metres of a bridge" unconditionally.
  - gold: WHEN within 30 metres of a bridge, viaduct or tunnel, the DRIVER MUST NOT pass to the left of the centreline.
  - C9 (PASS-LOC-01): WHEN on a ROADWAY with traffic in both directions AND approaching the crest of a grade OR on a curve OR within 30 metres of a bridge, viaduct or tunnel AND the DRIVER's view is obstructed so as to create a potential hazard, the DRIVER MUST NOT drive to the left of the centre of the ROADWAY, UNLESS the highway is one-way OR the highway is marked with more lanes for the DRIVER's direction than for the other direction.
- **PASS-LOC-03** (condition; conditions and exceptions): C9 omits gold's "not enough clear distance ahead" condition, applying whenever view is obstructed at crest or curve.
  - gold: WHEN there is not enough clear distance ahead to pass in safety AND the view of oncoming traffic is obstructed AND the DRIVER is approaching the crest of a hill or is on a curve, the DRIVER MUST NOT attempt to pass.
  - C9 (PASS-LOC-01): WHEN on a ROADWAY with traffic in both directions AND approaching the crest of a grade OR on a curve OR within 30 metres of a bridge, viaduct or tunnel AND the DRIVER's view is obstructed so as to create a potential hazard, the DRIVER MUST NOT drive to the left of the centre of the ROADWAY, UNLESS the highway is one-way OR the highway is marked with more lanes for the DRIVER's direction than for the other direction.
- **PASS-LOC-04** (condition; conditions and exceptions): C12 covers vehicles stopped "at a PEDESTRIAN CROSSOVER" only; gold covers vehicles stopped at any "CROSSWALK".
  - gold: WHEN a vehicle is stopped at a CROSSWALK, the DRIVER MUST NOT pass that vehicle.
  - C12 (PASS-LOC-04): WHEN another vehicle is stopped at a PEDESTRIAN CROSSOVER, the DRIVER MUST NOT overtake and pass the stopped vehicle.
- **PASS-SIDE-01** (condition; conditions and exceptions): C18 omits gold's "overtaking a STREETCAR" as a condition permitting right passing and adds "can be made in safety".
  - gold: WHEN on a multi-lane road OR on a one-way road OR overtaking a STREETCAR OR overtaking a left-turning vehicle, the DRIVER MAY pass on the right.
  - C18 (PASS-SIDE-01): WHEN the movement can be made in safety AND the vehicle being passed is making or signalling a left turn OR the highway has unobstructed pavement wide enough for two or more lanes moving in the DRIVER's direction OR the highway is one-way, the DRIVER of a motor vehicle MAY ONLY overtake and pass to the right of a vehicle or STREETCAR.
- **PASS-USER-07** (action; faithfulness): C29 requires waiting until "whole front ... is visible"; gold says "MUST NOT cut in closely in front" of the large vehicle.
  - gold: WHEN passing a LARGE VEHICLE, the PASSER MUST NOT cut in closely in front of it.
  - C29 (PASS-USER-10): WHEN returning to the lane in front of a LARGE VEHICLE that has been passed, the PASSER MUST NOT move back in until the whole front of the LARGE VEHICLE is visible in the inside rear-view mirror, or slow down after moving in front of it.
- **PASS-USER-10** (strength; strength): C31 says "SHOULD ... pass only when it is safe"; gold says "MUST NOT pass, UNLESS it is safe".
  - gold: WHEN behind farm machinery or another vehicle displaying a SLOW-MOVING VEHICLE SIGN, the DRIVER MUST NOT pass, UNLESS it is safe to do so.
  - C31 (PASS-USER-12): WHEN coming up behind a SLOW-MOVING VEHICLE, the DRIVER SHOULD slow down, keep well back, and pass only when it is safe.
- **PASS-USER-17** (strength; strength): C25 says "MAY pass at a reasonable speed"; gold says "MUST pass at a reasonable speed and be prepared".
  - gold: WHEN passing a safety island or area set aside for STREETCAR passengers at a STREETCAR stop, the DRIVER MUST pass at a reasonable speed and be prepared for pedestrians to make sudden or unexpected moves.
  - C25 (PASS-USER-06): WHEN overtaking a stopped STREETCAR AND there is a SAFETY ISLAND at the stop, the DRIVER MAY pass at a reasonable speed while watching for pedestrians.
- **PASS-USER-20** (action; faithfulness): C28 omits gold's "well in advance, signalling and checking mirrors and BLIND SPOTS" when moving over.
  - gold: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching, in the DRIVER's direction of travel, either an EMERGENCY VEHICLE stopped with its red, or red and blue, lights flashing or a tow truck stopped with its amber lights flashing, the DRIVER MUST move into a lane away from the EMERGENCY VEHICLE or tow truck, well in advance, signalling and checking mirrors and BLIND SPOTS, UNLESS it is not safe to do so.
  - C28 (PASS-USER-09): WHEN approaching a stopped EMERGENCY VEHICLE with its lights flashing in the same direction of travel AND the highway has two or more lanes in that direction, the DRIVER MUST move into a lane away from the EMERGENCY VEHICLE if it can be done safely.
- **PASS-USER-24** (condition; conditions and exceptions): C21 applies when "the lane is too narrow to share"; gold applies whenever "it is possible to change lanes".
  - gold: WHEN passing a CYCLIST AND it is possible to change lanes, the DRIVER SHOULD change lanes to pass.
  - C21 (PASS-USER-02): WHEN passing a CYCLIST AND the lane is too narrow to share, the DRIVER SHOULD change lanes to pass.
- **PASS-USER-25** (condition; conditions and exceptions): C22/C23 trigger only on "overhead red signal-lights flashing"; gold also on "stop arm activated" and release when arm folds.
  - gold: WHEN approaching a stopped SCHOOL BUS that has its overhead red lights flashing or its stop arm activated AND the DRIVER is coming from behind the bus or the road has no MEDIAN STRIP, the DRIVER MUST stop, at least 20 metres away when coming from behind the bus or at a safe distance for children to get off the bus and cross the road when approaching from the front, and not proceed until the bus moves or the red lights have stopped flashing and the stop arm has folded away.
  - C22 (PASS-USER-03): WHEN approaching from behind a stopped SCHOOL BUS with its overhead red signal-lights flashing, the DRIVER MUST stop at least 20 metres before reaching the bus and not proceed until the bus moves or the lights stop flashing.
  - C23 (PASS-USER-04): WHEN approaching from the front a stopped SCHOOL BUS with its overhead red signal-lights flashing, the DRIVER MUST stop before reaching the bus and not proceed until the bus moves or the lights stop flashing, UNLESS the highway is divided by a median strip.

## Conflicting extracted rules (1)

- **C19 (PASS-SIDE-02): WHEN passing a vehicle on the right, the PASSER MUST NOT drive off the ROADWAY or onto the SHOULDER, paved or not, to make the PASS.** (action; faithfulness): C19 says "MUST NOT drive ... onto the SHOULDER, paved or not" passing right; gold allows paved right shoulder to pass a left-turning vehicle.
  - gold PASS-LOC-07: WHEN passing a vehicle that is turning left AND the right shoulder is paved, the DRIVER MAY ONLY use the right shoulder to pass that vehicle.

## Missing gold rules (49)

- PASS-GEN-02: WHEN the DRIVER is in doubt about whether a PASS can be made safely, the DRIVER MUST NOT pass.
- PASS-GEN-03: WHEN about to begin a PASS, the PASSER MUST be sure there is enough space and time to complete the PASS safely.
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
- PASS-LOC-06: WHEN passing another vehicle, the DRIVER MUST NOT pass on the left shoulder, paved or not.
- PASS-LOC-07: WHEN passing a vehicle that is turning left AND the right shoulder is paved, the DRIVER MAY ONLY use the right shoulder to pass that vehicle.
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

## Extra (no gold equivalent) (9)

- C2 (PASS-GEN-02): WHEN overtaking another vehicle or a person on horseback, the PASSER MUST turn out to the left as far as necessary to avoid a collision with the vehicle or person being overtaken.
- C3 (PASS-GEN-03): WHEN making a PASS, the PASSER MUST NOT exceed the speed limit.
- C8 (PASS-PROC-05): WHEN the PASS is complete, the PASSER MUST cancel the turn signal.
- C10 (PASS-LOC-02): WHEN on a ROADWAY with traffic in both directions AND within 30 metres of a LEVEL RAILWAY CROSSING, the DRIVER MUST NOT drive to the left of the centre of the ROADWAY, UNLESS the highway is one-way OR the highway is marked with more lanes for the DRIVER's direction than for the other direction.
- C14 (PASS-LOC-06): WHEN passing a NO PASSING ZONE SIGN, the DRIVER SHOULD NOT pass other vehicles in the no-passing zone that follows.
- C17 (PASS-MARK-03): WHEN there are double SOLID LINEs between the lanes, the DRIVER MUST NOT pass.
- C33 (PASS-BEING-02): WHEN being overtaken, the DRIVER MAY keep up to one-half of the ROADWAY, without leaving more than one-half free for the PASSER.
- C35 (PASS-BEING-04): WHEN being overtaken by a vehicle or person on horseback travelling at a greater speed, the CYCLIST MUST turn out to the right and allow the vehicle or person to pass.
- C37 (PASS-BEING-06): WHEN being passed by a LARGE VEHICLE, the DRIVER SHOULD keep to the right and slow down slightly.

## Covered gold rules (16)

- PASS-PROC-01 ← C4, C5
- PASS-PROC-03 ← C5
- PASS-PROC-04 ← C6
- PASS-PROC-05 ← C7
- PASS-LOC-01 ← C11
- PASS-MARK-01 ← C15
- PASS-MARK-02 ← C16
- PASS-SIGN-01 ← C13
- PASS-SIDE-03 ← C26
- PASS-USER-01 ← C20
- PASS-USER-13 ← C30
- PASS-USER-14 ← C30
- PASS-USER-16 ← C24
- PASS-USER-18 ← C27
- PASS-BEING-01 ← C32
- PASS-BEING-02 ← C34

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| ROADWAY | (no gold equivalent) |
| SHOULDER | (no gold equivalent) |
| BROKEN LINE | BROKEN LINE |
| SOLID LINE | SOLID LINE |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| LEVEL RAILWAY CROSSING | (no gold equivalent) |
| SCHOOL BUS | SCHOOL BUS |
| STREETCAR | STREETCAR |
| SAFETY ISLAND | (no gold equivalent) |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
| DO NOT PASS SIGN | (no gold equivalent) |
| NO PASSING ZONE SIGN | (no gold equivalent) |
| LARGE VEHICLE | LARGE VEHICLE |
| SLOW-MOVING VEHICLE | (no gold equivalent) |
