# Semantic match: ca_turning_no-handbook_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_turning_no-handbook_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · turning · no-handbook |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 32 covered, 16 partial, 37 missing |
| Extracted rules (54) | 45 match, 0 conflict, 0 duplicate, 2 out of scope, 7 extra |

## Partial gold rules (16)

- **TURN-SIG-01** (condition; conditions and exceptions): C2 requires signal only "any other vehicle may be affected"; gold requires it "even when no other vehicles are seen".
  - gold: WHEN preparing to turn, the DRIVER MUST signal the turn, even when no other vehicles are seen around the DRIVER.
  - C2 (TURN-GEN-02): WHEN turning right or left or moving right or left upon a ROADWAY AND any other vehicle may be affected by the movement, the DRIVER MUST give an appropriate signal before making the movement.
- **TURN-RT-01** (exception; conditions and exceptions): C12 lacks gold's exception for "the center lane at a T INTERSECTION turning from a one-way street onto a two-way street".
  - gold: WHEN preparing to make a right turn, the DRIVER MUST drive close to the right edge of the road, UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C12 (TURN-RT-01): WHEN making a right turn, the DRIVER MUST make both the approach for the turn and the turn as close as practicable to the right-hand curb or edge of the ROADWAY.
  - C27 (TURN-LANE-01): WHEN signs or lane arrows show that turns may be made from more than one lane, the DRIVER MAY turn from any lane so marked.
- **TURN-RT-03** (condition; faithfulness): C52/C53 omit gold's "BICYCLISTS and motorcyclists riding next to the vehicle".
  - gold: WHEN making a right turn, the DRIVER MUST watch for PEDESTRIANS crossing the street, for PEDESTRIANS, BICYCLISTS and motorcyclists between the vehicle and the curb, and for BICYCLISTS and motorcyclists riding next to the vehicle.
  - C52 (TURN-USER-02): WHEN making a right turn, the DRIVER MUST watch for PEDESTRIANS, CYCLISTS and motorcycles between the vehicle and the curb.
  - C53 (TURN-USER-03): WHEN turning at an INTERSECTION, the DRIVER MUST look for PEDESTRIANS crossing or about to cross the street being entered.
- **TURN-RT-07** (exception; conditions and exceptions): C13 "end the turn in the right lane" lacks gold's exceptions "one-way street onto a one-way street" and T INTERSECTION center lane.
  - gold: WHEN making a right turn, the DRIVER MUST begin and end the turn in the lane closest to the right edge of the road, or in a lane that signs or arrows indicate, without turning wide into another lane, UNLESS turning from a one-way street onto a one-way street OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C12 (TURN-RT-01): WHEN making a right turn, the DRIVER MUST make both the approach for the turn and the turn as close as practicable to the right-hand curb or edge of the ROADWAY.
  - C13 (TURN-RT-02): WHEN completing a right turn, the DRIVER MUST end the turn in the right lane of the road entered without swinging wide into another lane of traffic.
  - C28 (TURN-LANE-02): WHEN turning from one of two or more marked turn lanes, the DRIVER MUST stay in the corresponding lane through the turn and end the turn in that lane.
- **TURN-LT-01** (exception; conditions and exceptions): C18 lacks gold's exception for "the center lane at a T INTERSECTION turning from a one-way street onto a two-way street".
  - gold: WHEN preparing to make a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane, UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C18 (TURN-LT-01): WHEN making a left turn, the DRIVER MUST make the approach as close as practicable to the left-hand edge of the extreme left-hand lane or portion of the ROADWAY lawfully available to traffic moving in the DRIVER's direction.
  - C27 (TURN-LANE-01): WHEN signs or lane arrows show that turns may be made from more than one lane, the DRIVER MAY turn from any lane so marked.
- **TURN-LT-06** (exception; conditions and exceptions): C21 "end the turn in the left lane" lacks gold's "any open lane when the street being entered is one-way with three or more lanes".
  - gold: WHEN making a left turn, the DRIVER MUST proceed into the INTERSECTION while turning, without turning the steering wheel too soon and entering the lane of oncoming vehicles, and complete the turn in the left lane, or in any open lane when the street being entered is one-way with three or more lanes in the DRIVER's direction of travel, or in a lane that signs or arrows indicate.
  - C19 (TURN-LT-02): WHEN making a left turn at an INTERSECTION, the DRIVER MUST NOT begin the left turn before entering the INTERSECTION.
  - C21 (TURN-LT-04): WHEN completing a left turn from a single left-turn lane, the DRIVER MUST end the turn in the left lane for traffic moving in the DRIVER's direction on the road entered.
  - C28 (TURN-LANE-02): WHEN turning from one of two or more marked turn lanes, the DRIVER MUST stay in the corresponding lane through the turn and end the turn in that lane.
