# Semantic match: mto_overtaking_full-corpus_2026_11_23

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/mto_overtaking_full-corpus_2026_11_23.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Gold set | `gold_set/mto/overtaking/gold_set.json` (77 rules) |
| Scope notes | `gold_set/mto/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 69 covered, 3 partial, 5 missing |
| Extracted rules (83) | 61 match, 0 conflict, 2 duplicate, 6 out of scope, 14 extra |

## Partial gold rules (3)

- **PASS-GEN-06** (action; faithfulness): C3 says "SHOULD NOT make unnecessary lane changes or weave"; gold says "SHOULD consider staying behind it for a few seconds".
  - gold: WHEN following another vehicle AND considering changing lanes to go around it, the DRIVER SHOULD consider staying behind it for a few seconds rather than going around it.
  - C3 (PASS-GEN-03): WHEN following another vehicle, the DRIVER SHOULD NOT make unnecessary lane changes or weave from lane to lane to get around it.
- **PASS-USER-09** (strength; strength): C48 says "MUST ... account for its extended length"; gold says "SHOULD anticipate its extended length".
  - gold: WHEN preparing to pass a LONG COMMERCIAL VEHICLE on the highway, the DRIVER SHOULD anticipate its extended length and limited speed.
  - C48 (PASS-USER-07): WHEN preparing to pass a LONG COMMERCIAL VEHICLE on a highway, the PASSER MUST recognize its rear placard and account for its extended length and limited speed in planning the pass.
- **PASS-USER-24** (strength; strength): C38 says "MUST change lanes to pass"; gold says "SHOULD change lanes to pass" when possible.
  - gold: WHEN passing a CYCLIST AND it is possible to change lanes, the DRIVER SHOULD change lanes to pass.
  - C38 (PASS-BIKE-03): WHEN passing a motorcycle, bicycle, limited-speed motorcycle or moped, the PASSER MUST change lanes to pass rather than treat the rider's movement to one side as an invitation to pass in the same lane.

## Conflicting extracted rules (0)


## Missing gold rules (5)

- PASS-NIGHT-02: WHEN passing at night, the DRIVER SHOULD be very careful.
- PASS-SIGN-05: WHEN a hazard marker sign is posted at a hazard close to the edge of the road, the DRIVER MAY pass the hazard on the side shown by the sign's downward lines.
- PASS-SIDE-04: WHEN driving through an intersection AND the DRIVER's lane is blocked by a vehicle turning left or a vehicle edging into the intersection from the right, the DRIVER MUST slow down or stop and not pull out to go around the vehicle.
- PASS-SIDE-05: WHEN passing another vehicle, the DRIVER SHOULD pass on the left of the vehicle being passed, UNLESS passing a STREETCAR AND not driving on a one-way road.
- PASS-USER-23: WHEN an animal is on or near the road, the DRIVER MUST slow down and pass carefully.

## Duplicates (2)

- C21 (PASS-LANE-07): WHEN travelling more slowly than other traffic on a multilane road signed for slower traffic to keep right, the DRIVER MUST keep right. — repeats C15's keep-right rule for slower traffic
- C29 (PASS-LOC-08): WHEN between a no-passing-here-to-crossing sign and the PEDESTRIAN CROSSOVER it marks, the PASSER MUST NOT pass another vehicle. — repeats C23's crossover no-passing rule via the sign

## Out of scope (6)

- C14 (PASS-PROC-11): WHEN changing lanes to pass, the PASSER MUST keep both hands on the steering wheel, UNLESS a disability prevents use of both hands. — hand position on the steering wheel is a human-only action
- C43 (PASS-USER-02): WHEN a large vehicle ahead swings out to make a right turn, the DRIVER MUST stay well back until it has completely cleared the lane rather than move up into the space that opens on its right. — moving up beside a large vehicle turning wide, not overtaking
- C44 (PASS-USER-03): WHEN on an expressway off-ramp with two left-turn lanes AND a large vehicle ahead is turning left, the DRIVER MUST stay well back until it has cleared the turn instead of driving up into the lane on its left. — moving up beside a large turning vehicle, not overtaking
- C64 (PASS-BEING-09): WHEN another vehicle could overtake while the DRIVER is turning, the DRIVER MUST check the BLIND SPOT before starting the turn. — blind-spot check before turning is out of scope per scope notes
- C65 (PASS-BEING-10): WHEN pulling over for a roadside stop AND traffic or pedestrians may be overtaking on the right, the DRIVER MUST check the right BLIND SPOT just before pulling over. — blind-spot check before pulling over is out of scope per scope notes
- C72 (PASS-WORK-05): WHEN slowing to pass a stopped EMERGENCY VEHICLE flashing red or red and blue lights, or a stopped tow truck flashing amber lights, in the same direction, the PASSER in a manual-transmission vehicle SHOULD use the brakes rather than downshifting so the rear brake lights indicate the reduction in speed. — manual-transmission downshifting is a human-only gear task

## Extra (no gold equivalent) (14)

- C1 (PASS-GEN-01): WHEN overtaking another vehicle, the PASSER MUST NOT exceed the applicable speed limit.
- C6 (PASS-PROC-03): WHEN moving out to pass, the PASSER MUST steer gradually to the centre of the new lane, maintaining speed or increasing it gently rather than slowing down during the lane change.
- C8 (PASS-PROC-05): WHEN a lane change out to pass or back from passing is complete, the PASSER MUST turn off the lane-change signal as soon as the change is complete.
- C12 (PASS-PROC-09): WHEN traffic in the intended passing lane is heavy, the PASSER MAY signal the intended lane change before there is enough space to move, without entering until the way is clear.
- C13 (PASS-PROC-10): WHEN changing lanes to pass with a vehicle ahead, the PASSER MUST keep at least a two- to three-second distance behind the vehicle ahead and, if there is a lane beyond the target lane, take care not to move in beside another vehicle or into its BLIND SPOT.
- C50 (PASS-BUS-02): WHEN approaching a SCHOOL BUS from behind or from the front AND its overhead amber lights are flashing, the DRIVER MUST slow down and prepare to stop, UNLESS approaching from the front on a road with a MEDIAN STRIP.
- C56 (PASS-BEING-01): WHEN parked beside the roadway and about to open a door next to passing traffic, the DRIVER MUST look behind, check the mirrors and BLIND SPOT for a passing CYCLIST, and open the door only when it will not endanger anyone or interfere with traffic.
- C60 (PASS-BEING-05): WHEN an EMERGENCY VEHICLE approaches from behind with flashing red or red and blue lights or a sounding siren or bell, the DRIVER MUST clear the way and stop immediately as near as practical to the right-hand curb or road edge, or at the closest curb or edge on a one-way road or divided highway having more than two lanes, keeping shoulders, intersections and ramps clear until it passes.
- C61 (PASS-BEING-06): WHEN in an intersection preparing to turn AND an EMERGENCY VEHICLE is approaching, the DRIVER SHOULD abandon the turn, clear the intersection straight ahead when safe, then pull right and stop.
- C62 (PASS-BEING-07): WHEN an EMERGENCY VEHICLE has passed after the DRIVER pulled over for it, the DRIVER MUST watch for additional emergency vehicles, check that the way is clear and signal before merging back into traffic.
- C63 (PASS-BEING-08): WHEN stopped behind another vehicle at an intersection, the DRIVER MUST leave enough space to pull out and pass it without backing up.
- C68 (PASS-WORK-01): WHEN driving through a construction zone, the PASSER MUST NOT change lanes to pass.
- C77 (PASS-WX-03): WHEN driving in blowing snow or a whiteout, the PASSER SHOULD NOT pass another vehicle.
- C80 (PASS-TOW-01): WHEN towing a trailer, the DRIVER MUST keep out of the fast lanes and maintain spacing and speed that allow smooth slowing and stopping.

## Covered gold rules (69)

- PASS-GEN-01 ← C2
- PASS-GEN-02 ← C2
- PASS-GEN-03 ← C2
- PASS-GEN-04 ← C15
- PASS-GEN-05 ← C20
- PASS-GEN-07 ← C16
- PASS-PROC-01 ← C4, C5
- PASS-PROC-02 ← C9
- PASS-PROC-03 ← C4
- PASS-PROC-04 ← C10
- PASS-PROC-05 ← C10
- PASS-PROC-06 ← C7
- PASS-PROC-07 ← C11
- PASS-NIGHT-01 ← C66
- PASS-NIGHT-03 ← C67
- PASS-NIGHT-04 ← C67
- PASS-LOC-01 ← C23
- PASS-LOC-02 ← C26
- PASS-LOC-03 ← C27
- PASS-LOC-04 ← C22
- PASS-LOC-05 ← C24
- PASS-LOC-06 ← C33
- PASS-LOC-07 ← C32
- PASS-LOC-08 ← C25
- PASS-MARK-01 ← C30
- PASS-MARK-02 ← C31
- PASS-SIGN-01 ← C28
- PASS-SIGN-02 ← C74
- PASS-SIGN-03 ← C18
- PASS-SIGN-04 ← C19
- PASS-SIDE-01 ← C34
- PASS-SIDE-02 ← C35
- PASS-SIDE-03 ← C54
- PASS-USER-01 ← C37
- PASS-USER-02 ← C39
- PASS-USER-03 ← C40
- PASS-USER-04 ← C38
- PASS-USER-05 ← C41
- PASS-USER-06 ← C41
- PASS-USER-07 ← C42
- PASS-USER-08 ← C42
- PASS-USER-10 ← C45
- PASS-USER-11 ← C46
- PASS-USER-12 ← C46
- PASS-USER-13 ← C75
- PASS-USER-14 ← C79
- PASS-USER-15 ← C47
- PASS-USER-16 ← C55
- PASS-USER-17 ← C49
- PASS-USER-18 ← C70
- PASS-USER-19 ← C71
- PASS-USER-20 ← C73
- PASS-USER-21 ← C69
- PASS-USER-22 ← C69
- PASS-USER-25 ← C51, C52, C53
- PASS-WX-01 ← C76
- PASS-WX-02 ← C76
- PASS-WX-03 ← C78
- PASS-BEING-01 ← C58
- PASS-BEING-02 ← C57
- PASS-BEING-03 ← C57
- PASS-BEING-04 ← C59
- PASS-BEING-05 ← C59
- PASS-BEING-06 ← C17
- PASS-BEING-07 ← C36
- PASS-TOW-01 ← C81
- PASS-TOW-02 ← C81
- PASS-TOW-03 ← C82
- PASS-TOW-04 ← C83

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| CYCLIST | CYCLIST |
| BLIND SPOT | BLIND SPOT |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| FREEWAY | FREEWAY |
| SCHOOL BUS | SCHOOL BUS |
| MEDIAN STRIP | MEDIAN STRIP |
| STREETCAR SAFETY ZONE | (no gold equivalent) |
| SLOW-MOVING VEHICLE SIGN | SLOW-MOVING VEHICLE SIGN |
| LONG COMMERCIAL VEHICLE | LONG COMMERCIAL VEHICLE |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
| SOLID LINE | SOLID LINE |
| BROKEN LINE | BROKEN LINE |
