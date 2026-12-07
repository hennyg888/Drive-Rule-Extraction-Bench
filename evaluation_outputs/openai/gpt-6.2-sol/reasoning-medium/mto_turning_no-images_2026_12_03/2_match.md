# Semantic match: mto_turning_no-images_2026_12_03

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/mto_turning_no-images_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | mto · turning · no-images |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-042006-eval-match-all-mto-turning` |
| Gold rules | 68 covered, 23 partial, 7 missing |
| Extracted rules (100) | 68 match, 0 conflict, 0 duplicate, 22 out of scope, 10 extra |

## Partial gold rules (23)

- **TURN-GEN-04** (condition; granularity): C10/C11 yield only to pedestrians and approaching traffic in specific cases; gold says "MUST yield the RIGHT-OF-WAY" at any intersection turn.
  - gold: WHEN turning left or right at any intersection, the DRIVER MUST yield the RIGHT-OF-WAY.
  - C10 (TURN-YLD-01): WHEN turning right at an intersection AND pedestrians are crossing in or approaching the intended path, the DRIVER MUST yield the RIGHT-OF-WAY and wait for those pedestrians to cross.
  - C11 (TURN-YLD-02): WHEN turning left at an intersection AND there is approaching traffic or there are pedestrians in or approaching the intended path, the DRIVER MUST yield the RIGHT-OF-WAY by waiting for approaching traffic to pass or turn and for those pedestrians to cross, stopping to let oncoming bicycles pass before turning.
- **TURN-GEN-07** (actor; scope): C76 applies to "the DRIVER taking the Level Two road test" only; gold applies to every DRIVER approaching a turn.
  - gold: WHEN approaching an intersection to make a turn or approaching the stopping point for a THREE-POINT TURN, the DRIVER MUST look all around and check the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes or, if necessary, before pulling over to the right side of the road to stop.
  - C76 (TURN-TEST-01): WHEN approaching an examiner-directed right or left turn, the DRIVER taking the Level Two road test MUST look all around before slowing, check rear traffic with the rearview and side mirrors, and look over the shoulder to check the relevant BLIND SPOT if changing lanes.
- **TURN-GEN-08** (actor; scope): C78 limited to "DRIVER taking the Level Two road test"; gold applies to every DRIVER signalling before slowing.
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST turn on the signal before slowing down for the turn, UNLESS there are vehicles waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point.
  - C78 (TURN-TEST-03): WHEN approaching a right or left turn, the DRIVER taking the Level Two road test MUST signal before slowing down for the turn, but delay the signal until past any intervening side-road or driveway entrances where vehicles are waiting to enter.
- **TURN-GEN-09** (actor; scope): C79 limited to "DRIVER taking the Level Two road test"; gold applies to every DRIVER reducing speed steadily.
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST steadily reduce speed.
  - C79 (TURN-TEST-04): WHEN approaching a right or left turn, the DRIVER taking the Level Two road test MUST reduce speed steadily.
- **TURN-GEN-10** (actor; scope): C82 limited to "DRIVER taking the Level Two road test"; gold's two- to three-second distance applies to every DRIVER.
  - gold: WHEN slowing down for a turn behind another vehicle, the DRIVER MUST keep at least a two- to three-second distance behind the vehicle in front.
  - C82 (TURN-TEST-07): WHEN slowing for a right or left turn behind another vehicle, the DRIVER taking the Level Two road test MUST keep at least a two- to three-second distance behind the vehicle ahead.
- **TURN-GEN-11** (actor; scope): C83 limited to "DRIVER taking the Level Two road test"; gold's complete stop applies to every DRIVER.
  - gold: WHEN making a turn AND the DRIVER cannot complete it without stopping because the way is not clear or there is a stop sign or red light, the DRIVER MUST come to a complete stop and not let the vehicle roll forward or backward.
  - C83 (TURN-TEST-08): WHEN unable to complete a right or left turn without stopping because the way is not clear or a stop sign or red light requires stopping, the DRIVER taking the Level Two road test MUST come to a complete stop without rolling forward or backward, then move forward only when traffic conditions allow checking the way or starting the turn.
- **TURN-GEN-12** (actor; scope): C84 limited to "DRIVER taking the Level Two road test"; gold "MUST NOT back up" applies to every DRIVER.
  - gold: WHEN stopped past the STOP LINE while waiting to turn, the DRIVER MUST NOT back up.
  - C84 (TURN-TEST-09): WHEN having to stop for an intended turn after already passing the STOP LINE, the DRIVER taking the Level Two road test MUST NOT back up.
- **TURN-GEN-13** (actor; scope): C85 limited to "DRIVER taking the Level Two road test"; gold applies to every DRIVER stopped behind another vehicle.
  - gold: WHEN stopped behind another vehicle at an intersection while waiting to turn, the DRIVER MUST leave enough space to pull out and pass the vehicle ahead without having to back up.
  - C85 (TURN-TEST-10): WHEN stopped behind another vehicle at an intersection while waiting to turn, the DRIVER taking the Level Two road test MUST leave enough space to pull out and pass without backing up.
- **TURN-GEN-15** (actor; scope): C89 limited to "DRIVER taking the Level Two road test"; gold "keep checking traffic all around" applies to every DRIVER.
  - gold: WHEN stopped before making a turn at an intersection AND waiting for a green light or for the way to be clear, the DRIVER MUST keep checking traffic all around.
  - C89 (TURN-TEST-14): WHEN waiting to turn or about to enter an intersection for a turn, the DRIVER taking the Level Two road test MUST keep checking surrounding traffic while stopped, look left, ahead and right just before entry to make sure the way is clear, and check the relevant BLIND SPOT before turning if another vehicle could overtake.
- **TURN-GEN-19** (actor; scope): C93 limited to "DRIVER taking the Level Two road test"; gold's four-to-five-second start applies to every DRIVER.
  - gold: WHEN the DRIVER is waiting to make a turn AND it becomes safe to start the turn, the DRIVER MUST start the turn within four to five seconds after it becomes safe.
  - C93 (TURN-TEST-18): WHEN it is safe to start an intended right or left turn, the DRIVER taking the Level Two road test MUST move ahead within four to five seconds and turn at a steady speed slow enough to keep full control without slowing other traffic, increasing speed as the turn is completed.
- **TURN-GEN-20** (actor; scope): C93 limited to "DRIVER taking the Level Two road test"; gold's steady-speed turn applies to every DRIVER.
  - gold: WHEN making a left or right turn, the DRIVER MUST turn at a steady speed slow enough to keep full control of the vehicle without slowing down other traffic, increasing speed gradually as the turn is completed.
  - C93 (TURN-TEST-18): WHEN it is safe to start an intended right or left turn, the DRIVER taking the Level Two road test MUST move ahead within four to five seconds and turn at a steady speed slow enough to keep full control without slowing other traffic, increasing speed as the turn is completed.
- **TURN-GEN-21** (actor; scope): C94 limited to "DRIVER taking the Level Two road test"; gold's corresponding-lane rule applies to every DRIVER.
  - gold: WHEN making a turn, the DRIVER MUST turn into the lane on the intersecting road that corresponds to the lane turned from, without going over any lane markings or curbs, UNLESS the turn is a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons.
  - C94 (TURN-TEST-19): WHEN turning onto the intersecting road, the DRIVER taking the Level Two road test MUST turn into the corresponding lane without going over lane markings or curbs, moving directly into the next available lane on a right turn if the right lane is blocked or otherwise unusable.
- **TURN-GEN-22** (actor; scope): C96 limited to "DRIVER taking the Level Two road test"; gold's mirror check after a turn applies to every DRIVER.
  - gold: WHEN returning to normal traffic speed after a turn, the DRIVER MUST check the mirrors to become aware of the traffic situation on the new road.
  - C96 (TURN-TEST-21): WHEN returning to traffic speed after a right or left turn, the DRIVER taking the Level Two road test MUST check the mirrors and accelerate smoothly to blend with traffic, accelerating moderately in light traffic and more quickly if needed in heavier traffic, and shifting gears as speed increases in a manual-transmission vehicle.
- **TURN-GEN-23** (actor; scope): C96 limited to "DRIVER taking the Level Two road test"; gold's smooth acceleration applies to every DRIVER.
  - gold: WHEN returning to normal traffic speed after a turn, the DRIVER MUST accelerate smoothly to blend with the surrounding traffic, moderately in light traffic.
  - C96 (TURN-TEST-21): WHEN returning to traffic speed after a right or left turn, the DRIVER taking the Level Two road test MUST check the mirrors and accelerate smoothly to blend with traffic, accelerating moderately in light traffic and more quickly if needed in heavier traffic, and shifting gears as speed increases in a manual-transmission vehicle.
- **TURN-GEN-25** (actor; scope): C78 limited to "DRIVER taking the Level Two road test"; gold's delayed signal applies to every DRIVER.
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN AND vehicles are waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point, the DRIVER MUST wait until past those entrances before signalling.
  - C78 (TURN-TEST-03): WHEN approaching a right or left turn, the DRIVER taking the Level Two road test MUST signal before slowing down for the turn, but delay the signal until past any intervening side-road or driveway entrances where vehicles are waiting to enter.
- **TURN-RT-07** (exception; conditions and exceptions): C16 lacks gold's "UNLESS that lane is blocked by parked vehicles"; only road-test C94 states the blocked case.
  - gold: WHEN completing a right turn AND it is safe, the DRIVER MUST turn into the right-hand lane of the road being entered, UNLESS that lane is blocked by parked vehicles or cannot be used for other reasons OR signs or pavement markings indicate otherwise.
  - C16 (TURN-LANE-02): WHEN making a right turn, the DRIVER MUST begin and end close to the right side of the road by moving into the right-hand lane when the way is clear, keeping as far right as possible if the approach lane is unmarked, and completing the turn into the right-hand lane when it is safe, UNLESS signs or pavement markings direct otherwise.
  - C94 (TURN-TEST-19): WHEN turning onto the intersecting road, the DRIVER taking the Level Two road test MUST turn into the corresponding lane without going over lane markings or curbs, moving directly into the next available lane on a right turn if the right lane is blocked or otherwise unusable.
- **TURN-RT-11** (actor; scope): C87 limited to "DRIVER taking the Level Two road test"; gold's straight front wheels applies to every DRIVER.
  - gold: WHEN waiting to turn right AND there is a risk of being pushed into PEDESTRIANS crossing the intersection, the DRIVER MUST keep the front wheels straight.
  - C87 (TURN-TEST-12): WHEN waiting to turn right AND there is a risk of being pushed into pedestrians crossing the intersection, the DRIVER taking the Level Two road test MUST keep the front wheels straight.
- **TURN-RT-12** (actor; scope): C88 limited to "DRIVER taking the Level Two road test"; gold's angling to the curb applies to every DRIVER.
  - gold: WHEN waiting to turn right at a large intersection with curved sidewalks, the DRIVER MUST angle the vehicle to follow the curb so that no other vehicle can fit between it and the curb.
  - C88 (TURN-TEST-13): WHEN positioning for a right turn at a large intersection with curved sidewalks, the DRIVER taking the Level Two road test MUST angle the vehicle to follow the curb so that no other vehicle can fit between it and the curb.
- **TURN-RT-14** (actor; scope): C94 limited to "DRIVER taking the Level Two road test"; gold's move to the next available lane applies to every DRIVER.
  - gold: WHEN completing a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons, the DRIVER MUST move directly to the next available lane.
  - C94 (TURN-TEST-19): WHEN turning onto the intersecting road, the DRIVER taking the Level Two road test MUST turn into the corresponding lane without going over lane markings or curbs, moving directly into the next available lane on a right turn if the right lane is blocked or otherwise unusable.
- **TURN-LT-14** (actor; scope): C95 limited to "DRIVER taking the Level Two road test"; gold's move to the curb lane applies to every DRIVER.
  - gold: WHEN having turned left onto a multi-lane road, the DRIVER MUST return to normal traffic speed and move into the curb lane when it is safe to do so.
  - C95 (TURN-TEST-20): WHEN completing a left turn onto a multi-lane road, the DRIVER taking the Level Two road test MUST return to normal traffic speed and move into the curb lane when it is safe.
- **TURN-LT-17** (condition; conditions and exceptions): C53 applies only "on an expressway off-ramp"; gold applies wherever "there are two left-turning lanes".
  - gold: WHEN a LARGE VEHICLE in front is making a left turn where there are two left-turning lanes, the DRIVER MUST stay well back until the LARGE VEHICLE has cleared the left turn and not drive up into the left one of the two left-turning lanes.
  - C53 (TURN-USER-06): WHEN a large vehicle ahead is turning left on an expressway off-ramp with two left-turn lanes, the DRIVER MUST stay well back until it has cleared the turn without advancing into the left lane beside it.
- **TURN-SIGN-02** (condition; granularity): C32 says generally "a regulatory sign prohibits the intended turn"; gold specifies the sign's "times or days" limits.
  - gold: WHEN a no-left-turn sign shows times or days AND the current time and day are within those shown, the DRIVER MUST NOT turn left.
  - C32 (TURN-SIG-05): WHEN a regulatory sign prohibits the intended turn, the DRIVER MUST NOT make that turn.
- **TURN-SIGN-04** (condition; conditions and exceptions): C27 covers only "a white directional arrow painted"; gold also covers "lane-use arrow signs shown above the road".
  - gold: WHEN lane-use arrow signs are shown above the road or on the pavement before an intersection OR a white arrow is painted on the DRIVER's lane, the DRIVER MUST travel in the direction shown for the DRIVER's lane.
  - C27 (TURN-LANE-13): WHEN using a lane with a white directional arrow painted on it, the DRIVER MUST move only in the direction indicated by the arrow.

## Conflicting extracted rules (0)


## Missing gold rules (7)

- TURN-GEN-18: WHEN turning left or right at an intersection, the DRIVER MUST NOT make the turn in a way that forces another vehicle or PEDESTRIAN that has the RIGHT-OF-WAY to take action to avoid the DRIVER's vehicle.
- TURN-LTL-05: WHEN on a road with a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use that lane for anything other than left turns.
- TURN-UT-08: WHEN on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view, the DRIVER MUST NOT make a THREE-POINT TURN.
- TURN-UT-09: WHEN about to make a THREE-POINT TURN, the DRIVER MUST stop at the far right side of the road, parallel to the curb and not more than 30 centimetres away, or as far as possible off the travelled part of the road if there is no curb, without blocking an entrance or other traffic.
- TURN-UT-10: WHEN making a THREE-POINT TURN, the DRIVER MUST signal left and, when the way is clear in both directions, move forward slowly and smoothly turning the wheel sharply left to the far side of the road and stop; shift into reverse, signal right, check the way is still clear and back up slowly turning the wheel sharply right to the other side and stop; then shift to forward gear, check traffic and drive forward when the way is clear.
- TURN-UT-11: WHEN making a THREE-POINT TURN, the DRIVER MUST use the whole road, reverse only once, and not reverse over the edge or shoulder of the road or into the curb.
- TURN-UT-12: WHEN making a THREE-POINT TURN, the DRIVER MUST check the mirrors and BLIND SPOT just before starting, wait until the way is clear or traffic has stopped to let the DRIVER turn, and check traffic in both directions each time the vehicle stops.

## Duplicates (0)

None.

## Out of scope (22)

- C2 (TURN-GEN-02): WHEN preparing to turn AND the turn signals and brake lights are not working, the DRIVER MUST use hand and arm signals. — hand-and-arm signals are human-only actions
- C6 (TURN-GEN-06): WHEN making a sharp turn, the DRIVER MUST steer with one hand, cross the other hand over it, grip the wheel on the other side and continue turning. — hand positions on the steering wheel
- C7 (TURN-GEN-07): WHEN steering through a turn, the DRIVER MUST NOT turn the steering wheel with one finger or the flat palm of the hand. — hand use on the steering wheel
- C8 (TURN-GEN-08): WHEN completing a turn, the DRIVER MUST let the steering wheel slip through a relaxed grip or gently feed it through the hands to return it to straight ahead, and increase speed gradually. — mainly about letting the wheel slip through the hands
- C50 (TURN-USER-03): WHEN signalling a right turn, the CYCLIST MAY extend the right arm straight out. — cyclist hand signals are out of scope
- C57 (TURN-RND-02): WHEN approaching the entrance yield line of a ROUNDABOUT to turn right or left, the DRIVER MUST slow down, watch for pedestrians and stay in the chosen lane. — entering a roundabout is out of scope
- C58 (TURN-RND-03): WHEN entering a ROUNDABOUT to turn right or left, the DRIVER MUST visually check circulating and waiting vehicles including cyclists, pay special attention to traffic on the left, yield the RIGHT-OF-WAY to circulating traffic, adjust speed or stop at the yield sign if necessary, and enter only in an adequate gap without drawing directly alongside a circulating vehicle. — entering a roundabout is out of scope
- C59 (TURN-RND-04): WHEN circulating in a ROUNDABOUT to complete a right or left turn, the DRIVER MUST keep to the right of the central island and travel counter-clockwise. — circulating in a roundabout is out of scope
- C60 (TURN-RND-05): WHEN circulating in a ROUNDABOUT, the DRIVER MUST NOT stop, UNLESS stopping is needed to avoid a collision. — circulating in a roundabout is out of scope
- C61 (TURN-RND-06): WHEN circulating in a ROUNDABOUT, the DRIVER MUST NOT change lanes. — circulating in a roundabout is out of scope
- C62 (TURN-RND-07): WHEN in the inside lane of a ROUNDABOUT AND the intended exit has been missed, the DRIVER MUST continue around until reaching the intended exit again. — circulating in a roundabout is out of scope
- C67 (TURN-RND-12): WHEN already in a ROUNDABOUT AND an emergency vehicle approaches, the DRIVER MUST leave at the intended exit and go beyond the traffic island before pulling over. — pulling over for emergency vehicle in roundabout is out of scope
- C68 (TURN-RND-13): WHEN approaching a ROUNDABOUT without having entered AND an emergency vehicle approaches, the DRIVER MUST pull over to the right if possible and wait until the emergency vehicle has passed. — pulling over for emergency vehicle at roundabout is out of scope
- C80 (TURN-TEST-05): WHEN slowing for a right or left turn, the DRIVER taking the Level Two road test in a manual-transmission vehicle MAY downshift into a lower gear. — manual gear shifting
- C81 (TURN-TEST-06): WHEN slowing for a right or left turn, the DRIVER taking the Level Two road test in a manual-transmission vehicle MUST NOT coast with a foot on the clutch pedal. — manual clutch use
- C90 (TURN-TEST-15): WHEN preparing to turn at an intersection AND uncertain about the RIGHT-OF-WAY, the DRIVER taking the Level Two road test MUST try to make eye contact with nearby drivers or pedestrians. — eye contact is a human-only action
- C91 (TURN-TEST-16): WHEN steering through a right or left turn, the DRIVER taking the Level Two road test MUST use both hands to turn the steering wheel throughout the turn, UNLESS a disability prevents use of both hands. — hand use on the steering wheel
- C92 (TURN-TEST-17): WHEN making a right or left turn, the DRIVER taking the Level Two road test in a manual-transmission vehicle MUST NOT shift gears during the turn, UNLESS a shift is needed immediately after the vehicle starts moving and before it is well into the turn OR the intersection is wider than four lanes and not shifting would slow other traffic. — manual gear shifting
- C97 (TURN-SNOW-01): WHEN turning a snowmobile, the SNOWMOBILE OPERATOR MUST use body weight to control balance and lean in the intended direction of the turn. — snowmobile operation, body lean
- C98 (TURN-SNOW-02): WHEN driving on hard-packed snow or ice, the SNOWMOBILE OPERATOR MUST reduce speed to allow for the greater distance needed to turn. — snowmobile operation
- C99 (TURN-SNOW-03): WHEN preparing to turn left, the SNOWMOBILE OPERATOR MUST signal well before turning by extending the left arm straight out and pointing in the direction of the turn where others can see it. — snowmobile hand signals
- C100 (TURN-SNOW-04): WHEN preparing to turn right, the SNOWMOBILE OPERATOR MUST signal well before turning by raising the left arm to shoulder height with the elbow bent where others can see it. — snowmobile hand signals

## Extra (no gold equivalent) (10)

- C9 (TURN-GEN-09): WHEN turning on a slippery road, the DRIVER MUST drive at a reduced speed and steer gently, using the vehicle controls smoothly.
- C28 (TURN-SIG-01): WHEN approaching a yield sign at an intersection where the driver intends to turn, the DRIVER MUST slow down or stop if necessary, yield the RIGHT-OF-WAY to traffic in the intersection or on the intersecting road, and wait until the way is clear before turning.
- C34 (TURN-SIG-07): WHEN approaching an intersection to turn AND the controlling light is steady yellow, the DRIVER MUST stop if able to do so safely, otherwise proceed with caution.
- C35 (TURN-SIG-08): WHEN stopped at a steady red light before an intended turn, the DRIVER MUST wait until the light turns green and the intersection is clear before entering, UNLESS a turn on red is permitted OR a green arrow authorizes the turn.
- C42 (TURN-SIG-15): WHEN preparing to turn at an intersection where a TRANSIT PRIORITY SIGNAL is displayed, the DRIVER MUST yield the RIGHT-OF-WAY to public transit vehicles using that signal.
- C45 (TURN-SIG-18): WHEN approaching an intersection to turn AND facing a flashing red light or a flashing red beacon above the intersection or stop sign, the DRIVER MUST come to a complete stop and turn only when it is safe.
- C46 (TURN-SIG-19): WHEN approaching and turning at an intersection controlled by a flashing yellow light or marked by a flashing yellow beacon, the DRIVER SHOULD drive with caution.
- C47 (TURN-SIG-20): WHEN approaching to turn at an intersection whose traffic lights are not working during a power loss, the DRIVER MUST use the intersection as an all-way stop, yield the RIGHT-OF-WAY to vehicles already in the intersection and to vehicles entering from the right, and proceed cautiously.
- C48 (TURN-USER-01): WHEN turning left OR getting into position to turn left, the CYCLIST MAY ride away from the right edge of the road.
- C66 (TURN-RND-11): WHEN alongside a truck or bus on the approach to or within a ROUNDABOUT, the DRIVER MUST allow extra room for the large vehicle to manoeuvre.

## Covered gold rules (68)

- TURN-GEN-01 ← C3
- TURN-GEN-02 ← C1
- TURN-GEN-03 ← C3
- TURN-GEN-05 ← C5
- TURN-GEN-06 ← C5
- TURN-GEN-14 ← C29, C86
- TURN-GEN-16 ← C4, C89
- TURN-GEN-17 ← C3, C89
- TURN-GEN-24 ← C55
- TURN-GEN-26 ← C13
- TURN-RT-01 ← C16
- TURN-RT-02 ← C16, C77
- TURN-RT-03 ← C17
- TURN-RT-04 ← C12
- TURN-RT-05 ← C14
- TURN-RT-06 ← C10
- TURN-RT-08 ← C15
- TURN-RT-09 ← C30
- TURN-RT-10 ← C30
- TURN-RT-13 ← C52
- TURN-LT-01 ← C18
- TURN-LT-02 ← C18, C77
- TURN-LT-03 ← C11
- TURN-LT-04 ← C11
- TURN-LT-05 ← C19
- TURN-LT-06 ← C20
- TURN-LT-07 ← C54
- TURN-LT-08 ← C54
- TURN-LT-09 ← C51
- TURN-LT-10 ← C21
- TURN-LT-11 ← C22
- TURN-LT-12 ← C23
- TURN-LT-13 ← C24
- TURN-LT-15 ← C31
- TURN-LT-16 ← C31
- TURN-LT-18 ← C49
- TURN-LTL-01 ← C25
- TURN-LTL-02 ← C26
- TURN-LTL-03 ← C26
- TURN-LTL-04 ← C26
- TURN-SIG-01 ← C33
- TURN-SIG-02 ← C33
- TURN-SIG-03 ← C36
- TURN-SIG-04 ← C37
- TURN-SIG-05 ← C38
- TURN-SIG-06 ← C39
- TURN-SIG-07 ← C40
- TURN-SIG-08 ← C41
- TURN-SIG-09 ← C37
- TURN-SIG-10 ← C43
- TURN-SIG-11 ← C44
- TURN-SIG-12 ← C39
- TURN-SIGN-01 ← C32
- TURN-SIGN-03 ← C30, C32
- TURN-RBT-01 ← C56
- TURN-RBT-02 ← C56
- TURN-RBT-03 ← C63
- TURN-RBT-04 ← C64, C65
- TURN-USER-01 ← C4
- TURN-UT-01 ← C69
- TURN-UT-02 ← C70
- TURN-UT-03 ← C32
- TURN-UT-04 ← C72
- TURN-UT-05 ← C71
- TURN-UT-06 ← C73
- TURN-UT-07 ← C73
- TURN-TOW-01 ← C74
- TURN-TOW-02 ← C75

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| RIGHT-OF-WAY | RIGHT-OF-WAY |
| BLIND SPOT | BLIND SPOT |
| BIKE LANE | BIKE LANE |
| STOP LINE | STOP LINE |
| CROSSWALK | CROSSWALK |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
| U-TURN | U-TURN |
| TRANSIT PRIORITY SIGNAL | (no gold equivalent) |
| SNOWMOBILE OPERATOR | (no gold equivalent) |
