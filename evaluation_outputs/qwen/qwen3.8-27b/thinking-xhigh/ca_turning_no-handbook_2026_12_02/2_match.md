# Semantic match: ca_turning_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_turning_no-handbook_2026_12_02.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · turning · no-handbook |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 11 covered, 11 partial, 63 missing |
| Extracted rules (40) | 18 match, 3 conflict, 0 duplicate, 3 out of scope, 16 extra |

## Partial gold rules (11)

- **TURN-SIG-02** (condition; conditions and exceptions): C2 applies only "WHEN a ... TURN requires a signal"; gold applies whenever "preparing to turn".
  - gold: WHEN preparing to turn, the DRIVER MUST start signaling about 100 feet before the turn.
  - C2 (TURN-GEN-02): WHEN a LEFT TURN OR RIGHT TURN OR U-TURN requires a signal, the DRIVER MUST give a signal continuously for at least the last 100 feet before the turn.
- **TURN-RT-01** (exception; conditions and exceptions): C11 has no exception; gold adds "UNLESS signs or arrows indicate ... more than one lane OR ... center lane at a T INTERSECTION".
  - gold: WHEN preparing to make a right turn, the DRIVER MUST drive close to the right edge of the road, UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C11 (TURN-LANE-06): WHEN making a RIGHT TURN, the DRIVER MUST move as close as practicable to the right-hand curb or edge of the roadway in the direction intended.
- **TURN-RT-05** (exception; conditions and exceptions): C12/C19 lack gold's exception "UNLESS turning from a DEDICATED RIGHT TURN LANE" without a curb light or sign.
  - gold: WHEN about to make a right turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK, UNLESS turning from a DEDICATED RIGHT TURN LANE AND there is no traffic light or sign on the right curb of that lane.
  - C12 (TURN-SIG-01): WHEN a RED SIGNAL controls an INTERSECTION AND the DRIVER intends a RIGHT TURN, the DRIVER MUST stop before the stop line or before the CROSSWALK or before the INTERSECTION.
  - C19 (TURN-SIG-08): WHEN a STOP SIGN controls an INTERSECTION AND the DRIVER intends a TURN, the DRIVER MUST stop before the stop line or before the CROSSWALK or before the INTERSECTION.
- **TURN-RT-07** (exception; conditions and exceptions): C7 lacks gold's exceptions "one-way street onto a one-way street" and "center lane at a T INTERSECTION".
  - gold: WHEN making a right turn, the DRIVER MUST begin and end the turn in the lane closest to the right edge of the road, or in a lane that signs or arrows indicate, without turning wide into another lane, UNLESS turning from a one-way street onto a one-way street OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C7 (TURN-LANE-02): WHEN making a RIGHT TURN at an INTERSECTION, the DRIVER MUST complete the RIGHT TURN in the lane nearest the right-hand curb or edge of the roadway, UNLESS signs or markings permit otherwise.
  - C11 (TURN-LANE-06): WHEN making a RIGHT TURN, the DRIVER MUST move as close as practicable to the right-hand curb or edge of the roadway in the direction intended.
- **TURN-RT-08** (exception; conditions and exceptions): C11 has no exception; gold adds "UNLESS signs or arrows indicate that the turn can be made from ... more than one lane".
  - gold: WHEN making a right turn from a one-way street onto a one-way street, the DRIVER MUST start the turn in the far-right lane, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
  - C11 (TURN-LANE-06): WHEN making a RIGHT TURN, the DRIVER MUST move as close as practicable to the right-hand curb or edge of the roadway in the direction intended.
- **TURN-LT-01** (exception; conditions and exceptions): C9 lacks gold's exception for "the center lane at a T INTERSECTION turning from a one-way street onto a two-way street".
  - gold: WHEN preparing to make a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane, UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C9 (TURN-LANE-04): WHEN making a LEFT TURN at an INTERSECTION, the DRIVER MUST begin the LEFT TURN from the lane nearest the centerline, UNLESS signs or markings permit otherwise.
- **TURN-LT-04** (condition; conditions and exceptions): C19 requires the stop only at a "STOP SIGN"; gold also covers "a red light, a red arrow".
  - gold: WHEN about to make a left turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK.
  - C19 (TURN-SIG-08): WHEN a STOP SIGN controls an INTERSECTION AND the DRIVER intends a TURN, the DRIVER MUST stop before the stop line or before the CROSSWALK or before the INTERSECTION.
