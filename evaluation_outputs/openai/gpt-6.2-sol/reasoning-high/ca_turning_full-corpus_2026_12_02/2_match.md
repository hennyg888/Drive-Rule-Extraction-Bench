# Semantic match: ca_turning_full-corpus_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/ca_turning_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 76 covered, 7 partial, 2 missing |
| Extracted rules (95) | 74 match, 0 conflict, 1 duplicate, 13 out of scope, 7 extra |

## Partial gold rules (7)

- **TURN-RT-03** (action; faithfulness): C7 only watches "between the vehicle and the curb"; gold adds pedestrians "crossing the street" and cyclists "riding next to the vehicle".
  - gold: WHEN making a right turn, the DRIVER MUST watch for PEDESTRIANS crossing the street, for PEDESTRIANS, BICYCLISTS and motorcyclists between the vehicle and the curb, and for BICYCLISTS and motorcyclists riding next to the vehicle.
  - C7 (TURN-CTRL-07): WHEN preparing to turn, the DRIVER MUST watch for PEDESTRIANS, BICYCLISTS, and motorcyclists between the vehicle and the curb.
- **TURN-RT-05** (condition; conditions and exceptions): C8 applies "WHEN stopping before a right turn"; gold requires the stop "facing a red light, a red arrow or a stop sign".
  - gold: WHEN about to make a right turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK, UNLESS turning from a DEDICATED RIGHT TURN LANE AND there is no traffic light or sign on the right curb of that lane.
  - C8 (TURN-CTRL-08): WHEN stopping before a right turn or a left turn at an INTERSECTION, the DRIVER MUST stop without crossing the LIMIT LINE, or if there is no LIMIT LINE, stop before entering the CROSSWALK, or if neither is present, stop before entering the INTERSECTION.
  - C37 (TURN-RGHT-07): WHEN making a right turn through a DEDICATED RIGHT TURN LANE, the DRIVER MAY make the turn without stopping even if the signal for straight-through traffic is red, UNLESS a sign or signal governing the right-turn lane requires stopping OR stopping is necessary to YIELD to a PEDESTRIAN in the CROSSWALK.
- **TURN-LT-04** (condition; conditions and exceptions): C8 applies "WHEN stopping before a ... left turn"; gold requires the stop "facing a red light, a red arrow or a stop sign".
  - gold: WHEN about to make a left turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK.
  - C8 (TURN-CTRL-08): WHEN stopping before a right turn or a left turn at an INTERSECTION, the DRIVER MUST stop without crossing the LIMIT LINE, or if there is no LIMIT LINE, stop before entering the CROSSWALK, or if neither is present, stop before entering the INTERSECTION.
- **TURN-LT-14** (condition; conditions and exceptions): C75 limits to a street "of the type marked for either turn"; gold allows the center lane at any such T INTERSECTION.
  - gold: WHEN turning at a T INTERSECTION from a one-way street onto a two-way street, the DRIVER MAY turn either right or left from the center lane.
  - C75 (TURN-YLD-03): WHEN turning at a T INTERSECTION from the center lane of a one-way approach onto a two-way street of the type marked for either turn, the DRIVER MAY turn right or left from the center lane.
- **TURN-SIGNL-08** (condition; scope): C70 covers only "a regulatory left-turn arrow with the word Only"; gold applies to any lane-use sign "for turning only".
  - gold: WHEN a lane-use sign shows that the DRIVER's lane is for turning only, the DRIVER MUST turn in the direction the sign shows.
  - C70 (TURN-TCTL-08): WHEN using a lane governed by a regulatory left-turn arrow with the word Only, the DRIVER MUST turn left from that lane rather than proceed straight or turn right.
- **TURN-UT-03** (strength; strength): C53 says "MAY ONLY make the U-TURN if no vehicles are approaching"; gold says "MAY make a U-TURN", a plain permission.
  - gold: WHEN in a residential district AND no vehicles are approaching the DRIVER within 200 feet, the DRIVER MAY make a U-TURN.
  - C53 (TURN-UTRN-03): WHEN planning a U-TURN in a residential district, the DRIVER MAY ONLY make the U-TURN if no vehicles are approaching within 200 feet.
