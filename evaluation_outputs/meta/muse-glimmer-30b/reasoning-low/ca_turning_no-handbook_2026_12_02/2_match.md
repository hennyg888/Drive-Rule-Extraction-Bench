# Semantic match: ca_turning_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/ca_turning_no-handbook_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | ca · turning · no-handbook |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 2 covered, 8 partial, 75 missing |
| Extracted rules (13) | 11 match, 2 conflict, 0 duplicate, 0 out of scope, 0 extra |

## Partial gold rules (8)

- **TURN-RT-01** (exception; conditions and exceptions): C3 requires "extreme right-hand lane" with no exceptions; gold excepts signs/arrows allowing more lanes and the T-intersection center lane.
  - gold: WHEN preparing to make a right turn, the DRIVER MUST drive close to the right edge of the road, UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C3 (TURN-RIGHT-03): WHEN making a RIGHT TURN at an INTERSECTION, the DRIVER MUST be in the extreme right-hand lane for the roadway being entered.
- **TURN-RT-07** (exception; conditions and exceptions): C3 has no exception; gold adds "UNLESS turning from a one-way street onto a one-way street" or T-intersection center lane, and sign-indicated lanes.
  - gold: WHEN making a right turn, the DRIVER MUST begin and end the turn in the lane closest to the right edge of the road, or in a lane that signs or arrows indicate, without turning wide into another lane, UNLESS turning from a one-way street onto a one-way street OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C3 (TURN-RIGHT-03): WHEN making a RIGHT TURN at an INTERSECTION, the DRIVER MUST be in the extreme right-hand lane for the roadway being entered.
- **TURN-LT-01** (exception; conditions and exceptions): C6 requires "extreme left-hand lane" without exceptions; gold excepts signs/arrows allowing more lanes and the T-intersection center lane.
  - gold: WHEN preparing to make a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane, UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C6 (TURN-LEFT-03): WHEN making a LEFT TURN at an INTERSECTION, the DRIVER MUST be in the extreme left-hand lane for the roadway being entered.
- **TURN-SIGNL-01** (condition; conditions and exceptions): C1 permits the turn "when approaching a steady red signal"; gold requires the DRIVER "has made a complete stop at the stop or LIMIT LINE".
  - gold: WHEN facing a solid red light AND the DRIVER has made a complete stop at the stop or LIMIT LINE AND the DRIVER has yielded to PEDESTRIANS AND it is safe, the DRIVER MAY turn right, UNLESS a sign prohibits turning right on a red light.
  - C1 (TURN-RIGHT-01): WHEN approaching a steady red signal, the DRIVER MAY make a RIGHT TURN ON RED, UNLESS a sign prohibits RIGHT TURN ON RED OR traffic is not stopped OR the turn cannot be made safely.
  - C2 (TURN-RIGHT-02): WHEN making a RIGHT TURN ON RED, the DRIVER MUST yield to PEDESTRIANS and to other traffic lawfully using the INTERSECTION.
- **TURN-SIGNL-03** (condition; conditions and exceptions): C4 permits left on red "when approaching a steady red signal"; gold requires "the DRIVER has stopped" first.
  - gold: WHEN facing a red light AND turning from a one-way street onto a one-way street AND the DRIVER has stopped AND the DRIVER has yielded to other vehicles, PEDESTRIANS and BICYCLISTS who have a green light AND it is safe, the DRIVER MAY turn left, UNLESS a sign prohibits the turn.
  - C4 (TURN-LEFT-01): WHEN approaching a steady red signal AND the DRIVER is on a ONE WAY STREET AND the roadway ahead is a ONE WAY STREET, the DRIVER MAY make a LEFT TURN ON RED, UNLESS a sign prohibits the turn OR the turn cannot be made safely.
  - C5 (TURN-LEFT-02): WHEN making a LEFT TURN ON RED, the DRIVER MUST yield to PEDESTRIANS and to other traffic lawfully using the INTERSECTION.
- **TURN-UT-12** (exception; conditions and exceptions): C9 excepts only "an INTERSECTION with a traffic-control signal"; gold excepts any INTERSECTION "OR on a divided highway where an opening has been provided".
  - gold: WHEN in a BUSINESS DISTRICT, the DRIVER MUST NOT make a U-TURN, UNLESS the DRIVER is at an INTERSECTION OR on a divided highway where an opening has been provided.
  - C9 (TURN-UTURN-02): WHEN in a business district, the DRIVER MUST NOT make a U-TURN, UNLESS the U-TURN is made at an INTERSECTION with a traffic-control signal and the signal permits it.
