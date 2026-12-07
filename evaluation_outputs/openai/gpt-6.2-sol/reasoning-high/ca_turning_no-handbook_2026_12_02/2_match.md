# Semantic match: ca_turning_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/ca_turning_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | ca · turning · no-handbook |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 44 covered, 16 partial, 25 missing |
| Extracted rules (74) | 50 match, 0 conflict, 0 duplicate, 7 out of scope, 17 extra |

## Partial gold rules (16)

- **TURN-RT-05** (condition; conditions and exceptions): C35 covers "stop sign or a steady red signal" but omits the gold's "red arrow" trigger for the stop.
  - gold: WHEN about to make a right turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK, UNLESS turning from a DEDICATED RIGHT TURN LANE AND there is no traffic light or sign on the right curb of that lane.
  - C35 (TURN-CTRL-01): WHEN approaching a turn controlled by a stop sign or a steady red signal or a flashing red signal, the DRIVER MUST stop at the marked LIMIT LINE or, if none, before the near-side CROSSWALK or, if none, before entering the INTERSECTION.
  - C19 (TURN-RGHT-07): WHEN a dedicated right-turn lane bypasses the signal controlling through traffic AND no stop control applies to the right-turn lane AND the turn can be made safely, the DRIVER MAY make the right turn without stopping for a red light that controls only through traffic.
- **TURN-RT-07** (exception; conditions and exceptions): C15 lets turns "from a one-way HIGHWAY OR onto a one-way ROADWAY" end in any lane; gold excepts only one-way onto one-way.
  - gold: WHEN making a right turn, the DRIVER MUST begin and end the turn in the lane closest to the right edge of the road, or in a lane that signs or arrows indicate, without turning wide into another lane, UNLESS turning from a one-way street onto a one-way street OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C13 (TURN-RGHT-01): WHEN approaching and making a right turn, the DRIVER MUST make the approach and the turn as close as practicable to the right-hand curb or edge of the ROADWAY, UNLESS an official traffic control device directs or authorizes a different path OR a statutory lane exception applies to that part of the turn.
  - C15 (TURN-RGHT-03): WHEN making a right turn at an INTERSECTION from a one-way HIGHWAY OR making a right turn at an INTERSECTION onto a one-way ROADWAY, the DRIVER MAY complete the turn in any lane lawfully available for travel in the direction of the turn, UNLESS an official traffic control device directs otherwise.
- **TURN-LT-04** (condition; conditions and exceptions): C35 lists "stop sign or a steady red signal"; gold also requires the stop at "a red arrow".
  - gold: WHEN about to make a left turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK.
  - C35 (TURN-CTRL-01): WHEN approaching a turn controlled by a stop sign or a steady red signal or a flashing red signal, the DRIVER MUST stop at the marked LIMIT LINE or, if none, before the near-side CROSSWALK or, if none, before entering the INTERSECTION.
- **TURN-LT-06** (strength; strength): C23 says "SHOULD finish in the lane nearest the center"; gold says "MUST ... complete the turn in the left lane".
  - gold: WHEN making a left turn, the DRIVER MUST proceed into the INTERSECTION while turning, without turning the steering wheel too soon and entering the lane of oncoming vehicles, and complete the turn in the left lane, or in any open lane when the street being entered is one-way with three or more lanes in the DRIVER's direction of travel, or in a lane that signs or arrows indicate.
  - C21 (TURN-LEFT-02): WHEN making a left turn at an INTERSECTION, the DRIVER MUST NOT begin the left turn before entering the INTERSECTION, UNLESS an official traffic control device directs a different turn path.
  - C27 (TURN-LEFT-08): WHEN making a left turn, the DRIVER MUST NOT turn so early that the vehicle cuts into a lane for opposing traffic on the ROADWAY being entered.
  - C23 (TURN-LEFT-04): WHEN making an ordinary single-lane left turn onto a two-way ROADWAY AND no traffic control assigns a different exit lane, the DRIVER SHOULD finish in the lane nearest the center that carries traffic in the direction of the turn.