- **TURN-LT-12** (exception; conditions and exceptions): Candidate rules lack gold's exception "the DRIVER is in the center lane at a T INTERSECTION".
  - gold: WHEN making a left turn from a one-way street onto a two-way street, the DRIVER MUST start the turn from the far-left lane and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C18 (TURN-LT-01): WHEN making a left turn, the DRIVER MUST make the approach as close as practicable to the left-hand edge of the extreme left-hand lane or portion of the ROADWAY lawfully available to traffic moving in the DRIVER's direction.
  - C21 (TURN-LT-04): WHEN completing a left turn from a single left-turn lane, the DRIVER MUST end the turn in the left lane for traffic moving in the DRIVER's direction on the road entered.
  - C27 (TURN-LANE-01): WHEN signs or lane arrows show that turns may be made from more than one lane, the DRIVER MAY turn from any lane so marked.
- **TURN-GEN-03** (action; faithfulness): C6 checks only "the shoulder on the side of the turn"; gold requires "looking over the right and left shoulders".
  - gold: WHEN about to turn at an INTERSECTION, the DRIVER MUST check the BLIND SPOTS by looking over the right and left shoulders.
  - C6 (TURN-GEN-06): WHEN about to make a right or left turn, the DRIVER MUST look over the shoulder on the side of the turn for vehicles, motorcycles, CYCLISTS and PEDESTRIANS.
- **TURN-SIGNL-03** (strength; strength): C24 says "MAY ONLY turn left"; gold says "MAY turn left".
  - gold: WHEN facing a red light AND turning from a one-way street onto a one-way street AND the DRIVER has stopped AND the DRIVER has yielded to other vehicles, PEDESTRIANS and BICYCLISTS who have a green light AND it is safe, the DRIVER MAY turn left, UNLESS a sign prohibits the turn.
  - C24 (TURN-LT-07): WHEN facing a steady circular red signal, the DRIVER MAY ONLY turn left after stopping and after yielding to PEDESTRIANS lawfully in an adjacent CROSSWALK and to other traffic lawfully using the INTERSECTION, and only when turning from a ONE-WAY STREET onto a ONE-WAY STREET, UNLESS a sign prohibits the turn.
- **TURN-SIGNL-04** (strength; strength): C38 says "SHOULD cautiously complete the turn"; gold says "MUST cautiously complete the turn".
  - gold: WHEN facing a yellow arrow AND the DRIVER cannot stop safely or is already in the INTERSECTION, the DRIVER MUST cautiously complete the turn and pay attention to the next signal.
  - C38 (TURN-SIG-04): WHEN facing a YELLOW ARROW AND the DRIVER cannot stop safely or is already in the INTERSECTION, the DRIVER SHOULD cautiously complete the turn and pay attention to the next signal.
- **TURN-SIGNL-10** (condition; conditions and exceptions): C35 requires yielding on any "circular green signal"; gold is specific to a posted "left-turn-yield-on-green sign".
  - gold: WHEN turning left on a solid green light AND a left-turn-yield-on-green sign is posted, the DRIVER MUST yield to oncoming traffic before turning.
  - C35 (TURN-SIG-01): WHEN facing a circular green signal, the DRIVER MAY turn right or left after yielding to other traffic and to PEDESTRIANS lawfully within the INTERSECTION or an adjacent CROSSWALK, UNLESS a sign prohibits the turn.
- **TURN-YLD-01** (condition; conditions and exceptions): C51 applies only "within any marked or unmarked CROSSWALK" at intersections; gold says "whether or not in a CROSSWALK".
  - gold: WHEN turning, the DRIVER MUST yield to PEDESTRIANS crossing the road, whether or not in a CROSSWALK.
  - C51 (TURN-USER-01): WHEN turning at an INTERSECTION AND a PEDESTRIAN is crossing the ROADWAY within any marked or unmarked CROSSWALK, the DRIVER MUST yield the right-of-way to the PEDESTRIAN.
