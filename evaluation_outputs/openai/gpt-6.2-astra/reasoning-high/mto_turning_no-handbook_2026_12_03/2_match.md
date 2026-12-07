# Semantic match: mto_turning_no-handbook_2026_12_03

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/mto_turning_no-handbook_2026_12_03.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | mto · turning · no-handbook |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-042006-eval-match-all-mto-turning` |
| Gold rules | 50 covered, 15 partial, 33 missing |
| Extracted rules (70) | 50 match, 0 conflict, 0 duplicate, 4 out of scope, 16 extra |

## Partial gold rules (15)

- **TURN-GEN-01** (condition; conditions and exceptions): C6 checks mirrors and blind spot only "when moving into position for a turn"; gold applies "when about to turn a corner or turn around".
  - gold: WHEN about to turn a corner or turn around, the DRIVER MUST check the mirrors and over the shoulder to make sure the way is clear and there is enough space to complete the move safely.
  - C6 (TURN-PREP-06): WHEN moving into position for a turn, the DRIVER MUST check the mirrors and the blind spot on the side of the movement and move into the proper lane when the way is clear.
- **TURN-GEN-08** (action; faithfulness): C3 says "signal well before the turn"; gold requires turning on the signal "before slowing down for the turn".
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST turn on the signal before slowing down for the turn, UNLESS there are vehicles waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point.
  - C3 (TURN-PREP-03): WHEN approaching an intended turn, the DRIVER MUST signal well before the turn but delay the turn signal past an intervening driveway or INTERSECTION if the signal would mislead others into expecting an earlier turn.
- **TURN-RT-05** (condition; scope): C18 and C20 let "cyclists" pass; gold also covers "limited-speed motorcycle rider or moped rider" going through.
  - gold: WHEN turning right at an intersection AND a CYCLIST, limited-speed motorcycle rider or moped rider is going through the intersection, the DRIVER MUST let that rider go through the intersection before turning.
  - C18 (TURN-RGT-03): WHEN about to turn right across the path used by cyclists, the DRIVER MUST check the right mirror and right blind spot and let cyclists travelling through on the right pass before turning across their path.
  - C20 (TURN-RGT-05): WHEN turning right across a bicycle lane that continues as a separate lane to the INTERSECTION, the DRIVER of a motor vehicle MUST turn from the adjacent motor-vehicle lane after checking for and yielding to cyclists using the bicycle lane, UNLESS signs or markings direct a different turning movement.
- **TURN-RT-07** (exception; conditions and exceptions): C17 lacks gold's exception "UNLESS that lane is blocked by parked vehicles", offering only "vehicle's dimensions make that course impracticable".
  - gold: WHEN completing a right turn AND it is safe, the DRIVER MUST turn into the right-hand lane of the road being entered, UNLESS that lane is blocked by parked vehicles or cannot be used for other reasons OR signs or pavement markings indicate otherwise.
  - C17 (TURN-RGT-02): WHEN making a right turn at an INTERSECTION, the DRIVER MUST turn into the right-hand lane of the road entered or, if it is unmarked, keep as close as practicable to its right-hand curb or edge, UNLESS a different turning course is designated OR the vehicle's dimensions make that course impracticable.
- **TURN-RT-08** (condition; conditions and exceptions): C19 applies only "when a dashed bicycle-lane boundary indicates a shared approach"; gold applies whenever a right turn "requires entering or crossing a BIKE LANE".
  - gold: WHEN a right turn at a corner or driveway requires entering or crossing a BIKE LANE, the DRIVER MUST take extra care, enter the BIKE LANE only after ensuring it can be done safely, and then make the turn.
  - C19 (TURN-RGT-04): WHEN a dashed bicycle-lane boundary indicates a shared approach for a right turn AND the lane can be entered without cutting off a CYCLIST, the DRIVER of a motor vehicle MAY signal and move into the shared approach before turning right, UNLESS signs direct otherwise.
- **TURN-RT-10** (action; faithfulness): C36 conditions the turn on stopping and yielding but omits gold's "signal the turn".
  - gold: WHEN turning right while facing a red light, the DRIVER MUST come to a complete stop first and wait until the way is clear, signal the turn, and yield to PEDESTRIANS and others using the road.
  - C36 (TURN-CTRL-07): WHEN facing a steady red light AND the vehicle has come to a complete stop at the required stopping place AND the DRIVER has yielded to pedestrians and traffic lawfully using the INTERSECTION AND the way is clear, the DRIVER MAY turn right from a lane permitting a right turn, UNLESS a sign prohibits the turn OR a police officer directs otherwise.
- **TURN-RT-13** (action; faithfulness): C52 only says "MUST NOT move into the space"; gold also requires "stay well back until the LARGE VEHICLE has completely cleared the lane".
  - gold: WHEN a LARGE VEHICLE in front is making a right turn, the DRIVER MUST stay well back until the LARGE VEHICLE has completely cleared the lane and not move up into the space that opens up in the right lane.
  - C52 (TURN-USER-09): WHEN a large vehicle ahead is preparing to turn right and has moved left or left a gap beside the curb, the DRIVER MUST NOT move into the space between the turning vehicle and the curb.
- **TURN-LT-03** (action; faithfulness): C26 only requires "affording its operator a reasonable opportunity to avoid a collision"; gold says "wait for approaching traffic to pass or turn".
  - gold: WHEN turning left at an intersection, the DRIVER MUST wait for approaching traffic to pass or turn and for PEDESTRIANS in or approaching the DRIVER's path to cross.
  - C26 (TURN-LFT-06): WHEN turning left at an INTERSECTION across the path of a vehicle approaching from the opposite direction, the DRIVER MUST NOT turn across its path without affording its operator a reasonable opportunity to avoid a collision.
  - C45 (TURN-USER-02): WHEN making a right or left turn AND pedestrians crossing the road are in or approaching the intended path, the DRIVER MUST wait for the pedestrians to cross the path before turning.
- **TURN-LT-04** (action; faithfulness): C26 only requires affording "a reasonable opportunity to avoid a collision"; gold says "stop and wait for the oncoming bicycles to pass".
  - gold: WHEN turning left at an intersection AND bicycles are oncoming, the DRIVER MUST stop and wait for the oncoming bicycles to pass before turning.
  - C26 (TURN-LFT-06): WHEN turning left at an INTERSECTION across the path of a vehicle approaching from the opposite direction, the DRIVER MUST NOT turn across its path without affording its operator a reasonable opportunity to avoid a collision.
- **TURN-LT-14** (action; faithfulness): C29 covers the lane change to the right lane but omits gold's "return to normal traffic speed".
  - gold: WHEN having turned left onto a multi-lane road, the DRIVER MUST return to normal traffic speed and move into the curb lane when it is safe to do so.
  - C29 (TURN-LFT-09): WHEN a left turn onto a multilane road is complete AND moving over to the right-hand driving lane, the DRIVER MUST make the move as a separate lane change, checking traffic and signalling before changing lanes when the way is clear.
- **TURN-LTL-02** (action; faithfulness): C15 says signal and "move into it when safe shortly before the turn" but omits gold's "and slow down".
  - gold: WHEN intending to turn left using a TWO-WAY LEFT-TURN LANE, the DRIVER MUST signal and move into the TWO-WAY LEFT-TURN LANE shortly before the turn and slow down.
  - C15 (TURN-SIGN-06): WHEN preparing to turn left from a CENTRE TURN LANE, the DRIVER MUST signal, check for vehicles entering or using the lane from either direction and move into it when safe shortly before the turn.
- **TURN-LTL-05** (action; faithfulness): C14 forbids use "as a through lane or passing lane"; gold forbids use "for anything other than left turns".
  - gold: WHEN on a road with a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use that lane for anything other than left turns.
  - C14 (TURN-SIGN-05): WHEN a CENTRE TURN LANE is provided, the DRIVER MUST NOT use it as a through lane or passing lane.
- **TURN-UT-05** (condition; conditions and exceptions): C56-C59 forbid U-turns only where view is limited within 150 metres or within 30 m of rail; gold forbids them "on a curve" or "near a hilltop" outright.
  - gold: WHEN on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view, the DRIVER MUST NOT make a U-TURN.
  - C56 (TURN-UTRN-01): WHEN on a curve where the DRIVER cannot see traffic approaching from either direction within a distance of 150 metres, the DRIVER MUST NOT make a U-TURN.
  - C57 (TURN-UTRN-02): WHEN on a railway crossing or within 30 metres of a railway crossing, the DRIVER MUST NOT make a U-TURN.
  - C58 (TURN-UTRN-03): WHEN on an approach to or near the crest of a grade where the vehicle cannot be seen by a driver approaching from either direction within a distance of 150 metres, the DRIVER MUST NOT make a U-TURN.
  - C59 (TURN-UTRN-04): WHEN within 150 metres of a bridge, viaduct or tunnel where the DRIVER's view is obstructed within that distance, the DRIVER MUST NOT make a U-TURN.
- **TURN-UT-09** (action; faithfulness): C66 only says "start from a stop at the right edge"; gold requires stopping "parallel to the curb and not more than 30 centimetres away".
  - gold: WHEN about to make a THREE-POINT TURN, the DRIVER MUST stop at the far right side of the road, parallel to the curb and not more than 30 centimetres away, or as far as possible off the travelled part of the road if there is no curb, without blocking an entrance or other traffic.
  - C66 (TURN-UTRN-11): WHEN making a three-point turn, the DRIVER MUST start from a stop at the right edge, signal left and check traffic, turn left across the road and stop before the opposite edge, check all around and back slowly turning right, then check traffic and drive forward into the proper lane in the new direction.
- **TURN-UT-12** (action; faithfulness): C66 says "check traffic" and "check all around" but omits gold's "check the mirrors and BLIND SPOT just before starting".
  - gold: WHEN making a THREE-POINT TURN, the DRIVER MUST check the mirrors and BLIND SPOT just before starting, wait until the way is clear or traffic has stopped to let the DRIVER turn, and check traffic in both directions each time the vehicle stops.
  - C66 (TURN-UTRN-11): WHEN making a three-point turn, the DRIVER MUST start from a stop at the right edge, signal left and check traffic, turn left across the road and stop before the opposite edge, check all around and back slowly turning right, then check traffic and drive forward into the proper lane in the new direction.

## Conflicting extracted rules (0)


## Missing gold rules (33)

- TURN-GEN-04: WHEN turning left or right at any intersection, the DRIVER MUST yield the RIGHT-OF-WAY.
- TURN-GEN-06: WHEN about to turn, the DRIVER MUST finish braking before turning the steering wheel.
- TURN-GEN-07: WHEN approaching an intersection to make a turn or approaching the stopping point for a THREE-POINT TURN, the DRIVER MUST look all around and check the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes or, if necessary, before pulling over to the right side of the road to stop.
- TURN-GEN-09: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST steadily reduce speed.
- TURN-GEN-10: WHEN slowing down for a turn behind another vehicle, the DRIVER MUST keep at least a two- to three-second distance behind the vehicle in front.
- TURN-GEN-11: WHEN making a turn AND the DRIVER cannot complete it without stopping because the way is not clear or there is a stop sign or red light, the DRIVER MUST come to a complete stop and not let the vehicle roll forward or backward.
- TURN-GEN-12: WHEN stopped past the STOP LINE while waiting to turn, the DRIVER MUST NOT back up.
- TURN-GEN-13: WHEN stopped behind another vehicle at an intersection while waiting to turn, the DRIVER MUST leave enough space to pull out and pass the vehicle ahead without having to back up.
- TURN-GEN-15: WHEN stopped before making a turn at an intersection AND waiting for a green light or for the way to be clear, the DRIVER MUST keep checking traffic all around.
- TURN-GEN-17: WHEN another vehicle could overtake the DRIVER while turning, the DRIVER MUST check the BLIND SPOT before starting to turn.
- TURN-GEN-18: WHEN turning left or right at an intersection, the DRIVER MUST NOT make the turn in a way that forces another vehicle or PEDESTRIAN that has the RIGHT-OF-WAY to take action to avoid the DRIVER's vehicle.
- TURN-GEN-19: WHEN the DRIVER is waiting to make a turn AND it becomes safe to start the turn, the DRIVER MUST start the turn within four to five seconds after it becomes safe.
- TURN-GEN-20: WHEN making a left or right turn, the DRIVER MUST turn at a steady speed slow enough to keep full control of the vehicle without slowing down other traffic, increasing speed gradually as the turn is completed.
- TURN-GEN-21: WHEN making a turn, the DRIVER MUST turn into the lane on the intersecting road that corresponds to the lane turned from, without going over any lane markings or curbs, UNLESS the turn is a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons.
- TURN-GEN-22: WHEN returning to normal traffic speed after a turn, the DRIVER MUST check the mirrors to become aware of the traffic situation on the new road.
- TURN-GEN-23: WHEN returning to normal traffic speed after a turn, the DRIVER MUST accelerate smoothly to blend with the surrounding traffic, moderately in light traffic.
- TURN-GEN-24: WHEN in an intersection preparing to make a turn AND an EMERGENCY VEHICLE is approaching, the DRIVER SHOULD abandon the turn, clear the intersection by proceeding straight when safe to do so, then pull to the right and stop.
- TURN-RT-11: WHEN waiting to turn right AND there is a risk of being pushed into PEDESTRIANS crossing the intersection, the DRIVER MUST keep the front wheels straight.
- TURN-RT-12: WHEN waiting to turn right at a large intersection with curved sidewalks, the DRIVER MUST angle the vehicle to follow the curb so that no other vehicle can fit between it and the curb.
- TURN-RT-14: WHEN completing a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons, the DRIVER MUST move directly to the next available lane.
- TURN-LT-07: WHEN making a left turn at an intersection behind a motorcycle, bicycle, limited-speed motorcycle or moped, the DRIVER MUST NOT pull up beside it to make the turn at the same time.
- TURN-LT-08: WHEN the DRIVER has turned left behind a motorcycle, bicycle, limited-speed motorcycle or moped (the smaller vehicle) and is still behind it, the DRIVER MUST NOT pass the smaller vehicle, UNLESS the smaller vehicle has moved right.
- TURN-LT-09: WHEN turning left in front of an oncoming motorcycle with its turn signal on, the DRIVER MUST make sure the motorcyclist is actually turning before turning.
- TURN-LT-17: WHEN a LARGE VEHICLE in front is making a left turn where there are two left-turning lanes, the DRIVER MUST stay well back until the LARGE VEHICLE has cleared the left turn and not drive up into the left one of the two left-turning lanes.
- TURN-LTL-03: WHEN using a TWO-WAY LEFT-TURN LANE to turn left, the DRIVER MUST carefully move forward to a spot opposite the road or driveway where the DRIVER wants to turn.
- TURN-LTL-04: WHEN waiting in a TWO-WAY LEFT-TURN LANE to turn left, the DRIVER MUST NOT turn left out of the TWO-WAY LEFT-TURN LANE, UNLESS the DRIVER is sure the way is clear.
- TURN-SIG-05: WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow, the DRIVER MUST NOT start a left turn.
- TURN-UT-01: WHEN needing to turn around to go in the opposite direction, the DRIVER SHOULD drive around the block, UNLESS driving around the block is not possible.
- TURN-UT-02: WHEN about to make a U-TURN, the DRIVER MUST check that there is no sign prohibiting it.
- TURN-UT-08: WHEN on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view, the DRIVER MUST NOT make a THREE-POINT TURN.
- TURN-UT-11: WHEN making a THREE-POINT TURN, the DRIVER MUST use the whole road, reverse only once, and not reverse over the edge or shoulder of the road or into the curb.
- TURN-TOW-01: WHEN making a right turn, the DRIVER towing a trailer MUST check traffic, look in the right mirror, signal and slow down, and for a sharp turn move ahead until the front wheels are well ahead of the curb before turning right.
- TURN-TOW-02: WHEN making a left turn at an intersection, the DRIVER towing a trailer MUST check traffic, signal, proceed slowly and swing wide by driving well into the intersection before turning.

## Duplicates (0)

None.

## Out of scope (4)

- C4 (TURN-PREP-04): WHEN giving the left-turn signal by hand and arm, the DRIVER MUST extend the left hand and arm horizontally beyond the left side of the vehicle. — hand-and-arm signal, a human-only action
- C5 (TURN-PREP-05): WHEN giving the right-turn signal by hand and arm, the DRIVER MUST extend the left arm beyond the left side of the vehicle with the forearm pointing upward, UNLESS the DRIVER is a CYCLIST using the alternative horizontal right-arm signal. — hand-and-arm signal, a human-only action
- C68 (TURN-RND-02): WHEN entering a ROUNDABOUT to make a turn, the DRIVER MUST yield to traffic already circulating and enter to the right of the central island only when there is a safe gap, UNLESS a police officer directing traffic directs otherwise. — entering a roundabout is out of scope per scope notes
- C69 (TURN-RND-03): WHEN making a turn or U-TURN by way of a ROUNDABOUT, the DRIVER MUST travel counter-clockwise following the chosen lane and its markings to the intended exit without changing lanes in the circle. — circulating in a roundabout is out of scope per scope notes

## Extra (no gold equivalent) (16)

- C9 (TURN-PREP-09): WHEN the turn has been completed, the DRIVER MUST make sure the turn signal is off.
- C13 (TURN-SIGN-04): WHEN a proposed turn would enter a one-way road against the indicated direction OR a do-not-enter sign faces the vehicle at the proposed entrance, the DRIVER MUST NOT make that entry, UNLESS a police officer directing traffic directs otherwise.
- C25 (TURN-LFT-05): WHEN approaching an INTERSECTION for a left turn on an unmarked two-way road, the DRIVER MUST move close to the centre of the road while remaining on its right-hand side, UNLESS signs or markers direct a different course.
- C31 (TURN-CTRL-02): WHEN starting a turn after stopping at a stop sign, the DRIVER MUST yield to traffic in the INTERSECTION or approaching so closely that proceeding would constitute an immediate hazard, UNLESS a police officer directing traffic directs otherwise.
- C32 (TURN-CTRL-03): WHEN waiting to turn at an all-way stop with other vehicles arriving, the DRIVER MUST let the vehicle that stopped first go first and, on simultaneous stops, yield to the vehicle on the right, UNLESS a police officer directing traffic directs otherwise.
- C33 (TURN-CTRL-04): WHEN approaching an uncontrolled INTERSECTION for a turn at approximately the same time as a vehicle on the intersecting road to the right, the DRIVER MUST yield the right of way to that vehicle.
- C34 (TURN-CTRL-05): WHEN a yield sign controls the approach to a turn, including a separate right-turn channel, the DRIVER MUST slow down, stop if necessary and yield to traffic in the INTERSECTION or approaching so closely that entry would constitute an immediate hazard, UNLESS a police officer directing traffic directs otherwise.
- C46 (TURN-USER-03): WHEN a turn approaches a PEDESTRIAN CROSSOVER where a pedestrian is crossing the ROADWAY, the DRIVER MUST stop before entering the crossover and wait until the pedestrian is no longer on the ROADWAY before proceeding.
- C47 (TURN-USER-04): WHEN a school crossing guard displays the stop sign at a crossing in the turning path, the DRIVER MUST stop before the crossing and remain stopped until the pedestrians and the guard have cleared the ROADWAY and the guard is no longer displaying the stop sign.
- C50 (TURN-USER-07): WHEN turning left across opposing traffic to enter a private road or driveway, the DRIVER MUST wait until the movement across the opposing lanes can be made in safety.
- C51 (TURN-USER-08): WHEN stopping for a red light before a BIKE BOX to make a turn, the DRIVER of a motor vehicle MUST stop behind the motor-vehicle stop line and leave the BIKE BOX clear for cyclists.
- C53 (TURN-USER-10): WHEN a streetcar is turning at an INTERSECTION, the DRIVER MUST stay clear of the streetcar's path and allow room for its rear to swing out.
- C54 (TURN-USER-11): WHEN a right turn would take the vehicle past the open passenger doors of a streetcar stopped for passengers without a safety island or zone, the DRIVER MUST stop at least 2 metres behind the rearmost door and wait until the passengers are clear and the doors have closed before proceeding.
- C61 (TURN-UTRN-06): WHEN a U-TURN would cross the dividing space, barrier or dividing section separating the roadways of a divided highway, the DRIVER MUST NOT drive across the divider, UNLESS the crossing is through an opening, crossover or INTERSECTION provided for that movement and open to the vehicle.
- C62 (TURN-UTRN-07): WHEN the intended freeway exit has been missed, the DRIVER MUST continue to the next exit instead of reversing or turning around on the freeway.
- C65 (TURN-UTRN-10): WHEN a road is too narrow to turn around in one movement AND turning around is lawful at the location AND there is clear sight distance and time to complete the manoeuvre safely, the DRIVER MAY use a three-point turn.

## Covered gold rules (50)

- TURN-GEN-02 ← C2, C3
- TURN-GEN-03 ← C1
- TURN-GEN-05 ← C7
- TURN-GEN-14 ← C30
- TURN-GEN-16 ← C8
- TURN-GEN-25 ← C3
- TURN-GEN-26 ← C48, C49
- TURN-RT-01 ← C16, C17
- TURN-RT-02 ← C16
- TURN-RT-03 ← C8
- TURN-RT-04 ← C18
- TURN-RT-06 ← C45
- TURN-RT-09 ← C36
- TURN-LT-01 ← C21, C22, C23, C24
- TURN-LT-02 ← C6, C8
- TURN-LT-05 ← C27
- TURN-LT-06 ← C28
- TURN-LT-10 ← C21, C29
- TURN-LT-11 ← C22
- TURN-LT-12 ← C23, C29
- TURN-LT-13 ← C24
- TURN-LT-15 ← C37
- TURN-LT-16 ← C37
- TURN-LT-18 ← C55
- TURN-LTL-01 ← C11, C12
- TURN-SIG-01 ← C35
- TURN-SIG-02 ← C44
- TURN-SIG-03 ← C40
- TURN-SIG-04 ← C39
- TURN-SIG-06 ← C42
- TURN-SIG-07 ← C41
- TURN-SIG-08 ← C43
- TURN-SIG-09 ← C39
- TURN-SIG-10 ← C38
- TURN-SIG-11 ← C43
- TURN-SIG-12 ← C42
- TURN-SIGN-01 ← C10
- TURN-SIGN-02 ← C10
- TURN-SIGN-03 ← C10
- TURN-SIGN-04 ← C11
- TURN-RBT-01 ← C67
- TURN-RBT-02 ← C67
- TURN-RBT-03 ← C70
- TURN-RBT-04 ← C70
- TURN-USER-01 ← C8, C44
- TURN-UT-03 ← C10
- TURN-UT-04 ← C60
- TURN-UT-06 ← C63
- TURN-UT-07 ← C64
- TURN-UT-10 ← C66

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| ROADWAY | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| U-TURN | U-TURN |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| CENTRE TURN LANE | TWO-WAY LEFT-TURN LANE |
| BIKE BOX | (no gold equivalent) |
| ROUNDABOUT | (no gold equivalent) |
