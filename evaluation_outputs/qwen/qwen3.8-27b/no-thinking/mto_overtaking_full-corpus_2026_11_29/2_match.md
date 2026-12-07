# Semantic match: mto_overtaking_full-corpus_2026_11_29

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/mto_overtaking_full-corpus_2026_11_29.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Gold set | `gold_set/mto/overtaking/gold_set.json` (77 rules) |
| Scope notes | `gold_set/mto/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 17 covered, 10 partial, 50 missing |
| Extracted rules (25) | 23 match, 0 conflict, 1 duplicate, 0 out of scope, 1 extra |

## Partial gold rules (10)

- **PASS-PROC-01** (action; faithfulness): C3 requires only "left-turn signal AND check that the way is clear"; gold also requires checking "the mirrors and BLIND SPOT".
  - gold: WHEN about to change lanes to pass, the PASSER MUST use the left-turn signal, check the mirrors and BLIND SPOT and check that the way is clear ahead and behind.
  - C3 (PASS-PROC-01): WHEN preparing to PASS, the PASSER MUST use left-turn signal AND check that the way is clear ahead and behind before moving into the passing lane.
- **PASS-PROC-02** (strength; strength): C4 says "SHOULD watch for bicycles"; gold says "MUST watch for bicycles and small vehicles".
  - gold: WHEN preparing to pass a vehicle, the PASSER MUST watch for bicycles and small vehicles that may be hidden from view in front of the vehicle being passed, vehicles that may be turning left in front of the PASSER, and vehicles or pedestrians entering the road from another road or driveway.
  - C4 (PASS-PROC-02): WHEN preparing to PASS, the PASSER SHOULD watch for bicycles, small vehicles, turning vehicles, and entering traffic.
- **PASS-PROC-06** (strength; strength): C6 says "SHOULD NOT cut off a vehicle"; gold says "MUST NOT cut off the vehicle".
  - gold: WHEN moving back in front of the passed vehicle, the PASSER MUST NOT cut off the vehicle by suddenly moving in front of it.
  - C6 (PASS-PROC-04): WHEN returning to the original lane, the PASSER SHOULD NOT cut off a vehicle by suddenly moving in front of it.
- **PASS-LOC-03** (strength; strength): C11 says "SHOULD NOT attempt to pass"; gold says "MUST NOT attempt to pass".
  - gold: WHEN there is not enough clear distance ahead to pass in safety AND the view of oncoming traffic is obstructed AND the DRIVER is approaching the crest of a hill or is on a curve, the DRIVER MUST NOT attempt to pass.
  - C11 (PASS-LOC-03): WHEN approaching the crest of a hill OR on a curve where vision of oncoming traffic is obstructed AND there is not enough clear distance ahead to pass in safety, the PASSER SHOULD NOT attempt to pass.
- **PASS-SIDE-02** (strength; strength): C18 says "SHOULD NOT suddenly change lanes"; gold says "MUST wait ... and not suddenly change lanes".
  - gold: WHEN driving in the leftmost lane with a slower vehicle in front, the DRIVER MUST wait for the slower vehicle to move to the right and not suddenly change lanes to pass on the right.
  - C18 (PASS-SIDE-04): WHEN driving in the left-most lane with a slower vehicle in front, the PASSER SHOULD NOT suddenly change lanes and pass on the right.
- **PASS-USER-04** (strength; strength): C22 says "SHOULD pass by changing lanes"; gold says "MUST pass by changing lanes".
  - gold: WHEN a motorcycle, bicycle, limited-speed motorcycle or moped has pulled to the left or right side of its lane AND the DRIVER wants to pass it, the DRIVER MUST pass by changing lanes, not within the same lane.
  - C22 (PASS-USER-04): WHEN wanting to pass motorcycles, bicycles, limited-speed motorcycles or mopeds, the PASSER SHOULD pass by changing lanes.
- **PASS-BEING-01** (strength; strength): C23 says "SHOULD move to the right"; gold says "MUST move to the right and let it pass".
  - gold: WHEN faster traffic wants to pass, the DRIVER being passed MUST move to the right and let it pass in safety.
  - C23 (PASS-BEING-01): WHEN faster traffic wants to pass the DRIVER, the DRIVER SHOULD move to the right and let it pass in safety.
- **PASS-BEING-04** (strength; strength): C24 says "SHOULD pay attention ... move closer to the right"; gold says "MUST pay attention".
  - gold: WHEN on an undivided road AND the PASSER has pulled into the opposite lane, the DRIVER being passed MUST pay attention to oncoming traffic and move closer to the right side of the lane.
  - C24 (PASS-BEING-02): WHEN being passed on an undivided road where the passing driver has pulled into the opposite lane, the DRIVER SHOULD pay attention to oncoming traffic AND move closer to the right side of the lane AND be prepared to slow down.
- **PASS-BEING-05** (strength; strength): C24 says "SHOULD ... be prepared to slow down"; gold says "MUST be prepared to slow down".
  - gold: WHEN on an undivided road AND the PASSER has pulled into the opposite lane, the DRIVER being passed MUST be prepared to slow down to let the PASSER get in front more quickly.
  - C24 (PASS-BEING-02): WHEN being passed on an undivided road where the passing driver has pulled into the opposite lane, the DRIVER SHOULD pay attention to oncoming traffic AND move closer to the right side of the lane AND be prepared to slow down.
- **PASS-BEING-06** (strength; strength): C25 says "SHOULD move into the right-hand lane"; gold says "MUST move into the lane to the right".
  - gold: WHEN driving in the TRUCK PASSING LANE AND a truck wants to pass, the DRIVER MUST move into the lane to the right of the TRUCK PASSING LANE as soon as possible.
  - C25 (PASS-BEING-03): WHEN in the lane next to the far-left lane on high-speed roads with three or more lanes per direction AND a truck wants to pass, the DRIVER SHOULD move into the right-hand lane as soon as possible.

## Conflicting extracted rules (0)


## Missing gold rules (50)

- PASS-GEN-03: WHEN about to begin a PASS, the PASSER MUST be sure there is enough space and time to complete the PASS safely.
- PASS-GEN-04: WHEN driving on a road, the DRIVER MUST keep to the right of the road, or in the right-hand lane on a multi-lane road, UNLESS preparing to turn left OR passing another vehicle.
- PASS-GEN-05: WHEN driving on a multi-lane FREEWAY AND passing traffic moving slower than the speed limit, the DRIVER MUST use the far left lane, and not stay in that lane after passing, UNLESS the DRIVER is driving a truck on a road that has a TRUCK PASSING LANE.
- PASS-GEN-06: WHEN following another vehicle AND considering changing lanes to go around it, the DRIVER SHOULD consider staying behind it for a few seconds rather than going around it.
- PASS-GEN-07: WHEN on a road that has a TRUCK PASSING LANE, the DRIVER of a truck MUST use the TRUCK PASSING LANE for passing and not drive in the far left lane.
- PASS-NIGHT-01: WHEN using headlights AND less than 60 metres behind another vehicle, the DRIVER MUST use low-beam headlights, UNLESS the DRIVER has pulled out and is moving alongside the vehicle being passed.
- PASS-NIGHT-02: WHEN passing at night, the DRIVER SHOULD be very careful.
- PASS-NIGHT-04: WHEN passing at night AND moving alongside the vehicle being passed, the PASSER MUST switch on the high-beam headlights, UNLESS an oncoming vehicle is within 150 metres.
- PASS-LOC-04: WHEN a vehicle is stopped at a CROSSWALK, the DRIVER MUST NOT pass that vehicle.
- PASS-LOC-05: WHEN on a road with a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use the TWO-WAY LEFT-TURN LANE for passing.
- PASS-LOC-08: WHEN in or near an intersection, the DRIVER MUST NOT change lanes to pass.
- PASS-MARK-01: WHEN there is a SOLID LINE at the left of the DRIVER's lane, the DRIVER SHOULD NOT pass.
- PASS-MARK-02: WHEN there is a BROKEN LINE at the left of the DRIVER's lane AND the way is clear AND enough BROKEN LINE remains ahead to complete the PASS safely, the DRIVER MAY pass.
- PASS-SIGN-01: WHEN on a road posted with a do-not-pass sign, the DRIVER MUST NOT pass.
- PASS-SIGN-02: WHEN following a pilot vehicle or pace vehicle bearing a do-not-pass 'When Flashing' sign AND the sign is flashing, the DRIVER MUST NOT pass that vehicle.
- PASS-SIGN-03: WHEN on a two-lane section where a PASSING LANE is provided AND a keep-right-except-to-pass sign is posted, the DRIVER MUST keep to the right lane, UNLESS the DRIVER is passing.
- PASS-SIGN-04: WHEN in the right-hand lane of a PASSING LANE section AND a sign warns that the lane is ending, the DRIVER MUST merge safely with traffic in the left-hand lane.
- PASS-SIGN-05: WHEN a hazard marker sign is posted at a hazard close to the edge of the road, the DRIVER MAY pass the hazard on the side shown by the sign's downward lines.
- PASS-SIDE-04: WHEN driving through an intersection AND the DRIVER's lane is blocked by a vehicle turning left or a vehicle edging into the intersection from the right, the DRIVER MUST slow down or stop and not pull out to go around the vehicle.
- PASS-SIDE-05: WHEN passing another vehicle, the DRIVER SHOULD pass on the left of the vehicle being passed, UNLESS passing a STREETCAR AND not driving on a one-way road.
- PASS-USER-01: WHEN passing a CYCLIST, the DRIVER MUST keep at least 1 metre between the vehicle and the CYCLIST, where practical.
- PASS-USER-02: WHEN overtaking a CYCLIST, the DRIVER MUST NOT sound the horn unnecessarily.
- PASS-USER-03: WHEN overtaking a CYCLIST AND the DRIVER feels the horn must be used, the DRIVER MUST tap the horn quickly and lightly while still some distance away from the CYCLIST.
- PASS-USER-05: WHEN making a left turn behind a motorcycle, bicycle, limited-speed motorcycle or moped, the DRIVER MUST NOT pull up beside it to make the left turn at the same time.
- PASS-USER-06: WHEN the DRIVER has turned left behind a motorcycle, bicycle, limited-speed motorcycle or moped (the smaller vehicle) and is still behind it, the DRIVER MUST NOT pass the smaller vehicle, UNLESS the smaller vehicle has moved right.
- PASS-USER-07: WHEN passing a LARGE VEHICLE, the PASSER MUST NOT cut in closely in front of it.
- PASS-USER-08: WHEN passing a LARGE VEHICLE, the PASSER MUST allow more room in front of the LARGE VEHICLE than when passing a smaller vehicle, before returning to the original lane.
- PASS-USER-09: WHEN preparing to pass a LONG COMMERCIAL VEHICLE on the highway, the DRIVER SHOULD anticipate its extended length and limited speed.
- PASS-USER-10: WHEN behind farm machinery or another vehicle displaying a SLOW-MOVING VEHICLE SIGN, the DRIVER MUST NOT pass, UNLESS it is safe to do so.
- PASS-USER-11: WHEN behind a HORSE-DRAWN VEHICLE, the DRIVER MUST NOT pass, UNLESS it is safe to do so.
- PASS-USER-12: WHEN passing a HORSE-DRAWN VEHICLE, the PASSER MUST leave as much distance as possible between the PASSER's vehicle and the HORSE-DRAWN VEHICLE.
- PASS-USER-14: WHEN on a FREEWAY where several SNOW PLOWS are staggered across the road, the DRIVER MUST NOT try to pass between them.
- PASS-USER-15: WHEN passing parked vehicles, the DRIVER MUST watch carefully for people suddenly opening doors or for doors opened to load and unload.
- PASS-USER-18: WHEN approaching, in the DRIVER's direction of travel, an EMERGENCY VEHICLE stopped with its red, or red and blue, lights flashing OR a tow truck stopped with its amber lights flashing, the DRIVER MUST reduce speed, assessing the speed of the surrounding traffic and the condition of the roadway, and proceed with caution.
- PASS-USER-19: WHEN approaching, in the DRIVER's direction of travel, an EMERGENCY VEHICLE stopped with its red, or red and blue, lights flashing OR a tow truck stopped with its amber lights flashing, the DRIVER MUST brake early and gradually.
- PASS-USER-20: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching, in the DRIVER's direction of travel, either an EMERGENCY VEHICLE stopped with its red, or red and blue, lights flashing or a tow truck stopped with its amber lights flashing, the DRIVER MUST move into a lane away from the EMERGENCY VEHICLE or tow truck, well in advance, signalling and checking mirrors and BLIND SPOTS, UNLESS it is not safe to do so.
- PASS-USER-21: WHEN approaching workers or vehicles on the road that pose a hazard, such as roadside assistance vehicles, disabled vehicles, surveyors, road maintenance workers or utility workers, the DRIVER MUST slow down and pass with caution.
- PASS-USER-22: WHEN passing workers or vehicles on the road that pose a hazard, such as roadside assistance vehicles, disabled vehicles, surveyors, road maintenance workers or utility workers, AND it is safe to do so, the DRIVER MUST move over a lane to increase the space between the vehicle and the hazard.
- PASS-USER-23: WHEN an animal is on or near the road, the DRIVER MUST slow down and pass carefully.
- PASS-USER-24: WHEN passing a CYCLIST AND it is possible to change lanes, the DRIVER SHOULD change lanes to pass.
- PASS-USER-25: WHEN approaching a stopped SCHOOL BUS that has its overhead red lights flashing or its stop arm activated AND the DRIVER is coming from behind the bus or the road has no MEDIAN STRIP, the DRIVER MUST stop, at least 20 metres away when coming from behind the bus or at a safe distance for children to get off the bus and cross the road when approaching from the front, and not proceed until the bus moves or the red lights have stopped flashing and the stop arm has folded away.
- PASS-WX-01: WHEN driving in fog, the DRIVER MUST NOT pass other vehicles.
- PASS-WX-02: WHEN driving in fog, the DRIVER MUST NOT speed up to pass a vehicle moving slowly.
- PASS-WX-03: WHEN driving in blowing snow OR a whiteout, the DRIVER MUST NOT attempt to pass a vehicle moving slowly.
- PASS-BEING-03: WHEN another vehicle is passing or trying to pass the DRIVER's vehicle, the DRIVER MUST NOT drive so as to prevent the other vehicle from passing.
- PASS-BEING-07: WHEN travelling slower than other traffic AND the lane is too narrow to be shared safely, the CYCLIST or rider of a moped MAY use any part of the lane to discourage passing.
- PASS-TOW-01: WHEN about to pass another vehicle, the DRIVER towing a trailer MUST make sure there is enough time and room to complete the PASS.
- PASS-TOW-02: WHEN returning to the original lane after passing, the DRIVER towing a trailer MUST allow more room than when not towing before moving back and not cut back into the lane too soon.
- PASS-TOW-03: WHEN holding up a line of traffic, the DRIVER towing a trailer MUST signal, pull over and let the other vehicles pass.
- PASS-TOW-04: WHEN a large bus or truck passes the DRIVER AND its wind pushes the trailer to the side, the DRIVER towing a trailer MUST carefully steer the vehicle and trailer back into position and not brake.

## Duplicates (1)

- C14 (PASS-NIGHT-03): WHEN the entire front of the PASSED VEHICLE is visible in the rear view mirror, the PASSER MUST pull back into the right lane AND signal. — repeats C5's signal and wait-for-front-in-mirror return step

## Out of scope (0)

None.

## Extra (no gold equivalent) (1)

- C13 (PASS-NIGHT-02): WHEN moving alongside the PASSED VEHICLE at night, the PASSER MAY switch on high beams.

## Covered gold rules (17)

- PASS-GEN-01 ← C1
- PASS-GEN-02 ← C1
- PASS-PROC-03 ← C3
- PASS-PROC-04 ← C5
- PASS-PROC-05 ← C5
- PASS-PROC-07 ← C7
- PASS-NIGHT-03 ← C12
- PASS-LOC-01 ← C9
- PASS-LOC-02 ← C10
- PASS-LOC-06 ← C16
- PASS-LOC-07 ← C15
- PASS-SIDE-01 ← C17
- PASS-SIDE-03 ← C19
- PASS-USER-13 ← C2
- PASS-USER-16 ← C20
- PASS-USER-17 ← C21
- PASS-BEING-02 ← C8

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| PASSED VEHICLE | (no gold equivalent) |
