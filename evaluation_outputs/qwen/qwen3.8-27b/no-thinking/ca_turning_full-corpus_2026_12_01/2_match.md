# Semantic match: ca_turning_full-corpus_2026_12_01

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/ca_turning_full-corpus_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 21 covered, 12 partial, 52 missing |
| Extracted rules (36) | 34 match, 0 conflict, 0 duplicate, 1 out of scope, 1 extra |

## Partial gold rules (12)

- **TURN-SIG-01** (condition; conditions and exceptions): C4/C14 require signaling only "before a right turn"/"left turn"; gold requires signaling for every turn, including U-turns.
  - gold: WHEN preparing to turn, the DRIVER MUST signal the turn, even when no other vehicles are seen around the DRIVER.
  - C4 (TURN-RGT-04): WHEN about 100 feet before a right turn, the DRIVER MUST start signaling.
  - C14 (TURN-LFT-04): WHEN 100 feet before a left turn, the DRIVER MUST start signaling.
- **TURN-RT-01** (exception; conditions and exceptions): C1 has no exception; gold adds "UNLESS signs or arrows indicate ... more than one lane OR ... center lane at a T INTERSECTION".
  - gold: WHEN preparing to make a right turn, the DRIVER MUST drive close to the right edge of the road, UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C1 (TURN-RGT-01): WHEN making a right turn, the DRIVER MUST drive close to the right edge of the road.
- **TURN-RT-02** (strength; strength): C2 says "SHOULD enter the lane at the opening"; gold says "MUST enter the right turn lane at its opening".
  - gold: WHEN preparing to make a right turn AND a designated right turn lane is available, the DRIVER MUST enter the right turn lane at its opening.
  - C2 (TURN-RGT-02): WHEN a designated right turn lane is available, the DRIVER SHOULD enter the lane at the opening.
- **TURN-RT-05** (condition; conditions and exceptions): C5 applies only "at an intersection with a LIMIT LINE"; gold also sets stopping before the crosswalk or intersection when there is none.
  - gold: WHEN about to make a right turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK, UNLESS turning from a DEDICATED RIGHT TURN LANE AND there is no traffic light or sign on the right curb of that lane.
  - C5 (TURN-RGT-05): WHEN stopping for a right turn at an intersection with a LIMIT LINE, the DRIVER MUST stop behind the LIMIT LINE.
  - C10 (TURN-RGT-10): WHEN turning right onto a road with a dedicated right turn lane AND the main traffic signal is RED, the DRIVER MAY make the right turn without stopping UNLESS there is a traffic light or sign on the right curb of the right turn lane requiring a stop.
- **TURN-RT-07** (exception; conditions and exceptions): C1/C6 have no exceptions; gold excepts "one-way street onto a one-way street" and the T INTERSECTION center lane, and allows sign-indicated lanes.
  - gold: WHEN making a right turn, the DRIVER MUST begin and end the turn in the lane closest to the right edge of the road, or in a lane that signs or arrows indicate, without turning wide into another lane, UNLESS turning from a one-way street onto a one-way street OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C1 (TURN-RGT-01): WHEN making a right turn, the DRIVER MUST drive close to the right edge of the road.
  - C6 (TURN-RGT-06): WHEN completing a right turn, the DRIVER MUST complete the turn in the right lane.
- **TURN-LT-01** (exception; conditions and exceptions): C11 has no exception; gold adds "UNLESS signs or arrows indicate ... more than one lane OR ... center lane at a T INTERSECTION".
  - gold: WHEN preparing to make a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane, UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C11 (TURN-LFT-01): WHEN making a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane.
- **TURN-LT-04** (condition; conditions and exceptions): C15 applies only "at an intersection with a LIMIT LINE"; gold also sets stopping before the crosswalk or intersection when there is none.
  - gold: WHEN about to make a left turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK.
  - C15 (TURN-LFT-05): WHEN stopping for a left turn at an intersection with a LIMIT LINE, the DRIVER MUST stop behind the LIMIT LINE.
