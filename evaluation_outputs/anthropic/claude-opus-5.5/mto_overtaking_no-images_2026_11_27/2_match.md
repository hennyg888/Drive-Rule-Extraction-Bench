# Semantic match: mto_overtaking_no-images_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/mto_overtaking_no-images_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | mto · overtaking · no-images |
| Gold set | `gold_set/mto/overtaking/gold_set.json` (77 rules) |
| Scope notes | `gold_set/mto/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 62 covered, 5 partial, 10 missing |
| Extracted rules (60) | 60 match, 0 conflict, 0 duplicate, 0 out of scope, 0 extra |

## Partial gold rules (5)

- **PASS-GEN-05** (action; faithfulness): C43 only says "MUST NOT stay in the far left lane"; gold also requires "MUST use the far left lane" for passing.
  - gold: WHEN driving on a multi-lane FREEWAY AND passing traffic moving slower than the speed limit, the DRIVER MUST use the far left lane, and not stay in that lane after passing, UNLESS the DRIVER is driving a truck on a road that has a TRUCK PASSING LANE.
  - C43 (PASS-LANE-02): WHEN having used the far left lane of a multi-lane FREEWAY to pass traffic moving slower than the speed limit, the DRIVER MUST NOT stay in the far left lane.
- **PASS-PROC-01** (action; faithfulness): C5 says "use the left-turn signal and check that the way is clear"; gold also requires checking "the mirrors and BLIND SPOT".
  - gold: WHEN about to change lanes to pass, the PASSER MUST use the left-turn signal, check the mirrors and BLIND SPOT and check that the way is clear ahead and behind.
  - C5 (PASS-PROC-01): WHEN about to move into the passing lane to PASS, the PASSER MUST use the left-turn signal and check that the way is clear ahead and behind.
- **PASS-NIGHT-04** (exception; conditions and exceptions): C53 has no exception; gold adds "UNLESS an oncoming vehicle is within 150 metres".
  - gold: WHEN passing at night AND moving alongside the vehicle being passed, the PASSER MUST switch on the high-beam headlights, UNLESS an oncoming vehicle is within 150 metres.
  - C53 (PASS-NIGHT-03): WHEN pulling out to pass at night, the PASSER MUST signal, check mirrors and BLIND SPOT, and switch on the high beams on moving alongside the vehicle being passed.
- **PASS-SIGN-03** (strength; strength): C44 says "SHOULD use the right-hand lane"; gold says "MUST keep to the right lane, UNLESS passing".
  - gold: WHEN on a two-lane section where a PASSING LANE is provided AND a keep-right-except-to-pass sign is posted, the DRIVER MUST keep to the right lane, UNLESS the DRIVER is passing.
  - C44 (PASS-LANE-03): WHEN on a road with a PASSING LANE, the DRIVER SHOULD use the right-hand lane if slower and the left lane if passing.
- **PASS-SIGN-04** (strength; strength): C45 says "SHOULD begin to merge safely"; gold says "MUST merge safely".
  - gold: WHEN in the right-hand lane of a PASSING LANE section AND a sign warns that the lane is ending, the DRIVER MUST merge safely with traffic in the left-hand lane.
  - C45 (PASS-LANE-04): WHEN in the right-hand lane of a PASSING LANE section AND a sign warns that the lane is ending, the DRIVER SHOULD begin to merge safely with traffic in the left-hand lane.

## Conflicting extracted rules (0)


## Missing gold rules (10)

- PASS-GEN-07: WHEN on a road that has a TRUCK PASSING LANE, the DRIVER of a truck MUST use the TRUCK PASSING LANE for passing and not drive in the far left lane.
- PASS-LOC-08: WHEN in or near an intersection, the DRIVER MUST NOT change lanes to pass.
- PASS-SIGN-01: WHEN on a road posted with a do-not-pass sign, the DRIVER MUST NOT pass.
- PASS-SIGN-02: WHEN following a pilot vehicle or pace vehicle bearing a do-not-pass 'When Flashing' sign AND the sign is flashing, the DRIVER MUST NOT pass that vehicle.
- PASS-SIGN-05: WHEN a hazard marker sign is posted at a hazard close to the edge of the road, the DRIVER MAY pass the hazard on the side shown by the sign's downward lines.
- PASS-SIDE-05: WHEN passing another vehicle, the DRIVER SHOULD pass on the left of the vehicle being passed, UNLESS passing a STREETCAR AND not driving on a one-way road.
- PASS-USER-09: WHEN preparing to pass a LONG COMMERCIAL VEHICLE on the highway, the DRIVER SHOULD anticipate its extended length and limited speed.
- PASS-USER-23: WHEN an animal is on or near the road, the DRIVER MUST slow down and pass carefully.
- PASS-USER-25: WHEN approaching a stopped SCHOOL BUS that has its overhead red lights flashing or its stop arm activated AND the DRIVER is coming from behind the bus or the road has no MEDIAN STRIP, the DRIVER MUST stop, at least 20 metres away when coming from behind the bus or at a safe distance for children to get off the bus and cross the road when approaching from the front, and not proceed until the bus moves or the red lights have stopped flashing and the stop arm has folded away.
- PASS-BEING-07: WHEN travelling slower than other traffic AND the lane is too narrow to be shared safely, the CYCLIST or rider of a moped MAY use any part of the lane to discourage passing.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (62)

- PASS-GEN-01 ← C1
- PASS-GEN-02 ← C2
- PASS-GEN-03 ← C1
- PASS-GEN-04 ← C42
- PASS-GEN-06 ← C4
- PASS-PROC-02 ← C6
- PASS-PROC-03 ← C5
- PASS-PROC-04 ← C7
- PASS-PROC-05 ← C7
- PASS-PROC-06 ← C8
- PASS-PROC-07 ← C3
- PASS-NIGHT-01 ← C54
- PASS-NIGHT-02 ← C51
- PASS-NIGHT-03 ← C52
- PASS-LOC-01 ← C10
- PASS-LOC-02 ← C11
- PASS-LOC-03 ← C12
- PASS-LOC-04 ← C13
- PASS-LOC-05 ← C14
- PASS-LOC-06 ← C19
- PASS-LOC-07 ← C18
- PASS-MARK-01 ← C16
- PASS-MARK-02 ← C17
- PASS-SIDE-01 ← C20
- PASS-SIDE-02 ← C21
- PASS-SIDE-03 ← C35
- PASS-SIDE-04 ← C15
- PASS-USER-01 ← C22
- PASS-USER-02 ← C24
- PASS-USER-03 ← C25
- PASS-USER-04 ← C26
- PASS-USER-05 ← C27
- PASS-USER-06 ← C27
- PASS-USER-07 ← C28
- PASS-USER-08 ← C29
- PASS-USER-10 ← C30
- PASS-USER-11 ← C31
- PASS-USER-12 ← C32
- PASS-USER-13 ← C33
- PASS-USER-14 ← C34
- PASS-USER-15 ← C9
- PASS-USER-16 ← C36
- PASS-USER-17 ← C37
- PASS-USER-18 ← C40
- PASS-USER-19 ← C40
- PASS-USER-20 ← C41
- PASS-USER-21 ← C38
- PASS-USER-22 ← C39
- PASS-USER-24 ← C23
- PASS-WX-01 ← C55
- PASS-WX-02 ← C55
- PASS-WX-03 ← C56
- PASS-BEING-01 ← C46
- PASS-BEING-02 ← C47
- PASS-BEING-03 ← C47
- PASS-BEING-04 ← C48
- PASS-BEING-05 ← C49
- PASS-BEING-06 ← C50
- PASS-TOW-01 ← C57
- PASS-TOW-02 ← C58
- PASS-TOW-03 ← C59
- PASS-TOW-04 ← C60

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| SMALL VEHICLE | (no gold equivalent) |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| CROSSWALK | CROSSWALK |
| SOLID LINE | SOLID LINE |
| BROKEN LINE | BROKEN LINE |
| BLIND SPOT | BLIND SPOT |
| LARGE VEHICLE | LARGE VEHICLE |
| SLOW-MOVING VEHICLE SIGN | SLOW-MOVING VEHICLE SIGN |
| SNOW PLOW | SNOW PLOW |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| PASSING LANE | PASSING LANE |
| FREEWAY | FREEWAY |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
