# Semantic match: ca_turning_full-corpus_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/ca_turning_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 75 covered, 5 partial, 5 missing |
| Extracted rules (80) | 69 match, 0 conflict, 1 duplicate, 7 out of scope, 3 extra |

## Partial gold rules (5)

- **TURN-RT-03** (action; faithfulness): C29 only watches for users "between the vehicle and the curb"; gold also requires watching pedestrians crossing and bicyclists "riding next to the vehicle".
  - gold: WHEN making a right turn, the DRIVER MUST watch for PEDESTRIANS crossing the street, for PEDESTRIANS, BICYCLISTS and motorcyclists between the vehicle and the curb, and for BICYCLISTS and motorcyclists riding next to the vehicle.
  - C29 (TURN-RGHT-03): WHEN preparing to turn right, the DRIVER MUST look over the right shoulder, watch for any PEDESTRIAN, BICYCLIST, or motorcyclist between the vehicle and the curb, and reduce speed.
- **TURN-RT-05** (condition; conditions and exceptions): C43 applies "WHEN stopping before a right or left turn"; gold requires the stop when "facing a red light, a red arrow or a stop sign".
  - gold: WHEN about to make a right turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK, UNLESS turning from a DEDICATED RIGHT TURN LANE AND there is no traffic light or sign on the right curb of that lane.
  - C43 (TURN-JCT-01): WHEN stopping before a right or left turn, the DRIVER MUST stop behind the LIMIT LINE, or before the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is neither.
  - C53 (TURN-LGHT-03): WHEN using a DEDICATED RIGHT TURN LANE AND any applicable curbside sign or signal permits proceeding without stopping, the DRIVER MAY turn right without stopping even if the signal for through traffic is red, while yielding to pedestrians in a CROSSWALK.
- **TURN-LT-04** (condition; conditions and exceptions): C43 applies "WHEN stopping before a right or left turn"; gold requires the stop when "facing a red light, a red arrow or a stop sign".
  - gold: WHEN about to make a left turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK.
  - C43 (TURN-JCT-01): WHEN stopping before a right or left turn, the DRIVER MUST stop behind the LIMIT LINE, or before the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is neither.
- **TURN-SIGNL-08** (condition; conditions and exceptions): C60 applies only to a "left-arrow-only regulatory sign"; gold covers any sign showing "the DRIVER's lane is for turning only".
  - gold: WHEN a lane-use sign shows that the DRIVER's lane is for turning only, the DRIVER MUST turn in the direction the sign shows.
  - C60 (TURN-SIGN-02): WHEN using a lane controlled by a left-arrow-only regulatory sign, the DRIVER MUST turn left rather than proceed straight or turn right.
- **TURN-YLD-01** (condition; conditions and exceptions): C49 applies to "a marked or unmarked CROSSWALK occupied by a PEDESTRIAN"; gold covers pedestrians crossing "whether or not in a CROSSWALK".
  - gold: WHEN turning, the DRIVER MUST yield to PEDESTRIANS crossing the road, whether or not in a CROSSWALK.
  - C49 (TURN-JCT-07): WHEN turning across a marked or unmarked CROSSWALK occupied by a PEDESTRIAN, the DRIVER MUST YIELD and allow the PEDESTRIAN to cross, stopping at the LIMIT LINE if one is present.

## Conflicting extracted rules (0)


## Missing gold rules (5)

- TURN-GEN-05: WHEN driving on ice, packed snow or another slippery surface, the DRIVER SHOULD NOT make fast turns.
- TURN-GEN-06: WHEN driving in wet or rainy conditions AND changing direction, the DRIVER MUST slow down.
- TURN-UT-13: WHEN the DRIVER has entered a roadway against traffic, the DRIVER MUST back out or turn around when it is safe.
- TURN-YLD-05: WHEN entering a road from a driveway, alley or private road, the DRIVER MUST proceed with caution and yield to the traffic already occupying the lanes.
- TURN-BIKE-06: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn.

## Duplicates (1)

- C18 (TURN-LANE-03): WHEN choosing a lane for a left turn, the DRIVER SHOULD use the left lane, UNLESS signs or arrows permit another turn lane. — weaker SHOULD wording of the left-lane rule already stated by C33

## Out of scope (7)

