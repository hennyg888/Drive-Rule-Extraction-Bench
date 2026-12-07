# Semantic match: ca_turning_full-corpus_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/ca_turning_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 77 covered, 5 partial, 3 missing |
| Extracted rules (90) | 74 match, 0 conflict, 1 duplicate, 12 out of scope, 3 extra |

## Partial gold rules (5)

- **TURN-LT-01** (exception; conditions and exceptions): C33 has no exception; gold adds "UNLESS signs or arrows indicate ... more than one lane OR ... center lane at a T INTERSECTION".
  - gold: WHEN preparing to make a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane, UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C33 (TURN-LEFT-03): WHEN preparing for a left turn, the DRIVER MUST drive close to the center divider or into the left-turn lane.
- **TURN-SIGNL-08** (condition; conditions and exceptions): C69 limited to "a left-arrow-only sign"; gold covers any "lane-use sign shows ... lane is for turning only".
  - gold: WHEN a lane-use sign shows that the DRIVER's lane is for turning only, the DRIVER MUST turn in the direction the sign shows.
  - C69 (TURN-CTRL-09): WHEN proceeding from a lane controlled by a left-arrow-only sign, the DRIVER MUST turn left.
- **TURN-YLD-01** (condition; conditions and exceptions): C15 limited to "CROSSWALK occupied by a PEDESTRIAN"; gold covers pedestrians crossing "whether or not in a CROSSWALK".
  - gold: WHEN turning, the DRIVER MUST yield to PEDESTRIANS crossing the road, whether or not in a CROSSWALK.
  - C15 (TURN-GEN-08): WHEN turning across a marked or unmarked CROSSWALK occupied by a PEDESTRIAN, the DRIVER MUST YIELD to the PEDESTRIAN.
- **TURN-YLD-03** (condition; conditions and exceptions): C18 yields to through traffic only when turning "from the center lane" one-way to two-way; gold covers any turn from the ending road.
  - gold: WHEN turning from the ending road at a T INTERSECTION without stop or yield signs, the DRIVER MUST yield to vehicles, BICYCLISTS and PEDESTRIANS on the through road.
  - C18 (TURN-GEN-11): WHEN turning at a T-shaped INTERSECTION from a one-way street onto a two-way street, the DRIVER MAY turn right or left from the center lane after yielding to traffic going straight through.
- **TURN-BIKE-01** (condition; conditions and exceptions): C77 only limits entry "to make a turn" to 200 feet; gold forbids driving in the BIKE LANE generally "UNLESS preparing to turn".
  - gold: WHEN driving on a road with a BIKE LANE, the DRIVER MUST NOT drive in the BIKE LANE, UNLESS preparing to turn AND within 200 feet of the turn.
  - C77 (TURN-BIKE-02): WHEN entering a BIKE LANE to make a turn at an INTERSECTION, the DRIVER MUST NOT enter more than 200 feet before the turn.

## Conflicting extracted rules (0)


## Missing gold rules (3)

- TURN-YLD-04: WHEN turning AND there is a PEDESTRIAN using a guide dog or white cane, the DRIVER MUST give the PEDESTRIAN the RIGHT-OF-WAY.
- TURN-YLD-05: WHEN entering a road from a driveway, alley or private road, the DRIVER MUST proceed with caution and yield to the traffic already occupying the lanes.
- TURN-BIKE-06: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn.

## Duplicates (1)

- C5 (TURN-SIG-05): WHEN approaching a turn, the DRIVER SHOULD signal at least 100 feet before the turn. — weaker SHOULD version of C25/C35

## Out of scope (12)

- C2 (TURN-SIG-02): WHEN signaling a turn, the DRIVER MAY use the vehicle's signal lights or the corresponding hand-and-arm signal, UNLESS the lights are not functioning OR bright sunlight makes them hard to see. — about choosing hand-and-arm signals
- C3 (TURN-SIG-03): WHEN signaling a left turn with nonfunctioning signal lights OR signaling a left turn when bright sunlight makes the lights hard to see, the DRIVER MUST extend the left arm straight out to the left. — hand-and-arm signal
- C4 (TURN-SIG-04): WHEN signaling a right turn with nonfunctioning signal lights OR signaling a right turn when bright sunlight makes the lights hard to see, the DRIVER MUST extend the left upper arm to the left with the forearm pointing upward. — hand-and-arm signal
- C8 (TURN-GEN-01): WHEN using hand-to-hand steering to turn, the DRIVER MUST keep the hands in the 9 and 3 o'clock or 8 and 4 o'clock positions without crossing them over the middle of the wheel. — hand positions on the wheel
- C9 (TURN-GEN-02): WHEN turning at low speeds, the DRIVER MUST steer hand-over-hand: start at 8 and 4 o'clock, reach across to grasp the opposite side, release the other hand, then reach across the holding arm, grip the wheel and pull up. — hand positions on the wheel
- C10 (TURN-GEN-03): WHEN steering one-handed while turning and backing up to see behind the vehicle, the DRIVER MUST place the steering hand at 12 o'clock. — hand positions on the wheel
- C71 (TURN-RND-01): WHEN approaching a ROUNDABOUT to turn, the DRIVER MUST slow down, YIELD to traffic already circulating, enter heading right when there is a big enough gap to merge safely, and follow signs and lane markings counterclockwise without stopping or passing. — entering and circulating in a roundabout is out of scope
- C73 (TURN-RND-03): WHEN the intended exit in a ROUNDABOUT is missed, the DRIVER MUST continue around until reaching that exit again. — missed roundabout exit is out of scope
- C76 (TURN-BIKE-01): WHEN signaling a turn, the CYCLIST MAY hold an arm straight out pointing in the intended direction. — hand-and-arm signal
- C84 (TURN-USER-01): WHEN the vehicle ahead is turning left AND it is safe to pass on the right without leaving the paved or main-traveled road, the DRIVER MAY pass it on the right. — passing a left-turning driver belongs to overtaking set
- C85 (TURN-USER-02): WHEN the vehicle ahead is signaling a left turn, the DRIVER MUST NOT pass it on the left. — passing a left-turning driver belongs to overtaking set
- C87 (TURN-USER-04): WHEN following a large vehicle and preparing to pass it, the DRIVER MUST look at its turn signals before starting to pass. — large vehicle turn signals before passing belongs to overtaking set

