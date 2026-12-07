# Semantic match: ca_turning_full-corpus_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_turning_full-corpus_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 45 covered, 19 partial, 21 missing |
| Extracted rules (67) | 62 match, 0 conflict, 2 duplicate, 0 out of scope, 3 extra |

## Partial gold rules (19)

- **TURN-RT-01** (exception; conditions and exceptions): C16 has no exception; gold adds "UNLESS signs or arrows indicate... more than one lane OR... center lane at a T INTERSECTION".
  - gold: WHEN preparing to make a right turn, the DRIVER MUST drive close to the right edge of the road, UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C16 (TURN-RGT-01): WHEN making a right turn, the DRIVER MUST drive close to the right edge of the road.
- **TURN-RT-03** (action; faithfulness): C6 only watches "between the vehicle and the curb"; gold also requires watching "PEDESTRIANS crossing the street" and bicyclists "riding next to the vehicle".
  - gold: WHEN making a right turn, the DRIVER MUST watch for PEDESTRIANS crossing the street, for PEDESTRIANS, BICYCLISTS and motorcyclists between the vehicle and the curb, and for BICYCLISTS and motorcyclists riding next to the vehicle.
  - C6 (TURN-GEN-06): WHEN making a turn, the DRIVER MUST watch for pedestrians, motorcycles, and bicycles between the vehicle and the curb.
- **TURN-RT-05** (exception; conditions and exceptions): C4 lacks gold's exception "UNLESS turning from a DEDICATED RIGHT TURN LANE AND there is no traffic light or sign".
  - gold: WHEN about to make a right turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK, UNLESS turning from a DEDICATED RIGHT TURN LANE AND there is no traffic light or sign on the right curb of that lane.
  - C4 (TURN-GEN-04): WHEN stopping at an intersection to make a turn, the DRIVER MUST stop behind the LIMIT LINE, or before the crosswalk if there is no LIMIT LINE, or before entering the intersection if there is no crosswalk.
- **TURN-RT-06** (condition; conditions and exceptions): C21 applies only "at a stop"; gold applies whenever "about to make a right turn".
  - gold: WHEN about to make a right turn, the DRIVER MUST look left, right and left again and turn only when it is safe.
  - C21 (TURN-RGT-06): WHEN making a right turn at a stop, the DRIVER MUST look both ways (left-right-left) and turn when safe.
- **TURN-RT-07** (exception; conditions and exceptions): C56 has no exceptions; gold excepts "one-way street onto a one-way street", the T INTERSECTION center lane, and signed lanes.
  - gold: WHEN making a right turn, the DRIVER MUST begin and end the turn in the lane closest to the right edge of the road, or in a lane that signs or arrows indicate, without turning wide into another lane, UNLESS turning from a one-way street onto a one-way street OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C56 (TURN-TYP-02): WHEN making a right turn, the DRIVER MUST begin and end the turn in the lane closest to the right edge of the road without swinging wide into another lane.
- **TURN-RT-08** (exception; conditions and exceptions): C62 lacks gold's "UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane".
  - gold: WHEN making a right turn from a one-way street onto a one-way street, the DRIVER MUST start the turn in the far-right lane, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
  - C62 (TURN-TYP-08): WHEN turning right from a one-way street onto a one-way street, the DRIVER MUST start the turn in the far-right lane.
- **TURN-LT-01** (exception; conditions and exceptions): C26 has no exception; gold adds "UNLESS signs or arrows indicate... more than one lane OR... center lane at a T INTERSECTION".
  - gold: WHEN preparing to make a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane, UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C26 (TURN-LFT-02): WHEN making a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane.
- **TURN-LT-05** (condition; conditions and exceptions): C30 applies only "at a stop"; gold applies whenever "about to make a left turn".
  - gold: WHEN about to make a left turn, the DRIVER MUST look left, right and left again and begin the turn only when it is safe.
  - C30 (TURN-LFT-06): WHEN making a left turn at a stop, the DRIVER MUST look both ways (left-right-left) and begin the turn when safe.
