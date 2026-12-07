# Semantic match: mto_overtaking_no-images_2026_12_04

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/mto_overtaking_no-images_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | mto · overtaking · no-images |
| Gold set | `gold_set/mto/overtaking/gold_set.json` (77 rules) |
| Scope notes | `gold_set/mto/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 40 covered, 9 partial, 28 missing |
| Extracted rules (59) | 55 match, 0 conflict, 2 duplicate, 1 out of scope, 1 extra |

## Partial gold rules (9)

- **PASS-GEN-05** (exception; conditions and exceptions): C29/C30 lack the exception; gold adds "UNLESS the DRIVER is driving a truck on a road that has a TRUCK PASSING LANE".
  - gold: WHEN driving on a multi-lane FREEWAY AND passing traffic moving slower than the speed limit, the DRIVER MUST use the far left lane, and not stay in that lane after passing, UNLESS the DRIVER is driving a truck on a road that has a TRUCK PASSING LANE.
  - C29 (PASS-FREW-01): WHEN the DRIVER is on a multi-lane FREWAY AND is passing traffic moving slower than the speed limit, the DRIVER MUST use the far left lane to pass.
  - C30 (PASS-FREW-02): WHEN the DRIVER is on a multi-lane FREWAY, the DRIVER MUST NOT stay in the far left lane.
- **PASS-PROC-01** (action; faithfulness): C4 says "use the left turn signal... check that the way is clear" but omits gold's "check the mirrors and BLIND SPOT".
  - gold: WHEN about to change lanes to pass, the PASSER MUST use the left-turn signal, check the mirrors and BLIND SPOT and check that the way is clear ahead and behind.
  - C4 (PASS-PROC-01): WHEN the DRIVER wants to pass a vehicle, the DRIVER MUST use the left turn signal to show the intention to pass and check that the way is clear ahead and behind before moving into the passing lane.
- **PASS-PROC-06** (strength; strength): C7 says "SHOULD NOT cut off a vehicle"; gold says "MUST NOT cut off the vehicle".
  - gold: WHEN moving back in front of the passed vehicle, the PASSER MUST NOT cut off the vehicle by suddenly moving in front of it.
  - C7 (PASS-PROC-04): WHEN the DRIVER is returning to the original lane after passing, the DRIVER SHOULD NOT cut off a vehicle by suddenly moving in front of it.
- **PASS-NIGHT-04** (exception; conditions and exceptions): C16 says "switch on the high beams" with no exception; gold adds "UNLESS an oncoming vehicle is within 150 metres".
  - gold: WHEN passing at night AND moving alongside the vehicle being passed, the PASSER MUST switch on the high-beam headlights, UNLESS an oncoming vehicle is within 150 metres.
  - C16 (PASS-NIGHT-02): WHEN the DRIVER is passing at night, the DRIVER MUST signal, check the mirrors and the blind spot, pull out to pass, and switch on the high beams as the vehicle moves alongside the vehicle being passed.
- **PASS-SIGN-03** (strength; strength): C27 says slower vehicles "MAY move into the right-hand lane"; gold says "MUST keep to the right lane".
  - gold: WHEN on a two-lane section where a PASSING LANE is provided AND a keep-right-except-to-pass sign is posted, the DRIVER MUST keep to the right lane, UNLESS the DRIVER is passing.
  - C27 (PASS-LANE-02): WHEN the road has a PASSING OR CLIMBING LANE, the DRIVER of a slower vehicle MAY move into the right-hand lane so that faster vehicles can pass in the left lane.
  - C26 (PASS-LANE-01): WHEN the road has a PASSING OR CLIMBING LANE, the DRIVER of a faster vehicle MAY pass a slower vehicle safely in the left-hand lane.
- **PASS-SIGN-04** (strength; strength): C28 says "MAY begin to merge safely"; gold says "MUST merge safely with traffic in the left-hand lane".
  - gold: WHEN in the right-hand lane of a PASSING LANE section AND a sign warns that the lane is ending, the DRIVER MUST merge safely with traffic in the left-hand lane.
  - C28 (PASS-LANE-03): WHEN a sign warns that the PASSING OR CLIMBING LANE is ending AND the DRIVER is in the right-hand lane, the DRIVER MAY begin to merge safely with the traffic in the left-hand lane.
- **PASS-SIDE-01** (strength; strength): C21 says "MAY ONLY pass on the right", forbidding it elsewhere; gold says "MAY pass on the right".
  - gold: WHEN on a multi-lane road OR on a one-way road OR overtaking a STREETCAR OR overtaking a left-turning vehicle, the DRIVER MAY pass on the right.
  - C21 (PASS-SIDE-03): WHEN the road is a multi-lane road OR a one-way road OR the vehicle being passed is a streetcar OR a left-turning vehicle, the DRIVER MAY ONLY pass on the right.
- **PASS-USER-10** (condition; conditions and exceptions): C36 applies only to "farm machinery displaying a SLOW-MOVING VEHICLE SIGN"; gold covers "farm machinery or another vehicle displaying" it.
  - gold: WHEN behind farm machinery or another vehicle displaying a SLOW-MOVING VEHICLE SIGN, the DRIVER MUST NOT pass, UNLESS it is safe to do so.
  - C36 (PASS-USER-05): WHEN the DRIVER sees farm machinery displaying a SLOW-MOVING VEHICLE SIGN, the DRIVER MUST NOT pass the farm machinery until it is safe to do so.
- **PASS-USER-12** (strength; strength): C38 says "SHOULD give as much distance"; gold says "MUST leave as much distance as possible".
  - gold: WHEN passing a HORSE-DRAWN VEHICLE, the PASSER MUST leave as much distance as possible between the PASSER's vehicle and the HORSE-DRAWN VEHICLE.
  - C38 (PASS-USER-07): WHEN passing a horse-drawn vehicle, the DRIVER SHOULD give as much distance between the vehicle and the horse-drawn vehicle as possible.

## Conflicting extracted rules (0)


## Missing gold rules (28)

- PASS-GEN-04: WHEN driving on a road, the DRIVER MUST keep to the right of the road, or in the right-hand lane on a multi-lane road, UNLESS preparing to turn left OR passing another vehicle.
- PASS-GEN-06: WHEN following another vehicle AND considering changing lanes to go around it, the DRIVER SHOULD consider staying behind it for a few seconds rather than going around it.
- PASS-NIGHT-01: WHEN using headlights AND less than 60 metres behind another vehicle, the DRIVER MUST use low-beam headlights, UNLESS the DRIVER has pulled out and is moving alongside the vehicle being passed.
- PASS-NIGHT-02: WHEN passing at night, the DRIVER SHOULD be very careful.
- PASS-LOC-04: WHEN a vehicle is stopped at a CROSSWALK, the DRIVER MUST NOT pass that vehicle.
- PASS-LOC-05: WHEN on a road with a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use the TWO-WAY LEFT-TURN LANE for passing.
- PASS-LOC-08: WHEN in or near an intersection, the DRIVER MUST NOT change lanes to pass.
- PASS-SIGN-01: WHEN on a road posted with a do-not-pass sign, the DRIVER MUST NOT pass.
- PASS-SIGN-02: WHEN following a pilot vehicle or pace vehicle bearing a do-not-pass 'When Flashing' sign AND the sign is flashing, the DRIVER MUST NOT pass that vehicle.
- PASS-SIGN-05: WHEN a hazard marker sign is posted at a hazard close to the edge of the road, the DRIVER MAY pass the hazard on the side shown by the sign's downward lines.
- PASS-SIDE-04: WHEN driving through an intersection AND the DRIVER's lane is blocked by a vehicle turning left or a vehicle edging into the intersection from the right, the DRIVER MUST slow down or stop and not pull out to go around the vehicle.
- PASS-SIDE-05: WHEN passing another vehicle, the DRIVER SHOULD pass on the left of the vehicle being passed, UNLESS passing a STREETCAR AND not driving on a one-way road.
- PASS-USER-02: WHEN overtaking a CYCLIST, the DRIVER MUST NOT sound the horn unnecessarily.
- PASS-USER-03: WHEN overtaking a CYCLIST AND the DRIVER feels the horn must be used, the DRIVER MUST tap the horn quickly and lightly while still some distance away from the CYCLIST.
- PASS-USER-09: WHEN preparing to pass a LONG COMMERCIAL VEHICLE on the highway, the DRIVER SHOULD anticipate its extended length and limited speed.
- PASS-USER-16: WHEN at a STREETCAR stop where passengers are getting off or on, the DRIVER MUST stay at least 2 metres behind the rear doors of the STREETCAR, UNLESS an area has been set aside for STREETCAR passengers at the stop.
- PASS-USER-18: WHEN approaching, in the DRIVER's direction of travel, an EMERGENCY VEHICLE stopped with its red, or red and blue, lights flashing OR a tow truck stopped with its amber lights flashing, the DRIVER MUST reduce speed, assessing the speed of the surrounding traffic and the condition of the roadway, and proceed with caution.
- PASS-USER-19: WHEN approaching, in the DRIVER's direction of travel, an EMERGENCY VEHICLE stopped with its red, or red and blue, lights flashing OR a tow truck stopped with its amber lights flashing, the DRIVER MUST brake early and gradually.
- PASS-USER-20: WHEN the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching, in the DRIVER's direction of travel, either an EMERGENCY VEHICLE stopped with its red, or red and blue, lights flashing or a tow truck stopped with its amber lights flashing, the DRIVER MUST move into a lane away from the EMERGENCY VEHICLE or tow truck, well in advance, signalling and checking mirrors and BLIND SPOTS, UNLESS it is not safe to do so.
- PASS-USER-21: WHEN approaching workers or vehicles on the road that pose a hazard, such as roadside assistance vehicles, disabled vehicles, surveyors, road maintenance workers or utility workers, the DRIVER MUST slow down and pass with caution.
- PASS-USER-22: WHEN passing workers or vehicles on the road that pose a hazard, such as roadside assistance vehicles, disabled vehicles, surveyors, road maintenance workers or utility workers, AND it is safe to do so, the DRIVER MUST move over a lane to increase the space between the vehicle and the hazard.
- PASS-USER-23: WHEN an animal is on or near the road, the DRIVER MUST slow down and pass carefully.
- PASS-USER-25: WHEN approaching a stopped SCHOOL BUS that has its overhead red lights flashing or its stop arm activated AND the DRIVER is coming from behind the bus or the road has no MEDIAN STRIP, the DRIVER MUST stop, at least 20 metres away when coming from behind the bus or at a safe distance for children to get off the bus and cross the road when approaching from the front, and not proceed until the bus moves or the red lights have stopped flashing and the stop arm has folded away.
- PASS-WX-01: WHEN driving in fog, the DRIVER MUST NOT pass other vehicles.
- PASS-WX-02: WHEN driving in fog, the DRIVER MUST NOT speed up to pass a vehicle moving slowly.
- PASS-WX-03: WHEN driving in blowing snow OR a whiteout, the DRIVER MUST NOT attempt to pass a vehicle moving slowly.
- PASS-BEING-03: WHEN another vehicle is passing or trying to pass the DRIVER's vehicle, the DRIVER MUST NOT drive so as to prevent the other vehicle from passing.
- PASS-BEING-07: WHEN travelling slower than other traffic AND the lane is too narrow to be shared safely, the CYCLIST or rider of a moped MAY use any part of the lane to discourage passing.

## Duplicates (2)

- C17 (PASS-NIGHT-03): WHEN the DRIVER has passed a vehicle at night AND the entire front of the vehicle being passed is visible in the rear-view mirror, the DRIVER MAY pull back into the right lane. — repeats C6's return-when-front-visible rule for night passing
- C18 (PASS-NIGHT-04): WHEN the DRIVER pulls back into the right lane after passing at night, the DRIVER MUST signal. — repeats C6's signal-before-returning rule for night passing

## Out of scope (1)

- C31 (PASS-FREW-03): WHEN the DRIVER is driving along a FREWAY, the DRIVER SHOULD drive in the right-hand lane when possible, leaving the other lanes clear for passing. — general lane-use advice (drive in right-hand lane when possible), out of scope per notes

## Extra (no gold equivalent) (1)

- C59 (PASS-TOW-07): WHEN a large bus or truck passes a vehicle towing a trailer AND the wind from the passing vehicle pushes the trailer to the side, the DRIVER of a vehicle towing a trailer MAY increase speed slightly.

## Covered gold rules (40)

- PASS-GEN-01 ← C2
- PASS-GEN-02 ← C3
- PASS-GEN-03 ← C1
- PASS-GEN-07 ← C51, C52
- PASS-PROC-02 ← C5
- PASS-PROC-03 ← C4
- PASS-PROC-04 ← C6
- PASS-PROC-05 ← C6
- PASS-PROC-07 ← C8, C9
- PASS-NIGHT-03 ← C15
- PASS-LOC-01 ← C10
- PASS-LOC-02 ← C11
- PASS-LOC-03 ← C12
- PASS-LOC-06 ← C20
- PASS-LOC-07 ← C19
- PASS-MARK-01 ← C13
- PASS-MARK-02 ← C14
- PASS-SIDE-02 ← C22, C23
- PASS-SIDE-03 ← C24
- PASS-USER-01 ← C32
- PASS-USER-04 ← C43, C44
- PASS-USER-05 ← C39
- PASS-USER-06 ← C40
- PASS-USER-07 ← C34
- PASS-USER-08 ← C35
- PASS-USER-11 ← C37
- PASS-USER-13 ← C41
- PASS-USER-14 ← C45
- PASS-USER-15 ← C42
- PASS-USER-17 ← C25
- PASS-USER-24 ← C33
- PASS-BEING-01 ← C47
- PASS-BEING-02 ← C46
- PASS-BEING-04 ← C48
- PASS-BEING-05 ← C49
- PASS-BEING-06 ← C50
- PASS-TOW-01 ← C53
- PASS-TOW-02 ← C54, C55
- PASS-TOW-03 ← C56
- PASS-TOW-04 ← C57, C58

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| SOLID LINE | SOLID LINE |
| BROKEN LINE | BROKEN LINE |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| SNOW PLOW | SNOW PLOW |
| SLOW-MOVING VEHICLE SIGN | SLOW-MOVING VEHICLE SIGN |
| LARGE COMMERCIAL VEHICLE | LARGE VEHICLE |
| FREWAY | FREEWAY |
| TRUCK PASSING LANE | TRUCK PASSING LANE |
| PASSING OR CLIMBING LANE | PASSING LANE |