- **TURN-YLD-01** (condition; conditions and exceptions): C11/C12 yield to pedestrians "lawfully within a crosswalk"; gold says "whether or not in a CROSSWALK".
  - gold: WHEN turning, the DRIVER MUST yield to PEDESTRIANS crossing the road, whether or not in a CROSSWALK.
  - C11 (TURN-YIELD-01): WHEN making a RIGHT TURN, the DRIVER MUST yield to PEDESTRIANS lawfully within a crosswalk.
  - C12 (TURN-YIELD-02): WHEN making a LEFT TURN, the DRIVER MUST yield to PEDESTRIANS lawfully within a crosswalk.
- **TURN-YLD-02** (condition; conditions and exceptions): C12 limits pedestrian yielding to "within a crosswalk"; gold says give RIGHT-OF-WAY to "any PEDESTRIAN".
  - gold: WHEN turning left at an INTERSECTION, the DRIVER MUST check for PEDESTRIANS and give the RIGHT-OF-WAY to any PEDESTRIAN, and to any approaching vehicle that is close enough to be dangerous.
  - C7 (TURN-LEFT-04): WHEN making a LEFT TURN across oncoming traffic, the DRIVER MUST yield to oncoming traffic.
  - C12 (TURN-YIELD-02): WHEN making a LEFT TURN, the DRIVER MUST yield to PEDESTRIANS lawfully within a crosswalk.

## Conflicting extracted rules (2)

- **C8 (TURN-UTURN-01): WHEN approaching an INTERSECTION controlled by a traffic-control signal, the DRIVER MUST NOT make a U-TURN, UNLESS the signal displays a green arrow to permit the U-TURN.** (action; faithfulness): C8 says "MUST NOT make a U-TURN, UNLESS the signal displays a green arrow"; gold says "MAY make a U-TURN" on green light or green arrow.
  - gold TURN-UT-04: WHEN at an INTERSECTION AND facing a green light or green arrow, the DRIVER MAY make a U-TURN, UNLESS a sign prohibits U-TURNS.
- **C10 (TURN-UTURN-03): WHEN making a U-TURN, the DRIVER MUST NOT make the U-TURN in the INTERSECTION, UNLESS no crosswalk is present.** (action; faithfulness): C10 says "MUST NOT make the U-TURN in the INTERSECTION" unless no crosswalk; gold says at an INTERSECTION on green "MAY make a U-TURN".
  - gold TURN-UT-04: WHEN at an INTERSECTION AND facing a green light or green arrow, the DRIVER MAY make a U-TURN, UNLESS a sign prohibits U-TURNS.

## Missing gold rules (75)