- **TURN-BIKE-01** (action; faithfulness): C14 only says "drive into the BICYCLE LANE ... no more than 200 feet" before turning; gold's general "MUST NOT drive in the BIKE LANE" is absent.
  - gold: WHEN driving on a road with a BIKE LANE, the DRIVER MUST NOT drive in the BIKE LANE, UNLESS preparing to turn AND within 200 feet of the turn.
  - C14 (TURN-RT-03): WHEN it is necessary to cross a BICYCLE LANE adjacent to the DRIVER's lane to make a turn, the DRIVER of a motor vehicle MUST drive into the BICYCLE LANE before making the turn, no more than 200 feet from the INTERSECTION or place of the turn.
- **TURN-BIKE-02** (condition; conditions and exceptions): C15 is limited to "to make a right turn"; gold applies to "entering a BIKE LANE to turn".
  - gold: WHEN entering a BIKE LANE to turn, the DRIVER MUST check the BLIND SPOTS for BICYCLISTS and enter only when it is safe.
  - C15 (TURN-RT-04): WHEN about to merge into a BICYCLE LANE to make a right turn, the DRIVER of a motor vehicle MUST look over the right shoulder for CYCLISTS and merge only when no CYCLIST is in the way.
- **TURN-RAB-01** (action; faithfulness): C33 says "choose the right lane" only; gold also requires to "exit in the right lane".
  - gold: WHEN turning right at a ROUNDABOUT with multiple lanes, the DRIVER MUST choose the right lane and exit in the right lane.
  - C33 (TURN-LANE-07): WHEN approaching a multi-lane ROUNDABOUT intending to turn right, the DRIVER MUST choose the right lane, or follow lane signs and markings.
- **TURN-RAB-02** (action; faithfulness): C34 says "choose the left lane" only; gold adds "continue driving counter-clockwise until reaching the exit".
  - gold: WHEN turning left at a ROUNDABOUT with multiple lanes, the DRIVER MUST enter in the left lane and continue driving counter-clockwise until reaching the exit to the left.
  - C34 (TURN-LANE-08): WHEN approaching a multi-lane ROUNDABOUT intending to turn left or make a U-TURN, the DRIVER MUST choose the left lane, or follow lane signs and markings.

## Conflicting extracted rules (0)


## Missing gold rules (37)