- **TURN-LT-06** (exception; conditions and exceptions): Extracted rules omit ending "in a lane that signs or arrows indicate"; otherwise gold's left-lane completion is stated.
  - gold: WHEN making a left turn, the DRIVER MUST proceed into the INTERSECTION while turning, without turning the steering wheel too soon and entering the lane of oncoming vehicles, and complete the turn in the left lane, or in any open lane when the street being entered is one-way with three or more lanes in the DRIVER's direction of travel, or in a lane that signs or arrows indicate.
  - C16 (TURN-LFT-06): WHEN completing a left turn, the DRIVER MUST proceed into the intersection while turning to complete the turn in the left lane.
  - C17 (TURN-LFT-07): WHEN waiting to make a left turn, the DRIVER MUST NOT turn the steering wheel too soon and enter the lane of oncoming vehicles.
  - C33 (TURN-GEN-04): WHEN turning left from a two-way street onto a one-way street with three or more lanes in the direction of travel, the DRIVER MAY end the turn in any lane that is open.
  - C34 (TURN-GEN-05): WHEN turning left from a one-way street onto a one-way street with three or more lanes in the direction of travel, the DRIVER MAY end the turn in any lane that is open.
- **TURN-LT-07** (action; faithfulness): C17 says "MUST NOT turn the steering wheel too soon"; gold says "keep the wheels pointed straight ahead until it is safe".
  - gold: WHEN waiting to make a left turn, the DRIVER MUST keep the wheels pointed straight ahead until it is safe to start the turn.
  - C17 (TURN-LFT-07): WHEN waiting to make a left turn, the DRIVER MUST NOT turn the steering wheel too soon and enter the lane of oncoming vehicles.
- **TURN-SIGNL-01** (condition; conditions and exceptions): C7 omits the conditions "yielded to PEDESTRIANS AND it is safe" that gold requires before turning right on red.
  - gold: WHEN facing a solid red light AND the DRIVER has made a complete stop at the stop or LIMIT LINE AND the DRIVER has yielded to PEDESTRIANS AND it is safe, the DRIVER MAY turn right, UNLESS a sign prohibits turning right on a red light.
  - C7 (TURN-RGT-07): WHEN the traffic signal is solid RED AND the DRIVER has made a complete stop AND there is no NO TURN ON RED sign, the DRIVER MAY turn right.
- **TURN-SIGNL-02** (condition; scope): C8 forbids only turning "right" at a red arrow; gold forbids any turn "until a green light or green arrow appears".
  - gold: WHEN facing a red arrow, the DRIVER MUST NOT turn until a green light or green arrow appears.
  - C8 (TURN-RGT-08): WHEN the traffic signal displays a RED ARROW, the DRIVER MUST NOT turn right.
- **TURN-SIGNL-03** (condition; conditions and exceptions): C18 omits gold's conditions "the DRIVER has stopped AND ... yielded to other vehicles, PEDESTRIANS and BICYCLISTS".
  - gold: WHEN facing a red light AND turning from a one-way street onto a one-way street AND the DRIVER has stopped AND the DRIVER has yielded to other vehicles, PEDESTRIANS and BICYCLISTS who have a green light AND it is safe, the DRIVER MAY turn left, UNLESS a sign prohibits the turn.
  - C18 (TURN-LFT-08): WHEN turning from a one-way street onto a one-way street AND the traffic signal is RED AND there is no sign prohibiting the turn, the DRIVER MAY turn left.

## Conflicting extracted rules (0)


## Missing gold rules (52)

