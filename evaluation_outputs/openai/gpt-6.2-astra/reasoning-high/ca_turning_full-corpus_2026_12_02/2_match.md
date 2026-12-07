# Semantic match: ca_turning_full-corpus_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/ca_turning_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 73 covered, 8 partial, 4 missing |
| Extracted rules (89) | 67 match, 0 conflict, 1 duplicate, 10 out of scope, 11 extra |

## Partial gold rules (8)

- **TURN-RT-03** (action; faithfulness): C24 only watches for users "between the vehicle and the curb"; gold adds pedestrians crossing and "bicyclists and motorcyclists riding next to the vehicle".
  - gold: WHEN making a right turn, the DRIVER MUST watch for PEDESTRIANS crossing the street, for PEDESTRIANS, BICYCLISTS and motorcyclists between the vehicle and the curb, and for BICYCLISTS and motorcyclists riding next to the vehicle.
  - C24 (TURN-CHECK-01): WHEN preparing to turn, the DRIVER MUST watch for PEDESTRIANS, bicycles, and motorcycles between the vehicle and the curb.
- **TURN-RT-05** (condition; conditions and exceptions): C25 applies only "when stopping for a turn"; gold requires the stop when "facing a red light, a red arrow or a stop sign".
  - gold: WHEN about to make a right turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK, UNLESS turning from a DEDICATED RIGHT TURN LANE AND there is no traffic light or sign on the right curb of that lane.
  - C25 (TURN-CHECK-02): WHEN stopping for a right or left turn at an INTERSECTION, the DRIVER MUST stop behind the LIMIT LINE; if there is no LIMIT LINE, stop before entering the CROSSWALK, or before entering the INTERSECTION if there is neither a LIMIT LINE nor a CROSSWALK.
- **TURN-LT-04** (condition; conditions and exceptions): C25 applies only "when stopping for a turn"; gold requires the stop when "facing a red light, a red arrow or a stop sign".
  - gold: WHEN about to make a left turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK.
  - C25 (TURN-CHECK-02): WHEN stopping for a right or left turn at an INTERSECTION, the DRIVER MUST stop behind the LIMIT LINE; if there is no LIMIT LINE, stop before entering the CROSSWALK, or before entering the INTERSECTION if there is neither a LIMIT LINE nor a CROSSWALK.
- **TURN-CTL-06** (condition; conditions and exceptions): C19 applies only when entering "for a left turn"; gold applies whenever "entering a two-way CENTER LEFT TURN LANE", including U-turns.
  - gold: WHEN entering a two-way CENTER LEFT TURN LANE, the DRIVER MUST respect the RIGHT-OF-WAY of any vehicle, BICYCLIST or motorcyclist already in the lane and yield to PEDESTRIANS.
  - C19 (TURN-MARK-05): WHEN entering a CENTER LEFT TURN LANE for a left turn, the DRIVER MUST YIELD to any vehicle, CYCLIST, or motorcyclist already in the lane and to PEDESTRIANS.
- **TURN-SIGNL-08** (condition; conditions and exceptions): C23 covers only "left-turn-only sign or a left-or-U-turn arrow sign"; gold covers any lane-use sign "for turning only".
  - gold: WHEN a lane-use sign shows that the DRIVER's lane is for turning only, the DRIVER MUST turn in the direction the sign shows.
  - C23 (TURN-MARK-09): WHEN proceeding from a lane governed by a left-turn-only sign or a left-or-U-turn arrow sign, the DRIVER MUST make a left turn at the left-turn-only sign or choose one of the two indicated turns at the left-or-U-turn sign.
- **TURN-UT-03** (strength; strength): C53 says "MAY ONLY make a U-TURN if no vehicle is approaching"; gold says "MAY make a U-TURN".
  - gold: WHEN in a residential district AND no vehicles are approaching the DRIVER within 200 feet, the DRIVER MAY make a U-TURN.
  - C53 (TURN-UT-02): WHEN in a residential district, the DRIVER MAY ONLY make a U-TURN if no vehicle is approaching within 200 feet.
- **TURN-BIKE-01** (condition; conditions and exceptions): C20 applies only "when using a BIKE LANE to prepare for a turn"; gold forbids driving in the bike lane whenever "on a road with a BIKE LANE".
  - gold: WHEN driving on a road with a BIKE LANE, the DRIVER MUST NOT drive in the BIKE LANE, UNLESS preparing to turn AND within 200 feet of the turn.
  - C20 (TURN-MARK-06): WHEN using a BIKE LANE to prepare for a turn, the DRIVER MUST NOT drive in the BIKE LANE, UNLESS the vehicle is within 200 feet of the INTERSECTION and no more than 200 feet from the start of the turn.
