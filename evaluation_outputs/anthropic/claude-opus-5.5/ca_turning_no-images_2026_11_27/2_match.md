# Semantic match: ca_turning_no-images_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_turning_no-images_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · turning · no-images |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 62 covered, 17 partial, 6 missing |
| Extracted rules (93) | 83 match, 0 conflict, 1 duplicate, 6 out of scope, 3 extra |

## Partial gold rules (17)

- **TURN-SIG-04** (strength; strength): C5 says "SHOULD turn off the signal"; gold says "MUST turn off the turn signal".
  - gold: WHEN the turn signal is no longer needed, the DRIVER MUST turn off the turn signal.
  - C5 (TURN-GEN-05): WHEN a turn signal is no longer needed, the DRIVER SHOULD turn off the signal.
- **TURN-RT-01** (exception; conditions and exceptions): C16 has no exception; gold adds "UNLESS signs or arrows indicate ... more than one lane OR ... center lane at a T INTERSECTION".
  - gold: WHEN preparing to make a right turn, the DRIVER MUST drive close to the right edge of the road, UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C16 (TURN-RT-01): WHEN preparing to make a right turn, the DRIVER MUST drive close to the right edge of the road.
- **TURN-RT-05** (condition; conditions and exceptions): C20 requires stopping on every right turn at an intersection; gold limits it to "facing a red light, a red arrow or a stop sign".
  - gold: WHEN about to make a right turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK, UNLESS turning from a DEDICATED RIGHT TURN LANE AND there is no traffic light or sign on the right curb of that lane.
  - C20 (TURN-RT-05): WHEN making a right turn at an INTERSECTION, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK.
  - C25 (TURN-RT-10): WHEN turning right from a DEDICATED RIGHT TURN LANE, the DRIVER MAY make the turn without stopping, even if there is a red light for vehicles going straight through the INTERSECTION.
- **TURN-RT-07** (exception; conditions and exceptions): C22 lacks the exception "the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street".
  - gold: WHEN making a right turn, the DRIVER MUST begin and end the turn in the lane closest to the right edge of the road, or in a lane that signs or arrows indicate, without turning wide into another lane, UNLESS turning from a one-way street onto a one-way street OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C22 (TURN-RT-07): WHEN making a right turn, the DRIVER MUST begin and end the turn in the lane closest to the right edge of the road and not swing wide into another lane, UNLESS turning from a one-way street onto a one-way street OR signs or arrows indicate that the turn may end in more than one lane.
- **TURN-RT-08** (exception; conditions and exceptions): C74 states start "in the far-right lane" without gold's "UNLESS signs or arrows indicate ... more than one lane".
  - gold: WHEN making a right turn from a one-way street onto a one-way street, the DRIVER MUST start the turn in the far-right lane, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
  - C74 (TURN-LANE-07): WHEN turning right from a one-way street onto a one-way street AND it is safe, the DRIVER MAY end the turn in any lane, having started it in the far-right lane.
- **TURN-LT-01** (exception; conditions and exceptions): C27 has no exception; gold adds "UNLESS signs or arrows indicate ... more than one lane OR ... center lane at a T INTERSECTION".
  - gold: WHEN preparing to make a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane, UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C27 (TURN-LT-01): WHEN preparing to make a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane.
- **TURN-LT-04** (condition; conditions and exceptions): C30 requires stopping on every left turn at an intersection; gold limits it to "facing a red light, a red arrow or a stop sign".
  - gold: WHEN about to make a left turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK.
  - C30 (TURN-LT-04): WHEN making a left turn at an INTERSECTION, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK.
- **TURN-LT-06** (action; faithfulness): C32 omits gold's "without turning the steering wheel too soon and entering the lane of oncoming vehicles".
  - gold: WHEN making a left turn, the DRIVER MUST proceed into the INTERSECTION while turning, without turning the steering wheel too soon and entering the lane of oncoming vehicles, and complete the turn in the left lane, or in any open lane when the street being entered is one-way with three or more lanes in the DRIVER's direction of travel, or in a lane that signs or arrows indicate.
  - C32 (TURN-LT-06): WHEN making a left turn, the DRIVER MUST proceed into the INTERSECTION while turning so as to complete the turn in the left lane.
  - C73 (TURN-LANE-06): WHEN turning left onto a one-way street AND there are three or more lanes in the DRIVER's direction of travel, the DRIVER MAY end the turn in any lane that is open.
  - C77 (TURN-LANE-10): WHEN signs or arrows indicate that a turn can be made from or ended in more than one lane, the DRIVER MAY turn from or end the turn in the lanes the signs or arrows indicate.
- **TURN-LT-09** (exception; conditions and exceptions): C69 has no exception; gold adds "UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane".
  - gold: WHEN making a left turn from a two-way street onto a two-way street, the DRIVER MUST start the turn in the left lane closest to the middle of the street and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
  - C69 (TURN-LANE-02): WHEN turning left from a two-way street onto a two-way street, the DRIVER MUST start the turn in the left lane closest to the middle of the street and end it in the left lane closest to the middle of the street going in the vehicle's direction.