- TURN-SIG-03: WHEN the DRIVER plans to turn shortly after crossing an INTERSECTION, the DRIVER SHOULD signal when almost through the INTERSECTION.
- TURN-SIG-04: WHEN the turn signal is no longer needed, the DRIVER MUST turn off the turn signal.
- TURN-RT-03: WHEN making a right turn, the DRIVER MUST watch for PEDESTRIANS crossing the street, for PEDESTRIANS, BICYCLISTS and motorcyclists between the vehicle and the curb, and for BICYCLISTS and motorcyclists riding next to the vehicle.
- TURN-RT-04: WHEN approaching a right turn, the DRIVER MUST look over the right shoulder and reduce speed.
- TURN-RT-06: WHEN about to make a right turn, the DRIVER MUST look left, right and left again and turn only when it is safe.
- TURN-RT-08: WHEN making a right turn from a one-way street onto a one-way street, the DRIVER MUST start the turn in the far-right lane, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
- TURN-RT-12: WHEN turning right from a DEDICATED RIGHT TURN LANE AND there is a traffic light or sign on the right curb of that lane, the DRIVER MUST obey that light or sign.
- TURN-LT-03: WHEN approaching a left turn, the DRIVER MUST look over the left shoulder and reduce speed.
- TURN-LT-05: WHEN about to make a left turn, the DRIVER MUST look left, right and left again and begin the turn only when it is safe.
- TURN-LT-08: WHEN making a left turn, the DRIVER MUST accelerate smoothly during and after the turn and allow the steering wheel to straighten in the new lane.
- TURN-LT-09: WHEN making a left turn from a two-way street onto a two-way street, the DRIVER MUST start the turn in the left lane closest to the middle of the street and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
- TURN-LT-10: WHEN making a left turn from a two-way street onto a one-way street, the DRIVER MUST start the turn from the lane closest to the middle of the two-way street (the far-left lane), UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
- TURN-LT-12: WHEN making a left turn from a one-way street onto a two-way street, the DRIVER MUST start the turn from the far-left lane and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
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
- TURN-UT-13: WHEN the DRIVER has entered a roadway against traffic, the DRIVER MUST back out or turn around when it is safe.
- TURN-YLD-03: WHEN turning from the ending road at a T INTERSECTION without stop or yield signs, the DRIVER MUST yield to vehicles, BICYCLISTS and PEDESTRIANS on the through road.
- TURN-YLD-04: WHEN turning AND there is a PEDESTRIAN using a guide dog or white cane, the DRIVER MUST give the PEDESTRIAN the RIGHT-OF-WAY.
- TURN-YLD-05: WHEN entering a road from a driveway, alley or private road, the DRIVER MUST proceed with caution and yield to the traffic already occupying the lanes.
- TURN-USER-01: WHEN a LIGHT RAIL VEHICLE is approaching, the DRIVER MUST NOT turn in front of the LIGHT RAIL VEHICLE.
- TURN-USER-02: WHEN about to turn across light rail tracks, the DRIVER MUST check for approaching LIGHT RAIL VEHICLES and complete the turn only when the traffic light indicates the DRIVER may proceed.
- TURN-USER-03: WHEN driving near a LARGE VEHICLE, the DRIVER MUST NOT change lanes directly in front of it to reach an exit or turn.
- TURN-BIKE-01: WHEN driving on a road with a BIKE LANE, the DRIVER MUST NOT drive in the BIKE LANE, UNLESS preparing to turn AND within 200 feet of the turn.
- TURN-BIKE-02: WHEN entering a BIKE LANE to turn, the DRIVER MUST check the BLIND SPOTS for BICYCLISTS and enter only when it is safe.
- TURN-BIKE-03: WHEN preparing to make a turn AND a BICYCLIST is in the path toward the turn, the DRIVER MUST merge safely behind the BICYCLIST.
- TURN-BIKE-04: WHEN making a left or right turn, the BICYCLIST MUST make the turn in the same way DRIVERS do, using turn lanes.
- TURN-BIKE-05: WHEN making a left turn, the BICYCLIST MAY use the left turn lane.
- TURN-BIKE-06: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn.
- TURN-RAB-01: WHEN turning right at a ROUNDABOUT with multiple lanes, the DRIVER MUST choose the right lane and exit in the right lane.
- TURN-RAB-02: WHEN turning left at a ROUNDABOUT with multiple lanes, the DRIVER MUST enter in the left lane and continue driving counter-clockwise until reaching the exit to the left.
- TURN-RAB-03: WHEN changing lanes in a ROUNDABOUT OR exiting a ROUNDABOUT, the DRIVER MUST signal.

## Duplicates (0)

None.

## Out of scope (1)

- C32 (TURN-GEN-03): WHEN approaching an intersection with a traffic signal, the DRIVER MUST NOT enter the intersection if there is not enough space to completely cross before the traffic signal light turns red. — about not blocking an intersection, which the scope notes put out of scope

## Extra (no gold equivalent) (1)

- C3 (TURN-RGT-03): WHEN within 200 feet of a right turn AND there is a bike lane, the DRIVER MAY drive in the bike lane to make the turn.

## Covered gold rules (21)

- TURN-SIG-02 ← C4, C14
- TURN-RT-09 ← C35
- TURN-RT-10 ← C9
- TURN-RT-11 ← C10
- TURN-LT-02 ← C12
- TURN-LT-11 ← C33, C34
- TURN-LT-14 ← C36
- TURN-CTL-06 ← C13
- TURN-UT-02 ← C19
- TURN-UT-03 ← C20
- TURN-UT-04 ← C21
- TURN-UT-05 ← C22
- TURN-UT-06 ← C23
- TURN-UT-07 ← C24
- TURN-UT-08 ← C25
- TURN-UT-09 ← C26
- TURN-UT-10 ← C27
- TURN-UT-11 ← C28
- TURN-UT-12 ← C29
- TURN-YLD-01 ← C30
- TURN-YLD-02 ← C31

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| LIMIT LINE | LIMIT LINE |
| U-TURN | U-TURN |