- **TURN-BIKE-01** (condition; conditions and exceptions): C26 applies only "to prepare for a turn"; gold forbids driving in the BIKE LANE generally, "UNLESS preparing to turn AND within 200 feet".
  - gold: WHEN driving on a road with a BIKE LANE, the DRIVER MUST NOT drive in the BIKE LANE, UNLESS preparing to turn AND within 200 feet of the turn.
  - C26 (TURN-MARK-06): WHEN driving in or entering a BICYCLE LANE to prepare for a turn, the DRIVER MUST NOT use the BICYCLE LANE more than 200 feet before the turn.

## Conflicting extracted rules (0)


## Missing gold rules (2)

- TURN-YLD-05: WHEN entering a road from a driveway, alley or private road, the DRIVER MUST proceed with caution and yield to the traffic already occupying the lanes.
- TURN-BIKE-06: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn.

## Duplicates (1)

- C51 (TURN-UTRN-01): WHEN approaching the place where a U-TURN is planned, the DRIVER SHOULD signal at least 100 feet before the turn. — repeats the 100-foot signaling rule of C33/C42 at weaker SHOULD strength

## Out of scope (13)

- C1 (TURN-CTRL-01): WHEN steering through a turn, the DRIVER SHOULD keep both hands on the steering wheel whenever possible. — hand position on the steering wheel
- C2 (TURN-CTRL-02): WHEN using hand-to-hand steering for a turn, the DRIVER MUST start with hands at 9 and 3 o’clock or 8 and 4 o’clock, maintain those hand positions through the turn, and avoid crossing the hands over the middle of the wheel. — hand-to-hand steering hand positions
- C3 (TURN-CTRL-03): WHEN making a turn at low speed, the DRIVER MUST use hand-over-hand steering by starting at 8 and 4 o’clock, reaching across to grasp the opposite side of the wheel, releasing the other hand, then reaching across the arm still holding the wheel to grip it and pull up. — hand-over-hand steering technique
- C4 (TURN-CTRL-04): WHEN steering with one hand while turning in reverse to see behind the vehicle, the DRIVER MUST place the steering hand at 12 o’clock on the steering wheel. — hand position when steering in reverse
- C10 (TURN-CTRL-10): WHEN preparing to turn at a green light AND PEDESTRIANS or vehicles block the intended path OR preparing to turn at a green light AND there is not enough space to get completely across before the light turns red, the DRIVER MUST NOT enter the INTERSECTION. — not blocking an intersection is out of scope per scope notes
- C16 (TURN-SIGN-02): WHEN signaling a turn AND the vehicle’s signal lights work and are visible, the DRIVER MAY use the vehicle’s signal lights or the corresponding hand-and-arm signal. — choice of hand-and-arm signals
- C17 (TURN-SIGN-03): WHEN signaling a left turn AND the vehicle’s signal lights do not work or are hard to see in bright sunlight, the DRIVER MUST extend the left arm straight out to the left. — hand-and-arm signal
- C18 (TURN-SIGN-04): WHEN signaling a right turn AND the vehicle’s signal lights do not work or are hard to see in bright sunlight, the DRIVER MUST extend the left upper arm out to the left and point the forearm upward. — hand-and-arm signal
- C79 (TURN-ROND-01): WHEN approaching a ROUNDABOUT to turn, the DRIVER MUST slow down. — approaching/entering a roundabout is out of scope per scope notes
- C80 (TURN-ROND-02): WHEN entering a ROUNDABOUT to turn, the DRIVER MUST YIELD to all traffic already in the ROUNDABOUT and enter heading right only when there is a big enough gap to merge safely. — entering a roundabout is out of scope per scope notes
- C81 (TURN-ROND-03): WHEN following a turning path through a ROUNDABOUT, the DRIVER MUST watch for guiding signs and lane markings and travel counterclockwise without stopping or passing while circulating. — circulating in a roundabout is out of scope per scope notes
- C83 (TURN-ROND-05): WHEN the intended turning exit from a ROUNDABOUT has been missed, the DRIVER MUST continue around until reaching that exit again. — missed roundabout exit is out of scope per scope notes
- C90 (TURN-BIKE-01): WHEN signaling a turn, the BICYCLIST MAY hold an arm straight out in the direction of the intended turn. — bicyclist hand-and-arm signal

## Extra (no gold equivalent) (7)