- **TURN-LT-09** (strength; strength): C23 says end lane "SHOULD" be nearest the center; gold says "MUST ... end it in the left lane closest to the middle".
  - gold: WHEN making a left turn from a two-way street onto a two-way street, the DRIVER MUST start the turn in the left lane closest to the middle of the street and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
  - C20 (TURN-LEFT-01): WHEN approaching a left turn, the DRIVER MUST approach as close as practicable to the left-hand edge of the extreme left lane or portion of the ROADWAY lawfully available in the direction of travel, UNLESS an official traffic control device authorizes or requires a different approach.
  - C23 (TURN-LEFT-04): WHEN making an ordinary single-lane left turn onto a two-way ROADWAY AND no traffic control assigns a different exit lane, the DRIVER SHOULD finish in the lane nearest the center that carries traffic in the direction of the turn.
- **TURN-LT-11** (condition; conditions and exceptions): C22 allows any "lane lawfully available" on every left turn; gold only onto a one-way street "with three or more lanes".
  - gold: WHEN making a left turn onto a one-way street AND there are three or more lanes in the DRIVER's direction of travel, the DRIVER MAY end the turn in any lane that is open.
  - C22 (TURN-LEFT-03): WHEN completing a left turn at an INTERSECTION, the DRIVER MUST leave the INTERSECTION in a lane lawfully available for traffic going in the direction of the turn and follow any prescribed lane path.
- **TURN-LT-12** (strength; strength): C23 says end lane "SHOULD" be nearest the center; gold says "MUST ... end it in the left lane closest to the middle".
  - gold: WHEN making a left turn from a one-way street onto a two-way street, the DRIVER MUST start the turn from the far-left lane and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C20 (TURN-LEFT-01): WHEN approaching a left turn, the DRIVER MUST approach as close as practicable to the left-hand edge of the extreme left lane or portion of the ROADWAY lawfully available in the direction of travel, UNLESS an official traffic control device authorizes or requires a different approach.
  - C23 (TURN-LEFT-04): WHEN making an ordinary single-lane left turn onto a two-way ROADWAY AND no traffic control assigns a different exit lane, the DRIVER SHOULD finish in the lane nearest the center that carries traffic in the direction of the turn.
- **TURN-LT-14** (condition; conditions and exceptions): C14 only lets the middle lane "turn right"; gold lets the center lane "turn either right or left".
  - gold: WHEN turning at a T INTERSECTION from a one-way street onto a two-way street, the DRIVER MAY turn either right or left from the center lane.
  - C14 (TURN-RGHT-02): WHEN in the middle lane of a TERMINATING HIGHWAY with three marked lanes carrying traffic in the same direction AND the intersecting HIGHWAY carries traffic in both directions, the DRIVER MAY turn right into any lane lawfully available for travel in the direction of the turn, UNLESS an official traffic control device directs otherwise.
- **TURN-CTL-03** (condition; conditions and exceptions): C31 checks traffic "before entering" the lane; gold requires looking for oncoming lane traffic "when preparing to turn left from" it.
  - gold: WHEN preparing to turn left from a CENTER LEFT TURN LANE, the DRIVER MUST look for other vehicles coming toward the DRIVER in the CENTER LEFT TURN LANE.
  - C31 (TURN-LANE-04): WHEN entering a TWO-WAY LEFT-TURN LANE to prepare for a turn, the DRIVER MUST check for traffic already using the lane from either direction and give way before entering.
- **TURN-CTL-06** (condition; faithfulness): C31 gives way to "traffic already using the lane" but omits gold's "yield to PEDESTRIANS".
  - gold: WHEN entering a two-way CENTER LEFT TURN LANE, the DRIVER MUST respect the RIGHT-OF-WAY of any vehicle, BICYCLIST or motorcyclist already in the lane and yield to PEDESTRIANS.
  - C31 (TURN-LANE-04): WHEN entering a TWO-WAY LEFT-TURN LANE to prepare for a turn, the DRIVER MUST check for traffic already using the lane from either direction and give way before entering.
