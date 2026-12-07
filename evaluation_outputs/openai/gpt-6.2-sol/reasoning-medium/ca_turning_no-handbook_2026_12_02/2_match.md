# Semantic match: ca_turning_no-handbook_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/ca_turning_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | ca · turning · no-handbook |
| Gold set | `gold_set/ca/turning/gold_set.json` (85 rules) |
| Scope notes | `gold_set/ca/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261206-155318-eval-match-all` |
| Gold rules | 42 covered, 14 partial, 29 missing |
| Extracted rules (74) | 47 match, 1 conflict, 0 duplicate, 5 out of scope, 21 extra |

## Partial gold rules (14)

- **TURN-SIG-02** (condition; conditions and exceptions): C4 requires the 100-foot signal only "AND another vehicle may be affected"; gold applies "WHEN preparing to turn" always.
  - gold: WHEN preparing to turn, the DRIVER MUST start signaling about 100 feet before the turn.
  - C4 (TURN-SIG-01): WHEN turning from a direct course AND another vehicle may be affected, the DRIVER MUST give the appropriate turn signal continuously during the last 100 feet traveled before turning.
- **TURN-RT-09** (condition; conditions and exceptions): C14 applies to any right turn "from a one-way highway"; gold is limited to "from a one-way street onto a one-way street".
  - gold: WHEN making a right turn from a one-way street onto a one-way street AND it is safe, the DRIVER MAY end the turn in any lane of the one-way street being entered.
  - C14 (TURN-RGHT-03): WHEN turning right at an INTERSECTION from a one-way highway, the DRIVER MAY complete the turn in any lane lawfully available to traffic moving in the direction of the turn on the roadway entered.
- **TURN-LT-01** (exception; conditions and exceptions): C20 only excepts "another lane designated for the left turn"; gold also excepts the "center lane at a T INTERSECTION".
  - gold: WHEN preparing to make a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane, UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
  - C20 (TURN-LEFT-01): WHEN approaching a left turn, the DRIVER MUST approach as close as practicable to the left edge of the extreme left lane or roadway portion lawfully available in the direction of travel, UNLESS using another lane designated for the left turn.
- **TURN-LT-07** (strength; strength): C25 says "SHOULD keep the front wheels pointed straight"; gold says "MUST keep the wheels pointed straight ahead".
  - gold: WHEN waiting to make a left turn, the DRIVER MUST keep the wheels pointed straight ahead until it is safe to start the turn.
  - C25 (TURN-LEFT-06): WHEN waiting to make a left turn, the DRIVER SHOULD keep the front wheels pointed straight ahead until it is safe to start the turn.
- **TURN-LT-09** (strength; strength): C23 says "SHOULD finish in the lane nearest the center"; gold says "MUST ... end it in the left lane closest to the middle".
  - gold: WHEN making a left turn from a two-way street onto a two-way street, the DRIVER MUST start the turn in the left lane closest to the middle of the street and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane.
  - C20 (TURN-LEFT-01): WHEN approaching a left turn, the DRIVER MUST approach as close as practicable to the left edge of the extreme left lane or roadway portion lawfully available in the direction of travel, UNLESS using another lane designated for the left turn.
  - C23 (TURN-LEFT-04): WHEN turning left from a two-way street onto another two-way street, the DRIVER SHOULD finish in the lane nearest the center of the street being entered that carries traffic in the direction of the turn, UNLESS a sign or marking directs the turn into another lane.
- **TURN-LT-14** (action; faithfulness): C15 only allows the middle lane to "turn right"; gold says the center lane "MAY turn either right or left".
  - gold: WHEN turning at a T INTERSECTION from a one-way street onto a two-way street, the DRIVER MAY turn either right or left from the center lane.
  - C15 (TURN-RGHT-04): WHEN in the middle lane of a highway with three marked lanes in the same direction that terminates at a highway carrying traffic in both directions, the DRIVER MAY turn right into any lane lawfully available to traffic moving in the direction of the turn on the roadway entered, UNLESS an official traffic control device prohibits or restricts that movement.
