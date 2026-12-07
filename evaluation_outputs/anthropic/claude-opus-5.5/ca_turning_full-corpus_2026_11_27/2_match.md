# Semantic match: ca_turning_full-corpus_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_turning_full-corpus_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261206-153723-eval-match-all` |
| Gold rules | 68 covered, 15 partial, 2 missing |
| Extracted rules (93) | 83 match, 0 conflict, 0 duplicate, 8 out of scope, 2 extra |

## Partial gold rules (15)

- **TURN-RT-01** (exception; conditions and exceptions): C7 has no exception; gold adds "UNLESS signs or arrows indicate... more than one lane OR... center lane at a T INTERSECTION".
  - gold: WHEN preparing to make a right turn, the DRIVER MUST drive close to the right edge of the road, UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C7 (TURN-RT-01): WHEN preparing to make a right turn, the DRIVER MUST drive close to the right edge of the road.
- **TURN-RT-03** (action; faithfulness): C9 omits PEDESTRIANS between vehicle and curb; gold says "for PEDESTRIANS, BICYCLISTS and motorcyclists between the vehicle and the curb".
  - gold: WHEN making a right turn, the DRIVER MUST watch for PEDESTRIANS crossing the street, for PEDESTRIANS, BICYCLISTS and motorcyclists between the vehicle and the curb, and for BICYCLISTS and motorcyclists riding next to the vehicle.
  - C9 (TURN-RT-03): WHEN making a right turn, the DRIVER MUST watch for PEDESTRIANS crossing the street and for CYCLISTS and motorcyclists between the vehicle and the curb or riding next to the vehicle.
- **TURN-RT-05** (condition; conditions and exceptions): C11 requires a stop on every right turn; gold limits it to "facing a red light, a red arrow or a stop sign".
  - gold: WHEN about to make a right turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK, UNLESS turning from a DEDICATED RIGHT TURN LANE AND there is no traffic light or sign on the right curb of that lane.
  - C11 (TURN-RT-05): WHEN making a right turn at an INTERSECTION, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK, UNLESS turning from a DEDICATED RIGHT TURN LANE with no traffic light or sign requiring a stop.
- **TURN-RT-07** (exception; conditions and exceptions): C13 lacks exceptions; gold allows sign-indicated lanes "UNLESS turning from a one-way street onto a one-way street OR... center lane at a T INTERSECTION".
  - gold: WHEN making a right turn, the DRIVER MUST begin and end the turn in the lane closest to the right edge of the road, or in a lane that signs or arrows indicate, without turning wide into another lane, UNLESS turning from a one-way street onto a one-way street OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C13 (TURN-RT-07): WHEN making a right turn, the DRIVER MUST begin and end the turn in the lane closest to the right edge of the road without turning wide into another lane.
- **TURN-RT-08** (exception; conditions and exceptions): C14 has no exception; gold adds "UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane".
  - gold: WHEN making a right turn from a one-way street onto a one-way street, the DRIVER MUST start the turn in the far-right lane, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
  - C14 (TURN-RT-08): WHEN making a right turn from a one-way street onto a one-way street, the DRIVER MUST start the turn in the far-right lane.
- **TURN-LT-01** (exception; conditions and exceptions): C19 has no exception; gold adds "UNLESS signs or arrows indicate... more than one lane OR... center lane at a T INTERSECTION".
  - gold: WHEN preparing to make a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane, UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C19 (TURN-LT-01): WHEN preparing to make a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane.
- **TURN-LT-04** (condition; conditions and exceptions): C22 requires a stop on every left turn; gold limits it to "facing a red light, a red arrow or a stop sign".
  - gold: WHEN about to make a left turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK.
  - C22 (TURN-LT-04): WHEN making a left turn at an INTERSECTION, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK.
- **TURN-LT-06** (action; faithfulness): C24 omits gold's "without turning the steering wheel too soon and entering the lane of oncoming vehicles".
  - gold: WHEN making a left turn, the DRIVER MUST proceed into the INTERSECTION while turning, without turning the steering wheel too soon and entering the lane of oncoming vehicles, and complete the turn in the left lane, or in any open lane when the street being entered is one-way with three or more lanes in the DRIVER's direction of travel, or in a lane that signs or arrows indicate.
  - C24 (TURN-LT-06): WHEN making a left turn, the DRIVER MUST proceed into the INTERSECTION while turning and complete the turn in the left lane.
  - C29 (TURN-LT-11): WHEN making a left turn onto a one-way street AND there are three or more lanes in the DRIVER's direction of travel, the DRIVER MAY end the turn in any lane that is open.
  - C59 (TURN-SIGNL-09): WHEN signs or arrows indicate that a turn can be made from or end in more than one lane, the DRIVER MAY turn from or end the turn in any of the indicated lanes.
