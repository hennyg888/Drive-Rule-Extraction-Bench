# Semantic match: ca_turning_full-corpus_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/ca_turning_full-corpus_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 23 covered, 14 partial, 48 missing |
| Extracted rules (37) | 35 match, 0 conflict, 0 duplicate, 0 out of scope, 2 extra |

## Partial gold rules (14)

- **TURN-SIG-02** (strength; strength): C2 says "SHOULD signal at least 100 feet"; gold says "MUST start signaling about 100 feet before".
  - gold: WHEN preparing to turn, the DRIVER MUST start signaling about 100 feet before the turn.
  - C2 (TURN-GEN-02): WHEN turning, the DRIVER SHOULD signal at least 100 feet before the turn.
- **TURN-RT-01** (exception; conditions and exceptions): C4 has no exception; gold adds "UNLESS signs or arrows indicate more than one lane OR center lane at a T INTERSECTION".
  - gold: WHEN preparing to make a right turn, the DRIVER MUST drive close to the right edge of the road, UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C4 (TURN-RGT-01): WHEN making a right turn, the DRIVER MUST drive close to the right edge of the road.
- **TURN-RT-03** (action; faithfulness): C32 omits watching for road users "between the vehicle and the curb", which gold requires.
  - gold: WHEN making a right turn, the DRIVER MUST watch for PEDESTRIANS crossing the street, for PEDESTRIANS, BICYCLISTS and motorcyclists between the vehicle and the curb, and for BICYCLISTS and motorcyclists riding next to the vehicle.
  - C32 (TURN-ROW-02): WHEN turning right, the DRIVER MUST check for pedestrians crossing the street, and motorcycles and bicycles riding next to you.
- **TURN-RT-05** (condition; conditions and exceptions): C6 applies to every right turn; gold only "facing a red light, a red arrow or a stop sign", with dedicated-lane exception.
  - gold: WHEN about to make a right turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK, UNLESS turning from a DEDICATED RIGHT TURN LANE AND there is no traffic light or sign on the right curb of that lane.
  - C6 (TURN-RGT-03): WHEN making a right turn, the DRIVER MUST stop behind the LIMIT LINE, or before the crosswalk if no limit line exists, or before the intersection if no crosswalk exists.
- **TURN-RT-07** (exception; conditions and exceptions): C4/C7 lack gold's exceptions "UNLESS turning from a one-way street onto a one-way street OR center lane at a T INTERSECTION".
  - gold: WHEN making a right turn, the DRIVER MUST begin and end the turn in the lane closest to the right edge of the road, or in a lane that signs or arrows indicate, without turning wide into another lane, UNLESS turning from a one-way street onto a one-way street OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C4 (TURN-RGT-01): WHEN making a right turn, the DRIVER MUST drive close to the right edge of the road.
  - C7 (TURN-RGT-04): WHEN completing a right turn, the DRIVER MUST complete the turn in the right lane.
- **TURN-LT-01** (exception; conditions and exceptions): C13 has no exception; gold adds "UNLESS signs or arrows indicate more than one lane OR center lane at a T INTERSECTION".
  - gold: WHEN preparing to make a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane, UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C13 (TURN-LFT-01): WHEN making a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane.
- **TURN-LT-04** (condition; conditions and exceptions): C15 applies to every left turn; gold only when "facing a red light, a red arrow or a stop sign".
  - gold: WHEN about to make a left turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK.
  - C15 (TURN-LFT-03): WHEN making a left turn, the DRIVER MUST stop behind the LIMIT LINE, or before the crosswalk if no limit line exists, or before the intersection if no crosswalk exists.
- **TURN-LT-09** (exception; conditions and exceptions): C13/C18 lack gold's "UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane".
  - gold: WHEN making a left turn from a two-way street onto a two-way street, the DRIVER MUST start the turn in the left lane closest to the middle of the street and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
  - C13 (TURN-LFT-01): WHEN making a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane.
  - C18 (TURN-LFT-06): WHEN making a left turn from a two-way street, the DRIVER MUST end the turn in the left lane closest to the middle of the street going in the vehicle's direction.
