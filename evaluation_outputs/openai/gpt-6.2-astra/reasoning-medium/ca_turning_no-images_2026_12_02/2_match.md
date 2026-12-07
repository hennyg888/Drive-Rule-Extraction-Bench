# Semantic match: ca_turning_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/ca_turning_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | ca · turning · no-images |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 73 covered, 5 partial, 7 missing |
| Extracted rules (87) | 71 match, 0 conflict, 0 duplicate, 9 out of scope, 7 extra |

## Partial gold rules (5)

- **TURN-RT-03** (action; faithfulness): C23/C66 omit gold's "BICYCLISTS and motorcyclists riding next to the vehicle"; only crossing pedestrians and those between vehicle and curb.
  - gold: WHEN making a right turn, the DRIVER MUST watch for PEDESTRIANS crossing the street, for PEDESTRIANS, BICYCLISTS and motorcyclists between the vehicle and the curb, and for BICYCLISTS and motorcyclists riding next to the vehicle.
  - C23 (TURN-RIGHT-02): WHEN preparing to turn right, the DRIVER MUST watch for crossing pedestrians and for pedestrians, bicycles or motorcycles between the vehicle and the curb.
  - C66 (TURN-INT-02): WHEN making a turn, the DRIVER MUST watch for pedestrians, motorcycles and bicycles between the vehicle and the curb.
- **TURN-RT-05** (condition; conditions and exceptions): C25 applies "WHEN stopping to turn right"; gold requires the stop "facing a red light, a red arrow or a stop sign" with dedicated-lane exception.
  - gold: WHEN about to make a right turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK, UNLESS turning from a DEDICATED RIGHT TURN LANE AND there is no traffic light or sign on the right curb of that lane.
  - C25 (TURN-RIGHT-04): WHEN stopping to turn right, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no line, or before entering the INTERSECTION if there is neither.
- **TURN-LT-04** (condition; conditions and exceptions): C39 applies "WHEN stopping to turn left"; gold requires the stop "facing a red light, a red arrow or a stop sign".
  - gold: WHEN about to make a left turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK.
  - C39 (TURN-LEFT-07): WHEN stopping to turn left, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no line, or before entering the INTERSECTION if there is neither.
- **TURN-YLD-01** (condition; conditions and exceptions): C65 applies "across a marked or unmarked CROSSWALK"; gold covers pedestrians crossing "whether or not in a CROSSWALK".
  - gold: WHEN turning, the DRIVER MUST yield to PEDESTRIANS crossing the road, whether or not in a CROSSWALK.
  - C65 (TURN-INT-01): WHEN turning across a marked or unmarked CROSSWALK used by a PEDESTRIAN, the DRIVER MUST YIELD to the PEDESTRIAN, stopping at the LIMIT LINE if present and allowing time to finish crossing safely.
- **TURN-RAB-02** (action; faithfulness): C80 says "choose the lane based on the destination"; gold says "enter in the left lane".
  - gold: WHEN turning left at a ROUNDABOUT with multiple lanes, the DRIVER MUST enter in the left lane and continue driving counter-clockwise until reaching the exit to the left.
  - C80 (TURN-RND-05): WHEN turning left at a multilane ROUNDABOUT, the DRIVER MUST choose the lane based on the destination, enter and continue around until reaching the exit in the chosen direction.

## Conflicting extracted rules (0)


## Missing gold rules (7)

- TURN-SIGNL-07: WHEN a regulatory sign prohibits a turn, the DRIVER MUST NOT make the prohibited turn.
- TURN-SIGNL-08: WHEN a lane-use sign shows that the DRIVER's lane is for turning only, the DRIVER MUST turn in the direction the sign shows.
- TURN-SIGNL-10: WHEN turning left on a solid green light AND a left-turn-yield-on-green sign is posted, the DRIVER MUST yield to oncoming traffic before turning.
- TURN-YLD-04: WHEN turning AND there is a PEDESTRIAN using a guide dog or white cane, the DRIVER MUST give the PEDESTRIAN the RIGHT-OF-WAY.
- TURN-YLD-05: WHEN entering a road from a driveway, alley or private road, the DRIVER MUST proceed with caution and yield to the traffic already occupying the lanes.
- TURN-BIKE-01: WHEN driving on a road with a BIKE LANE, the DRIVER MUST NOT drive in the BIKE LANE, UNLESS preparing to turn AND within 200 feet of the turn.
- TURN-BIKE-06: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn.

## Duplicates (0)

None.

## Out of scope (9)

- C1 (TURN-CTRL-01): WHEN using hand-to-hand steering to turn, the DRIVER MUST keep the hands at 9 and 3 o’clock or 8 and 4 o’clock without crossing them over the middle of the wheel. — hand positions on the steering wheel
- C2 (TURN-CTRL-02): WHEN turning at low speeds, the DRIVER MUST steer hand-over-hand: start at 8 and 4 o’clock, reach across to grasp the opposite side, release the other hand, then reach across the holding arm, grip and pull up. — hand-over-hand steering technique
- C3 (TURN-CTRL-03): WHEN turning while backing up to see where the vehicle is going, the DRIVER MAY steer with one hand at 12 o’clock. — one-hand steering position
- C5 (TURN-SIG-02): WHEN signaling a turn, the DRIVER MAY use the vehicle’s signal lights or a hand-and-arm signal, UNLESS the lights are not functioning OR bright sunlight makes them hard to see. — hand-and-arm signal choice
- C6 (TURN-SIG-03): WHEN signaling a turn with nonfunctioning signal lights OR signaling a turn when bright sunlight makes the lights hard to see, the DRIVER MUST use the corresponding hand-and-arm signal. — hand-and-arm signals
- C7 (TURN-SIG-04): WHEN signaling a turn, the CYCLIST MAY hold an arm straight out pointing in the intended direction. — bicyclist hand signal
- C68 (TURN-INT-04): WHEN pedestrians or vehicles block the intended path across an INTERSECTION OR there is not enough space to cross completely before the signal turns red, the DRIVER MUST NOT enter the INTERSECTION to turn, even on a green light. — not blocking an intersection is out of scope
- C76 (TURN-RND-01): WHEN approaching a ROUNDABOUT for a turn, the DRIVER MUST slow down, YIELD to all traffic already in it and enter heading right when there is a big enough gap to merge safely. — entering a roundabout is out of scope
- C78 (TURN-RND-03): WHEN the intended exit in a ROUNDABOUT is missed, the DRIVER MUST continue around until reaching that exit again. — missed roundabout exit is out of scope