- **TURN-GEN-03** (strength; strength): C5 says "SHOULD check mirrors and blind spots"; gold says "MUST check the BLIND SPOTS".
  - gold: WHEN about to turn at an INTERSECTION, the DRIVER MUST check the BLIND SPOTS by looking over the right and left shoulders.
  - C5 (TURN-GEN-05): WHEN the DRIVER is about to make a LEFT TURN OR RIGHT TURN OR U-TURN, the DRIVER SHOULD check mirrors and blind spots for any PEDESTRIAN or CYCLIST.
- **TURN-UT-04** (condition; conditions and exceptions): C38 adds "the INTERSECTION is not in a business district or residential district" and other limits; gold allows U-turn on green at any intersection.
  - gold: WHEN at an INTERSECTION AND facing a green light or green arrow, the DRIVER MAY make a U-TURN, UNLESS a sign prohibits U-TURNS.
  - C38 (TURN-UTR-08): WHEN the DRIVER is at an INTERSECTION AND no sign prohibits a U-TURN AND no RED SIGNAL controls the INTERSECTION AND the INTERSECTION is not in a business district or residential district AND the INTERSECTION is not on a freeway or expressway AND the visibility of approaching traffic is at least 200 feet, the DRIVER MAY make a U-TURN.
- **TURN-YLD-01** (condition; conditions and exceptions): C24 covers only PEDESTRIANS "lawfully in a CROSSWALK at the INTERSECTION"; gold says "whether or not in a CROSSWALK".
  - gold: WHEN turning, the DRIVER MUST yield to PEDESTRIANS crossing the road, whether or not in a CROSSWALK.
  - C24 (TURN-YLD-01): WHEN making a LEFT TURN OR RIGHT TURN OR U-TURN at an INTERSECTION, the DRIVER MUST yield to any PEDESTRIAN lawfully in a CROSSWALK at the INTERSECTION.
- **TURN-YLD-02** (condition; conditions and exceptions): C24 yields only to pedestrians "in a CROSSWALK"; gold gives right-of-way to "any PEDESTRIAN".
  - gold: WHEN turning left at an INTERSECTION, the DRIVER MUST check for PEDESTRIANS and give the RIGHT-OF-WAY to any PEDESTRIAN, and to any approaching vehicle that is close enough to be dangerous.
  - C24 (TURN-YLD-01): WHEN making a LEFT TURN OR RIGHT TURN OR U-TURN at an INTERSECTION, the DRIVER MUST yield to any PEDESTRIAN lawfully in a CROSSWALK at the INTERSECTION.
  - C26 (TURN-YLD-03): WHEN making a LEFT TURN OR U-TURN at an INTERSECTION AND a GREEN ARROW does not control the LEFT TURN OR U-TURN, the DRIVER MUST yield to any ONCOMING VEHICLE that is lawfully in the INTERSECTION or approaching closely enough to be a hazard.

## Conflicting extracted rules (3)

- **C7 (TURN-LANE-02): WHEN making a RIGHT TURN at an INTERSECTION, the DRIVER MUST complete the RIGHT TURN in the lane nearest the right-hand curb or edge of the roadway, UNLESS signs or markings permit otherwise.** (action; conditions and exceptions): C7 requires completing "in the lane nearest the right-hand curb"; gold allows one-way to one-way turns to "end the turn in any lane".
  - gold TURN-RT-09: WHEN making a right turn from a one-way street onto a one-way street AND it is safe, the DRIVER MAY end the turn in any lane of the one-way street being entered.
- **C31 (TURN-UTR-01): WHEN making a U-TURN on a public road, the DRIVER MUST NOT make the U-TURN at a place other than an INTERSECTION.** (condition; faithfulness): C31 forbids U-turns "at a place other than an INTERSECTION"; gold allows them in residential districts and "through the opening" on divided highways.
  - gold TURN-UT-03: WHEN in a residential district AND no vehicles are approaching the DRIVER within 200 feet, the DRIVER MAY make a U-TURN.
  - gold TURN-UT-05: WHEN on a divided highway AND a center divider opening is provided, the DRIVER MAY make a U-TURN through the opening.