- TURN-SIG-03: WHEN the DRIVER plans to turn shortly after crossing an INTERSECTION, the DRIVER SHOULD signal when almost through the INTERSECTION.
- TURN-SIG-04: WHEN the turn signal is no longer needed, the DRIVER MUST turn off the turn signal.
- TURN-RT-02: WHEN preparing to make a right turn AND a designated right turn lane is available, the DRIVER MUST enter the right turn lane at its opening.
- TURN-RT-05: WHEN about to make a right turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK, UNLESS turning from a DEDICATED RIGHT TURN LANE AND there is no traffic light or sign on the right curb of that lane.
- TURN-RT-06: WHEN about to make a right turn, the DRIVER MUST look left, right and left again and turn only when it is safe.
- TURN-RT-08: WHEN making a right turn from a one-way street onto a one-way street, the DRIVER MUST start the turn in the far-right lane, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
- TURN-RT-09: WHEN making a right turn from a one-way street onto a one-way street AND it is safe, the DRIVER MAY end the turn in any lane of the one-way street being entered.
- TURN-RT-10: WHEN making a right turn AND a PUBLIC TRANSIT BUS LANE lies between the vehicle and the turn, the DRIVER MAY cross the PUBLIC TRANSIT BUS LANE to make the turn.
- TURN-RT-11: WHEN turning right from a DEDICATED RIGHT TURN LANE, the DRIVER MAY make the turn without stopping, even if the light for vehicles going straight through the INTERSECTION is red, UNLESS a traffic light or sign on the right curb of the DEDICATED RIGHT TURN LANE requires otherwise.
- TURN-RT-12: WHEN turning right from a DEDICATED RIGHT TURN LANE AND there is a traffic light or sign on the right curb of that lane, the DRIVER MUST obey that light or sign.
- TURN-LT-02: WHEN entering a designated left turn lane, the DRIVER MUST enter at the opening without crossing any solid line.
- TURN-LT-04: WHEN about to make a left turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK.
- TURN-LT-05: WHEN about to make a left turn, the DRIVER MUST look left, right and left again and begin the turn only when it is safe.
- TURN-LT-08: WHEN making a left turn, the DRIVER MUST accelerate smoothly during and after the turn and allow the steering wheel to straighten in the new lane.
- TURN-LT-11: WHEN making a left turn onto a one-way street AND there are three or more lanes in the DRIVER's direction of travel, the DRIVER MAY end the turn in any lane that is open.
- TURN-LT-14: WHEN turning at a T INTERSECTION from a one-way street onto a two-way street, the DRIVER MAY turn either right or left from the center lane.
- TURN-LT-15: WHEN preparing to turn left AND an oncoming vehicle has its right turn signal on, the DRIVER MUST wait for the oncoming vehicle to start its turn before beginning the left turn.
- TURN-CTL-04: WHEN moving into a CENTER LEFT TURN LANE to turn left, the DRIVER MUST signal and look over the shoulder to check the BLIND SPOTS.
- TURN-CTL-05: WHEN entering a CENTER LEFT TURN LANE to turn left, the DRIVER MUST merge completely into the CENTER LEFT TURN LANE so as not to block traffic, then turn when it is safe.
- TURN-CTL-06: WHEN entering a two-way CENTER LEFT TURN LANE, the DRIVER MUST respect the RIGHT-OF-WAY of any vehicle, BICYCLIST or motorcyclist already in the lane and yield to PEDESTRIANS.
- TURN-GEN-01: WHEN the DRIVER has started to make a turn, the DRIVER MUST follow through and complete the turn.
- TURN-GEN-02: WHEN the DRIVER misses a turn, the DRIVER MUST keep driving until the DRIVER can safely and legally turn around.
- TURN-GEN-04: WHEN turning into a side road or driveway, the DRIVER MUST check traffic behind using the rearview mirror, side mirrors and by turning the head.
- TURN-GEN-05: WHEN driving on ice, packed snow or another slippery surface, the DRIVER SHOULD NOT make fast turns.
- TURN-GEN-06: WHEN driving in wet or rainy conditions AND changing direction, the DRIVER MUST slow down.
- TURN-UT-01: WHEN making a U-TURN, the DRIVER MUST signal and use the left turn lane or far-left lane.
- TURN-UT-13: WHEN the DRIVER has entered a roadway against traffic, the DRIVER MUST back out or turn around when it is safe.
- TURN-YLD-03: WHEN turning from the ending road at a T INTERSECTION without stop or yield signs, the DRIVER MUST yield to vehicles, BICYCLISTS and PEDESTRIANS on the through road.
- TURN-YLD-04: WHEN turning AND there is a PEDESTRIAN using a guide dog or white cane, the DRIVER MUST give the PEDESTRIAN the RIGHT-OF-WAY.
- TURN-USER-01: WHEN a LIGHT RAIL VEHICLE is approaching, the DRIVER MUST NOT turn in front of the LIGHT RAIL VEHICLE.
- TURN-USER-02: WHEN about to turn across light rail tracks, the DRIVER MUST check for approaching LIGHT RAIL VEHICLES and complete the turn only when the traffic light indicates the DRIVER may proceed.
- TURN-USER-03: WHEN driving near a LARGE VEHICLE, the DRIVER MUST NOT change lanes directly in front of it to reach an exit or turn.
- TURN-BIKE-03: WHEN preparing to make a turn AND a BICYCLIST is in the path toward the turn, the DRIVER MUST merge safely behind the BICYCLIST.
- TURN-BIKE-04: WHEN making a left or right turn, the BICYCLIST MUST make the turn in the same way DRIVERS do, using turn lanes.
- TURN-BIKE-05: WHEN making a left turn, the BICYCLIST MAY use the left turn lane.
- TURN-BIKE-06: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn.
- TURN-RAB-03: WHEN changing lanes in a ROUNDABOUT OR exiting a ROUNDABOUT, the DRIVER MUST signal.

## Duplicates (0)

None.

## Out of scope (2)