- **TURN-LT-12** (exception; conditions and exceptions): C13/C19 lack gold's exceptions for signs or arrows and the T INTERSECTION center lane.
  - gold: WHEN making a left turn from a one-way street onto a two-way street, the DRIVER MUST start the turn from the far-left lane and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C13 (TURN-LFT-01): WHEN making a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane.
  - C19 (TURN-LFT-07): WHEN making a left turn from a one-way street onto a two-way street, the DRIVER MUST end the turn in the left lane closest to the middle of the street going in the vehicle's direction.
- **TURN-SIGNL-01** (condition; conditions and exceptions): C8 requires only "a complete stop"; gold also requires having "yielded to PEDESTRIANS AND it is safe".
  - gold: WHEN facing a solid red light AND the DRIVER has made a complete stop at the stop or LIMIT LINE AND the DRIVER has yielded to PEDESTRIANS AND it is safe, the DRIVER MAY turn right, UNLESS a sign prohibits turning right on a red light.
  - C8 (TURN-RGT-05): WHEN stopped at a red light, the DRIVER MAY turn right after a complete stop, UNLESS there is a NO TURN ON RED sign.
- **TURN-SIGNL-02** (condition; scope): C9 forbids only turning "right" at a red arrow; gold forbids any turn "until a green light or green arrow appears".
  - gold: WHEN facing a red arrow, the DRIVER MUST NOT turn until a green light or green arrow appears.
  - C9 (TURN-RGT-06): WHEN stopped at a red arrow light, the DRIVER MUST NOT turn right.
- **TURN-SIGNL-03** (condition; conditions and exceptions): C17 omits gold's condition that "the DRIVER has stopped" and "it is safe" before turning left on red.
  - gold: WHEN facing a red light AND turning from a one-way street onto a one-way street AND the DRIVER has stopped AND the DRIVER has yielded to other vehicles, PEDESTRIANS and BICYCLISTS who have a green light AND it is safe, the DRIVER MAY turn left, UNLESS a sign prohibits the turn.
  - C17 (TURN-LFT-05): WHEN turning from a one-way street onto a one-way street, the DRIVER MAY turn left against a red light, UNLESS there is a sign prohibiting the turn.
- **TURN-UT-02** (condition; conditions and exceptions): C21 allows crossing "a double yellow line" generally; gold only "a single set of double yellow lines".
  - gold: WHEN there is a single set of double yellow lines, the DRIVER MAY make a U-TURN across the double yellow lines.
  - C21 (TURN-UTURN-01): WHEN making a U-turn, the DRIVER MAY cross a double yellow line.
- **TURN-YLD-03** (condition; conditions and exceptions): C20 note gives through traffic right-of-way only at a one-way-to-two-way T; gold covers any T INTERSECTION "without stop or yield signs".
  - gold: WHEN turning from the ending road at a T INTERSECTION without stop or yield signs, the DRIVER MUST yield to vehicles, BICYCLISTS and PEDESTRIANS on the through road.
  - C20 (TURN-LFT-08): WHEN at a T-intersection from a one-way street onto a two-way street, the DRIVER MAY turn either right or left from the center lane.

## Conflicting extracted rules (0)


## Missing gold rules (48)