- **TURN-LT-09** (exception; conditions and exceptions): C27 has no exception; gold adds "UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane".
  - gold: WHEN making a left turn from a two-way street onto a two-way street, the DRIVER MUST start the turn in the left lane closest to the middle of the street and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
  - C27 (TURN-LT-09): WHEN making a left turn from a two-way street onto a two-way street, the DRIVER MUST start the turn in the left lane closest to the middle of the street and end it in the left lane closest to the middle of the street going in the vehicle's direction.
- **TURN-LT-10** (exception; conditions and exceptions): C28 has no exception; gold adds "UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane".
  - gold: WHEN making a left turn from a two-way street onto a one-way street, the DRIVER MUST start the turn from the lane closest to the middle of the two-way street (the far-left lane), UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
  - C28 (TURN-LT-10): WHEN making a left turn from a two-way street onto a one-way street, the DRIVER MUST start the turn from the lane closest to the middle of the street.
- **TURN-LT-12** (exception; conditions and exceptions): C30 has no exception; gold adds "UNLESS signs or arrows indicate... OR... center lane at a T INTERSECTION".
  - gold: WHEN making a left turn from a one-way street onto a two-way street, the DRIVER MUST start the turn from the far-left lane and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C30 (TURN-LT-12): WHEN making a left turn from a one-way street onto a two-way street, the DRIVER MUST start the turn from the far-left lane and end it in the left lane closest to the middle of the street going in the vehicle's direction.
- **TURN-LT-13** (exception; conditions and exceptions): C31 has no exception; gold adds "UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane".
  - gold: WHEN making a left turn from a one-way street onto a one-way street, the DRIVER MUST start the turn from the far-left lane, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
  - C31 (TURN-LT-13): WHEN making a left turn from a one-way street onto a one-way street, the DRIVER MUST start the turn from the far-left lane.
- **TURN-YLD-01** (condition; conditions and exceptions): C74 limits yielding to "PEDESTRIANS in a CROSSWALK"; gold says "whether or not in a CROSSWALK".
  - gold: WHEN turning, the DRIVER MUST yield to PEDESTRIANS crossing the road, whether or not in a CROSSWALK.
  - C74 (TURN-YLD-01): WHEN turning, the DRIVER MUST YIELD to PEDESTRIANS in a CROSSWALK.
- **TURN-YLD-04** (strength; strength): C77 says "SHOULD be careful and give the PEDESTRIAN the RIGHT-OF-WAY"; gold says "MUST give the PEDESTRIAN the RIGHT-OF-WAY".
  - gold: WHEN turning AND there is a PEDESTRIAN using a guide dog or white cane, the DRIVER MUST give the PEDESTRIAN the RIGHT-OF-WAY.
  - C77 (TURN-YLD-04): WHEN turning AND a PEDESTRIAN using a guide dog or white cane is nearby, the DRIVER SHOULD be careful and give the PEDESTRIAN the RIGHT-OF-WAY, especially when driving a hybrid or electric vehicle.
- **TURN-RAB-02** (action; faithfulness): C92 says "MUST enter" without a lane; gold says "MUST enter in the left lane".
  - gold: WHEN turning left at a ROUNDABOUT with multiple lanes, the DRIVER MUST enter in the left lane and continue driving counter-clockwise until reaching the exit to the left.
  - C92 (TURN-RAB-02): WHEN turning left at a ROUNDABOUT with multiple lanes, the DRIVER MUST enter and continue driving counter-clockwise until reaching the exit in the chosen direction.

## Conflicting extracted rules (0)


## Missing gold rules (2)

- TURN-YLD-05: WHEN entering a road from a driveway, alley or private road, the DRIVER MUST proceed with caution and yield to the traffic already occupying the lanes.
- TURN-BIKE-06: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn.

## Duplicates (0)

None.

## Out of scope (8)

- C5 (TURN-SIG-05): WHEN turning AND the vehicle's signal lights are not functioning OR bright sunlight makes the signal lights hard to see, the DRIVER MUST signal with hand-and-arm positions: the left arm extended straight out for a left turn, the left arm bent upward at the elbow for a right turn. — hand-and-arm signals are human-only actions
- C6 (TURN-SIG-06): WHEN planning to turn, the CYCLIST MAY signal the turn with an arm held straight out, pointing in the direction of the turn. — cyclist arm signal is a hand signal, human-only
- C46 (TURN-GEN-05): WHEN turning at low speeds, the DRIVER MUST use HAND-OVER-HAND STEERING. — hand positions on the steering wheel are human-only
- C47 (TURN-GEN-06): WHEN using HAND-TO-HAND STEERING AND making a turn, the DRIVER MUST keep the hands at 9 and 3 o'clock or 8 and 4 o'clock without crossing them over the middle of the steering wheel. — hand positions on the steering wheel are human-only
- C48 (TURN-GEN-07): WHEN turning while backing up AND steering with one hand to see behind, the DRIVER MUST place the steering hand at the 12 o'clock position on the steering wheel. — hand position on the steering wheel is human-only
- C80 (TURN-USER-03): WHEN following a large vehicle AND about to pass it, the DRIVER MUST look at the large vehicle's turn signals before starting to pass. — large vehicle turn signals before passing belongs to the overtaking set
- C82 (TURN-USER-05): WHEN the driver ahead is signaling a left turn, the DRIVER MUST NOT pass that vehicle on the left. — passing a left-turning driver belongs to the overtaking set
- C83 (TURN-USER-06): WHEN the driver ahead is turning left AND the DRIVER can safely pass on the right, the DRIVER MAY pass on the right. — passing a left-turning driver on the right belongs to the overtaking set