## Extra (no gold equivalent) (7)

- C16 (TURN-BIKE-01): WHEN preparing to turn at an INTERSECTION AND within 200 feet of the turn, the DRIVER MAY enter a BICYCLE LANE for the turn.
- C19 (TURN-BIKE-04): WHEN about to turn, the CYCLIST MUST look over the shoulder to make sure the lane is clear.
- C21 (TURN-BIKE-06): WHEN riding slower than the flow of traffic AND preparing for a left turn or approaching a right turn, the CYCLIST MAY depart from the usual position near the right curb or edge of the road.
- C70 (TURN-INT-06): WHEN about to enter an INTERSECTION to turn, the DRIVER MUST look left, right and ahead for vehicles, bicyclists and pedestrians and be prepared to slow down and stop if necessary.
- C73 (TURN-INT-09): WHEN turning near a pedestrian using a guide dog or white cane, the DRIVER SHOULD be careful, particularly in a hybrid or electric vehicle.
- C84 (TURN-SHARE-04): WHEN turning into or out of a driveway or alley, the DRIVER MAY drive on or cross a sidewalk to enter or exit.
- C85 (TURN-SURF-01): WHEN approaching an INTERSECTION or curve on a slippery surface, the DRIVER MUST slow down on approach and, for a sharp curve, while moving through it.

## Covered gold rules (73)

- TURN-SIG-01 ← C4
- TURN-SIG-02 ← C8, C24, C38
- TURN-SIG-03 ← C9
- TURN-SIG-04 ← C10
- TURN-RT-01 ← C22, C67
- TURN-RT-02 ← C22
- TURN-RT-04 ← C24
- TURN-RT-06 ← C26
- TURN-RT-07 ← C27
- TURN-RT-08 ← C31
- TURN-RT-09 ← C32
- TURN-RT-10 ← C28
- TURN-RT-11 ← C29
- TURN-RT-12 ← C30
- TURN-LT-01 ← C33, C67
- TURN-LT-02 ← C36
- TURN-LT-03 ← C38
- TURN-LT-05 ← C40
- TURN-LT-06 ← C41, C42
- TURN-LT-07 ← C42
- TURN-LT-08 ← C43
- TURN-LT-09 ← C44
- TURN-LT-10 ← C44
- TURN-LT-11 ← C45
- TURN-LT-12 ← C46
- TURN-LT-13 ← C46
- TURN-LT-14 ← C67
- TURN-LT-15 ← C47
- TURN-CTL-01 ← C34
- TURN-CTL-02 ← C34, C37
- TURN-CTL-03 ← C35
- TURN-CTL-04 ← C35
- TURN-CTL-05 ← C35
- TURN-CTL-06 ← C37
- TURN-MARK-01 ← C11
- TURN-MARK-02 ← C12
- TURN-GEN-01 ← C13
- TURN-GEN-02 ← C14
- TURN-GEN-03 ← C74
- TURN-GEN-04 ← C75
- TURN-GEN-05 ← C86
- TURN-GEN-06 ← C87
- TURN-SIGNL-01 ← C59
- TURN-SIGNL-02 ← C60
- TURN-SIGNL-03 ← C61
- TURN-SIGNL-04 ← C62
- TURN-SIGNL-05 ← C63
- TURN-SIGNL-06 ← C64
- TURN-SIGNL-09 ← C15
- TURN-UT-01 ← C48
- TURN-UT-02 ← C11
- TURN-UT-03 ← C49
- TURN-UT-04 ← C50
- TURN-UT-05 ← C51
- TURN-UT-06 ← C52
- TURN-UT-07 ← C53
- TURN-UT-08 ← C54
- TURN-UT-09 ← C55
- TURN-UT-10 ← C56
- TURN-UT-11 ← C57
- TURN-UT-12 ← C58
- TURN-UT-13 ← C69
- TURN-YLD-02 ← C72
- TURN-YLD-03 ← C71
- TURN-USER-01 ← C82
- TURN-USER-02 ← C83
- TURN-USER-03 ← C81
- TURN-BIKE-02 ← C17
- TURN-BIKE-03 ← C17
- TURN-BIKE-04 ← C20
- TURN-BIKE-05 ← C18
- TURN-RAB-01 ← C79
- TURN-RAB-03 ← C77

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | LIMIT LINE |
| YIELD | (no gold equivalent) |
| BLIND SPOT | BLIND SPOT |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| U-TURN | U-TURN |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| ROUNDABOUT | ROUNDABOUT |
| BICYCLE LANE | BIKE LANE |