- **TURN-SIGNL-09** (action; granularity): C16 and C24 only allow turning "from any lane designated"; gold also allows to "end the turn in any of the indicated lanes".
  - gold: WHEN signs or arrows indicate that a turn can be made from or end in more than one lane, the DRIVER MAY turn from or end the turn in any of the indicated lanes.
  - C16 (TURN-RGHT-05): WHEN official signs or markings designate additional right-turn lanes, the DRIVER MAY turn right from any lane designated for that turn.
  - C24 (TURN-LEFT-05): WHEN official signs or markings designate additional left-turn lanes, the DRIVER MAY turn left from any lane designated for that turn.
- **TURN-UT-01** (condition; conditions and exceptions): C60 requires the far-left lane only "at an INTERSECTION controlled by traffic signals"; gold applies to every U-TURN.
  - gold: WHEN making a U-TURN, the DRIVER MUST signal and use the left turn lane or far-left lane.
  - C60 (TURN-UTRN-01): WHEN making a U-TURN at an INTERSECTION controlled by traffic signals, the DRIVER MUST start the U-TURN from the far-left lane lawfully available to traffic moving in the direction from which the turn begins.
  - C63 (TURN-UTRN-04): WHEN about to make a lawful U-TURN in a BUSINESS DISTRICT, the DRIVER MUST position the vehicle as close as practicable to the extreme left edge of the lanes moving in the direction of travel immediately before starting the turn.
- **TURN-UT-08** (exception; conditions and exceptions): C30 adds "UNLESS using an opening designated"; gold forbids crossing two sets of double yellow lines with no opening exception.
  - gold: WHEN on a divided highway, the DRIVER MUST NOT make a U-TURN by crossing a dividing section, curb, strip of land or two sets of double yellow lines.
  - C30 (TURN-MARK-05): WHEN a divided highway has a dividing section, curb, strip of land, or barrier marking separating opposing roadways, the DRIVER MUST NOT make a left turn or U-TURN across the divider, UNLESS using an opening designated and intended for that movement.
- **TURN-YLD-01** (condition; conditions and exceptions): C52 applies only "across a marked CROSSWALK or an unmarked CROSSWALK at an INTERSECTION"; gold says "whether or not in a CROSSWALK".
  - gold: WHEN turning, the DRIVER MUST yield to PEDESTRIANS crossing the road, whether or not in a CROSSWALK.
  - C52 (TURN-USER-01): WHEN turning across a marked CROSSWALK or an unmarked CROSSWALK at an INTERSECTION AND a PEDESTRIAN is crossing within it, the DRIVER MUST yield to the PEDESTRIAN and exercise due care, reducing speed or taking other action as necessary to safeguard the PEDESTRIAN.
- **TURN-YLD-02** (condition; conditions and exceptions): C52 yields to pedestrians only "within" a CROSSWALK; gold gives RIGHT-OF-WAY to "any PEDESTRIAN" when turning left.
  - gold: WHEN turning left at an INTERSECTION, the DRIVER MUST check for PEDESTRIANS and give the RIGHT-OF-WAY to any PEDESTRIAN, and to any approaching vehicle that is close enough to be dangerous.
  - C43 (TURN-YLD-01): WHEN intending to turn left or complete a U-TURN on a highway OR intending to turn left into public or private property or an alley, the DRIVER MUST yield to all vehicles approaching from the opposite direction that are close enough to constitute a hazard at any time during the turn and continue yielding until the turn can be made with reasonable safety.
  - C52 (TURN-USER-01): WHEN turning across a marked CROSSWALK or an unmarked CROSSWALK at an INTERSECTION AND a PEDESTRIAN is crossing within it, the DRIVER MUST yield to the PEDESTRIAN and exercise due care, reducing speed or taking other action as necessary to safeguard the PEDESTRIAN.