- **TURN-LT-06** (action; faithfulness): C31 only says "complete the turn in the left lane"; gold also requires proceeding into the intersection "without turning the steering wheel too soon".
  - gold: WHEN making a left turn, the DRIVER MUST proceed into the INTERSECTION while turning, without turning the steering wheel too soon and entering the lane of oncoming vehicles, and complete the turn in the left lane, or in any open lane when the street being entered is one-way with three or more lanes in the DRIVER's direction of travel, or in a lane that signs or arrows indicate.
  - C31 (TURN-LFT-07): WHEN making a left turn, the DRIVER MUST complete the turn in the left lane.
- **TURN-LT-09** (exception; conditions and exceptions): C55 lacks gold's "UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane".
  - gold: WHEN making a left turn from a two-way street onto a two-way street, the DRIVER MUST start the turn in the left lane closest to the middle of the street and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
  - C55 (TURN-TYP-01): WHEN turning left from a two-way street, the DRIVER MUST start the turn in the left lane closest to the middle of the street and complete the turn in the left lane closest to the middle of the street going in the direction of travel.
- **TURN-LT-10** (exception; conditions and exceptions): C57 lacks gold's "UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane".
  - gold: WHEN making a left turn from a two-way street onto a one-way street, the DRIVER MUST start the turn from the lane closest to the middle of the two-way street (the far-left lane), UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
  - C57 (TURN-TYP-03): WHEN turning left from a two-way street onto a one-way street, the DRIVER MUST start the turn from the lane closest to the middle of the street (far-left lane).
- **TURN-LT-12** (exception; conditions and exceptions): C59 has no exceptions; gold adds signs/arrows and "center lane at a T INTERSECTION" exceptions.
  - gold: WHEN making a left turn from a one-way street onto a two-way street, the DRIVER MUST start the turn from the far-left lane and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C59 (TURN-TYP-05): WHEN turning left from a one-way street onto a two-way street, the DRIVER MUST start the turn from the far-left lane and complete the turn in the left lane closest to the middle of the street going in the direction of travel.
- **TURN-LT-13** (exception; conditions and exceptions): C60 lacks gold's "UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane".
  - gold: WHEN making a left turn from a one-way street onto a one-way street, the DRIVER MUST start the turn from the far-left lane, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
  - C60 (TURN-TYP-06): WHEN turning left from a one-way street onto a one-way street, the DRIVER MUST start the turn from the far-left lane.
- **TURN-SIGNL-03** (condition; conditions and exceptions): C14 allows the turn "after yielding" without requiring that the DRIVER "has stopped", as gold does.
  - gold: WHEN facing a red light AND turning from a one-way street onto a one-way street AND the DRIVER has stopped AND the DRIVER has yielded to other vehicles, PEDESTRIANS and BICYCLISTS who have a green light AND it is safe, the DRIVER MAY turn left, UNLESS a sign prohibits the turn.
  - C14 (TURN-SIG-03): WHEN turning left from a one-way street onto a one-way street AND facing a red light AND no sign prohibits the turn, the DRIVER MAY turn left after yielding to vehicles, pedestrians, and cyclists who have a green light, and turning when safe.
- **TURN-YLD-01** (condition; conditions and exceptions): C5 applies when "a pedestrian is in a crosswalk"; gold covers pedestrians "whether or not in a CROSSWALK".
  - gold: WHEN turning, the DRIVER MUST yield to PEDESTRIANS crossing the road, whether or not in a CROSSWALK.
  - C5 (TURN-GEN-05): WHEN turning AND a pedestrian is in a crosswalk, the DRIVER MUST yield to the pedestrian.
- **TURN-YLD-02** (condition; conditions and exceptions): C35 yields to pedestrians only if "close enough to be dangerous"; gold gives RIGHT-OF-WAY "to any PEDESTRIAN".
  - gold: WHEN turning left at an INTERSECTION, the DRIVER MUST check for PEDESTRIANS and give the RIGHT-OF-WAY to any PEDESTRIAN, and to any approaching vehicle that is close enough to be dangerous.
  - C35 (TURN-LFT-11): WHEN turning left, the DRIVER MUST yield to any pedestrian or approaching vehicle that is close enough to be dangerous.