- TURN-SIG-03: WHEN the DRIVER plans to turn shortly after crossing an INTERSECTION, the DRIVER SHOULD signal when almost through the INTERSECTION.
- TURN-SIG-04: WHEN the turn signal is no longer needed, the DRIVER MUST turn off the turn signal.
- TURN-RT-02: WHEN preparing to make a right turn AND a designated right turn lane is available, the DRIVER MUST enter the right turn lane at its opening.
- TURN-RT-03: WHEN making a right turn, the DRIVER MUST watch for PEDESTRIANS crossing the street, for PEDESTRIANS, BICYCLISTS and motorcyclists between the vehicle and the curb, and for BICYCLISTS and motorcyclists riding next to the vehicle.
- TURN-RT-04: WHEN approaching a right turn, the DRIVER MUST look over the right shoulder and reduce speed.
- TURN-RT-05: WHEN about to make a right turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK, UNLESS turning from a DEDICATED RIGHT TURN LANE AND there is no traffic light or sign on the right curb of that lane.
- TURN-RT-06: WHEN about to make a right turn, the DRIVER MUST look left, right and left again and turn only when it is safe.
- TURN-RT-08: WHEN making a right turn from a one-way street onto a one-way street, the DRIVER MUST start the turn in the far-right lane, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
- TURN-RT-09: WHEN making a right turn from a one-way street onto a one-way street AND it is safe, the DRIVER MAY end the turn in any lane of the one-way street being entered.
- TURN-RT-10: WHEN making a right turn AND a PUBLIC TRANSIT BUS LANE lies between the vehicle and the turn, the DRIVER MAY cross the PUBLIC TRANSIT BUS LANE to make the turn.
- TURN-RT-11: WHEN turning right from a DEDICATED RIGHT TURN LANE, the DRIVER MAY make the turn without stopping, even if the light for vehicles going straight through the INTERSECTION is red, UNLESS a traffic light or sign on the right curb of the DEDICATED RIGHT TURN LANE requires otherwise.
- TURN-RT-12: WHEN turning right from a DEDICATED RIGHT TURN LANE AND there is a traffic light or sign on the right curb of that lane, the DRIVER MUST obey that light or sign.
- TURN-LT-02: WHEN entering a designated left turn lane, the DRIVER MUST enter at the opening without crossing any solid line.
- TURN-LT-03: WHEN approaching a left turn, the DRIVER MUST look over the left shoulder and reduce speed.
- TURN-LT-04: WHEN about to make a left turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK.
- TURN-LT-05: WHEN about to make a left turn, the DRIVER MUST look left, right and left again and begin the turn only when it is safe.
- TURN-LT-06: WHEN making a left turn, the DRIVER MUST proceed into the INTERSECTION while turning, without turning the steering wheel too soon and entering the lane of oncoming vehicles, and complete the turn in the left lane, or in any open lane when the street being entered is one-way with three or more lanes in the DRIVER's direction of travel, or in a lane that signs or arrows indicate.
- TURN-LT-07: WHEN waiting to make a left turn, the DRIVER MUST keep the wheels pointed straight ahead until it is safe to start the turn.
- TURN-LT-08: WHEN making a left turn, the DRIVER MUST accelerate smoothly during and after the turn and allow the steering wheel to straighten in the new lane.
- TURN-LT-09: WHEN making a left turn from a two-way street onto a two-way street, the DRIVER MUST start the turn in the left lane closest to the middle of the street and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
- TURN-LT-10: WHEN making a left turn from a two-way street onto a one-way street, the DRIVER MUST start the turn from the lane closest to the middle of the two-way street (the far-left lane), UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
- TURN-LT-11: WHEN making a left turn onto a one-way street AND there are three or more lanes in the DRIVER's direction of travel, the DRIVER MAY end the turn in any lane that is open.
- TURN-LT-12: WHEN making a left turn from a one-way street onto a two-way street, the DRIVER MUST start the turn from the far-left lane and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
- TURN-LT-13: WHEN making a left turn from a one-way street onto a one-way street, the DRIVER MUST start the turn from the far-left lane, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
- TURN-LT-14: WHEN turning at a T INTERSECTION from a one-way street onto a two-way street, the DRIVER MAY turn either right or left from the center lane.
- TURN-LT-15: WHEN preparing to turn left AND an oncoming vehicle has its right turn signal on, the DRIVER MUST wait for the oncoming vehicle to start its turn before beginning the left turn.
- TURN-CTL-01: WHEN on a road with a CENTER LEFT TURN LANE, the DRIVER MUST NOT use the CENTER LEFT TURN LANE as a regular traffic lane or passing lane.
- TURN-CTL-02: WHEN using a CENTER LEFT TURN LANE to make a left turn or a U-TURN, the DRIVER MUST enter the CENTER LEFT TURN LANE within 200 feet of the turn and not drive in it for more than 200 feet.
- TURN-CTL-03: WHEN preparing to turn left from a CENTER LEFT TURN LANE, the DRIVER MUST look for other vehicles coming toward the DRIVER in the CENTER LEFT TURN LANE.
- TURN-CTL-04: WHEN moving into a CENTER LEFT TURN LANE to turn left, the DRIVER MUST signal and look over the shoulder to check the BLIND SPOTS.
- TURN-CTL-05: WHEN entering a CENTER LEFT TURN LANE to turn left, the DRIVER MUST merge completely into the CENTER LEFT TURN LANE so as not to block traffic, then turn when it is safe.
- TURN-CTL-06: WHEN entering a two-way CENTER LEFT TURN LANE, the DRIVER MUST respect the RIGHT-OF-WAY of any vehicle, BICYCLIST or motorcyclist already in the lane and yield to PEDESTRIANS.
- TURN-MARK-01: WHEN turning left to enter or exit a driveway or private road AND there is a single set of double solid yellow lines, the DRIVER MAY cross the double yellow lines to make the turn.
- TURN-MARK-02: WHEN there is a BARRIER beside the DRIVER's lane, the DRIVER MUST NOT make a left turn or a U-TURN across the BARRIER, UNLESS the turn is made at a designated opening in the BARRIER.
- TURN-GEN-01: WHEN the DRIVER has started to make a turn, the DRIVER MUST follow through and complete the turn.
- TURN-GEN-02: WHEN the DRIVER misses a turn, the DRIVER MUST keep driving until the DRIVER can safely and legally turn around.
- TURN-GEN-03: WHEN about to turn at an INTERSECTION, the DRIVER MUST check the BLIND SPOTS by looking over the right and left shoulders.
- TURN-GEN-04: WHEN turning into a side road or driveway, the DRIVER MUST check traffic behind using the rearview mirror, side mirrors and by turning the head.
- TURN-GEN-05: WHEN driving on ice, packed snow or another slippery surface, the DRIVER SHOULD NOT make fast turns.
- TURN-GEN-06: WHEN driving in wet or rainy conditions AND changing direction, the DRIVER MUST slow down.
- TURN-SIGNL-02: WHEN facing a red arrow, the DRIVER MUST NOT turn until a green light or green arrow appears.
- TURN-SIGNL-04: WHEN facing a yellow arrow AND the DRIVER cannot stop safely or is already in the INTERSECTION, the DRIVER MUST cautiously complete the turn and pay attention to the next signal.
- TURN-SIGNL-05: WHEN facing a flashing yellow arrow AND the DRIVER has yielded to oncoming traffic, the DRIVER MAY turn left with caution.
- TURN-SIGNL-06: WHEN facing a green arrow, the DRIVER MAY make a protected turn in the direction the arrow points.
- TURN-SIGNL-07: WHEN a regulatory sign prohibits a turn, the DRIVER MUST NOT make the prohibited turn.
- TURN-SIGNL-08: WHEN a lane-use sign shows that the DRIVER's lane is for turning only, the DRIVER MUST turn in the direction the sign shows.
- TURN-SIGNL-09: WHEN signs or arrows indicate that a turn can be made from or end in more than one lane, the DRIVER MAY turn from or end the turn in any of the indicated lanes.
- TURN-SIGNL-10: WHEN turning left on a solid green light AND a left-turn-yield-on-green sign is posted, the DRIVER MUST yield to oncoming traffic before turning.
- TURN-UT-01: WHEN making a U-TURN, the DRIVER MUST signal and use the left turn lane or far-left lane.
- TURN-UT-02: WHEN there is a single set of double yellow lines, the DRIVER MAY make a U-TURN across the double yellow lines.
- TURN-UT-03: WHEN in a residential district AND no vehicles are approaching the DRIVER within 200 feet, the DRIVER MAY make a U-TURN.
- TURN-UT-04: WHEN at an INTERSECTION AND facing a green light or green arrow, the DRIVER MAY make a U-TURN, UNLESS a sign prohibits U-TURNS.
- TURN-UT-05: WHEN on a divided highway AND a center divider opening is provided, the DRIVER MAY make a U-TURN through the opening.
- TURN-UT-06: WHEN a sign prohibits U-TURNS, the DRIVER MUST NOT make a U-TURN.
- TURN-UT-07: WHEN at or on a railroad crossing, the DRIVER MUST NOT make a U-TURN.
- TURN-UT-08: WHEN on a divided highway, the DRIVER MUST NOT make a U-TURN by crossing a dividing section, curb, strip of land or two sets of double yellow lines.
- TURN-UT-09: WHEN the DRIVER cannot see clearly for 200 feet in each direction, the DRIVER MUST NOT make a U-TURN.
- TURN-UT-10: WHEN on a one-way street, the DRIVER MUST NOT make a U-TURN.
- TURN-UT-11: WHEN in front of a fire station, the DRIVER MUST NOT make a U-TURN or use the fire station driveway to turn around.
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

## Out of scope (0)

None.

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (2)

- TURN-SIG-01 ← C13
- TURN-SIG-02 ← C13

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PEDESTRIAN | PEDESTRIAN |
| INTERSECTION | INTERSECTION |
| ONE WAY STREET | (no gold equivalent) |
| RIGHT TURN ON RED | (no gold equivalent) |
| LEFT TURN ON RED | (no gold equivalent) |
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