- **TURN-YLD-03** (condition; conditions and exceptions): C49 yields only "to the vehicle on the continuing road"; gold also yields to "BICYCLISTS and PEDESTRIANS on the through road".
  - gold: WHEN turning from the ending road at a T INTERSECTION without stop or yield signs, the DRIVER MUST yield to vehicles, BICYCLISTS and PEDESTRIANS on the through road.
  - C49 (TURN-YLD-07): WHEN approaching to turn from the terminating road at a T-shaped INTERSECTION without stop or yield controls AND a vehicle on the continuing road is entering or approaching at the same time, the DRIVER MUST yield to the vehicle on the continuing road.
- **TURN-RAB-01** (action; faithfulness): C70 only requires selecting "the right entry lane"; gold also requires to "exit in the right lane".
  - gold: WHEN turning right at a ROUNDABOUT with multiple lanes, the DRIVER MUST choose the right lane and exit in the right lane.
  - C70 (TURN-RND-01): WHEN approaching a multilane roundabout to turn right, turn left, or return in the opposite direction, the DRIVER MUST select the right entry lane for a right turn or the left entry lane for a left turn or return in the opposite direction, UNLESS signs or markings prescribe a different lane for the intended exit.
- **TURN-RAB-03** (condition; conditions and exceptions): C73 requires signaling only "before exiting"; gold also requires signaling when "changing lanes in a ROUNDABOUT".
  - gold: WHEN changing lanes in a ROUNDABOUT OR exiting a ROUNDABOUT, the DRIVER MUST signal.
  - C73 (TURN-RND-04): WHEN preparing to exit a roundabout, the DRIVER MUST signal right before exiting.

## Conflicting extracted rules (1)

- **C22 (TURN-LEFT-03): WHEN completing a left turn at an INTERSECTION, the DRIVER MUST leave the INTERSECTION in a lane lawfully available to traffic moving in the direction of the turn on the roadway entered.** (action; faithfulness): C22 allows leaving "in a lane lawfully available" (not the leftmost); gold requires to "complete the turn in the left lane".
  - gold TURN-LT-06: WHEN making a left turn, the DRIVER MUST proceed into the INTERSECTION while turning, without turning the steering wheel too soon and entering the lane of oncoming vehicles, and complete the turn in the left lane, or in any open lane when the street being entered is one-way with three or more lanes in the DRIVER's direction of travel, or in a lane that signs or arrows indicate.

## Missing gold rules (29)