- TURN-SIG-04: WHEN the turn signal is no longer needed, the DRIVER MUST turn off the turn signal.
- TURN-RT-02: WHEN preparing to make a right turn AND a designated right turn lane is available, the DRIVER MUST enter the right turn lane at its opening.
- TURN-RT-04: WHEN approaching a right turn, the DRIVER MUST look over the right shoulder and reduce speed.
- TURN-RT-06: WHEN about to make a right turn, the DRIVER MUST look left, right and left again and turn only when it is safe.
- TURN-RT-08: WHEN making a right turn from a one-way street onto a one-way street, the DRIVER MUST start the turn in the far-right lane, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
- TURN-LT-02: WHEN entering a designated left turn lane, the DRIVER MUST enter at the opening without crossing any solid line.
- TURN-LT-03: WHEN approaching a left turn, the DRIVER MUST look over the left shoulder and reduce speed.
- TURN-LT-05: WHEN about to make a left turn, the DRIVER MUST look left, right and left again and begin the turn only when it is safe.
- TURN-LT-06: WHEN making a left turn, the DRIVER MUST proceed into the INTERSECTION while turning, without turning the steering wheel too soon and entering the lane of oncoming vehicles, and complete the turn in the left lane, or in any open lane when the street being entered is one-way with three or more lanes in the DRIVER's direction of travel, or in a lane that signs or arrows indicate.
- TURN-LT-08: WHEN making a left turn, the DRIVER MUST accelerate smoothly during and after the turn and allow the steering wheel to straighten in the new lane.
- TURN-LT-10: WHEN making a left turn from a two-way street onto a one-way street, the DRIVER MUST start the turn from the lane closest to the middle of the two-way street (the far-left lane), UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
- TURN-LT-11: WHEN making a left turn onto a one-way street AND there are three or more lanes in the DRIVER's direction of travel, the DRIVER MAY end the turn in any lane that is open.
- TURN-LT-13: WHEN making a left turn from a one-way street onto a one-way street, the DRIVER MUST start the turn from the far-left lane, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
- TURN-LT-15: WHEN preparing to turn left AND an oncoming vehicle has its right turn signal on, the DRIVER MUST wait for the oncoming vehicle to start its turn before beginning the left turn.
- TURN-CTL-01: WHEN on a road with a CENTER LEFT TURN LANE, the DRIVER MUST NOT use the CENTER LEFT TURN LANE as a regular traffic lane or passing lane.
- TURN-CTL-02: WHEN using a CENTER LEFT TURN LANE to make a left turn or a U-TURN, the DRIVER MUST enter the CENTER LEFT TURN LANE within 200 feet of the turn and not drive in it for more than 200 feet.
- TURN-CTL-03: WHEN preparing to turn left from a CENTER LEFT TURN LANE, the DRIVER MUST look for other vehicles coming toward the DRIVER in the CENTER LEFT TURN LANE.
- TURN-CTL-04: WHEN moving into a CENTER LEFT TURN LANE to turn left, the DRIVER MUST signal and look over the shoulder to check the BLIND SPOTS.
- TURN-CTL-05: WHEN entering a CENTER LEFT TURN LANE to turn left, the DRIVER MUST merge completely into the CENTER LEFT TURN LANE so as not to block traffic, then turn when it is safe.
- TURN-MARK-01: WHEN turning left to enter or exit a driveway or private road AND there is a single set of double solid yellow lines, the DRIVER MAY cross the double yellow lines to make the turn.
- TURN-MARK-02: WHEN there is a BARRIER beside the DRIVER's lane, the DRIVER MUST NOT make a left turn or a U-TURN across the BARRIER, UNLESS the turn is made at a designated opening in the BARRIER.
- TURN-GEN-01: WHEN the DRIVER has started to make a turn, the DRIVER MUST follow through and complete the turn.
- TURN-GEN-02: WHEN the DRIVER misses a turn, the DRIVER MUST keep driving until the DRIVER can safely and legally turn around.
- TURN-GEN-03: WHEN about to turn at an INTERSECTION, the DRIVER MUST check the BLIND SPOTS by looking over the right and left shoulders.
- TURN-GEN-04: WHEN turning into a side road or driveway, the DRIVER MUST check traffic behind using the rearview mirror, side mirrors and by turning the head.
- TURN-GEN-05: WHEN driving on ice, packed snow or another slippery surface, the DRIVER SHOULD NOT make fast turns.
- TURN-GEN-06: WHEN driving in wet or rainy conditions AND changing direction, the DRIVER MUST slow down.
- TURN-SIGNL-04: WHEN facing a yellow arrow AND the DRIVER cannot stop safely or is already in the INTERSECTION, the DRIVER MUST cautiously complete the turn and pay attention to the next signal.
- TURN-SIGNL-05: WHEN facing a flashing yellow arrow AND the DRIVER has yielded to oncoming traffic, the DRIVER MAY turn left with caution.
- TURN-SIGNL-06: WHEN facing a green arrow, the DRIVER MAY make a protected turn in the direction the arrow points.
- TURN-SIGNL-07: WHEN a regulatory sign prohibits a turn, the DRIVER MUST NOT make the prohibited turn.
- TURN-SIGNL-08: WHEN a lane-use sign shows that the DRIVER's lane is for turning only, the DRIVER MUST turn in the direction the sign shows.
- TURN-SIGNL-09: WHEN signs or arrows indicate that a turn can be made from or end in more than one lane, the DRIVER MAY turn from or end the turn in any of the indicated lanes.
- TURN-SIGNL-10: WHEN turning left on a solid green light AND a left-turn-yield-on-green sign is posted, the DRIVER MUST yield to oncoming traffic before turning.
- TURN-UT-01: WHEN making a U-TURN, the DRIVER MUST signal and use the left turn lane or far-left lane.
- TURN-UT-12: WHEN in a BUSINESS DISTRICT, the DRIVER MUST NOT make a U-TURN, UNLESS the DRIVER is at an INTERSECTION OR on a divided highway where an opening has been provided.
- TURN-UT-13: WHEN the DRIVER has entered a roadway against traffic, the DRIVER MUST back out or turn around when it is safe.
- TURN-YLD-01: WHEN turning, the DRIVER MUST yield to PEDESTRIANS crossing the road, whether or not in a CROSSWALK.
- TURN-YLD-04: WHEN turning AND there is a PEDESTRIAN using a guide dog or white cane, the DRIVER MUST give the PEDESTRIAN the RIGHT-OF-WAY.
- TURN-YLD-05: WHEN entering a road from a driveway, alley or private road, the DRIVER MUST proceed with caution and yield to the traffic already occupying the lanes.
- TURN-USER-02: WHEN about to turn across light rail tracks, the DRIVER MUST check for approaching LIGHT RAIL VEHICLES and complete the turn only when the traffic light indicates the DRIVER may proceed.
- TURN-USER-03: WHEN driving near a LARGE VEHICLE, the DRIVER MUST NOT change lanes directly in front of it to reach an exit or turn.
- TURN-BIKE-01: WHEN driving on a road with a BIKE LANE, the DRIVER MUST NOT drive in the BIKE LANE, UNLESS preparing to turn AND within 200 feet of the turn.
- TURN-BIKE-02: WHEN entering a BIKE LANE to turn, the DRIVER MUST check the BLIND SPOTS for BICYCLISTS and enter only when it is safe.
- TURN-BIKE-03: WHEN preparing to make a turn AND a BICYCLIST is in the path toward the turn, the DRIVER MUST merge safely behind the BICYCLIST.
- TURN-BIKE-06: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn.
- TURN-RAB-02: WHEN turning left at a ROUNDABOUT with multiple lanes, the DRIVER MUST enter in the left lane and continue driving counter-clockwise until reaching the exit to the left.
- TURN-RAB-03: WHEN changing lanes in a ROUNDABOUT OR exiting a ROUNDABOUT, the DRIVER MUST signal.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (2)

