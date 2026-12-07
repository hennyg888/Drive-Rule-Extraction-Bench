# Semantic match: mto_turning_no-images_2026_12_03

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/mto_turning_no-images_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | mto · turning · no-images |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-042006-eval-match-all-mto-turning` |
| Gold rules | 80 covered, 8 partial, 10 missing |
| Extracted rules (113) | 69 match, 0 conflict, 0 duplicate, 24 out of scope, 20 extra |

## Partial gold rules (8)

- **TURN-GEN-07** (condition; conditions and exceptions): C90 applies only to "an assigned right or left turn"; gold also covers "the stopping point for a THREE-POINT TURN" and pulling over.
  - gold: WHEN approaching an intersection to make a turn or approaching the stopping point for a THREE-POINT TURN, the DRIVER MUST look all around and check the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes or, if necessary, before pulling over to the right side of the road to stop.
  - C90 (TURN-TEST-01): WHEN approaching an assigned right or left turn, the DRIVER taking the Level Two road test MUST look all around before slowing, use the rearview and side mirrors to check behind and check the BLIND SPOT over the shoulder if changing lanes.
- **TURN-GEN-08** (condition; conditions and exceptions): C92 covers only "an assigned right or left turn"; gold also covers "the stopping point for a THREE-POINT TURN".
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST turn on the signal before slowing down for the turn, UNLESS there are vehicles waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point.
  - C92 (TURN-TEST-03): WHEN approaching an assigned right or left turn, the DRIVER taking the Level Two road test MUST turn on the signal before slowing down for the turn, UNLESS vehicles are waiting to enter from intervening side roads or driveways, in which case wait until past those entrances before signalling.
- **TURN-GEN-09** (condition; conditions and exceptions): C93 covers only "an assigned right or left turn"; gold also covers "the stopping point for a THREE-POINT TURN".
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST steadily reduce speed.
  - C93 (TURN-TEST-04): WHEN approaching an assigned right or left turn, the DRIVER taking the Level Two road test MUST reduce speed steadily and while slowing keep at least a two- to three-second distance behind any vehicle ahead.
- **TURN-GEN-25** (condition; conditions and exceptions): C92 covers only "an assigned right or left turn"; gold also covers "the stopping point for a THREE-POINT TURN".
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN AND vehicles are waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point, the DRIVER MUST wait until past those entrances before signalling.
  - C92 (TURN-TEST-03): WHEN approaching an assigned right or left turn, the DRIVER taking the Level Two road test MUST turn on the signal before slowing down for the turn, UNLESS vehicles are waiting to enter from intervening side roads or driveways, in which case wait until past those entrances before signalling.
- **TURN-LT-10** (action; granularity): C27's general "far left lane" rule plus C32 omit gold's "following a smooth arc" for two-way to two-way turns.
  - gold: WHEN turning left from a two-way road onto a two-way road, the DRIVER MUST turn from the lane closest to the centre line to the lane just right of the centre line, following a smooth arc, then move into the right curb lane when possible.
  - C27 (TURN-LEFT-05): WHEN making a left turn, the DRIVER MUST begin in the far left lane in the direction of travel and finish in the far left lane in the direction of travel on the receiving road, UNLESS signs or pavement markings direct otherwise.
  - C32 (TURN-LEFT-10): WHEN a left turn has been completed in the lane just right of the centre line AND a separate right curb lane is available, the DRIVER MUST move into the right curb lane when able to do so safely.
- **TURN-SIG-08** (condition; conditions and exceptions): C52 limited to "a simultaneous-left-turn signal arrangement"; gold applies when "the light turns red" during any signalled left turn.
  - gold: WHEN the light turns red while the DRIVER is in the intersection making a left turn, the DRIVER MUST complete the turn when it is safe.
  - C52 (TURN-CTRL-17): WHEN already in the intersection to turn left at a simultaneous-left-turn signal arrangement AND the light turns red, the DRIVER MUST complete the left turn when it is safe.
- **TURN-SIGN-04** (condition; conditions and exceptions): C7 covers only "a lane marked with a white arrow"; gold also covers "lane-use arrow signs shown above the road".
  - gold: WHEN lane-use arrow signs are shown above the road or on the pavement before an intersection OR a white arrow is painted on the DRIVER's lane, the DRIVER MUST travel in the direction shown for the DRIVER's lane.
  - C7 (TURN-GEN-07): WHEN preparing to turn from a lane marked with a white arrow, the DRIVER MUST NOT move in a direction other than the direction of the arrow.
- **TURN-USER-01** (condition; conditions and exceptions): C6 scans for pedestrians "when approaching an intersection"; gold requires watching "when turning ... across a CROSSWALK".
  - gold: WHEN turning at an intersection across a CROSSWALK, the DRIVER MUST watch for PEDESTRIANS crossing.
  - C6 (TURN-GEN-06): WHEN approaching an intersection to turn, the DRIVER MUST scan the roadways, sidewalks and paths or trails for pedestrians, cyclists and other vehicles, and look for yield signs, stop signs and traffic lights.

## Conflicting extracted rules (0)


## Missing gold rules (10)

- TURN-GEN-04: WHEN turning left or right at any intersection, the DRIVER MUST yield the RIGHT-OF-WAY.
- TURN-GEN-18: WHEN turning left or right at an intersection, the DRIVER MUST NOT make the turn in a way that forces another vehicle or PEDESTRIAN that has the RIGHT-OF-WAY to take action to avoid the DRIVER's vehicle.
- TURN-LTL-05: WHEN on a road with a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use that lane for anything other than left turns.
- TURN-SIGN-01: WHEN at an intersection with a no-left-turn sign, the DRIVER MUST NOT turn left at the intersection.
- TURN-SIGN-02: WHEN a no-left-turn sign shows times or days AND the current time and day are within those shown, the DRIVER MUST NOT turn left.
- TURN-UT-08: WHEN on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view, the DRIVER MUST NOT make a THREE-POINT TURN.
- TURN-UT-09: WHEN about to make a THREE-POINT TURN, the DRIVER MUST stop at the far right side of the road, parallel to the curb and not more than 30 centimetres away, or as far as possible off the travelled part of the road if there is no curb, without blocking an entrance or other traffic.
- TURN-UT-10: WHEN making a THREE-POINT TURN, the DRIVER MUST signal left and, when the way is clear in both directions, move forward slowly and smoothly turning the wheel sharply left to the far side of the road and stop; shift into reverse, signal right, check the way is still clear and back up slowly turning the wheel sharply right to the other side and stop; then shift to forward gear, check traffic and drive forward when the way is clear.
- TURN-UT-11: WHEN making a THREE-POINT TURN, the DRIVER MUST use the whole road, reverse only once, and not reverse over the edge or shoulder of the road or into the curb.
- TURN-UT-12: WHEN making a THREE-POINT TURN, the DRIVER MUST check the mirrors and BLIND SPOT just before starting, wait until the way is clear or traffic has stopped to let the DRIVER turn, and check traffic in both directions each time the vehicle stops.

## Duplicates (0)

None.

## Out of scope (24)

- C1 (TURN-GEN-01): WHEN preparing to turn at an intersection, the DRIVER MUST make eye contact with pedestrians, cyclists and other drivers. — eye contact is a human-only action
- C4 (TURN-GEN-04): WHEN preparing to turn AND the turn signals are not working, the DRIVER MUST use hand and arm signals. — hand and arm signals are human-only
- C11 (TURN-GEN-11): WHEN making a sharp turn, the DRIVER MUST turn the wheel with one hand, cross the other hand over and grip the opposite side of the wheel to continue turning. — hand positions on the wheel
- C12 (TURN-GEN-12): WHEN steering through a turn, the DRIVER MUST NOT turn the steering wheel with one finger or the flat palm of a hand. — hand technique on the wheel
- C13 (TURN-GEN-13): WHEN completing a turn, the DRIVER MUST gradually increase speed and return the steering wheel to the straight-ahead position by relaxing the grip and letting it slip or by gently feeding it through the hands. — steering-wheel hand technique
- C53 (TURN-CTRL-18): WHEN facing a flashing green light OR facing a left-turn green arrow, the pedestrian MUST NOT begin crossing, UNLESS a pedestrian signal tells the pedestrian to cross. — pedestrians not crossing on a left-turn arrow is out of scope
- C64 (TURN-OTHR-01): WHEN watching for a CYCLIST's turn signal, the DRIVER MUST watch for hand signals and recognize that a right arm held straight out may signal a right turn. — recognising cyclists' hand signals is out of scope
- C75 (TURN-RNDB-02): WHEN approaching the entrance yield line to turn via a ROUNDABOUT, the DRIVER MUST slow down, stay in the chosen lane and watch for pedestrians. — entering a roundabout is out of scope
- C76 (TURN-RNDB-03): WHEN preparing to enter a ROUNDABOUT to turn, the DRIVER MUST check circulating and waiting vehicles including cyclists, pay special attention to traffic on the left, and YIELD to circulating traffic by adjusting speed or stopping at the yield sign if necessary. — entering a roundabout is out of scope
- C77 (TURN-RNDB-04): WHEN entering a ROUNDABOUT to turn, the DRIVER MUST enter only in an adequate gap in circulating traffic and not directly beside a vehicle already in the roundabout. — entering a roundabout is out of scope
- C78 (TURN-RNDB-05): WHEN circulating in a ROUNDABOUT to reach a turn exit, the DRIVER MUST keep to the right of the central island and travel counter-clockwise. — circulating in a roundabout is out of scope
- C79 (TURN-RNDB-06): WHEN circulating in a ROUNDABOUT to reach a turn exit, the DRIVER MUST NOT stop, UNLESS stopping is needed to avoid a collision. — circulating in a roundabout is out of scope
- C81 (TURN-RNDB-08): WHEN in the inside lane of a ROUNDABOUT AND the intended turn exit has been missed, the DRIVER MUST continue around until reaching that exit again. — circulating in a roundabout is out of scope
- C85 (TURN-RNDB-12): WHEN inside a ROUNDABOUT to make a turn AND an EMERGENCY VEHICLE approaches, the DRIVER MUST leave at the intended exit and proceed beyond the traffic island before pulling over. — pulling over for emergency vehicle in roundabout is out of scope
- C86 (TURN-RNDB-13): WHEN approaching a ROUNDABOUT to turn AND an EMERGENCY VEHICLE approaches before entry, the DRIVER MUST pull over to the right if possible and wait until the emergency vehicle has passed. — pulling over for emergency vehicle at roundabout is out of scope
- C94 (TURN-TEST-05): WHEN slowing down on approach to an assigned turn, the DRIVER taking the Level Two road test in a manual-transmission vehicle MAY downshift into a lower gear. — manual gear shifting
- C95 (TURN-TEST-06): WHEN slowing down on approach to an assigned turn, the DRIVER taking the Level Two road test in a manual-transmission vehicle MUST NOT coast with a foot on the clutch pedal. — manual clutch technique
- C103 (TURN-TEST-14): WHEN making an assigned turn, the DRIVER taking the Level Two road test MUST use both hands to turn the steering wheel throughout the turn, UNLESS a disability prevents use of both hands. — hand use on the steering wheel
- C104 (TURN-TEST-15): WHEN making an assigned turn, the DRIVER taking the Level Two road test in a manual-transmission vehicle MUST NOT shift gears during the turn, UNLESS a shift is needed immediately after moving but before the vehicle is well into the turn OR the intersection is wider than four lanes and not shifting would slow other traffic. — manual gear shifting
- C109 (TURN-SNOW-01): WHEN making a turn, the DRIVER of a snowmobile MUST use body weight to control balance and lean in the direction of the turn. — snowmobile body-lean technique, human-only
- C110 (TURN-SNOW-02): WHEN turning on hard-packed snow or ice, the DRIVER of a snowmobile MUST reduce speed to allow for the greater distance needed to turn. — snowmobile operation, not motor vehicle turning on road
- C111 (TURN-SNOW-03): WHEN preparing to turn left, the DRIVER of a snowmobile MUST extend the left arm straight out and point in the direction of the turn well before turning, making sure others can see the signal. — snowmobile hand signal
- C112 (TURN-SNOW-04): WHEN preparing to turn right, the DRIVER of a snowmobile MUST raise the left arm to shoulder height with the elbow bent well before turning, making sure others can see the signal. — snowmobile hand signal
- C113 (TURN-SNOW-05): WHEN a trail direction sign applies to the intended turn, the DRIVER of a snowmobile MUST follow the direction indicated by the sign. — snowmobile trail signs

## Extra (no gold equivalent) (20)

- C2 (TURN-GEN-02): WHEN steering through a turn, the DRIVER SHOULD steer smoothly and precisely.
- C10 (TURN-GEN-10): WHEN choosing a speed for a turn, the DRIVER SHOULD go slower for a sharper turn.
- C14 (TURN-GEN-14): WHEN turning on a slippery road, the DRIVER MUST drive at a reduced speed, turn gently and operate the controls smoothly.
- C15 (TURN-GEN-15): WHEN turning on a snowy road, the DRIVER SHOULD NOT steer, brake or accelerate suddenly.
- C36 (TURN-CTRL-01): WHEN preparing to turn AND a police officer is directing traffic, the DRIVER MUST follow the officer's directions even if they differ from traffic lights or signs.
- C37 (TURN-CTRL-02): WHEN approaching an intersection to turn AND facing a yield sign, the DRIVER MUST slow down or stop if necessary, YIELD to traffic in the intersection or on the intersecting road and wait until the way is clear.
- C38 (TURN-CTRL-03): WHEN approaching an intersection without signs or lights to turn, the DRIVER MUST YIELD to a vehicle that approaches the intersection first and to a vehicle approaching from the right that arrives at the same time.
- C39 (TURN-CTRL-04): WHEN preparing to turn at an intersection with stop signs at all corners, the DRIVER MUST YIELD to a vehicle that comes to a complete stop first and to a vehicle on the right that stops at the same time.
- C42 (TURN-CTRL-07): WHEN stopped at a stop sign before a turn, the DRIVER MUST NOT enter the intersection to turn until the way is clear.
- C44 (TURN-CTRL-09): WHEN approaching an intersection for a turn AND facing a steady yellow light governing the movement AND able to stop safely, the DRIVER MUST stop.
- C45 (TURN-CTRL-10): WHEN approaching an intersection for a turn AND facing a steady yellow light governing the movement AND unable to stop safely, the DRIVER MUST proceed with caution.
- C46 (TURN-CTRL-11): WHEN stopped at a steady red light before an intended turn, the DRIVER MUST wait for the light governing the turn to permit movement and for the intersection to be clear, UNLESS the intended turn on red is permitted and its conditions are met.
- C54 (TURN-CTRL-19): WHEN preparing to turn at an intersection where a TRANSIT PRIORITY SIGNAL authorizes a public transit vehicle to proceed, the DRIVER MUST YIELD to the public transit vehicle.
- C55 (TURN-CTRL-20): WHEN facing a TRANSIT PRIORITY SIGNAL displaying its white vertical bar, the DRIVER of a public transit vehicle MAY turn left or right.
- C59 (TURN-CTRL-24): WHEN approaching an intersection to turn AND facing a flashing red traffic light, the DRIVER MUST come to a complete stop and turn only when it is safe.
- C60 (TURN-CTRL-25): WHEN approaching and turning at an intersection with a flashing yellow traffic light, the DRIVER SHOULD drive with caution.
- C61 (TURN-CTRL-26): WHEN approaching an intersection to turn AND its traffic lights are out, the DRIVER MUST use the intersection as an all-way stop, YIELD to vehicles already in it and vehicles entering from the right, and turn cautiously.
- C62 (TURN-CTRL-27): WHEN approaching a turn AND a flashing red TRAFFIC BEACON is above the intersection or stop sign, the DRIVER MUST come to a complete stop and turn only when it is safe.
- C63 (TURN-CTRL-28): WHEN making a turn at an intersection with a flashing yellow TRAFFIC BEACON, the DRIVER SHOULD drive with caution.
- C84 (TURN-RNDB-11): WHEN alongside a large vehicle on the approach to or within a ROUNDABOUT, the DRIVER MUST give the large vehicle extra room to manoeuvre.

## Covered gold rules (80)

- TURN-GEN-01 ← C8
- TURN-GEN-02 ← C3
- TURN-GEN-03 ← C5
- TURN-GEN-05 ← C9
- TURN-GEN-06 ← C9
- TURN-GEN-10 ← C93
- TURN-GEN-11 ← C96
- TURN-GEN-12 ← C97
- TURN-GEN-13 ← C98
- TURN-GEN-14 ← C41
- TURN-GEN-15 ← C101
- TURN-GEN-16 ← C101, C6
- TURN-GEN-17 ← C102
- TURN-GEN-19 ← C105
- TURN-GEN-20 ← C105
- TURN-GEN-21 ← C106
- TURN-GEN-22 ← C107
- TURN-GEN-23 ← C107
- TURN-GEN-24 ← C67
- TURN-GEN-26 ← C40
- TURN-RT-01 ← C19
- TURN-RT-02 ← C19, C91
- TURN-RT-03 ← C20
- TURN-RT-04 ← C16
- TURN-RT-05 ← C21
- TURN-RT-06 ← C18
- TURN-RT-07 ← C19, C106
- TURN-RT-08 ← C17
- TURN-RT-09 ← C22
- TURN-RT-10 ← C22
- TURN-RT-11 ← C99
- TURN-RT-12 ← C100
- TURN-RT-13 ← C65
- TURN-RT-14 ← C106
- TURN-LT-01 ← C27
- TURN-LT-02 ← C28, C91
- TURN-LT-03 ← C26
- TURN-LT-04 ← C24
- TURN-LT-05 ← C29
- TURN-LT-06 ← C30
- TURN-LT-07 ← C31
- TURN-LT-08 ← C31
- TURN-LT-09 ← C25
- TURN-LT-11 ← C27
- TURN-LT-12 ← C27, C32
- TURN-LT-13 ← C27
- TURN-LT-14 ← C108
- TURN-LT-15 ← C35
- TURN-LT-16 ← C35
- TURN-LT-17 ← C66
- TURN-LT-18 ← C23
- TURN-LTL-01 ← C33
- TURN-LTL-02 ← C34
- TURN-LTL-03 ← C34
- TURN-LTL-04 ← C34
- TURN-SIG-01 ← C43
- TURN-SIG-02 ← C43, C18, C26
- TURN-SIG-03 ← C47
- TURN-SIG-04 ← C48
- TURN-SIG-05 ← C49
- TURN-SIG-06 ← C50
- TURN-SIG-07 ← C43, C26
- TURN-SIG-09 ← C56
- TURN-SIG-10 ← C57
- TURN-SIG-11 ← C58
- TURN-SIG-12 ← C51
- TURN-SIGN-03 ← C22
- TURN-RBT-01 ← C74
- TURN-RBT-02 ← C74
- TURN-RBT-03 ← C82
- TURN-RBT-04 ← C80, C83
- TURN-UT-01 ← C68
- TURN-UT-02 ← C69
- TURN-UT-03 ← C70
- TURN-UT-04 ← C72
- TURN-UT-05 ← C71
- TURN-UT-06 ← C73
- TURN-UT-07 ← C73
- TURN-TOW-01 ← C87, C88
- TURN-TOW-02 ← C89

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| BLIND SPOT | BLIND SPOT |
| CROSSWALK | CROSSWALK |
| STOP LINE | STOP LINE |
| YIELD | RIGHT-OF-WAY |
| U-TURN | U-TURN |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
| TRANSIT PRIORITY SIGNAL | (no gold equivalent) |
| TRAFFIC BEACON | (no gold equivalent) |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