- TURN-RT-03: WHEN making a right turn, the DRIVER MUST watch for PEDESTRIANS crossing the street, for PEDESTRIANS, BICYCLISTS and motorcyclists between the vehicle and the curb, and for BICYCLISTS and motorcyclists riding next to the vehicle.
- TURN-LT-02: WHEN entering a designated left turn lane, the DRIVER MUST enter at the opening without crossing any solid line.
- TURN-LT-03: WHEN approaching a left turn, the DRIVER MUST look over the left shoulder and reduce speed.
- TURN-LT-05: WHEN about to make a left turn, the DRIVER MUST look left, right and left again and begin the turn only when it is safe.
- TURN-LT-06: WHEN making a left turn, the DRIVER MUST proceed into the INTERSECTION while turning, without turning the steering wheel too soon and entering the lane of oncoming vehicles, and complete the turn in the left lane, or in any open lane when the street being entered is one-way with three or more lanes in the DRIVER's direction of travel, or in a lane that signs or arrows indicate.
- TURN-LT-08: WHEN making a left turn, the DRIVER MUST accelerate smoothly during and after the turn and allow the steering wheel to straighten in the new lane.
- TURN-LT-11: WHEN making a left turn onto a one-way street AND there are three or more lanes in the DRIVER's direction of travel, the DRIVER MAY end the turn in any lane that is open.
- TURN-LT-12: WHEN making a left turn from a one-way street onto a two-way street, the DRIVER MUST start the turn from the far-left lane and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street.
- TURN-LT-15: WHEN preparing to turn left AND an oncoming vehicle has its right turn signal on, the DRIVER MUST wait for the oncoming vehicle to start its turn before beginning the left turn.
- TURN-CTL-03: WHEN preparing to turn left from a CENTER LEFT TURN LANE, the DRIVER MUST look for other vehicles coming toward the DRIVER in the CENTER LEFT TURN LANE.
- TURN-CTL-04: WHEN moving into a CENTER LEFT TURN LANE to turn left, the DRIVER MUST signal and look over the shoulder to check the BLIND SPOTS.
- TURN-CTL-05: WHEN entering a CENTER LEFT TURN LANE to turn left, the DRIVER MUST merge completely into the CENTER LEFT TURN LANE so as not to block traffic, then turn when it is safe.
- TURN-CTL-06: WHEN entering a two-way CENTER LEFT TURN LANE, the DRIVER MUST respect the RIGHT-OF-WAY of any vehicle, BICYCLIST or motorcyclist already in the lane and yield to PEDESTRIANS.
- TURN-GEN-01: WHEN the DRIVER has started to make a turn, the DRIVER MUST follow through and complete the turn.
- TURN-GEN-02: WHEN the DRIVER misses a turn, the DRIVER MUST keep driving until the DRIVER can safely and legally turn around.
- TURN-GEN-03: WHEN about to turn at an INTERSECTION, the DRIVER MUST check the BLIND SPOTS by looking over the right and left shoulders.
- TURN-GEN-04: WHEN turning into a side road or driveway, the DRIVER MUST check traffic behind using the rearview mirror, side mirrors and by turning the head.
- TURN-GEN-05: WHEN driving on ice, packed snow or another slippery surface, the DRIVER SHOULD NOT make fast turns.
- TURN-GEN-06: WHEN driving in wet or rainy conditions AND changing direction, the DRIVER MUST slow down.
- TURN-SIGNL-04: WHEN facing a yellow arrow AND the DRIVER cannot stop safely or is already in the INTERSECTION, the DRIVER MUST cautiously complete the turn and pay attention to the next signal.
- TURN-SIGNL-06: WHEN facing a green arrow, the DRIVER MAY make a protected turn in the direction the arrow points.
- TURN-UT-13: WHEN the DRIVER has entered a roadway against traffic, the DRIVER MUST back out or turn around when it is safe.
- TURN-USER-01: WHEN a LIGHT RAIL VEHICLE is approaching, the DRIVER MUST NOT turn in front of the LIGHT RAIL VEHICLE.
- TURN-USER-02: WHEN about to turn across light rail tracks, the DRIVER MUST check for approaching LIGHT RAIL VEHICLES and complete the turn only when the traffic light indicates the DRIVER may proceed.
- TURN-USER-03: WHEN driving near a LARGE VEHICLE, the DRIVER MUST NOT change lanes directly in front of it to reach an exit or turn.
- TURN-BIKE-01: WHEN driving on a road with a BIKE LANE, the DRIVER MUST NOT drive in the BIKE LANE, UNLESS preparing to turn AND within 200 feet of the turn.
- TURN-BIKE-04: WHEN making a left or right turn, the BICYCLIST MUST make the turn in the same way DRIVERS do, using turn lanes.
- TURN-BIKE-05: WHEN making a left turn, the BICYCLIST MAY use the left turn lane.
- TURN-BIKE-06: WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn.

## Duplicates (0)

None.

## Out of scope (5)

