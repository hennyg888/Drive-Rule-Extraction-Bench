# Semantic match: mto_overtaking_full-corpus_2026_11_14

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/mto_overtaking_full-corpus_2026_11_14.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Gold set | `gold_set/mto/overtaking/gold_set.json` (77 rules) |
| Scope notes | `gold_set/mto/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261206-155318-eval-match-all` |
| Gold rules | 60 covered, 9 partial, 8 missing |
| Extracted rules (68) | 67 match, 0 conflict, 1 duplicate, 0 out of scope, 0 extra |

## Partial gold rules (9)

- **PASS-GEN-04** (condition; conditions and exceptions): C4 applies only "on a multi-lane road"; gold requires keeping "to the right of the road" on any road too.
  - gold: WHEN driving on a road, the DRIVER MUST keep to the right of the road, or in the right-hand lane on a multi-lane road, UNLESS preparing to turn left OR passing another vehicle.
  - C4 (PASS-GEN-04): WHEN driving on a multi-lane road, the DRIVER MUST keep in the right-hand lane, UNLESS turning left OR passing another vehicle.
- **PASS-GEN-05** (action; faithfulness): C5 says "use the far left lane only to pass"; gold requires "MUST use the far left lane" when passing slower traffic, with truck exception.
  - gold: WHEN driving on a multi-lane FREEWAY AND passing traffic moving slower than the speed limit, the DRIVER MUST use the far left lane, and not stay in that lane after passing, UNLESS the DRIVER is driving a truck on a road that has a TRUCK PASSING LANE.
  - C5 (PASS-GEN-05): WHEN driving on a multi-lane FREEWAY, the DRIVER MUST use the far left lane only to pass traffic moving slower than the speed limit, and not stay in that lane after passing.
- **PASS-PROC-06** (strength; strength): C12 says "SHOULD NOT cut off the vehicle"; gold says "MUST NOT cut off the vehicle".
  - gold: WHEN moving back in front of the passed vehicle, the PASSER MUST NOT cut off the vehicle by suddenly moving in front of it.
  - C12 (PASS-PROC-06): WHEN moving back in front of the passed vehicle, the PASSER SHOULD NOT cut off the vehicle by suddenly moving in front of it.
- **PASS-NIGHT-01** (exception; conditions and exceptions): C14 excepts whenever "the DRIVER is passing that vehicle"; gold excepts only once "pulled out and is moving alongside".
  - gold: WHEN using headlights AND less than 60 metres behind another vehicle, the DRIVER MUST use low-beam headlights, UNLESS the DRIVER has pulled out and is moving alongside the vehicle being passed.
  - C14 (PASS-NIGHT-01): WHEN using headlights AND less than 60 metres behind another vehicle, the DRIVER MUST use low-beam headlights, UNLESS the DRIVER is passing that vehicle.
- **PASS-NIGHT-04** (exception; conditions and exceptions): C17 has no exception; gold adds "UNLESS an oncoming vehicle is within 150 metres".
  - gold: WHEN passing at night AND moving alongside the vehicle being passed, the PASSER MUST switch on the high-beam headlights, UNLESS an oncoming vehicle is within 150 metres.
  - C17 (PASS-NIGHT-04): WHEN passing at night AND moving alongside the vehicle being passed, the PASSER MUST switch on the high-beam headlights.
- **PASS-SIGN-04** (strength; strength): C31 says "SHOULD begin to merge safely"; gold says "MUST merge safely".
  - gold: WHEN in the right-hand lane of a PASSING LANE section AND a sign warns that the lane is ending, the DRIVER MUST merge safely with traffic in the left-hand lane.
  - C31 (PASS-SIGN-05): WHEN in the right-hand lane of a PASSING LANE section AND a sign warns that the lane is ending, the DRIVER SHOULD begin to merge safely with traffic in the left-hand lane.
- **PASS-USER-03** (strength; strength): C38 says "SHOULD tap the horn quickly and lightly"; gold says "MUST tap the horn".
  - gold: WHEN overtaking a CYCLIST AND the DRIVER feels the horn must be used, the DRIVER MUST tap the horn quickly and lightly while still some distance away from the CYCLIST.
  - C38 (PASS-USER-04): WHEN overtaking a CYCLIST AND the DRIVER feels the horn must be used, the DRIVER SHOULD tap the horn quickly and lightly while still some distance away from the CYCLIST.
- **PASS-USER-04** (condition; conditions and exceptions): C39 applies whenever "wanting to pass"; gold only when the rider "has pulled to the left or right side of its lane".
  - gold: WHEN a motorcycle, bicycle, limited-speed motorcycle or moped has pulled to the left or right side of its lane AND the DRIVER wants to pass it, the DRIVER MUST pass by changing lanes, not within the same lane.
  - C39 (PASS-USER-05): WHEN wanting to pass a motorcycle, bicycle, limited-speed motorcycle or moped, the DRIVER MUST pass by changing lanes, not within the same lane.
- **PASS-USER-05** (exception; conditions and exceptions): C40 adds "UNLESS the smaller vehicle has moved right" to not pulling up beside; gold has no exception.
  - gold: WHEN making a left turn behind a motorcycle, bicycle, limited-speed motorcycle or moped, the DRIVER MUST NOT pull up beside it to make the left turn at the same time.
  - C40 (PASS-USER-06): WHEN making a left turn behind a motorcycle, bicycle, limited-speed motorcycle or moped, the DRIVER MUST NOT pull up beside it to turn at the same time or pass it, UNLESS the smaller vehicle has moved right.