- **TURN-LT-10** (exception; conditions and exceptions): C70 has no exception; gold adds "UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane".
  - gold: WHEN making a left turn from a two-way street onto a one-way street, the DRIVER MUST start the turn from the lane closest to the middle of the two-way street (the far-left lane), UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
  - C70 (TURN-LANE-03): WHEN turning left from a two-way street onto a one-way street, the DRIVER MUST start the turn from the lane closest to the middle of the street (far-left lane).
- **TURN-LT-12** (exception; conditions and exceptions): C71 has no exception; gold adds "UNLESS signs or arrows indicate ... OR ... center lane at a T INTERSECTION".
  - gold: WHEN making a left turn from a one-way street onto a two-way street, the DRIVER MUST start the turn from the far-left lane and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C71 (TURN-LANE-04): WHEN turning left from a one-way street onto a two-way street, the DRIVER MUST start the turn from the far-left lane and end it in the left lane closest to the middle of the street going in the vehicle's direction.
- **TURN-LT-13** (exception; conditions and exceptions): C72 has no exception; gold adds "UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane".
  - gold: WHEN making a left turn from a one-way street onto a one-way street, the DRIVER MUST start the turn from the far-left lane, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
  - C72 (TURN-LANE-05): WHEN turning left from a one-way street onto a one-way street, the DRIVER MUST start the turn from the far-left lane.
- **TURN-CTL-06** (action; faithfulness): C44 only says "respect the RIGHT-OF-WAY of any vehicle, CYCLIST, or motorcyclist"; gold adds "and yield to PEDESTRIANS".
  - gold: WHEN entering a two-way CENTER LEFT TURN LANE, the DRIVER MUST respect the RIGHT-OF-WAY of any vehicle, BICYCLIST or motorcyclist already in the lane and yield to PEDESTRIANS.
  - C44 (TURN-CTL-04): WHEN entering a CENTER LEFT TURN LANE, the DRIVER MUST respect the RIGHT-OF-WAY of any vehicle, CYCLIST, or motorcyclist already in the lane.
- **TURN-YLD-01** (condition; conditions and exceptions): C15 applies only when "a PEDESTRIAN is in a CROSSWALK"; gold says "whether or not in a CROSSWALK".
  - gold: WHEN turning, the DRIVER MUST yield to PEDESTRIANS crossing the road, whether or not in a CROSSWALK.
  - C15 (TURN-GEN-15): WHEN turning AND a PEDESTRIAN is in a CROSSWALK, the DRIVER MUST YIELD to the PEDESTRIAN.
- **TURN-YLD-03** (condition; conditions and exceptions): C76 applies at any T intersection; gold limits it to a T INTERSECTION "without stop or yield signs".
  - gold: WHEN turning from the ending road at a T INTERSECTION without stop or yield signs, the DRIVER MUST yield to vehicles, BICYCLISTS and PEDESTRIANS on the through road.
  - C76 (TURN-LANE-09): WHEN turning at a T-shaped INTERSECTION from the road that ends onto the through road, the DRIVER MUST YIELD to vehicles, CYCLISTS and PEDESTRIANS going straight on the through road.
- **TURN-BIKE-01** (condition; conditions and exceptions): C78 only applies "WHEN preparing to turn"; gold forbids driving in the BIKE LANE generally "UNLESS preparing to turn AND within 200 feet".
  - gold: WHEN driving on a road with a BIKE LANE, the DRIVER MUST NOT drive in the BIKE LANE, UNLESS preparing to turn AND within 200 feet of the turn.
  - C78 (TURN-LANE-11): WHEN preparing to turn AND a BIKE LANE runs along the DRIVER's lane on the side of the turn, the DRIVER MUST NOT drive in the BIKE LANE more than 200 feet before the turn.
- **TURN-RAB-02** (action; faithfulness): C92 says only "enter and continue driving counter-clockwise"; gold requires to "enter in the left lane".
  - gold: WHEN turning left at a ROUNDABOUT with multiple lanes, the DRIVER MUST enter in the left lane and continue driving counter-clockwise until reaching the exit to the left.
  - C92 (TURN-RND-02): WHEN turning left at a ROUNDABOUT, the DRIVER MUST enter and continue driving counter-clockwise until reaching the exit in the chosen direction.

## Conflicting extracted rules (0)


## Missing gold rules (6)

- TURN-SIGNL-07: WHEN a regulatory sign prohibits a turn, the DRIVER MUST NOT make the prohibited turn.
- TURN-SIGNL-08: WHEN a lane-use sign shows that the DRIVER's lane is for turning only, the DRIVER MUST turn in the direction the sign shows.
- TURN-SIGNL-10: WHEN turning left on a solid green light AND a left-turn-yield-on-green sign is posted, the DRIVER MUST yield to oncoming traffic before turning.
- TURN-YLD-04: WHEN turning AND there is a PEDESTRIAN using a guide dog or white cane, the DRIVER MUST give the PEDESTRIAN the RIGHT-OF-WAY.
- TURN-YLD-05: WHEN entering a road from a driveway, alley or private road, the DRIVER MUST proceed with caution and yield to the traffic already occupying the lanes.
- TURN-BIKE-06: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn.