- **TURN-YLD-03** (condition; conditions and exceptions): C64 covers any turn "at a T intersection"; gold limits to "turning from the ending road... without stop or yield signs".
  - gold: WHEN turning from the ending road at a T INTERSECTION without stop or yield signs, the DRIVER MUST yield to vehicles, BICYCLISTS and PEDESTRIANS on the through road.
  - C64 (TURN-TYP-10): WHEN turning at a T intersection, the DRIVER MUST yield to traffic going straight through the intersection.
- **TURN-BIKE-01** (strength; strength): C18 says "MAY drive in a BICYCLE LANE" when turning; gold says "MUST NOT drive in the BIKE LANE, UNLESS" turning within 200 feet.
  - gold: WHEN driving on a road with a BIKE LANE, the DRIVER MUST NOT drive in the BIKE LANE, UNLESS preparing to turn AND within 200 feet of the turn.
  - C18 (TURN-RGT-03): WHEN turning within 200 feet of an intersection, the DRIVER MAY drive in a BICYCLE LANE.
  - C54 (TURN-MK-07): WHEN making a turn that requires entering a BICYCLE LANE, the DRIVER MUST enter the BICYCLE LANE no more than 200 feet before starting the turn.
- **TURN-BIKE-02** (condition; conditions and exceptions): C19 applies only "to make a right turn" when already in the lane; gold covers "entering a BIKE LANE to turn" and entering only when safe.
  - gold: WHEN entering a BIKE LANE to turn, the DRIVER MUST check the BLIND SPOTS for BICYCLISTS and enter only when it is safe.
  - C19 (TURN-RGT-04): WHEN driving in a BICYCLE LANE to make a right turn, the DRIVER MUST check for bicyclists in the blind spots.

## Conflicting extracted rules (0)


## Missing gold rules (21)

- TURN-SIG-04: WHEN the turn signal is no longer needed, the DRIVER MUST turn off the turn signal.
- TURN-GEN-01: WHEN the DRIVER has started to make a turn, the DRIVER MUST follow through and complete the turn.
- TURN-GEN-02: WHEN the DRIVER misses a turn, the DRIVER MUST keep driving until the DRIVER can safely and legally turn around.
- TURN-GEN-03: WHEN about to turn at an INTERSECTION, the DRIVER MUST check the BLIND SPOTS by looking over the right and left shoulders.
- TURN-GEN-04: WHEN turning into a side road or driveway, the DRIVER MUST check traffic behind using the rearview mirror, side mirrors and by turning the head.
- TURN-GEN-05: WHEN driving on ice, packed snow or another slippery surface, the DRIVER SHOULD NOT make fast turns.
- TURN-GEN-06: WHEN driving in wet or rainy conditions AND changing direction, the DRIVER MUST slow down.
- TURN-SIGNL-04: WHEN facing a yellow arrow AND the DRIVER cannot stop safely or is already in the INTERSECTION, the DRIVER MUST cautiously complete the turn and pay attention to the next signal.
- TURN-SIGNL-05: WHEN facing a flashing yellow arrow AND the DRIVER has yielded to oncoming traffic, the DRIVER MAY turn left with caution.
- TURN-SIGNL-08: WHEN a lane-use sign shows that the DRIVER's lane is for turning only, the DRIVER MUST turn in the direction the sign shows.
- TURN-SIGNL-09: WHEN signs or arrows indicate that a turn can be made from or end in more than one lane, the DRIVER MAY turn from or end the turn in any of the indicated lanes.
- TURN-SIGNL-10: WHEN turning left on a solid green light AND a left-turn-yield-on-green sign is posted, the DRIVER MUST yield to oncoming traffic before turning.
- TURN-UT-13: WHEN the DRIVER has entered a roadway against traffic, the DRIVER MUST back out or turn around when it is safe.
- TURN-YLD-04: WHEN turning AND there is a PEDESTRIAN using a guide dog or white cane, the DRIVER MUST give the PEDESTRIAN the RIGHT-OF-WAY.
- TURN-YLD-05: WHEN entering a road from a driveway, alley or private road, the DRIVER MUST proceed with caution and yield to the traffic already occupying the lanes.
- TURN-USER-03: WHEN driving near a LARGE VEHICLE, the DRIVER MUST NOT change lanes directly in front of it to reach an exit or turn.
- TURN-BIKE-05: WHEN making a left turn, the BICYCLIST MAY use the left turn lane.
- TURN-BIKE-06: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn.
- TURN-RAB-01: WHEN turning right at a ROUNDABOUT with multiple lanes, the DRIVER MUST choose the right lane and exit in the right lane.
- TURN-RAB-02: WHEN turning left at a ROUNDABOUT with multiple lanes, the DRIVER MUST enter in the left lane and continue driving counter-clockwise until reaching the exit to the left.
- TURN-RAB-03: WHEN changing lanes in a ROUNDABOUT OR exiting a ROUNDABOUT, the DRIVER MUST signal.