- **TURN-YLD-01** (condition; conditions and exceptions): C56 applies when the turn "crosses a marked CROSSWALK or an unmarked CROSSWALK"; gold says "whether or not in a CROSSWALK".
  - gold: WHEN turning, the DRIVER MUST yield to PEDESTRIANS crossing the road, whether or not in a CROSSWALK.
  - C56 (TURN-USER-01): WHEN the turn crosses a marked CROSSWALK or an unmarked CROSSWALK at an INTERSECTION AND a pedestrian is crossing in it, the DRIVER MUST yield to the pedestrian and slow or take other action as necessary to safeguard the pedestrian, UNLESS a specific provision of the pedestrian laws provides otherwise.
- **TURN-YLD-03** (condition; conditions and exceptions): C53 yields only when a through vehicle "enters at the same time"; gold yields to all through-road vehicles, bicyclists and pedestrians.
  - gold: WHEN turning from the ending road at a T INTERSECTION without stop or yield signs, the DRIVER MUST yield to vehicles, BICYCLISTS and PEDESTRIANS on the through road.
  - C53 (TURN-YLD-07): WHEN turning from a TERMINATING HIGHWAY at an uncontrolled INTERSECTION or an INTERSECTION with inoperative signals AND a vehicle on the continuing HIGHWAY enters at the same time, the DRIVER MUST yield to the vehicle on the continuing HIGHWAY.
- **TURN-BIKE-01** (condition; conditions and exceptions): C59 only limits use "to prepare for a turn" to 200 feet; gold also bans driving in the BIKE LANE otherwise.
  - gold: WHEN driving on a road with a BIKE LANE, the DRIVER MUST NOT drive in the BIKE LANE, UNLESS preparing to turn AND within 200 feet of the turn.
  - C59 (TURN-USER-04): WHEN using a BICYCLE LANE to prepare for a turn at an INTERSECTION, the DRIVER of a motor vehicle MUST NOT drive in the BICYCLE LANE more than 200 feet before the INTERSECTION.
- **TURN-RAB-01** (action; granularity): C71 says "select the lane for the intended exit" per signs; gold specifies "choose the right lane and exit in the right lane".
  - gold: WHEN turning right at a ROUNDABOUT with multiple lanes, the DRIVER MUST choose the right lane and exit in the right lane.
  - C71 (TURN-RND-01): WHEN approaching a multilane roundabout to turn right or left or reverse direction, the DRIVER MUST select the lane for the intended exit before entering and follow the posted signs and lane arrows.
- **TURN-RAB-02** (action; granularity): C71 says "select the lane for the intended exit"; gold specifies "enter in the left lane" to turn left.
  - gold: WHEN turning left at a ROUNDABOUT with multiple lanes, the DRIVER MUST enter in the left lane and continue driving counter-clockwise until reaching the exit to the left.
  - C71 (TURN-RND-01): WHEN approaching a multilane roundabout to turn right or left or reverse direction, the DRIVER MUST select the lane for the intended exit before entering and follow the posted signs and lane arrows.
  - C73 (TURN-RND-03): WHEN using a roundabout to make a right turn or left turn or to reverse direction, the DRIVER MUST travel counterclockwise and signal when exiting.
- **TURN-RAB-03** (condition; conditions and exceptions): C73 requires to "signal when exiting" only; gold also requires signalling "when changing lanes in a ROUNDABOUT".
  - gold: WHEN changing lanes in a ROUNDABOUT OR exiting a ROUNDABOUT, the DRIVER MUST signal.
  - C73 (TURN-RND-03): WHEN using a roundabout to make a right turn or left turn or to reverse direction, the DRIVER MUST travel counterclockwise and signal when exiting.

## Conflicting extracted rules (0)


## Missing gold rules (25)