## Conflicting extracted rules (0)


## Missing gold rules (8)

- PASS-GEN-07: WHEN on a road that has a TRUCK PASSING LANE, the DRIVER of a truck MUST use the TRUCK PASSING LANE for passing and not drive in the far left lane.
- PASS-LOC-08: WHEN in or near an intersection, the DRIVER MUST NOT change lanes to pass.
- PASS-SIGN-05: WHEN a hazard marker sign is posted at a hazard close to the edge of the road, the DRIVER MAY pass the hazard on the side shown by the sign's downward lines.
- PASS-SIDE-04: WHEN driving through an intersection AND the DRIVER's lane is blocked by a vehicle turning left or a vehicle edging into the intersection from the right, the DRIVER MUST slow down or stop and not pull out to go around the vehicle.
- PASS-SIDE-05: WHEN passing another vehicle, the DRIVER SHOULD pass on the left of the vehicle being passed, UNLESS passing a STREETCAR AND not driving on a one-way road.
- PASS-USER-23: WHEN an animal is on or near the road, the DRIVER MUST slow down and pass carefully.
- PASS-USER-25: WHEN approaching a stopped SCHOOL BUS that has its overhead red lights flashing or its stop arm activated AND the DRIVER is coming from behind the bus or the road has no MEDIAN STRIP, the DRIVER MUST stop, at least 20 metres away when coming from behind the bus or at a safe distance for children to get off the bus and cross the road when approaching from the front, and not proceed until the bus moves or the red lights have stopped flashing and the stop arm has folded away.
- PASS-BEING-07: WHEN travelling slower than other traffic AND the lane is too narrow to be shared safely, the CYCLIST or rider of a moped MAY use any part of the lane to discourage passing.

## Duplicates (1)

- C30 (PASS-SIGN-04): WHEN on a road with a PASSING LANE, the DRIVER of a slower vehicle SHOULD move into the right-hand lane so faster vehicles can pass in the left lane. — softer restatement of the passing-lane keep-right rule already matched by C29

## Out of scope (0)

None.

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (60)

- PASS-GEN-01 ← C1
- PASS-GEN-02 ← C2
- PASS-GEN-03 ← C3
- PASS-GEN-06 ← C6
- PASS-PROC-01 ← C7
- PASS-PROC-02 ← C8
- PASS-PROC-03 ← C9
- PASS-PROC-04 ← C10
- PASS-PROC-05 ← C11
- PASS-PROC-07 ← C13
- PASS-NIGHT-02 ← C15
- PASS-NIGHT-03 ← C16
- PASS-LOC-01 ← C18
- PASS-LOC-02 ← C19
- PASS-LOC-03 ← C20
- PASS-LOC-04 ← C21
- PASS-LOC-05 ← C22
- PASS-LOC-06 ← C23
- PASS-LOC-07 ← C24
- PASS-MARK-01 ← C25
- PASS-MARK-02 ← C26
- PASS-SIGN-01 ← C27
- PASS-SIGN-02 ← C28
- PASS-SIGN-03 ← C29
- PASS-SIDE-01 ← C32
- PASS-SIDE-02 ← C33
- PASS-SIDE-03 ← C34
- PASS-USER-01 ← C35
- PASS-USER-02 ← C37
- PASS-USER-06 ← C40
- PASS-USER-07 ← C41
- PASS-USER-08 ← C42
- PASS-USER-09 ← C43
- PASS-USER-10 ← C44
- PASS-USER-11 ← C45
- PASS-USER-12 ← C46
- PASS-USER-13 ← C47
- PASS-USER-14 ← C48
- PASS-USER-15 ← C49
- PASS-USER-16 ← C50
- PASS-USER-17 ← C51
- PASS-USER-18 ← C52
- PASS-USER-19 ← C52
- PASS-USER-20 ← C53
- PASS-USER-21 ← C54
- PASS-USER-22 ← C55
- PASS-USER-24 ← C36
- PASS-WX-01 ← C56
- PASS-WX-02 ← C57
- PASS-WX-03 ← C58
- PASS-BEING-01 ← C59
- PASS-BEING-02 ← C60
- PASS-BEING-03 ← C61
- PASS-BEING-04 ← C62
- PASS-BEING-05 ← C63
- PASS-BEING-06 ← C64
- PASS-TOW-01 ← C65
- PASS-TOW-02 ← C66
- PASS-TOW-03 ← C67
- PASS-TOW-04 ← C68

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| CROSSWALK | CROSSWALK |
| SOLID LINE | SOLID LINE |
| BROKEN LINE | BROKEN LINE |
| STREETCAR | STREETCAR |
| LARGE VEHICLE | LARGE VEHICLE |
| LONG COMMERCIAL VEHICLE | LONG COMMERCIAL VEHICLE |
| SLOW-MOVING VEHICLE SIGN | SLOW-MOVING VEHICLE SIGN |
| HORSE-DRAWN VEHICLE | HORSE-DRAWN VEHICLE |
| SNOW PLOW | SNOW PLOW |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| PASSING LANE | PASSING LANE |
| FREEWAY | FREEWAY |
| TRUCK PASSING LANE | TRUCK PASSING LANE |