- C2 (TURN-SIG-02): WHEN signaling a turn AND the signal lights are not functioning OR signaling a turn AND bright sunlight makes the signal lights hard to see, the DRIVER MUST use the left arm extended straight out for a left turn or bent upward at the elbow for a right turn. — hand-and-arm signals are human-only actions
- C3 (TURN-SIG-03): WHEN signaling a turn, the BICYCLIST MAY hold an arm straight out in the direction of the turn. — bicyclist hand signal, a human-only action
- C9 (TURN-CTRL-01): WHEN turning at low speed, the DRIVER MUST use hand-over-hand steering, starting with hands at 8 and 4 o’clock, grasping the opposite side of the wheel, then releasing the other hand and reaching across the holding arm to grip and pull up. — hand positions on the steering wheel
- C10 (TURN-CTRL-02): WHEN turning using hand-to-hand steering, the DRIVER MUST keep the hands at 9 and 3 o’clock or at 8 and 4 o’clock without crossing them over the middle of the wheel. — hand positions on the steering wheel
- C11 (TURN-CTRL-03): WHEN steering with one hand to turn while backing up and looking behind, the DRIVER MUST place that hand at the 12 o’clock position on the steering wheel. — hand positions on the steering wheel
- C45 (TURN-JCT-03): WHEN about to turn through a signal-controlled INTERSECTION AND pedestrians or vehicles block the intended path OR about to turn through a signal-controlled INTERSECTION AND there is not enough room to get completely across before the signal turns red, the DRIVER MUST NOT enter the INTERSECTION. — not blocking an intersection is out of scope per scope notes
- C70 (TURN-RNDB-01): WHEN entering a ROUNDABOUT to make a turn, the DRIVER MUST slow on approach, YIELD to all traffic already circulating, and enter heading right only when there is a big enough gap to merge safely. — entering a roundabout is out of scope per scope notes

## Extra (no gold equivalent) (3)

- C46 (TURN-JCT-04): WHEN about to enter an INTERSECTION to turn, the DRIVER MUST look left, right, and ahead for vehicles, bicyclists, and pedestrians and be ready to slow or stop if necessary.
- C78 (TURN-BIKE-02): WHEN about to turn, the BICYCLIST MUST look over the shoulder to make sure the lane is clear.
- C80 (TURN-BIKE-04): WHEN traveling slower than the flow of traffic AND preparing to turn left OR traveling slower than the flow of traffic AND approaching a right turn, the BICYCLIST MAY move away from the right curb or road edge as needed for the turn.

## Covered gold rules (75)

- TURN-SIG-01 ← C1
- TURN-SIG-02 ← C6, C7
- TURN-SIG-03 ← C4
- TURN-SIG-04 ← C5
- TURN-RT-01 ← C27, C44
- TURN-RT-02 ← C28
- TURN-RT-04 ← C29
- TURN-RT-06 ← C30
- TURN-RT-07 ← C31, C27, C44
- TURN-RT-08 ← C27
- TURN-RT-09 ← C32
- TURN-RT-10 ← C24
- TURN-RT-11 ← C53
- TURN-RT-12 ← C54
- TURN-LT-01 ← C33, C44
- TURN-LT-02 ← C34
- TURN-LT-03 ← C35
- TURN-LT-05 ← C36
- TURN-LT-06 ← C37, C38
- TURN-LT-07 ← C38
- TURN-LT-08 ← C39
- TURN-LT-09 ← C33, C37
- TURN-LT-10 ← C33
- TURN-LT-11 ← C40
- TURN-LT-12 ← C41, C37
- TURN-LT-13 ← C41
- TURN-LT-14 ← C44
- TURN-LT-15 ← C42
- TURN-CTL-01 ← C19
- TURN-CTL-02 ← C20, C21
- TURN-CTL-03 ← C21
- TURN-CTL-04 ← C21
- TURN-CTL-05 ← C21
- TURN-CTL-06 ← C25
- TURN-MARK-01 ← C16
- TURN-MARK-02 ← C17
- TURN-GEN-01 ← C12
- TURN-GEN-02 ← C13
- TURN-GEN-03 ← C14
- TURN-GEN-04 ← C15
- TURN-SIGNL-01 ← C51
- TURN-SIGNL-02 ← C52
- TURN-SIGNL-03 ← C55
- TURN-SIGNL-04 ← C56
- TURN-SIGNL-05 ← C57
- TURN-SIGNL-06 ← C58
- TURN-SIGNL-07 ← C59
- TURN-SIGNL-09 ← C27, C31, C33, C37, C41
- TURN-SIGNL-10 ← C61
- TURN-UT-01 ← C8
- TURN-UT-02 ← C16
- TURN-UT-03 ← C62
- TURN-UT-04 ← C63
- TURN-UT-05 ← C64
- TURN-UT-06 ← C59
- TURN-UT-07 ← C65
- TURN-UT-08 ← C64
- TURN-UT-09 ← C66
- TURN-UT-10 ← C67
- TURN-UT-11 ← C68
- TURN-UT-12 ← C69
- TURN-YLD-02 ← C48
- TURN-YLD-03 ← C47
- TURN-YLD-04 ← C50
- TURN-USER-01 ← C75
- TURN-USER-02 ← C76
- TURN-USER-03 ← C74
- TURN-BIKE-01 ← C22
- TURN-BIKE-02 ← C23, C26
- TURN-BIKE-03 ← C26
- TURN-BIKE-04 ← C79
- TURN-BIKE-05 ← C77
- TURN-RAB-01 ← C72
- TURN-RAB-02 ← C73
- TURN-RAB-03 ← C71

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| YIELD | (no gold equivalent) |
| BLIND SPOT | BLIND SPOT |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | LIMIT LINE |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| BIKE LANE | BIKE LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| DOUBLE YELLOW BARRIER | BARRIER |
| U-TURN | U-TURN |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| ROUNDABOUT | ROUNDABOUT |