- C4 (TURN-GEN-04): WHEN signalling a left turn by hand and arm, the DRIVER MUST extend the hand and arm beyond the left side of the vehicle horizontally. — hand-and-arm signal, a human-only action
- C5 (TURN-GEN-05): WHEN signalling a right turn by hand and arm, the DRIVER MUST extend the left hand and arm upward beyond the left side of the vehicle. — hand-and-arm signal, a human-only action

## Extra (no gold equivalent) (7)

- C1 (TURN-GEN-01): WHEN intending to turn a vehicle from a direct course or move right or left upon a ROADWAY, the DRIVER MUST NOT make the movement, UNLESS it can be made with reasonable safety.
- C11 (TURN-GEN-11): WHEN turning into or out of a driveway, alley or private road AND crossing a sidewalk, the DRIVER MUST yield the right-of-way to any PEDESTRIAN approaching on the sidewalk.
- C20 (TURN-LT-03): WHEN making a left turn after entering an INTERSECTION, the DRIVER MUST make the turn so as to leave the INTERSECTION in a lane lawfully available to traffic moving in that direction on the ROADWAY being entered.
- C32 (TURN-LANE-06): WHEN turning left from a side street or driveway onto a road with a TWO-WAY LEFT-TURN LANE AND the DRIVER has signalled and waited until it is safe, the DRIVER MAY drive into the TWO-WAY LEFT-TURN LANE and then merge into traffic when it is safe.
- C42 (TURN-UT-04): WHEN in a RESIDENCE DISTRICT AND any vehicle is approaching within 200 feet, the DRIVER MUST NOT make a U-TURN, UNLESS the U-TURN is made at an INTERSECTION where an OFFICIAL TRAFFIC CONTROL DEVICE controls traffic and protects the DRIVER from approaching vehicles.
- C49 (TURN-UT-11): WHEN other vehicles may hit the DRIVER's vehicle during the turn, the DRIVER MUST NOT make a U-TURN.
- C54 (TURN-USER-04): WHEN a large truck or bus ahead is making a wide right turn, the DRIVER MUST NOT try to squeeze between the truck or bus and the curb or pass it on the right.

## Covered gold rules (32)

- TURN-SIG-02 ← C3
- TURN-RT-04 ← C6, C7
- TURN-LT-03 ← C6, C7
- TURN-LT-07 ← C23
- TURN-LT-09 ← C18, C21, C27
- TURN-LT-10 ← C18, C27
- TURN-LT-13 ← C18, C27
- TURN-CTL-01 ← C30
- TURN-CTL-02 ← C29
- TURN-CTL-03 ← C31
- TURN-MARK-01 ← C25
- TURN-MARK-02 ← C26
- TURN-SIGNL-01 ← C16
- TURN-SIGNL-02 ← C17
- TURN-SIGNL-05 ← C37
- TURN-SIGNL-06 ← C36
- TURN-SIGNL-07 ← C9
- TURN-SIGNL-08 ← C8
- TURN-SIGNL-09 ← C27, C28
- TURN-UT-02 ← C40
- TURN-UT-03 ← C50
- TURN-UT-04 ← C39
- TURN-UT-05 ← C47
- TURN-UT-06 ← C45
- TURN-UT-07 ← C46
- TURN-UT-08 ← C47
- TURN-UT-09 ← C44
- TURN-UT-10 ← C48
- TURN-UT-11 ← C43
- TURN-UT-12 ← C41
- TURN-YLD-02 ← C22, C51, C53
- TURN-YLD-05 ← C10

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| INTERSECTION | INTERSECTION |
| ROADWAY | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN | PEDESTRIAN |
| CYCLIST | BICYCLIST |
| BICYCLE LANE | BIKE LANE |
| LIMIT LINE | LIMIT LINE |
| U-TURN | U-TURN |
| TWO-WAY LEFT-TURN LANE | CENTER LEFT TURN LANE |
| DIVIDED HIGHWAY | (no gold equivalent) |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| RESIDENCE DISTRICT | (no gold equivalent) |
| OFFICIAL TRAFFIC CONTROL DEVICE | (no gold equivalent) |
| GREEN ARROW | (no gold equivalent) |
| YELLOW ARROW | (no gold equivalent) |
| FLASHING YELLOW ARROW | (no gold equivalent) |
| RED ARROW | (no gold equivalent) |
| ONE-WAY STREET | (no gold equivalent) |
| ROUNDABOUT | ROUNDABOUT |