- **TURN-RAB-02** (action; faithfulness): C77 says "choose the entry lane indicated for the destination"; gold says "enter in the left lane".
  - gold: WHEN turning left at a ROUNDABOUT with multiple lanes, the DRIVER MUST enter in the left lane and continue driving counter-clockwise until reaching the exit to the left.
  - C77 (TURN-RND-05): WHEN taking the left turn at a multilane ROUNDABOUT, the DRIVER MUST choose the entry lane indicated for the destination and continue counterclockwise to the exit in the intended direction.

## Conflicting extracted rules (0)


## Missing gold rules (4)

- TURN-SIGNL-10: WHEN turning left on a solid green light AND a left-turn-yield-on-green sign is posted, the DRIVER MUST yield to oncoming traffic before turning.
- TURN-YLD-04: WHEN turning AND there is a PEDESTRIAN using a guide dog or white cane, the DRIVER MUST give the PEDESTRIAN the RIGHT-OF-WAY.
- TURN-YLD-05: WHEN entering a road from a driveway, alley or private road, the DRIVER MUST proceed with caution and yield to the traffic already occupying the lanes.
- TURN-BIKE-06: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn.

## Duplicates (1)

- C4 (TURN-SIG-04): WHEN approaching a planned turn, the DRIVER SHOULD signal at least 100 feet before the turn. — repeats C34/C42 signal distance at weaker SHOULD strength

## Out of scope (10)

- C2 (TURN-SIG-02): WHEN signaling a turn AND the vehicle's signal lights function AND bright sunlight does not make them hard to see, the DRIVER MAY use either the vehicle's turn signal lights or the corresponding hand-and-arm signal. — about choosing hand-and-arm signals, a human-only action
- C3 (TURN-SIG-03): WHEN signaling a turn with nonfunctioning signal lights OR signaling a turn in bright sunlight that makes the signal lights hard to see, the DRIVER MUST signal with the left arm extended horizontally for a left turn or bent upward at the elbow for a right turn. — hand-and-arm signal positions, a human-only action
- C7 (TURN-CTRL-01): WHEN turning with hand-to-hand steering, the DRIVER MUST keep the hands at 9 and 3 o'clock or 8 and 4 o'clock without crossing them over the middle of the wheel. — hand positions on the steering wheel
- C8 (TURN-CTRL-02): WHEN turning at low speeds, the DRIVER MUST use hand-over-hand steering: start at 8 and 4 o'clock, reach across to grasp the opposite side, release the other hand, then reach across the holding arm, grip the wheel, and pull up. — hand-over-hand steering technique
- C9 (TURN-CTRL-03): WHEN steering with one hand while turning to see behind the vehicle when backing up, the DRIVER MUST place the steering hand at 12 o'clock. — hand position on the steering wheel when backing
- C28 (TURN-CHECK-05): WHEN PEDESTRIANS or vehicles block the turning path through an INTERSECTION OR there is not enough room to clear the INTERSECTION before the signal turns red, the DRIVER MUST NOT enter the INTERSECTION to turn, even on green. — not blocking an intersection is out of scope per scope notes
- C73 (TURN-RND-01): WHEN approaching a ROUNDABOUT to turn, the DRIVER MUST slow down, YIELD to all traffic already circulating, and enter heading right when there is a big enough gap to merge safely. — entering a roundabout is out of scope per scope notes
- C75 (TURN-RND-03): WHEN the intended turn exit is missed in a ROUNDABOUT, the DRIVER MUST continue around until reaching that exit again. — missed roundabout exit is out of scope per scope notes
- C79 (TURN-SHARE-02): WHEN following a large vehicle and preparing to pass it, the DRIVER MUST check its turn signals before starting to pass rather than inferring its turn solely from the direction it swings. — large vehicle turn signals before passing belongs to the overtaking set
- C84 (TURN-BIKE-01): WHEN signaling a turn, the CYCLIST MAY hold an arm straight out pointing in the intended turn direction. — hand-and-arm signal by cyclist

## Extra (no gold equivalent) (11)