- **C32 (TURN-UTR-02): WHEN in a business district or residential district on a public road, the DRIVER MUST NOT make a U-TURN.** (exception; conditions and exceptions): C32 bans U-turns in "business district or residential district" without exception; gold allows residential U-turns and business-district ones "at an INTERSECTION".
  - gold TURN-UT-03: WHEN in a residential district AND no vehicles are approaching the DRIVER within 200 feet, the DRIVER MAY make a U-TURN.
  - gold TURN-UT-12: WHEN in a BUSINESS DISTRICT, the DRIVER MUST NOT make a U-TURN, UNLESS the DRIVER is at an INTERSECTION OR on a divided highway where an opening has been provided.

## Missing gold rules (63)

- TURN-SIG-01: WHEN preparing to turn, the DRIVER MUST signal the turn, even when no other vehicles are seen around the DRIVER.
- TURN-SIG-03: WHEN the DRIVER plans to turn shortly after crossing an INTERSECTION, the DRIVER SHOULD signal when almost through the INTERSECTION.
- TURN-SIG-04: WHEN the turn signal is no longer needed, the DRIVER MUST turn off the turn signal.
- TURN-RT-02: WHEN preparing to make a right turn AND a designated right turn lane is available, the DRIVER MUST enter the right turn lane at its opening.
- TURN-RT-03: WHEN making a right turn, the DRIVER MUST watch for PEDESTRIANS crossing the street, for PEDESTRIANS, BICYCLISTS and motorcyclists between the vehicle and the curb, and for BICYCLISTS and motorcyclists riding next to the vehicle.
- TURN-RT-04: WHEN approaching a right turn, the DRIVER MUST look over the right shoulder and reduce speed.
- TURN-RT-06: WHEN about to make a right turn, the DRIVER MUST look left, right and left again and turn only when it is safe.
- TURN-RT-09: WHEN making a right turn from a one-way street onto a one-way street AND it is safe, the DRIVER MAY end the turn in any lane of the one-way street being entered.
- TURN-RT-10: WHEN making a right turn AND a PUBLIC TRANSIT BUS LANE lies between the vehicle and the turn, the DRIVER MAY cross the PUBLIC TRANSIT BUS LANE to make the turn.
- TURN-RT-11: WHEN turning right from a DEDICATED RIGHT TURN LANE, the DRIVER MAY make the turn without stopping, even if the light for vehicles going straight through the INTERSECTION is red, UNLESS a traffic light or sign on the right curb of the DEDICATED RIGHT TURN LANE requires otherwise.
- TURN-RT-12: WHEN turning right from a DEDICATED RIGHT TURN LANE AND there is a traffic light or sign on the right curb of that lane, the DRIVER MUST obey that light or sign.
- TURN-LT-02: WHEN entering a designated left turn lane, the DRIVER MUST enter at the opening without crossing any solid line.
- TURN-LT-03: WHEN approaching a left turn, the DRIVER MUST look over the left shoulder and reduce speed.
- TURN-LT-05: WHEN about to make a left turn, the DRIVER MUST look left, right and left again and begin the turn only when it is safe.
- TURN-LT-06: WHEN making a left turn, the DRIVER MUST proceed into the INTERSECTION while turning, without turning the steering wheel too soon and entering the lane of oncoming vehicles, and complete the turn in the left lane, or in any open lane when the street being entered is one-way with three or more lanes in the DRIVER's direction of travel, or in a lane that signs or arrows indicate.
- TURN-LT-07: WHEN waiting to make a left turn, the DRIVER MUST keep the wheels pointed straight ahead until it is safe to start the turn.
- TURN-LT-08: WHEN making a left turn, the DRIVER MUST accelerate smoothly during and after the turn and allow the steering wheel to straighten in the new lane.
- TURN-LT-09: WHEN making a left turn from a two-way street onto a two-way street, the DRIVER MUST start the turn in the left lane closest to the middle of the street and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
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
- TURN-MARK-02: WHEN there is a BARRIER beside the DRIVER's lane, the DRIVER MUST NOT make a left turn or a U-TURN across the BARRIER, UNLESS the turn is made at a designated opening in the BARRIER.
- TURN-GEN-01: WHEN the DRIVER has started to make a turn, the DRIVER MUST follow through and complete the turn.
- TURN-GEN-02: WHEN the DRIVER misses a turn, the DRIVER MUST keep driving until the DRIVER can safely and legally turn around.
- TURN-GEN-04: WHEN turning into a side road or driveway, the DRIVER MUST check traffic behind using the rearview mirror, side mirrors and by turning the head.
- TURN-GEN-05: WHEN driving on ice, packed snow or another slippery surface, the DRIVER SHOULD NOT make fast turns.
- TURN-GEN-06: WHEN driving in wet or rainy conditions AND changing direction, the DRIVER MUST slow down.
- TURN-SIGNL-04: WHEN facing a yellow arrow AND the DRIVER cannot stop safely or is already in the INTERSECTION, the DRIVER MUST cautiously complete the turn and pay attention to the next signal.
- TURN-SIGNL-05: WHEN facing a flashing yellow arrow AND the DRIVER has yielded to oncoming traffic, the DRIVER MAY turn left with caution.
- TURN-SIGNL-07: WHEN a regulatory sign prohibits a turn, the DRIVER MUST NOT make the prohibited turn.
- TURN-SIGNL-09: WHEN signs or arrows indicate that a turn can be made from or end in more than one lane, the DRIVER MAY turn from or end the turn in any of the indicated lanes.
- TURN-UT-01: WHEN making a U-TURN, the DRIVER MUST signal and use the left turn lane or far-left lane.
- TURN-UT-02: WHEN there is a single set of double yellow lines, the DRIVER MAY make a U-TURN across the double yellow lines.
- TURN-UT-03: WHEN in a residential district AND no vehicles are approaching the DRIVER within 200 feet, the DRIVER MAY make a U-TURN.
- TURN-UT-05: WHEN on a divided highway AND a center divider opening is provided, the DRIVER MAY make a U-TURN through the opening.
- TURN-UT-07: WHEN at or on a railroad crossing, the DRIVER MUST NOT make a U-TURN.
- TURN-UT-08: WHEN on a divided highway, the DRIVER MUST NOT make a U-TURN by crossing a dividing section, curb, strip of land or two sets of double yellow lines.
- TURN-UT-10: WHEN on a one-way street, the DRIVER MUST NOT make a U-TURN.
- TURN-UT-11: WHEN in front of a fire station, the DRIVER MUST NOT make a U-TURN or use the fire station driveway to turn around.
- TURN-UT-12: WHEN in a BUSINESS DISTRICT, the DRIVER MUST NOT make a U-TURN, UNLESS the DRIVER is at an INTERSECTION OR on a divided highway where an opening has been provided.
- TURN-UT-13: WHEN the DRIVER has entered a roadway against traffic, the DRIVER MUST back out or turn around when it is safe.
- TURN-YLD-03: WHEN turning from the ending road at a T INTERSECTION without stop or yield signs, the DRIVER MUST yield to vehicles, BICYCLISTS and PEDESTRIANS on the through road.
- TURN-YLD-04: WHEN turning AND there is a PEDESTRIAN using a guide dog or white cane, the DRIVER MUST give the PEDESTRIAN the RIGHT-OF-WAY.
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