- C3 (TURN-GEN-03): WHEN turning at an INTERSECTION AND there is insufficient space beyond the INTERSECTION or marked CROSSWALK to accommodate the vehicle without obstructing through passage, the DRIVER MUST NOT enter the INTERSECTION or marked CROSSWALK. — not blocking an intersection is out of scope per scope notes
- C8 (TURN-SIG-05): WHEN giving a left-turn signal by hand and arm, the DRIVER MUST extend the hand and arm horizontally from the left side. — hand-and-arm signals are human-only actions
- C9 (TURN-SIG-06): WHEN giving a right-turn signal by hand and arm, the DRIVER MUST extend the hand and arm upward from the left side, UNLESS the DRIVER is a CYCLIST extending the right hand and arm horizontally to the right. — hand-and-arm signals are human-only actions
- C71 (TURN-RND-02): WHEN entering a roundabout to turn right, turn left, or return in the opposite direction, the DRIVER MUST yield to traffic already circulating and enter only when there is a safe gap. — entering a roundabout is out of scope per scope notes
- C74 (TURN-RND-05): WHEN the intended roundabout exit has been missed, the DRIVER MUST continue around until the exit can be taken without stopping or reversing to reach it. — missed roundabout exit is out of scope per scope notes

## Extra (no gold equivalent) (21)

- C1 (TURN-GEN-01): WHEN turning from a direct course, the DRIVER MUST NOT begin the turn before it can be made with reasonable safety.
- C10 (TURN-SIG-07): WHEN a turn signal is required AND the vehicle's construction or load makes a hand-and-arm signal not visible to both the front and rear, the DRIVER of a motor vehicle MUST give the signal by lamps.
- C11 (TURN-SIG-08): WHEN a turn signal is required AND either the distance from the center of the top of the steering post to the left outside limit of the body, cab or load exceeds 24 inches or the distance from that point to the rear limit of the body or load exceeds 14 feet, the DRIVER of a motor vehicle MUST give the signal by lamps.
- C21 (TURN-LEFT-02): WHEN making a left turn at an INTERSECTION, the DRIVER MUST NOT begin the left turn before entering the INTERSECTION.
- C26 (TURN-MARK-01): WHEN making a left turn or a lawful U-TURN from a roadway with a TWO-WAY LEFT-TURN LANE designated for that movement, the DRIVER MUST make the turn from the TWO-WAY LEFT-TURN LANE.
- C35 (TURN-LGHT-04): WHEN stopped for a steady circular red signal controlling the intended turn, the DRIVER MUST remain stopped until an indication permitting the turn is shown, UNLESS making a lawful right turn on red OR making a lawful left turn on red from a one-way street onto a one-way street.
- C37 (TURN-LGHT-06): WHEN turning on a circular green signal OR turning in the direction shown by a green arrow, the DRIVER MUST yield to vehicles lawfully within the INTERSECTION and to pedestrians lawfully within an adjacent CROSSWALK.
- C38 (TURN-LGHT-07): WHEN a green arrow is displayed for the approach, the DRIVER MUST NOT enter the INTERSECTION to turn in a direction other than that indicated by the arrow, UNLESS another signal displayed at the same time permits the intended turn.
- C40 (TURN-LGHT-09): WHEN approaching to turn AND the controlling signal changes to steady yellow AND a safe stop can be made before entering the INTERSECTION, the DRIVER MUST stop rather than enter to turn.
- C41 (TURN-LGHT-10): WHEN a flashing red signal controls the intended turn, the DRIVER MUST stop at the near LIMIT LINE or, if none, before the near CROSSWALK or, if neither exists, before entering the INTERSECTION, then proceed subject to the right-of-way rules for a stop sign.
- C42 (TURN-LGHT-11): WHEN about to turn at an INTERSECTION controlled by an inoperative traffic signal, the DRIVER MUST stop before entering and proceed with caution when it is safe to turn.
- C44 (TURN-YLD-02): WHEN approaching from the opposite direction AND a vehicle has yielded as required and begun a left turn or U-TURN with reasonable safety, the DRIVER MUST yield to the turning vehicle.
- C46 (TURN-YLD-04): WHEN the approach to a turn at an INTERSECTION is controlled by a yield sign, the DRIVER MUST yield to vehicles that have entered or are approaching closely enough to constitute an immediate hazard, stop if necessary, and continue yielding until the turn can be made with reasonable safety.
- C48 (TURN-YLD-06): WHEN approaching on a highway AND a vehicle turning onto or across the highway from public or private property or an alley has yielded as required and is proceeding with reasonable safety, the DRIVER MUST yield to the entering vehicle.
- C50 (TURN-YLD-08): WHEN approaching an uncontrolled INTERSECTION to turn AND a vehicle has entered it from a different highway, the DRIVER MUST yield to the vehicle already in the INTERSECTION.
- C51 (TURN-YLD-09): WHEN approaching to turn at an uncontrolled INTERSECTION or an all-way stop AND arriving at the same time as a vehicle approaching from a different highway on the right, the DRIVER MUST yield to the vehicle on the right, UNLESS at a T-shaped INTERSECTION without stop or yield controls where the vehicle on the right is on the terminating road and the DRIVER is on the continuing road.
- C53 (TURN-USER-02): WHEN turning across a sidewalk, the DRIVER MUST yield to any PEDESTRIAN approaching on the sidewalk.
- C55 (TURN-USER-04): WHEN preparing to turn right on red, the DRIVER MUST NOT turn without first looking for pedestrians, including blind pedestrians who may be preparing to cross.
- C57 (TURN-USER-06): WHEN operating in a BICYCLE LANE AND preparing for a left turn at an INTERSECTION or into a private road or driveway, the CYCLIST MAY leave the BICYCLE LANE after determining that the movement can be made with reasonable safety and giving the appropriate signal if a vehicle may be affected.
- C58 (TURN-USER-07): WHEN traveling on a roadway below the normal speed of traffic moving in the same direction AND preparing for a left turn at an INTERSECTION or into a private road or driveway, the CYCLIST MAY move away from the right-hand curb or edge to prepare for the left turn.
- C59 (TURN-USER-08): WHEN a large truck or bus is making a right turn, the DRIVER MUST NOT pass between the turning vehicle and the curb.