## Duplicates (2)

- C22 (TURN-RGT-07): WHEN completing a right turn, the DRIVER MUST complete the turn in the right lane without turning wide into another lane. — repeats the end-lane part of C56
- C25 (TURN-LFT-01): WHEN planning a left turn, the DRIVER SHOULD use the left lane. — repeats C26 at the weaker SHOULD strength

## Out of scope (0)

None.

## Extra (no gold equivalent) (3)

- C7 (TURN-GEN-07): WHEN stopping at a LIMIT LINE, the DRIVER MUST NOT cross the LIMIT LINE.
- C8 (TURN-GEN-08): WHEN stopping behind another vehicle at an intersection, the DRIVER MUST leave enough space to see the vehicle's rear wheels.
- C10 (TURN-GEN-10): WHEN about to turn or change lanes, the CYCLIST MUST look over the shoulder to make sure the lane is clear.

## Covered gold rules (45)

- TURN-SIG-01 ← C1
- TURN-SIG-02 ← C2
- TURN-SIG-03 ← C3
- TURN-RT-02 ← C17
- TURN-RT-04 ← C20
- TURN-RT-09 ← C63
- TURN-RT-10 ← C52
- TURN-RT-11 ← C23, C24
- TURN-RT-12 ← C24
- TURN-LT-02 ← C27
- TURN-LT-03 ← C29
- TURN-LT-04 ← C4
- TURN-LT-07 ← C32
- TURN-LT-08 ← C33
- TURN-LT-11 ← C58, C61
- TURN-LT-14 ← C65
- TURN-LT-15 ← C34
- TURN-CTL-01 ← C50
- TURN-CTL-02 ← C50
- TURN-CTL-03 ← C51
- TURN-CTL-04 ← C51
- TURN-CTL-05 ← C51
- TURN-CTL-06 ← C28
- TURN-MARK-01 ← C48
- TURN-MARK-02 ← C49
- TURN-SIGNL-01 ← C12
- TURN-SIGNL-02 ← C13
- TURN-SIGNL-06 ← C15
- TURN-SIGNL-07 ← C9
- TURN-UT-01 ← C36
- TURN-UT-02 ← C37
- TURN-UT-03 ← C38
- TURN-UT-04 ← C39
- TURN-UT-05 ← C40
- TURN-UT-06 ← C41
- TURN-UT-07 ← C42
- TURN-UT-08 ← C43
- TURN-UT-09 ← C44
- TURN-UT-10 ← C45
- TURN-UT-11 ← C46
- TURN-UT-12 ← C47
- TURN-USER-01 ← C66
- TURN-USER-02 ← C67
- TURN-BIKE-03 ← C53
- TURN-BIKE-04 ← C11

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| U-TURN | U-TURN |
| LIMIT LINE | LIMIT LINE |
| CENTER TURN LANE | CENTER LEFT TURN LANE |
| DOUBLE SOLID YELLOW LINES | (no gold equivalent) |
| BICYCLE LANE | BIKE LANE |
| BUS LANE | PUBLIC TRANSIT BUS LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| PROTECTED TURN | (no gold equivalent) |