## Out of scope (3)

- C3 (TURN-GEN-03): WHEN a LEFT TURN OR RIGHT TURN OR U-TURN requires a signal AND the vehicle turn signal is inoperative, the DRIVER MUST give a hand signal continuously for at least the last 100 feet before the turn. — about hand signals, which only a human can give
- C4 (TURN-GEN-04): WHEN the DRIVER is stopped in an INTERSECTION waiting to make a LEFT TURN OR RIGHT TURN OR U-TURN, the DRIVER MUST NOT obstruct a CROSSWALK or the lane intended for through traffic. — not blocking the intersection is out of scope per scope notes
- C15 (TURN-SIG-04): WHEN a GREEN SIGNAL controls an INTERSECTION AND the DRIVER intends to enter the INTERSECTION to make a TURN, the DRIVER MUST NOT enter the INTERSECTION, UNLESS there is enough space beyond the INTERSECTION to clear it without blocking a CROSSWALK or through traffic. — not blocking the intersection is out of scope per scope notes

## Extra (no gold equivalent) (16)

- C1 (TURN-GEN-01): WHEN making a LEFT TURN OR RIGHT TURN OR U-TURN, the DRIVER MUST proceed in a safe manner and without interfering with other traffic.
- C8 (TURN-LANE-03): WHEN making a LEFT TURN at an INTERSECTION, the DRIVER MUST complete the LEFT TURN within the lane or lanes intended for travel in the direction of the turn.
- C10 (TURN-LANE-05): WHEN a lane is marked for through traffic AND the DRIVER intends a TURN, the DRIVER MUST NOT make a TURN from that lane, UNLESS the marking or sign permits the TURN.
- C17 (TURN-SIG-06): WHEN a YELLOW SIGNAL is displayed AND the DRIVER intends to make a TURN AND it is safe to stop, the DRIVER MUST stop before entering the INTERSECTION.
- C18 (TURN-SIG-07): WHEN a YELLOW SIGNAL is displayed AND the DRIVER intends to make a TURN AND it is not safe to stop, the DRIVER MAY proceed into the INTERSECTION and complete the TURN.
- C20 (TURN-SIG-09): WHEN a STOP SIGN controls an INTERSECTION AND the DRIVER intends a TURN, the DRIVER MUST yield to vehicles and any PEDESTRIAN already in the INTERSECTION before making the TURN.
- C22 (TURN-SIG-11): WHEN a flashing red light is displayed at an INTERSECTION, the DRIVER MUST treat the INTERSECTION as controlled by a STOP SIGN.
- C23 (TURN-SIG-12): WHEN a yield sign controls an INTERSECTION AND the DRIVER intends a TURN, the DRIVER MUST yield to vehicles and any PEDESTRIAN in the INTERSECTION before making the TURN.
- C25 (TURN-YLD-02): WHEN making a LEFT TURN OR RIGHT TURN OR U-TURN at an INTERSECTION, the DRIVER SHOULD yield to any CYCLIST lawfully in a CROSSWALK at the INTERSECTION or in the path of the TURN.
- C27 (TURN-YLD-04): WHEN making a LEFT TURN OR RIGHT TURN into a driveway or private road, the DRIVER MUST yield to any PEDESTRIAN and to vehicles in the driveway or private road.
- C29 (TURN-YLD-06): WHEN a GREEN SIGNAL controls an INTERSECTION AND the DRIVER makes a TURN, the DRIVER MUST yield to vehicles lawfully in the INTERSECTION.
- C30 (TURN-YLD-07): WHEN making a TURN at an INTERSECTION that has no STOP SIGN or traffic signal or yield sign, the DRIVER MUST yield to vehicles that have already entered the INTERSECTION or to vehicles on the right if arriving at the same time from different streets.
- C33 (TURN-UTR-03): WHEN on a freeway or expressway, the DRIVER MUST NOT make a U-TURN.
- C35 (TURN-UTR-05): WHEN a RED SIGNAL controls the INTERSECTION, the DRIVER MUST NOT make a U-TURN.
- C36 (TURN-UTR-06): WHEN a GREEN SIGNAL controls the INTERSECTION AND a sign prohibits a LEFT TURN OR U-TURN, the DRIVER MUST NOT make a U-TURN.
- C39 (TURN-MARK-01): WHEN making a TURN at an INTERSECTION, the DRIVER MUST NOT cross the curb or edge of the roadway.

## Covered gold rules (11)

- TURN-LT-10 ← C9
- TURN-MARK-01 ← C40
- TURN-SIGNL-01 ← C13
- TURN-SIGNL-02 ← C21
- TURN-SIGNL-03 ← C14
- TURN-SIGNL-06 ← C16
- TURN-SIGNL-08 ← C6
- TURN-SIGNL-10 ← C26
- TURN-UT-06 ← C34
- TURN-UT-09 ← C37
- TURN-YLD-05 ← C28

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| RIGHT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| RED SIGNAL | (no gold equivalent) |
| GREEN SIGNAL | (no gold equivalent) |
| GREEN ARROW | (no gold equivalent) |
| YELLOW SIGNAL | (no gold equivalent) |
| STOP SIGN | (no gold equivalent) |
| PEDESTRIAN | PEDESTRIAN |
| CYCLIST | BICYCLIST |
| ONCOMING VEHICLE | (no gold equivalent) |
| TURN LANE | (no gold equivalent) |
| DOUBLE YELLOW LINE | (no gold equivalent) |
