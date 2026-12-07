# Semantic match: mto_overtaking_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/mto_overtaking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | mto · overtaking · no-images |
| Gold set | `gold_set/mto/overtaking/gold_set.json` (77 rules) |
| Scope notes | `gold_set/mto/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 65 covered, 4 partial, 8 missing |
| Extracted rules (68) | 54 match, 0 conflict, 1 duplicate, 7 out of scope, 6 extra |

## Partial gold rules (4)

- **PASS-NIGHT-01** (condition; conditions and exceptions): C60 applies only "approaching a vehicle from behind to pass at night"; gold applies whenever "less than 60 metres behind another vehicle".
  - gold: WHEN using headlights AND less than 60 metres behind another vehicle, the DRIVER MUST use low-beam headlights, UNLESS the DRIVER has pulled out and is moving alongside the vehicle being passed.
  - C60 (PASS-DARK-01): WHEN approaching a vehicle from behind to pass at night, the PASSER MUST switch the headlights to low beams on approach.
- **PASS-SIGN-03** (strength; strength): C5 says the DRIVER "MAY use the right-hand lane"; gold says "MUST keep to the right lane, UNLESS ... passing".
  - gold: WHEN on a two-lane section where a PASSING LANE is provided AND a keep-right-except-to-pass sign is posted, the DRIVER MUST keep to the right lane, UNLESS the DRIVER is passing.
  - C5 (PASS-LANE-02): WHEN a passing or climbing lane provides a right-hand lane for slower vehicles, the DRIVER MAY use the right-hand lane to let faster traffic pass on the left.
- **PASS-SIGN-04** (strength; strength): C6 says "MAY begin to merge safely"; gold says "MUST merge safely with traffic in the left-hand lane".
  - gold: WHEN in the right-hand lane of a PASSING LANE section AND a sign warns that the lane is ending, the DRIVER MUST merge safely with traffic in the left-hand lane.
  - C6 (PASS-LANE-03): WHEN in the right-hand lane AND a sign warns that the passing or climbing lane section is ending, the DRIVER MAY begin to merge safely with traffic in the left-hand lane.
- **PASS-USER-25** (condition; conditions and exceptions): C40 covers only "approaching a school bus from behind"; gold also requires stopping when approaching from the front on roads with no MEDIAN STRIP.
  - gold: WHEN approaching a stopped SCHOOL BUS that has its overhead red lights flashing or its stop arm activated AND the DRIVER is coming from behind the bus or the road has no MEDIAN STRIP, the DRIVER MUST stop, at least 20 metres away when coming from behind the bus or at a safe distance for children to get off the bus and cross the road when approaching from the front, and not proceed until the bus moves or the red lights have stopped flashing and the stop arm has folded away.
  - C40 (PASS-USER-11): WHEN approaching a school bus from behind with overhead red lights flashing or its stop arm activated, the DRIVER MUST stop at least 20 metres behind it and remain stopped until the bus moves, the overhead red lights stop flashing and the stop arm is no longer activated.

## Conflicting extracted rules (0)


## Missing gold rules (8)

- PASS-NIGHT-02: WHEN passing at night, the DRIVER SHOULD be very careful.
- PASS-SIGN-01: WHEN on a road posted with a do-not-pass sign, the DRIVER MUST NOT pass.
- PASS-SIGN-02: WHEN following a pilot vehicle or pace vehicle bearing a do-not-pass 'When Flashing' sign AND the sign is flashing, the DRIVER MUST NOT pass that vehicle.
- PASS-SIGN-05: WHEN a hazard marker sign is posted at a hazard close to the edge of the road, the DRIVER MAY pass the hazard on the side shown by the sign's downward lines.
- PASS-SIDE-04: WHEN driving through an intersection AND the DRIVER's lane is blocked by a vehicle turning left or a vehicle edging into the intersection from the right, the DRIVER MUST slow down or stop and not pull out to go around the vehicle.
- PASS-SIDE-05: WHEN passing another vehicle, the DRIVER SHOULD pass on the left of the vehicle being passed, UNLESS passing a STREETCAR AND not driving on a one-way road.
- PASS-USER-09: WHEN preparing to pass a LONG COMMERCIAL VEHICLE on the highway, the DRIVER SHOULD anticipate its extended length and limited speed.
- PASS-USER-23: WHEN an animal is on or near the road, the DRIVER MUST slow down and pass carefully.

## Duplicates (1)

- C63 (PASS-WX-02): WHEN driving in blowing snow or a whiteout, the PASSER SHOULD NOT pass other vehicles. — weaker SHOULD NOT restatement of the blowing-snow rule already matched by C64

## Out of scope (7)

- C35 (PASS-USER-06): WHEN a large vehicle ahead swings wide to turn right, the DRIVER MUST stay well back and out of the space opening in the right lane until the vehicle completely clears the lane. — staying back from a large vehicle turning wide, not overtaking
- C36 (PASS-USER-07): WHEN on an expressway off-ramp with two left-turn lanes AND a large vehicle ahead is turning left, the DRIVER MUST stay well back without driving up into the left lane until the vehicle clears the left turn. — moving up beside a turning large vehicle, not overtaking
- C49 (PASS-USER-20): WHEN driving a manual-transmission vehicle AND slowing to pass a stopped emergency vehicle showing flashing red or red and blue lights or a stopped tow truck showing flashing amber lights in the direction of travel, the PASSER SHOULD use the brakes rather than downshifting to activate the rear brake lights. — about manual gear shifting technique
- C52 (PASS-BEING-02): WHEN preparing to turn right at an intersection, the DRIVER MUST signal and check the mirrors and right BLIND SPOT for a cyclist approaching from behind to avoid cutting the cyclist off. — blind-spot check before turning right, out of scope per notes
- C53 (PASS-BEING-03): WHEN parked at the roadside AND about to open a door, the DRIVER MUST look behind and check mirrors and blind spots for a passing cyclist before opening the door without endangering anyone or interfering with traffic. — opening a parked car door, a task not about overtaking
- C58 (PASS-BEING-08): WHEN another vehicle could overtake while the DRIVER is turning, the DRIVER MUST check the BLIND SPOT before starting the turn. — blind-spot check before turning, out of scope per notes
- C59 (PASS-BEING-09): WHEN preparing a roadside stop AND traffic or pedestrians might overtake on the right, the DRIVER MUST check the right BLIND SPOT just before pulling over. — blind-spot check before pulling over, out of scope per notes

## Extra (no gold equivalent) (6)

- C3 (PASS-GEN-03): WHEN overtaking, the PASSER MUST NOT exceed the applicable maximum speed limit.
- C11 (PASS-PROC-03): WHEN changing lanes to pass, the PASSER MUST steer gradually into the centre of the new lane, maintaining speed or increasing it gently without cutting in front of another vehicle, including a bicycle.
- C15 (PASS-PROC-07): WHEN a lane change for a PASS is complete, the PASSER MUST turn off the turn signal as soon as the lane change is complete.
- C19 (PASS-LOC-04): WHEN inside a roundabout, the PASSER MUST NOT change lanes to pass.
- C23 (PASS-LOC-08): WHEN in a construction zone, the PASSER MUST NOT change lanes to pass.
- C39 (PASS-USER-10): WHEN approaching a school bus from behind AND its overhead amber lights are flashing, the DRIVER MUST slow down and prepare to stop.

## Covered gold rules (65)

- PASS-GEN-01 ← C1
- PASS-GEN-02 ← C1
- PASS-GEN-03 ← C1
- PASS-GEN-04 ← C4
- PASS-GEN-05 ← C7, C8
- PASS-GEN-06 ← C2
- PASS-GEN-07 ← C8
- PASS-PROC-01 ← C9, C10
- PASS-PROC-02 ← C12
- PASS-PROC-03 ← C9
- PASS-PROC-04 ← C13
- PASS-PROC-05 ← C13
- PASS-PROC-06 ← C13
- PASS-PROC-07 ← C14
- PASS-NIGHT-03 ← C60
- PASS-NIGHT-04 ← C61
- PASS-LOC-01 ← C17
- PASS-LOC-02 ← C21
- PASS-LOC-03 ← C22
- PASS-LOC-04 ← C16
- PASS-LOC-05 ← C18
- PASS-LOC-06 ← C27
- PASS-LOC-07 ← C26
- PASS-LOC-08 ← C20
- PASS-MARK-01 ← C24
- PASS-MARK-02 ← C25
- PASS-SIDE-01 ← C28
- PASS-SIDE-02 ← C29
- PASS-SIDE-03 ← C44
- PASS-USER-01 ← C30
- PASS-USER-02 ← C32
- PASS-USER-03 ← C33
- PASS-USER-04 ← C31
- PASS-USER-05 ← C41
- PASS-USER-06 ← C41
- PASS-USER-07 ← C34
- PASS-USER-08 ← C34
- PASS-USER-10 ← C37
- PASS-USER-11 ← C38
- PASS-USER-12 ← C38
- PASS-USER-13 ← C42
- PASS-USER-14 ← C42
- PASS-USER-15 ← C43
- PASS-USER-16 ← C45
- PASS-USER-17 ← C46
- PASS-USER-18 ← C48
- PASS-USER-19 ← C48
- PASS-USER-20 ← C50
- PASS-USER-21 ← C47
- PASS-USER-22 ← C47
- PASS-USER-24 ← C31
- PASS-WX-01 ← C62
- PASS-WX-02 ← C62
- PASS-WX-03 ← C64
- PASS-BEING-01 ← C55
- PASS-BEING-02 ← C54
- PASS-BEING-03 ← C54
- PASS-BEING-04 ← C56
- PASS-BEING-05 ← C56
- PASS-BEING-06 ← C57
- PASS-BEING-07 ← C51
- PASS-TOW-01 ← C65
- PASS-TOW-02 ← C66
- PASS-TOW-03 ← C67
- PASS-TOW-04 ← C68

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| BLIND SPOT | BLIND SPOT |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| FREEWAY | FREEWAY |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| MEDIAN | MEDIAN STRIP |