- TURN-SIG-03: WHEN the DRIVER plans to turn shortly after crossing an INTERSECTION, the DRIVER SHOULD signal when almost through the INTERSECTION.
- TURN-RT-03: WHEN making a right turn, the DRIVER MUST watch for PEDESTRIANS crossing the street, for PEDESTRIANS, BICYCLISTS and motorcyclists between the vehicle and the curb, and for BICYCLISTS and motorcyclists riding next to the vehicle.
- TURN-RT-06: WHEN about to make a right turn, the DRIVER MUST look left, right and left again and turn only when it is safe.
- TURN-RT-12: WHEN turning right from a DEDICATED RIGHT TURN LANE AND there is a traffic light or sign on the right curb of that lane, the DRIVER MUST obey that light or sign.
- TURN-LT-05: WHEN about to make a left turn, the DRIVER MUST look left, right and left again and begin the turn only when it is safe.
- TURN-LT-08: WHEN making a left turn, the DRIVER MUST accelerate smoothly during and after the turn and allow the steering wheel to straighten in the new lane.
- TURN-LT-15: WHEN preparing to turn left AND an oncoming vehicle has its right turn signal on, the DRIVER MUST wait for the oncoming vehicle to start its turn before beginning the left turn.
- TURN-CTL-04: WHEN moving into a CENTER LEFT TURN LANE to turn left, the DRIVER MUST signal and look over the shoulder to check the BLIND SPOTS.
- TURN-CTL-05: WHEN entering a CENTER LEFT TURN LANE to turn left, the DRIVER MUST merge completely into the CENTER LEFT TURN LANE so as not to block traffic, then turn when it is safe.
- TURN-GEN-01: WHEN the DRIVER has started to make a turn, the DRIVER MUST follow through and complete the turn.
- TURN-GEN-02: WHEN the DRIVER misses a turn, the DRIVER MUST keep driving until the DRIVER can safely and legally turn around.
- TURN-GEN-03: WHEN about to turn at an INTERSECTION, the DRIVER MUST check the BLIND SPOTS by looking over the right and left shoulders.
- TURN-GEN-04: WHEN turning into a side road or driveway, the DRIVER MUST check traffic behind using the rearview mirror, side mirrors and by turning the head.
- TURN-GEN-05: WHEN driving on ice, packed snow or another slippery surface, the DRIVER SHOULD NOT make fast turns.
- TURN-GEN-06: WHEN driving in wet or rainy conditions AND changing direction, the DRIVER MUST slow down.
- TURN-SIGNL-04: WHEN facing a yellow arrow AND the DRIVER cannot stop safely or is already in the INTERSECTION, the DRIVER MUST cautiously complete the turn and pay attention to the next signal.
- TURN-UT-13: WHEN the DRIVER has entered a roadway against traffic, the DRIVER MUST back out or turn around when it is safe.
- TURN-YLD-04: WHEN turning AND there is a PEDESTRIAN using a guide dog or white cane, the DRIVER MUST give the PEDESTRIAN the RIGHT-OF-WAY.
- TURN-USER-01: WHEN a LIGHT RAIL VEHICLE is approaching, the DRIVER MUST NOT turn in front of the LIGHT RAIL VEHICLE.
- TURN-USER-02: WHEN about to turn across light rail tracks, the DRIVER MUST check for approaching LIGHT RAIL VEHICLES and complete the turn only when the traffic light indicates the DRIVER may proceed.
- TURN-USER-03: WHEN driving near a LARGE VEHICLE, the DRIVER MUST NOT change lanes directly in front of it to reach an exit or turn.
- TURN-BIKE-03: WHEN preparing to make a turn AND a BICYCLIST is in the path toward the turn, the DRIVER MUST merge safely behind the BICYCLIST.
- TURN-BIKE-04: WHEN making a left or right turn, the BICYCLIST MUST make the turn in the same way DRIVERS do, using turn lanes.
- TURN-BIKE-05: WHEN making a left turn, the BICYCLIST MAY use the left turn lane.
- TURN-BIKE-06: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn.

## Duplicates (0)

None.

## Out of scope (7)