## Extra (no gold equivalent) (3)

- C80 (TURN-BIKE-05): WHEN about to turn, the CYCLIST MUST look over the shoulder to make sure the lane is clear.
- C82 (TURN-BIKE-07): WHEN riding slower than the flow of traffic AND preparing to turn left or approaching a right turn, the CYCLIST MAY ride away from the right curb or edge of the road.
- C86 (TURN-USER-03): WHEN turning near a PEDESTRIAN using a guide dog or white cane, the DRIVER SHOULD be careful, particularly when driving a hybrid or electric vehicle.

## Covered gold rules (77)

- TURN-SIG-01 ← C1
- TURN-SIG-02 ← C25, C35
- TURN-SIG-03 ← C6
- TURN-SIG-04 ← C7
- TURN-RT-01 ← C23
- TURN-RT-02 ← C24
- TURN-RT-03 ← C16, C26
- TURN-RT-04 ← C26
- TURN-RT-05 ← C13
- TURN-RT-06 ← C14
- TURN-RT-07 ← C23
- TURN-RT-08 ← C23
- TURN-RT-09 ← C30
- TURN-RT-10 ← C27
- TURN-RT-11 ← C28
- TURN-RT-12 ← C29
- TURN-LT-02 ← C34
- TURN-LT-03 ← C36
- TURN-LT-04 ← C13
- TURN-LT-05 ← C14
- TURN-LT-06 ← C37, C38
- TURN-LT-07 ← C38
- TURN-LT-08 ← C39
- TURN-LT-09 ← C40, C37
- TURN-LT-10 ← C40
- TURN-LT-11 ← C41
- TURN-LT-12 ← C42, C37
- TURN-LT-13 ← C42
- TURN-LT-14 ← C18
- TURN-LT-15 ← C43
- TURN-CTL-01 ← C45
- TURN-CTL-02 ← C46, C48
- TURN-CTL-03 ← C47
- TURN-CTL-04 ← C47
- TURN-CTL-05 ← C47, C48
- TURN-CTL-06 ← C48
- TURN-MARK-01 ← C31
- TURN-MARK-02 ← C32
- TURN-GEN-01 ← C11
- TURN-GEN-02 ← C12
- TURN-GEN-03 ← C19
- TURN-GEN-04 ← C20
- TURN-GEN-05 ← C21
- TURN-GEN-06 ← C22
- TURN-SIGNL-01 ← C61
- TURN-SIGNL-02 ← C62
- TURN-SIGNL-03 ← C63
- TURN-SIGNL-04 ← C64
- TURN-SIGNL-05 ← C65
- TURN-SIGNL-06 ← C66
- TURN-SIGNL-07 ← C68
- TURN-SIGNL-09 ← C17
- TURN-SIGNL-10 ← C70
- TURN-UT-01 ← C49
- TURN-UT-02 ← C50
- TURN-UT-03 ← C51
- TURN-UT-04 ← C52
- TURN-UT-05 ← C53
- TURN-UT-06 ← C54
- TURN-UT-07 ← C55
- TURN-UT-08 ← C56
- TURN-UT-09 ← C57
- TURN-UT-10 ← C58
- TURN-UT-11 ← C59
- TURN-UT-12 ← C60
- TURN-UT-13 ← C67
- TURN-YLD-02 ← C44
- TURN-USER-01 ← C89
- TURN-USER-02 ← C90
- TURN-USER-03 ← C88
- TURN-BIKE-02 ← C78
- TURN-BIKE-03 ← C83
- TURN-BIKE-04 ← C81
- TURN-BIKE-05 ← C79
- TURN-RAB-01 ← C74
- TURN-RAB-02 ← C75
- TURN-RAB-03 ← C72

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| INTERSECTION | INTERSECTION |
| U-TURN | U-TURN |
| CENTER TURN LANE | CENTER LEFT TURN LANE |
| BIKE LANE | BIKE LANE |
| BLIND SPOT | BLIND SPOT |
| LIMIT LINE | LIMIT LINE |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN | PEDESTRIAN |
| YIELD | (no gold equivalent) |
| ROUNDABOUT | ROUNDABOUT |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