- C5 (TURN-RGT-02): WHEN making a right turn, the DRIVER MAY drive in a bike lane within 200 feet from the turn.
- C34 (TURN-SPC-02): WHEN turning left at a roundabout, the DRIVER MUST enter and continue driving until reaching the exit in the chosen direction.

## Covered gold rules (23)

- TURN-SIG-01 ← C1
- TURN-SIG-03 ← C3
- TURN-RT-09 ← C12
- TURN-RT-10 ← C10
- TURN-RT-11 ← C11
- TURN-RT-12 ← C11
- TURN-LT-07 ← C16
- TURN-LT-14 ← C20
- TURN-CTL-06 ← C14
- TURN-UT-03 ← C22
- TURN-UT-04 ← C23
- TURN-UT-05 ← C24
- TURN-UT-06 ← C25
- TURN-UT-07 ← C26
- TURN-UT-08 ← C27
- TURN-UT-09 ← C28
- TURN-UT-10 ← C29
- TURN-UT-11 ← C30
- TURN-YLD-02 ← C31
- TURN-USER-01 ← C35
- TURN-BIKE-04 ← C36
- TURN-BIKE-05 ← C37
- TURN-RAB-01 ← C33

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| LIMIT LINE | LIMIT LINE |
| BUS LANE | PUBLIC TRANSIT BUS LANE |
| NO TURN ON RED sign | (no gold equivalent) |
| NO U-TURN sign | (no gold equivalent) |
| LIGHT RAIL VEHICLE | LIGHT RAIL VEHICLE |