## Extra (no gold equivalent) (2)

- C89 (TURN-BIKE-06): WHEN about to turn, the CYCLIST MUST look over the shoulder to make sure the lane is clear.
- C90 (TURN-BIKE-07): WHEN traveling slower than the flow of traffic AND preparing to make a left turn OR approaching a right turn, the CYCLIST MAY ride away from the right curb or edge of the road.

## Covered gold rules (68)

- TURN-SIG-01 ← C1
- TURN-SIG-02 ← C2
- TURN-SIG-03 ← C3
- TURN-SIG-04 ← C4
- TURN-RT-02 ← C8
- TURN-RT-04 ← C10
- TURN-RT-06 ← C12
- TURN-RT-09 ← C15
- TURN-RT-10 ← C16
- TURN-RT-11 ← C17
- TURN-RT-12 ← C18
- TURN-LT-02 ← C20
- TURN-LT-03 ← C21
- TURN-LT-05 ← C23
- TURN-LT-07 ← C25
- TURN-LT-08 ← C26
- TURN-LT-11 ← C29
- TURN-LT-14 ← C32
- TURN-LT-15 ← C33
- TURN-CTL-01 ← C34
- TURN-CTL-02 ← C35
- TURN-CTL-03 ← C36
- TURN-CTL-04 ← C37
- TURN-CTL-05 ← C38
- TURN-CTL-06 ← C39
- TURN-MARK-01 ← C40
- TURN-MARK-02 ← C41
- TURN-GEN-01 ← C42
- TURN-GEN-02 ← C43
- TURN-GEN-03 ← C44
- TURN-GEN-04 ← C45
- TURN-GEN-05 ← C49
- TURN-GEN-06 ← C50
- TURN-SIGNL-01 ← C51
- TURN-SIGNL-02 ← C52
- TURN-SIGNL-03 ← C53
- TURN-SIGNL-04 ← C54
- TURN-SIGNL-05 ← C55
- TURN-SIGNL-06 ← C56
- TURN-SIGNL-07 ← C57
- TURN-SIGNL-08 ← C58
- TURN-SIGNL-09 ← C59
- TURN-SIGNL-10 ← C60
- TURN-UT-01 ← C61
- TURN-UT-02 ← C62
- TURN-UT-03 ← C63
- TURN-UT-04 ← C64
- TURN-UT-05 ← C65
- TURN-UT-06 ← C66
- TURN-UT-07 ← C67
- TURN-UT-08 ← C68
- TURN-UT-09 ← C69
- TURN-UT-10 ← C70
- TURN-UT-11 ← C71
- TURN-UT-12 ← C72
- TURN-UT-13 ← C73
- TURN-YLD-02 ← C75
- TURN-YLD-03 ← C76
- TURN-USER-01 ← C78
- TURN-USER-02 ← C79
- TURN-USER-03 ← C81
- TURN-BIKE-01 ← C84
- TURN-BIKE-02 ← C85
- TURN-BIKE-03 ← C86
- TURN-BIKE-04 ← C87
- TURN-BIKE-05 ← C88
- TURN-RAB-01 ← C91
- TURN-RAB-03 ← C93

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| INTERSECTION | INTERSECTION |
| T INTERSECTION | T INTERSECTION |
| LIMIT LINE | LIMIT LINE |
| CROSSWALK | CROSSWALK |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| U-TURN | U-TURN |
| BIKE LANE | BIKE LANE |
| PUBLIC TRANSIT BUS LANE | PUBLIC TRANSIT BUS LANE |
| BARRIER | BARRIER |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| ROUNDABOUT | ROUNDABOUT |
| LIGHT RAIL VEHICLE | LIGHT RAIL VEHICLE |
| YIELD | (no gold equivalent) |
| RIGHT-OF-WAY | RIGHT-OF-WAY |
| BLIND SPOT | BLIND SPOT |
| HAND-OVER-HAND STEERING | (no gold equivalent) |
| HAND-TO-HAND STEERING | (no gold equivalent) |
