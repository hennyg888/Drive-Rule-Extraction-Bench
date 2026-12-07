# Semantic match: mto_overtaking_full-corpus_2026_11_23

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/mto_overtaking_full-corpus_2026_11_23.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Gold set | `gold_set/mto/overtaking/gold_set.json` (77 rules) |
| Scope notes | `gold_set/mto/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 65 covered, 6 partial, 6 missing |
| Extracted rules (59) | 52 match, 0 conflict, 1 duplicate, 4 out of scope, 2 extra |

## Partial gold rules (6)

- **PASS-GEN-05** (action; faithfulness): C27 only says "MUST leave the passing lane after the PASS"; gold also requires "MUST use the far left lane" to pass.
  - gold: WHEN driving on a multi-lane FREEWAY AND passing traffic moving slower than the speed limit, the DRIVER MUST use the far left lane, and not stay in that lane after passing, UNLESS the DRIVER is driving a truck on a road that has a TRUCK PASSING LANE.
  - C27 (PASS-SIDE-09): WHEN using the far left general traffic lane on a multi-lane FREEWAY to pass traffic moving below the speed limit, the PASSER MUST leave the passing lane after the PASS and drive in the right-hand lane when possible.
- **PASS-USER-04** (condition; conditions and exceptions): C32 applies to all overtaking of these riders; gold applies when the rider "has pulled to the left or right side of its lane".
  - gold: WHEN a motorcycle, bicycle, limited-speed motorcycle or moped has pulled to the left or right side of its lane AND the DRIVER wants to pass it, the DRIVER MUST pass by changing lanes, not within the same lane.
  - C32 (PASS-USER-04): WHEN overtaking a motorcycle, bicycle, limited-speed motorcycle or moped, the PASSER MUST pass by changing lanes rather than passing in the same lane.
- **PASS-USER-09** (strength; strength): C48 says "MUST ... account for its extended length"; gold says "SHOULD anticipate its extended length and limited speed".
  - gold: WHEN preparing to pass a LONG COMMERCIAL VEHICLE on the highway, the DRIVER SHOULD anticipate its extended length and limited speed.
  - C48 (PASS-USER-20): WHEN preparing to pass a LONG COMMERCIAL VEHICLE on the highway, the PASSER MUST recognize its rear placard and account for its extended length and limited speed.
- **PASS-USER-24** (strength; strength): C32 says "MUST pass by changing lanes"; gold says "SHOULD change lanes to pass" when possible.
  - gold: WHEN passing a CYCLIST AND it is possible to change lanes, the DRIVER SHOULD change lanes to pass.
  - C32 (PASS-USER-04): WHEN overtaking a motorcycle, bicycle, limited-speed motorcycle or moped, the PASSER MUST pass by changing lanes rather than passing in the same lane.
- **PASS-USER-25** (condition; conditions and exceptions): C40 covers only "approaching a school bus from behind"; gold also requires stopping when approaching from the front on roads without a median.
  - gold: WHEN approaching a stopped SCHOOL BUS that has its overhead red lights flashing or its stop arm activated AND the DRIVER is coming from behind the bus or the road has no MEDIAN STRIP, the DRIVER MUST stop, at least 20 metres away when coming from behind the bus or at a safe distance for children to get off the bus and cross the road when approaching from the front, and not proceed until the bus moves or the red lights have stopped flashing and the stop arm has folded away.
  - C40 (PASS-USER-12): WHEN approaching a school bus from behind with its overhead red lights flashing or its stop arm activated, the DRIVER MUST stop at least 20 metres behind it and remain stopped until the bus moves, the red lights stop flashing and the stop arm folds away.
- **PASS-BEING-07** (condition; conditions and exceptions): C30 omits gold's condition "travelling slower than other traffic"; it only requires the lane be too narrow.
  - gold: WHEN travelling slower than other traffic AND the lane is too narrow to be shared safely, the CYCLIST or rider of a moped MAY use any part of the lane to discourage passing.
  - C30 (PASS-USER-02): WHEN the lane is too narrow to be shared safely, the CYCLIST or moped rider MAY use any part of the lane to discourage passing.

## Conflicting extracted rules (0)


## Missing gold rules (6)

- PASS-GEN-06: WHEN following another vehicle AND considering changing lanes to go around it, the DRIVER SHOULD consider staying behind it for a few seconds rather than going around it.
- PASS-NIGHT-01: WHEN using headlights AND less than 60 metres behind another vehicle, the DRIVER MUST use low-beam headlights, UNLESS the DRIVER has pulled out and is moving alongside the vehicle being passed.
- PASS-NIGHT-02: WHEN passing at night, the DRIVER SHOULD be very careful.
- PASS-SIGN-05: WHEN a hazard marker sign is posted at a hazard close to the edge of the road, the DRIVER MAY pass the hazard on the side shown by the sign's downward lines.
- PASS-SIDE-05: WHEN passing another vehicle, the DRIVER SHOULD pass on the left of the vehicle being passed, UNLESS passing a STREETCAR AND not driving on a one-way road.
- PASS-USER-23: WHEN an animal is on or near the road, the DRIVER MUST slow down and pass carefully.

## Duplicates (1)

- C50 (PASS-WX-02): WHEN driving in blowing snow or a WHITEOUT, the PASSER SHOULD NOT pass other vehicles. — weaker advisory wording of the blowing-snow passing ban stated by C51

## Out of scope (4)

- C35 (PASS-USER-07): WHEN a large vehicle ahead swings wide to turn right, the DRIVER MUST stay well back and out of the space opening on its right until the entire vehicle has cleared the lane. — about staying back from a large vehicle turning wide, not overtaking
- C36 (PASS-USER-08): WHEN on an expressway off-ramp with two left-turn lanes AND a large vehicle ahead is making a left turn, the DRIVER MUST stay well back without driving up into the left lane until the large vehicle clears the turn. — about moving up beside a turning large vehicle, not overtaking
- C55 (PASS-BEING-04): WHEN about to turn AND another vehicle could overtake during the turn, the DRIVER MUST check the BLIND SPOT before starting the turn. — blind-spot check before turning; scope notes exclude it
- C56 (PASS-BEING-05): WHEN about to pull over for a roadside stop AND traffic or pedestrians could overtake on the right, the DRIVER MUST check the right BLIND SPOT just before pulling over. — blind-spot check before pulling over; scope notes exclude it

## Extra (no gold equivalent) (2)

- C2 (PASS-GEN-02): WHEN overtaking another vehicle, the PASSER MUST NOT exceed the applicable maximum speed limit.
- C39 (PASS-USER-11): WHEN approaching a school bus from behind while its overhead amber lights flash, the DRIVER MUST slow down and prepare to stop.

## Covered gold rules (65)

- PASS-GEN-01 ← C1
- PASS-GEN-02 ← C1
- PASS-GEN-03 ← C1
- PASS-GEN-04 ← C19
- PASS-GEN-07 ← C28
- PASS-PROC-01 ← C3
- PASS-PROC-02 ← C4
- PASS-PROC-03 ← C3
- PASS-PROC-04 ← C5
- PASS-PROC-05 ← C5
- PASS-PROC-06 ← C5
- PASS-PROC-07 ← C6
- PASS-NIGHT-03 ← C8
- PASS-NIGHT-04 ← C8
- PASS-LOC-01 ← C10
- PASS-LOC-02 ← C13
- PASS-LOC-03 ← C14
- PASS-LOC-04 ← C9
- PASS-LOC-05 ← C11
- PASS-LOC-06 ← C24
- PASS-LOC-07 ← C23
- PASS-LOC-08 ← C12
- PASS-MARK-01 ← C17
- PASS-MARK-02 ← C18
- PASS-SIGN-01 ← C15
- PASS-SIGN-02 ← C16
- PASS-SIGN-03 ← C21
- PASS-SIGN-04 ← C22
- PASS-SIDE-01 ← C25
- PASS-SIDE-02 ← C26
- PASS-SIDE-03 ← C43
- PASS-SIDE-04 ← C12
- PASS-USER-01 ← C31
- PASS-USER-02 ← C33
- PASS-USER-03 ← C33
- PASS-USER-05 ← C41
- PASS-USER-06 ← C41
- PASS-USER-07 ← C34
- PASS-USER-08 ← C34
- PASS-USER-10 ← C37
- PASS-USER-11 ← C38
- PASS-USER-12 ← C38
- PASS-USER-13 ← C42
- PASS-USER-14 ← C42
- PASS-USER-15 ← C7
- PASS-USER-16 ← C44
- PASS-USER-17 ← C29
- PASS-USER-18 ← C46
- PASS-USER-19 ← C46
- PASS-USER-20 ← C47
- PASS-USER-21 ← C45
- PASS-USER-22 ← C45
- PASS-WX-01 ← C49
- PASS-WX-02 ← C49
- PASS-WX-03 ← C51
- PASS-BEING-01 ← C53
- PASS-BEING-02 ← C52
- PASS-BEING-03 ← C52
- PASS-BEING-04 ← C54
- PASS-BEING-05 ← C54
- PASS-BEING-06 ← C20
- PASS-TOW-01 ← C57
- PASS-TOW-02 ← C57
- PASS-TOW-03 ← C58
- PASS-TOW-04 ← C59

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| BLIND SPOT | BLIND SPOT |
| CYCLIST | CYCLIST |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| MEDIAN STRIP | MEDIAN STRIP |
| SHARROW | (no gold equivalent) |
| FREEWAY | FREEWAY |
| LONG COMMERCIAL VEHICLE | LONG COMMERCIAL VEHICLE |
| WHITEOUT | (no gold equivalent) |