- C67 (TURN-TCTL-05): WHEN an intended turn would enter a road or ramp in the direction controlled by a Do Not Enter sign, the DRIVER MUST NOT turn into that road or ramp.
- C72 (TURN-TCTL-10): WHEN a law enforcement officer or firefighter gives a direction, order, or signal affecting the intended turn, the DRIVER MUST obey it even if it conflicts with existing signs, signals, or laws.
- C77 (TURN-YLD-05): WHEN turning near a PEDESTRIAN using a guide dog or white cane, the DRIVER SHOULD be careful and account for the PEDESTRIAN relying on sound to detect the vehicle.
- C89 (TURN-SHAR-04): WHEN turning into or out of a driveway or alley, the DRIVER MAY drive on or cross the sidewalk to enter or exit the driveway or alley.
- C92 (TURN-BIKE-03): WHEN preparing to turn, the BICYCLIST MUST look over the shoulder to make sure the lane is clear.
- C93 (TURN-BIKE-04): WHEN turning would conflict with a PEDESTRIAN, the BICYCLIST MUST YIELD to the PEDESTRIAN.
- C95 (TURN-BIKE-06): WHEN riding slower than the flow of traffic AND preparing for a left turn or approaching a right turn, the BICYCLIST MAY ride away from the right curb or edge of the road to position for the turn.

## Covered gold rules (76)

- TURN-SIG-01 ← C15
- TURN-SIG-02 ← C33, C42
- TURN-SIG-03 ← C19
- TURN-SIG-04 ← C20
- TURN-RT-01 ← C31
- TURN-RT-02 ← C32
- TURN-RT-04 ← C34
- TURN-RT-06 ← C9
- TURN-RT-07 ← C31, C35
- TURN-RT-08 ← C31
- TURN-RT-09 ← C39
- TURN-RT-10 ← C28
- TURN-RT-11 ← C37
- TURN-RT-12 ← C38
- TURN-LT-01 ← C40, C49
- TURN-LT-02 ← C41
- TURN-LT-03 ← C43
- TURN-LT-05 ← C9
- TURN-LT-06 ← C44, C45
- TURN-LT-07 ← C45
- TURN-LT-08 ← C46
- TURN-LT-09 ← C40, C44
- TURN-LT-10 ← C40
- TURN-LT-11 ← C48
- TURN-LT-12 ← C44, C49
- TURN-LT-13 ← C49
- TURN-LT-15 ← C50
- TURN-CTL-01 ← C23
- TURN-CTL-02 ← C24, C25
- TURN-CTL-03 ← C25
- TURN-CTL-04 ← C25
- TURN-CTL-05 ← C25
- TURN-CTL-06 ← C25
- TURN-MARK-01 ← C21
- TURN-MARK-02 ← C22
- TURN-GEN-01 ← C5
- TURN-GEN-02 ← C6
- TURN-GEN-03 ← C11
- TURN-GEN-04 ← C12
- TURN-GEN-05 ← C13
- TURN-GEN-06 ← C14
- TURN-SIGNL-01 ← C36
- TURN-SIGNL-02 ← C63
- TURN-SIGNL-03 ← C47
- TURN-SIGNL-04 ← C64
- TURN-SIGNL-05 ← C65
- TURN-SIGNL-06 ← C66
- TURN-SIGNL-07 ← C69
- TURN-SIGNL-09 ← C29
- TURN-SIGNL-10 ← C71
- TURN-UT-01 ← C52
- TURN-UT-02 ← C21
- TURN-UT-04 ← C54
- TURN-UT-05 ← C55
- TURN-UT-06 ← C56
- TURN-UT-07 ← C57
- TURN-UT-08 ← C58
- TURN-UT-09 ← C59
- TURN-UT-10 ← C60
- TURN-UT-11 ← C61
- TURN-UT-12 ← C62
- TURN-UT-13 ← C68
- TURN-YLD-01 ← C73
- TURN-YLD-02 ← C76
- TURN-YLD-03 ← C74
- TURN-YLD-04 ← C78
- TURN-USER-01 ← C87
- TURN-USER-02 ← C88
- TURN-USER-03 ← C86
- TURN-BIKE-02 ← C27
- TURN-BIKE-03 ← C30
- TURN-BIKE-04 ← C94
- TURN-BIKE-05 ← C91
- TURN-RAB-01 ← C84
- TURN-RAB-02 ← C85
- TURN-RAB-03 ← C82

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| INTERSECTION | INTERSECTION |
| T INTERSECTION | T INTERSECTION |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | LIMIT LINE |
| BLIND SPOTS | BLIND SPOT |
| YIELD | (no gold equivalent) |
| U-TURN | U-TURN |
| DOUBLE YELLOW BARRIER | BARRIER |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| BICYCLE LANE | BIKE LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| ROUNDABOUT | ROUNDABOUT |