- C7 (TURN-SIG-04): WHEN giving a required turn signal, the DRIVER MAY use signal lamps or the prescribed hand-and-arm signal, UNLESS the vehicle's dimensions require the signal to be given by lamps. — about choosing hand-and-arm signals versus lamps
- C9 (TURN-SIG-06): WHEN giving a left-turn signal by hand and arm, the DRIVER MUST extend the left hand and arm horizontally beyond the left side of the vehicle. — hand-and-arm signal technique
- C10 (TURN-SIG-07): WHEN giving a right-turn signal by hand and arm, the DRIVER MUST extend the left hand and arm upward beyond the left side of the vehicle, UNLESS the signaler is a BICYCLIST using the permitted right-arm signal. — hand-and-arm signal technique
- C11 (TURN-SIG-08): WHEN giving a right-turn signal by hand and arm, the BICYCLIST MAY extend the right hand and arm horizontally to the right side of the bicycle. — bicyclist hand-and-arm signal
- C44 (TURN-CTRL-10): WHEN about to enter an INTERSECTION or marked CROSSWALK to turn, the DRIVER MUST NOT enter unless there is sufficient space on the other side to accommodate the vehicle without obstructing the passage of vehicles or pedestrians. — not blocking an intersection is out of scope per scope notes
- C72 (TURN-RND-02): WHEN entering a roundabout to reach a turn exit, the DRIVER MUST slow down and yield to traffic already circulating before entering when there is a safe gap. — entering a roundabout is out of scope per scope notes
- C74 (TURN-RND-04): WHEN the intended roundabout exit has been missed, the DRIVER MUST continue around to reach the exit again rather than stopping or backing to take it. — missed roundabout exit is out of scope per scope notes

## Extra (no gold equivalent) (17)

- C1 (TURN-GEN-01): WHEN turning from a direct course, the DRIVER MUST NOT begin the turn until it can be made with reasonable safety.
- C3 (TURN-GEN-03): WHEN a police officer lawfully directs the proposed turning movement, the DRIVER MUST follow the officer's direction even if a traffic signal or sign otherwise indicates a different movement.
- C8 (TURN-SIG-05): WHEN giving a required turn signal on a HIGHWAY, the DRIVER of a motor vehicle MUST give the signal by lamps if the center of the top of the steering post is more than 24 inches from the left outside limit of the body, cab, or load or more than 14 feet from the rear limit of the body or load.
- C28 (TURN-LANE-01): WHEN making a left turn or a lawful U-TURN from a ROADWAY with a TWO-WAY LEFT-TURN LANE designated for the movement, the DRIVER MUST make the turn from the TWO-WAY LEFT-TURN LANE rather than from another lane.
- C33 (TURN-LANE-06): WHEN positioning for or making a turn, the DRIVER MUST NOT cross double parallel solid white lines.
- C38 (TURN-CTRL-04): WHEN facing a steady circular red signal that controls the proposed turn, the DRIVER MUST NOT enter the INTERSECTION to turn before an indication authorizes movement, UNLESS the proposed right or left turn qualifies for the statutory turn-on-red exception.
- C43 (TURN-CTRL-09): WHEN approaching an INTERSECTION to turn AND the controlling signal changes to steady circular yellow, the DRIVER MUST stop if that can be done safely or otherwise proceed cautiously if the turn is lawful and the path is clear.
- C45 (TURN-CTRL-11): WHEN approaching an INTERSECTION to turn AND its official traffic signals are inoperative, the DRIVER MUST stop at the INTERSECTION and proceed with caution only when safe, UNLESS an officer directing traffic instructs otherwise.
- C46 (TURN-CTRL-12): WHEN entering an INTERSECTION to turn under a flashing circular yellow traffic signal, the DRIVER MUST proceed with caution.
- C48 (TURN-YLD-02): WHEN approaching from the opposite direction AND another driver is making a lawful left turn or U-TURN after yielding as required and giving any required signal, the DRIVER MUST yield to the turning vehicle.
- C49 (TURN-YLD-03): WHEN turning after stopping at a stop sign or flashing circular red signal, the DRIVER MUST yield to vehicles that have approached from another HIGHWAY or are approaching closely enough to constitute an immediate hazard and continue yielding until the turn can be made with reasonable safety.
- C50 (TURN-YLD-04): WHEN approaching an INTERSECTION to turn under a yield sign, the DRIVER MUST yield to vehicles that have entered from another HIGHWAY or are approaching closely enough to constitute an immediate hazard and stop if necessary to yield.
- C51 (TURN-YLD-05): WHEN approaching an uncontrolled INTERSECTION to turn AND a vehicle has entered it from a different HIGHWAY, the DRIVER MUST yield to the vehicle already in the INTERSECTION.
- C52 (TURN-YLD-06): WHEN turning at an uncontrolled INTERSECTION or an all-way stop or an INTERSECTION with inoperative signals AND a vehicle from a different HIGHWAY enters at the same time from the immediate right, the DRIVER MUST yield to the vehicle on the right, UNLESS the uncontrolled or inoperative-signal INTERSECTION gives priority to traffic on the continuing HIGHWAY.
- C55 (TURN-YLD-09): WHEN approaching a vehicle turning onto the HIGHWAY from public or private property or an alley after it has yielded as required, the DRIVER on a HIGHWAY MUST yield to the entering vehicle.
- C57 (TURN-USER-02): WHEN turning into or out of a driveway or other access and about to drive over a sidewalk, the DRIVER of a motor vehicle MUST yield to any pedestrian approaching on the sidewalk before driving onto it.
- C60 (TURN-USER-05): WHEN a large vehicle is turning right ahead after moving left or leaving space at the curb, the DRIVER MUST NOT attempt to pass between the large vehicle and the curb.