## Duplicates (1)

- C68 (TURN-LANE-01): WHEN planning to turn left on a road with more than one lane in the DRIVER's direction, the DRIVER SHOULD use the left lane. — repeats C27 at the weaker SHOULD strength

## Out of scope (6)

- C4 (TURN-GEN-04): WHEN signaling a turn AND the signal lights are not functioning OR bright sunlight makes the signal lights hard to see, the DRIVER MUST use hand-and-arm signals. — hand-and-arm signals are carried out only by a human
- C10 (TURN-GEN-10): WHEN turning using hand-to-hand (push/pull) steering, the DRIVER MUST keep the hands at 9 and 3 o'clock or 8 and 4 o'clock without crossing them over the middle of the steering wheel. — hand positions on the steering wheel
- C11 (TURN-GEN-11): WHEN turning at low speeds, the DRIVER MUST use hand-over-hand steering, starting with the hands at 8 and 4 o'clock. — hand positions on the steering wheel
- C12 (TURN-GEN-12): WHEN turning while backing up to see behind the vehicle, the DRIVER MAY steer with one hand placed at the 12 o'clock position on the steering wheel. — hand positions on the steering wheel
- C84 (TURN-USER-05): WHEN following a large vehicle AND about to start to pass it, the DRIVER MUST look at its turn signals before starting to pass. — large vehicle turn signals before passing belong to the overtaking set
- C88 (TURN-USER-09): WHEN signaling a turn, the CYCLIST MAY hold the arm straight out, pointing in the direction of the planned turn. — hand-and-arm signal by a cyclist, a human-only action

## Extra (no gold equivalent) (3)

- C81 (TURN-USER-02): WHEN turning AND a PEDESTRIAN using a guide dog or white cane may be nearby, the DRIVER SHOULD be careful.
- C87 (TURN-USER-08): WHEN about to turn, the CYCLIST MUST look over the shoulder to make sure the lane is clear.
- C90 (TURN-USER-11): WHEN traveling slower than the flow of traffic AND preparing to make a left turn OR approaching a right turn, the CYCLIST MAY ride away from the right curb or edge of the road.

## Covered gold rules (62)

- TURN-SIG-01 ← C1
- TURN-SIG-02 ← C2
- TURN-SIG-03 ← C3
- TURN-RT-02 ← C17
- TURN-RT-03 ← C18
- TURN-RT-04 ← C19
- TURN-RT-06 ← C21
- TURN-RT-09 ← C74
- TURN-RT-10 ← C24
- TURN-RT-11 ← C25, C26
- TURN-RT-12 ← C26
- TURN-LT-02 ← C28
- TURN-LT-03 ← C29
- TURN-LT-05 ← C31
- TURN-LT-07 ← C33
- TURN-LT-08 ← C34, C35
- TURN-LT-11 ← C73
- TURN-LT-14 ← C75
- TURN-LT-15 ← C36
- TURN-CTL-01 ← C41
- TURN-CTL-02 ← C42, C43
- TURN-CTL-03 ← C45
- TURN-CTL-04 ← C46
- TURN-CTL-05 ← C47, C48
- TURN-MARK-01 ← C39
- TURN-MARK-02 ← C40
- TURN-GEN-01 ← C8
- TURN-GEN-02 ← C9
- TURN-GEN-03 ← C6
- TURN-GEN-04 ← C7
- TURN-GEN-05 ← C13
- TURN-GEN-06 ← C14
- TURN-SIGNL-01 ← C23
- TURN-SIGNL-02 ← C49, C50
- TURN-SIGNL-03 ← C38, C30
- TURN-SIGNL-04 ← C51, C52
- TURN-SIGNL-05 ← C53
- TURN-SIGNL-06 ← C54
- TURN-SIGNL-09 ← C77
- TURN-UT-01 ← C55
- TURN-UT-02 ← C56
- TURN-UT-03 ← C57
- TURN-UT-04 ← C58
- TURN-UT-05 ← C59
- TURN-UT-06 ← C60
- TURN-UT-07 ← C61
- TURN-UT-08 ← C62
- TURN-UT-09 ← C63
- TURN-UT-10 ← C64
- TURN-UT-11 ← C65
- TURN-UT-12 ← C66
- TURN-UT-13 ← C67
- TURN-YLD-02 ← C37
- TURN-USER-01 ← C82
- TURN-USER-02 ← C83
- TURN-USER-03 ← C85
- TURN-BIKE-02 ← C79
- TURN-BIKE-03 ← C80
- TURN-BIKE-04 ← C86
- TURN-BIKE-05 ← C89
- TURN-RAB-01 ← C91
- TURN-RAB-03 ← C93

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| INTERSECTION | INTERSECTION |
| LIMIT LINE | LIMIT LINE |
| CROSSWALK | CROSSWALK |
| U-TURN | U-TURN |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| BIKE LANE | BIKE LANE |
| YIELD | (no gold equivalent) |
| RIGHT-OF-WAY | RIGHT-OF-WAY |
| BLIND SPOT | BLIND SPOT |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| ROUNDABOUT | ROUNDABOUT |
| BARRIER | BARRIER |