- C29 (TURN-CHECK-06): WHEN about to enter an INTERSECTION for a turn, the DRIVER MUST look left, right, and ahead for vehicles, CYCLISTS, and PEDESTRIANS and be ready to slow or stop, even if cross traffic has a red light or stop sign.
- C30 (TURN-CHECK-07): WHEN turning near a PEDESTRIAN using a white cane or guide dog, the DRIVER SHOULD be careful about the PEDESTRIAN's position, particularly when driving a hybrid or electric vehicle.
- C64 (TURN-INT-03): WHEN approaching a turn controlled by a flashing red light, the DRIVER MUST stop before proceeding with the turn when it is safe.
- C65 (TURN-INT-04): WHEN approaching a turn controlled by a solid yellow light, the DRIVER MUST stop if a safe stop is possible, otherwise cross the INTERSECTION cautiously.
- C67 (TURN-INT-06): WHEN approaching a turn controlled by a flashing yellow circular light, the DRIVER MUST slow down, be alert, and proceed with caution without treating the light itself as a stop requirement.
- C70 (TURN-INT-09): WHEN the traffic light at the intended turn is not working, the DRIVER MUST stop as at an all-way stop, then proceed cautiously when safe.
- C71 (TURN-INT-10): WHEN preparing to turn at an INTERSECTION without stop or yield signs or at an all-way stop, the DRIVER MUST stop first if there are stop signs, allow a vehicle that arrived first to go first, and YIELD to a vehicle, PEDESTRIAN, or CYCLIST on the right arriving at the same time.
- C83 (TURN-SHARE-06): WHEN turning into or out of a driveway or alley, the DRIVER MAY drive on or across the sidewalk to enter or leave the driveway or alley.
- C86 (TURN-BIKE-03): WHEN preparing to turn, the CYCLIST MUST look over the shoulder to make sure the lane is clear.
- C88 (TURN-BIKE-05): WHEN making a left turn at an INTERSECTION like the one illustrated with two bicycle turn paths, the CYCLIST MAY cross to the far side from the right, reposition there facing the intended direction, and cross with traffic in that direction instead of turning directly from the left lane.
- C89 (TURN-BIKE-06): WHEN traveling more slowly than the flow of traffic AND preparing to turn left or approaching a right turn, the CYCLIST MAY leave the position as close as possible to the right curb or road edge.

## Covered gold rules (73)

- TURN-SIG-01 ← C1
- TURN-SIG-02 ← C34, C42
- TURN-SIG-03 ← C5
- TURN-SIG-04 ← C6
- TURN-RT-01 ← C33, C63
- TURN-RT-02 ← C33
- TURN-RT-04 ← C34
- TURN-RT-06 ← C26
- TURN-RT-07 ← C33, C35, C63
- TURN-RT-08 ← C33, C40
- TURN-RT-09 ← C40
- TURN-RT-10 ← C37
- TURN-RT-11 ← C38
- TURN-RT-12 ← C39
- TURN-LT-01 ← C41, C63
- TURN-LT-02 ← C41
- TURN-LT-03 ← C42
- TURN-LT-05 ← C26
- TURN-LT-06 ← C43, C44
- TURN-LT-07 ← C44
- TURN-LT-08 ← C45
- TURN-LT-09 ← C43, C47
- TURN-LT-10 ← C47
- TURN-LT-11 ← C48
- TURN-LT-12 ← C43, C49
- TURN-LT-13 ← C49
- TURN-LT-14 ← C63
- TURN-LT-15 ← C50
- TURN-CTL-01 ← C17
- TURN-CTL-02 ← C17, C18
- TURN-CTL-03 ← C18
- TURN-CTL-04 ← C18
- TURN-CTL-05 ← C18
- TURN-MARK-01 ← C15
- TURN-MARK-02 ← C16
- TURN-GEN-01 ← C10
- TURN-GEN-02 ← C11
- TURN-GEN-03 ← C31
- TURN-GEN-04 ← C32
- TURN-GEN-05 ← C13
- TURN-GEN-06 ← C14
- TURN-SIGNL-01 ← C36
- TURN-SIGNL-02 ← C62
- TURN-SIGNL-03 ← C46
- TURN-SIGNL-04 ← C66
- TURN-SIGNL-05 ← C68
- TURN-SIGNL-06 ← C69
- TURN-SIGNL-07 ← C22
- TURN-SIGNL-09 ← C21
- TURN-UT-01 ← C52
- TURN-UT-02 ← C15
- TURN-UT-04 ← C54
- TURN-UT-05 ← C55
- TURN-UT-06 ← C22
- TURN-UT-07 ← C56
- TURN-UT-08 ← C57
- TURN-UT-09 ← C58
- TURN-UT-10 ← C59
- TURN-UT-11 ← C60
- TURN-UT-12 ← C61
- TURN-UT-13 ← C12
- TURN-YLD-01 ← C27
- TURN-YLD-02 ← C51
- TURN-YLD-03 ← C72
- TURN-USER-01 ← C81
- TURN-USER-02 ← C82
- TURN-USER-03 ← C80
- TURN-BIKE-02 ← C78
- TURN-BIKE-03 ← C78
- TURN-BIKE-04 ← C87
- TURN-BIKE-05 ← C85
- TURN-RAB-01 ← C76
- TURN-RAB-03 ← C74

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | LIMIT LINE |
| BLIND SPOTS | BLIND SPOT |
| YIELD | (no gold equivalent) |
| RIGHT-OF-WAY | RIGHT-OF-WAY |
| U-TURN | U-TURN |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| BIKE LANE | BIKE LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| ROUNDABOUT | ROUNDABOUT |