## Covered gold rules (44)

- TURN-SIG-01 ← C4, C6
- TURN-SIG-02 ← C5
- TURN-SIG-04 ← C12
- TURN-RT-01 ← C13
- TURN-RT-02 ← C16
- TURN-RT-04 ← C17
- TURN-RT-08 ← C13
- TURN-RT-09 ← C15
- TURN-RT-10 ← C18
- TURN-RT-11 ← C19
- TURN-LT-01 ← C20
- TURN-LT-02 ← C24
- TURN-LT-03 ← C25
- TURN-LT-07 ← C26
- TURN-LT-10 ← C20
- TURN-LT-13 ← C20
- TURN-CTL-01 ← C29
- TURN-CTL-02 ← C30
- TURN-MARK-01 ← C32
- TURN-MARK-02 ← C34
- TURN-SIGNL-01 ← C36
- TURN-SIGNL-02 ← C39
- TURN-SIGNL-03 ← C37
- TURN-SIGNL-05 ← C42
- TURN-SIGNL-06 ← C41
- TURN-SIGNL-07 ← C2
- TURN-SIGNL-08 ← C2
- TURN-SIGNL-09 ← C2
- TURN-SIGNL-10 ← C47
- TURN-UT-01 ← C61, C62
- TURN-UT-02 ← C32
- TURN-UT-03 ← C65
- TURN-UT-04 ← C40, C41
- TURN-UT-05 ← C34
- TURN-UT-06 ← C63
- TURN-UT-07 ← C70
- TURN-UT-08 ← C34
- TURN-UT-09 ← C66
- TURN-UT-10 ← C69
- TURN-UT-11 ← C67, C68
- TURN-UT-12 ← C64
- TURN-YLD-02 ← C47, C56
- TURN-YLD-05 ← C54
- TURN-BIKE-02 ← C58

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| U-TURN | U-TURN |
| LIMIT LINE | LIMIT LINE |
| CROSSWALK | CROSSWALK |
| BICYCLE LANE | BIKE LANE |
| TWO-WAY LEFT-TURN LANE | CENTER LEFT TURN LANE |
| DIVIDING SECTION | (no gold equivalent) |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| RESIDENCE DISTRICT | (no gold equivalent) |
| TERMINATING HIGHWAY | (no gold equivalent) |