## Covered gold rules (42)

- TURN-SIG-01 ← C4, C5
- TURN-SIG-03 ← C6
- TURN-SIG-04 ← C7
- TURN-RT-01 ← C12
- TURN-RT-02 ← C17
- TURN-RT-04 ← C18
- TURN-RT-05 ← C32, C36, C45, C19
- TURN-RT-06 ← C18
- TURN-RT-07 ← C13
- TURN-RT-08 ← C12
- TURN-RT-10 ← C31
- TURN-RT-11 ← C19
- TURN-RT-12 ← C19
- TURN-LT-04 ← C32, C36, C45
- TURN-LT-10 ← C20
- TURN-LT-13 ← C20
- TURN-CTL-01 ← C27
- TURN-CTL-02 ← C28
- TURN-MARK-01 ← C29
- TURN-MARK-02 ← C30
- TURN-SIGNL-01 ← C33
- TURN-SIGNL-02 ← C36
- TURN-SIGNL-03 ← C34
- TURN-SIGNL-05 ← C39
- TURN-SIGNL-07 ← C2
- TURN-SIGNL-08 ← C2
- TURN-SIGNL-10 ← C43
- TURN-UT-02 ← C29
- TURN-UT-03 ← C64
- TURN-UT-04 ← C61
- TURN-UT-05 ← C30
- TURN-UT-06 ← C2
- TURN-UT-07 ← C69
- TURN-UT-09 ← C65
- TURN-UT-10 ← C68
- TURN-UT-11 ← C66, C67
- TURN-UT-12 ← C62
- TURN-YLD-04 ← C54
- TURN-YLD-05 ← C47
- TURN-BIKE-02 ← C56
- TURN-BIKE-03 ← C56
- TURN-RAB-02 ← C70, C72

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | LIMIT LINE |
| U-TURN | U-TURN |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| RESIDENCE DISTRICT | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | CENTER LEFT TURN LANE |
| BICYCLE LANE | BIKE LANE |
