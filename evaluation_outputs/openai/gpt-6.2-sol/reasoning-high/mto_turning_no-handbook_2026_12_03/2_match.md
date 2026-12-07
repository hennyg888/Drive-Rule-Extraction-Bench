# Semantic match: mto_turning_no-handbook_2026_12_03

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/mto_turning_no-handbook_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | mto · turning · no-handbook |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-042006-eval-match-all-mto-turning` |
| Gold rules | 37 covered, 18 partial, 43 missing |
| Extracted rules (59) | 40 match, 0 conflict, 0 duplicate, 2 out of scope, 17 extra |

## Partial gold rules (18)

- **TURN-GEN-01** (condition; conditions and exceptions): C6 applies only "preparing to turn right or left"; gold also covers "turn around".
  - gold: WHEN about to turn a corner or turn around, the DRIVER MUST check the mirrors and over the shoulder to make sure the way is clear and there is enough space to complete the move safely.
  - C6 (TURN-GEN-06): WHEN preparing to turn right or left, the DRIVER MUST check the mirrors and look over the shoulder toward the intended movement to check the BLIND SPOT.
  - C1 (TURN-GEN-01): WHEN about to turn right or left at an INTERSECTION or into a private road or driveway, the DRIVER MUST first make sure the turn can be made in safety.
- **TURN-GEN-04** (condition; conditions and exceptions): C37 limits yielding to "a signal-controlled INTERSECTION"; gold says "at any intersection".
  - gold: WHEN turning left or right at any intersection, the DRIVER MUST yield the RIGHT-OF-WAY.
  - C37 (TURN-YLD-02): WHEN permitted to proceed with a turn at a signal-controlled INTERSECTION, the DRIVER MUST YIELD to pedestrians lawfully within a CROSSWALK and vehicles lawfully within the INTERSECTION.
- **TURN-GEN-16** (condition; faithfulness): C7 says "look ahead, left, right" but omits gold's "including any sidewalks and paths or trails".
  - gold: WHEN just before entering an intersection to turn, the DRIVER MUST look left, ahead and right, including any sidewalks and paths or trails, to check that the way is clear.
  - C7 (TURN-GEN-07): WHEN about to turn right or left at an INTERSECTION, the DRIVER MUST look ahead, left, right and left again and watch for pedestrians, cyclists and other traffic before starting the turn.
- **TURN-GEN-17** (condition; conditions and exceptions): C6 requires blind-spot check whenever "preparing to turn"; gold applies "when another vehicle could overtake".
  - gold: WHEN another vehicle could overtake the DRIVER while turning, the DRIVER MUST check the BLIND SPOT before starting to turn.
  - C6 (TURN-GEN-06): WHEN preparing to turn right or left, the DRIVER MUST check the mirrors and look over the shoulder toward the intended movement to check the BLIND SPOT.
- **TURN-GEN-21** (condition; conditions and exceptions): C17 applies only when "turning from one of several lanes designated"; gold applies to every turn.
  - gold: WHEN making a turn, the DRIVER MUST turn into the lane on the intersecting road that corresponds to the lane turned from, without going over any lane markings or curbs, UNLESS the turn is a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons.
  - C17 (TURN-LANE-03): WHEN turning from one of several lanes designated for turns in the same direction at an INTERSECTION, the DRIVER MUST follow the turn path into the lane of the intersecting ROADWAY that corresponds to the lane from which the turn began.
- **TURN-RT-05** (actor; scope): C48 covers only a "CYCLIST proceeding straight"; gold also includes "limited-speed motorcycle rider or moped rider".
  - gold: WHEN turning right at an intersection AND a CYCLIST, limited-speed motorcycle rider or moped rider is going through the intersection, the DRIVER MUST let that rider go through the intersection before turning.
  - C48 (TURN-USER-02): WHEN preparing to turn right AND a CYCLIST proceeding straight is beside the vehicle or approaching on its right, the DRIVER of a motor vehicle MUST NOT turn across the cyclist's path before the cyclist has cleared the turn path.
- **TURN-RT-06** (condition; conditions and exceptions): C37 covers pedestrians "within a CROSSWALK" at signals; gold covers pedestrians "in or approaching the DRIVER's path" at any intersection.
  - gold: WHEN turning right at an intersection AND PEDESTRIANS are in or approaching the DRIVER's path, the DRIVER MUST wait for them to cross.
  - C37 (TURN-YLD-02): WHEN permitted to proceed with a turn at a signal-controlled INTERSECTION, the DRIVER MUST YIELD to pedestrians lawfully within a CROSSWALK and vehicles lawfully within the INTERSECTION.
- **TURN-RT-07** (exception; conditions and exceptions): C8 lacks gold's exception "UNLESS that lane is blocked by parked vehicles or cannot be used".
  - gold: WHEN completing a right turn AND it is safe, the DRIVER MUST turn into the right-hand lane of the road being entered, UNLESS that lane is blocked by parked vehicles or cannot be used for other reasons OR signs or pavement markings indicate otherwise.
  - C8 (TURN-POS-01): WHEN turning right into an intersecting highway, the DRIVER MUST approach on the right and make the turn as closely as practicable to the right-hand curb or edge of the ROADWAY, UNLESS signs or markings designate a different lane or path for the turn.
- **TURN-RT-10** (action; faithfulness): C30 requires stop, clear way and yield but omits gold's "signal the turn".
  - gold: WHEN turning right while facing a red light, the DRIVER MUST come to a complete stop first and wait until the way is clear, signal the turn, and yield to PEDESTRIANS and others using the road.
  - C30 (TURN-CTRL-08): WHEN facing a circular red indication at an INTERSECTION AND the DRIVER has come to a complete stop at the required place AND no applicable sign prohibits the right turn on red AND the way is clear, the DRIVER MAY turn right from the proper lane after yielding to pedestrians and traffic that have priority.
  - C29 (TURN-CTRL-07): WHEN approaching an INTERSECTION to turn AND a circular red indication governs the intended movement without an applicable green arrow, the DRIVER MUST come to a complete stop at the marked stop line, or before the nearest CROSSWALK if there is no stop line, or before entering the INTERSECTION if there is neither, UNLESS a police officer directing traffic instructs otherwise.
- **TURN-LT-03** (condition; faithfulness): C36 only requires giving approaching driver "reasonable opportunity to avoid a collision"; gold says "wait for approaching traffic to pass or turn".
  - gold: WHEN turning left at an intersection, the DRIVER MUST wait for approaching traffic to pass or turn and for PEDESTRIANS in or approaching the DRIVER's path to cross.
  - C36 (TURN-YLD-01): WHEN turning left across the path of a vehicle approaching from the opposite direction, the DRIVER MUST NOT make the turn, UNLESS the approaching driver has been afforded a reasonable opportunity to avoid a collision.
  - C37 (TURN-YLD-02): WHEN permitted to proceed with a turn at a signal-controlled INTERSECTION, the DRIVER MUST YIELD to pedestrians lawfully within a CROSSWALK and vehicles lawfully within the INTERSECTION.
- **TURN-LT-06** (strength; strength): C14 says "MUST turn to the left"; gold says "SHOULD turn to the left of the other vehicle".
  - gold: WHEN two vehicles coming from opposite directions meet in an intersection waiting to turn left, the DRIVER of either vehicle SHOULD turn to the left of the other vehicle after yielding the RIGHT-OF-WAY to PEDESTRIANS and oncoming traffic.
  - C14 (TURN-POS-07): WHEN turning left at an INTERSECTION AND a driver from the opposite direction is also turning left, the DRIVER MUST turn to the left of the opposing left-turning vehicle after yielding to pedestrians and approaching traffic that have priority, UNLESS signs or markings direct a different turn path.
- **TURN-LT-10** (action; faithfulness): C9/C11 give the lanes but omit gold's "then move into the right curb lane when possible".
  - gold: WHEN turning left from a two-way road onto a two-way road, the DRIVER MUST turn from the lane closest to the centre line to the lane just right of the centre line, following a smooth arc, then move into the right curb lane when possible.
  - C9 (TURN-POS-02): WHEN approaching an INTERSECTION on a TWO-WAY ROADWAY to turn left, the DRIVER MUST approach in the lane to the right of and nearest to the CENTRE LINE, UNLESS signs or markings designate a different lane for the turn.
  - C11 (TURN-POS-04): WHEN turning left at an INTERSECTION into a TWO-WAY ROADWAY, the DRIVER MUST leave the INTERSECTION in the lane to the right of and nearest to the CENTRE LINE of the ROADWAY being entered, UNLESS signs or markings designate a different path for the turn.
- **TURN-LT-12** (action; faithfulness): C10/C11 give the lanes but omit gold's "then move into the right curb lane when possible".
  - gold: WHEN turning left from a one-way road onto a two-way road, the DRIVER MUST turn from the left curb lane to the lane just right of the centre line, then move into the right curb lane when possible.
  - C10 (TURN-POS-03): WHEN approaching an INTERSECTION on a ONE-WAY ROADWAY to turn left, the DRIVER MUST approach in the left-hand lane nearest the left curb or edge of the ROADWAY, UNLESS signs or markings designate a different lane for the turn.
  - C11 (TURN-POS-04): WHEN turning left at an INTERSECTION into a TWO-WAY ROADWAY, the DRIVER MUST leave the INTERSECTION in the lane to the right of and nearest to the CENTRE LINE of the ROADWAY being entered, UNLESS signs or markings designate a different path for the turn.
- **TURN-LTL-02** (action; faithfulness): C20 says "enter it only near the intended turn" but omits gold's "signal" and "slow down".
  - gold: WHEN intending to turn left using a TWO-WAY LEFT-TURN LANE, the DRIVER MUST signal and move into the TWO-WAY LEFT-TURN LANE shortly before the turn and slow down.
  - C20 (TURN-LANE-06): WHEN moving into a SHARED LEFT-TURN LANE to turn left, the DRIVER MUST enter it only near the intended turn and watch for vehicles using it from the opposite direction.
- **TURN-SIG-05** (exception; conditions and exceptions): C28 stops only "if the vehicle can be stopped safely"; gold says "MUST NOT start a left turn" without exception.
  - gold: WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow, the DRIVER MUST NOT start a left turn.
  - C28 (TURN-CTRL-06): WHEN approaching an INTERSECTION to turn AND the circular signal or turn arrow governing the movement displays amber, the DRIVER MUST stop before entering the INTERSECTION if the vehicle can be stopped safely.
- **TURN-SIG-12** (condition; conditions and exceptions): C34 applies "already in the INTERSECTION waiting"; gold applies when the yellow arrow shows and "the DRIVER cannot stop safely".
  - gold: WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow AND the DRIVER cannot stop safely, the DRIVER turning left MUST complete the turn with caution.
  - C34 (TURN-CTRL-12): WHEN already in the INTERSECTION waiting to complete a left turn AND the traffic signal changes to amber or red, the DRIVER MUST complete the turn and clear the INTERSECTION as soon as it is safe to do so.
- **TURN-UT-05** (condition; conditions and exceptions): C51/C53 add visibility thresholds ("cannot see ... for 150 metres"); gold forbids U-turns "on a curve" or hilltop outright.
  - gold: WHEN on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view, the DRIVER MUST NOT make a U-TURN.
  - C51 (TURN-UTRN-01): WHEN on a curve where the DRIVER cannot see approaching traffic for 150 metres in either direction, the DRIVER MUST NOT make a U-TURN.
  - C52 (TURN-UTRN-02): WHEN on or within 30 metres of a railway crossing, the DRIVER MUST NOT make a U-TURN.
  - C53 (TURN-UTRN-03): WHEN on the approach to or near the crest of a grade AND a driver approaching from either direction cannot see the turning vehicle from 150 metres away, the DRIVER MUST NOT make a U-TURN.
  - C54 (TURN-UTRN-04): WHEN within 150 metres of a bridge, viaduct or tunnel AND the DRIVER's view is obstructed within that distance, the DRIVER MUST NOT make a U-TURN.
- **TURN-UT-07** (action; faithfulness): C59 says "signal left and wait until traffic is clear"; omits gold's "turn quickly and sharply ... checking for traffic while turning".
  - gold: WHEN stopped at the right side of the road to make a U-TURN, the DRIVER MUST signal a left turn and, when traffic is clear in both directions, move forward and turn quickly and sharply into the opposite lane, checking for traffic while turning.
  - C59 (TURN-UTRN-09): WHEN stopped at the right side of the road to make a lawful U-TURN, the DRIVER MUST signal left and wait until traffic is clear in both directions before turning into the opposite direction of travel.

## Conflicting extracted rules (0)


## Missing gold rules (43)

- TURN-GEN-05: WHEN about to turn, the DRIVER MUST slow down before entering the turn.
- TURN-GEN-06: WHEN about to turn, the DRIVER MUST finish braking before turning the steering wheel.
- TURN-GEN-07: WHEN approaching an intersection to make a turn or approaching the stopping point for a THREE-POINT TURN, the DRIVER MUST look all around and check the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes or, if necessary, before pulling over to the right side of the road to stop.
- TURN-GEN-08: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST turn on the signal before slowing down for the turn, UNLESS there are vehicles waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point.
- TURN-GEN-09: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST steadily reduce speed.
- TURN-GEN-10: WHEN slowing down for a turn behind another vehicle, the DRIVER MUST keep at least a two- to three-second distance behind the vehicle in front.
- TURN-GEN-11: WHEN making a turn AND the DRIVER cannot complete it without stopping because the way is not clear or there is a stop sign or red light, the DRIVER MUST come to a complete stop and not let the vehicle roll forward or backward.
- TURN-GEN-12: WHEN stopped past the STOP LINE while waiting to turn, the DRIVER MUST NOT back up.
- TURN-GEN-13: WHEN stopped behind another vehicle at an intersection while waiting to turn, the DRIVER MUST leave enough space to pull out and pass the vehicle ahead without having to back up.
- TURN-GEN-15: WHEN stopped before making a turn at an intersection AND waiting for a green light or for the way to be clear, the DRIVER MUST keep checking traffic all around.
- TURN-GEN-18: WHEN turning left or right at an intersection, the DRIVER MUST NOT make the turn in a way that forces another vehicle or PEDESTRIAN that has the RIGHT-OF-WAY to take action to avoid the DRIVER's vehicle.
- TURN-GEN-19: WHEN the DRIVER is waiting to make a turn AND it becomes safe to start the turn, the DRIVER MUST start the turn within four to five seconds after it becomes safe.
- TURN-GEN-20: WHEN making a left or right turn, the DRIVER MUST turn at a steady speed slow enough to keep full control of the vehicle without slowing down other traffic, increasing speed gradually as the turn is completed.
- TURN-GEN-22: WHEN returning to normal traffic speed after a turn, the DRIVER MUST check the mirrors to become aware of the traffic situation on the new road.
- TURN-GEN-23: WHEN returning to normal traffic speed after a turn, the DRIVER MUST accelerate smoothly to blend with the surrounding traffic, moderately in light traffic.
- TURN-GEN-24: WHEN in an intersection preparing to make a turn AND an EMERGENCY VEHICLE is approaching, the DRIVER SHOULD abandon the turn, clear the intersection by proceeding straight when safe to do so, then pull to the right and stop.
- TURN-GEN-25: WHEN approaching a turn or the stopping point for a THREE-POINT TURN AND vehicles are waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point, the DRIVER MUST wait until past those entrances before signalling.
- TURN-RT-11: WHEN waiting to turn right AND there is a risk of being pushed into PEDESTRIANS crossing the intersection, the DRIVER MUST keep the front wheels straight.
- TURN-RT-12: WHEN waiting to turn right at a large intersection with curved sidewalks, the DRIVER MUST angle the vehicle to follow the curb so that no other vehicle can fit between it and the curb.
- TURN-RT-14: WHEN completing a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons, the DRIVER MUST move directly to the next available lane.
- TURN-LT-04: WHEN turning left at an intersection AND bicycles are oncoming, the DRIVER MUST stop and wait for the oncoming bicycles to pass before turning.
- TURN-LT-07: WHEN making a left turn at an intersection behind a motorcycle, bicycle, limited-speed motorcycle or moped, the DRIVER MUST NOT pull up beside it to make the turn at the same time.
- TURN-LT-08: WHEN the DRIVER has turned left behind a motorcycle, bicycle, limited-speed motorcycle or moped (the smaller vehicle) and is still behind it, the DRIVER MUST NOT pass the smaller vehicle, UNLESS the smaller vehicle has moved right.
- TURN-LT-09: WHEN turning left in front of an oncoming motorcycle with its turn signal on, the DRIVER MUST make sure the motorcyclist is actually turning before turning.
- TURN-LT-14: WHEN having turned left onto a multi-lane road, the DRIVER MUST return to normal traffic speed and move into the curb lane when it is safe to do so.
- TURN-LT-17: WHEN a LARGE VEHICLE in front is making a left turn where there are two left-turning lanes, the DRIVER MUST stay well back until the LARGE VEHICLE has cleared the left turn and not drive up into the left one of the two left-turning lanes.
- TURN-LT-18: WHEN turning left where a left-turn lane is available, the CYCLIST MAY make the left turn from the left-turn lane.
- TURN-LTL-03: WHEN using a TWO-WAY LEFT-TURN LANE to turn left, the DRIVER MUST carefully move forward to a spot opposite the road or driveway where the DRIVER wants to turn.
- TURN-LTL-04: WHEN waiting in a TWO-WAY LEFT-TURN LANE to turn left, the DRIVER MUST NOT turn left out of the TWO-WAY LEFT-TURN LANE, UNLESS the DRIVER is sure the way is clear.
- TURN-SIG-10: WHEN at a FULLY PROTECTED LEFT TURN AND the green light has appeared for traffic going straight ahead or turning right, the DRIVER MUST NOT begin turning left.
- TURN-RBT-01: WHEN approaching a multi-lane roundabout intending to turn left, the DRIVER MUST NOT enter the roundabout from the right lane.
- TURN-RBT-02: WHEN approaching a multi-lane roundabout intending to turn right, the DRIVER MUST use the right lane.
- TURN-RBT-03: WHEN in a roundabout AND the DRIVER has passed the exit before the one the DRIVER wants, the DRIVER MUST use the right-turn signal, and watch for PEDESTRIANS when exiting.
- TURN-RBT-04: WHEN exiting a multi-lane roundabout, the DRIVER MUST stay to the left if the DRIVER entered from the left lane, or stay to the right if the DRIVER entered from the right lane, and watch for vehicles on the right that continue to circulate when exiting from the left lane.
- TURN-UT-01: WHEN needing to turn around to go in the opposite direction, the DRIVER SHOULD drive around the block, UNLESS driving around the block is not possible.
- TURN-UT-02: WHEN about to make a U-TURN, the DRIVER MUST check that there is no sign prohibiting it.
- TURN-UT-08: WHEN on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view, the DRIVER MUST NOT make a THREE-POINT TURN.
- TURN-UT-09: WHEN about to make a THREE-POINT TURN, the DRIVER MUST stop at the far right side of the road, parallel to the curb and not more than 30 centimetres away, or as far as possible off the travelled part of the road if there is no curb, without blocking an entrance or other traffic.
- TURN-UT-10: WHEN making a THREE-POINT TURN, the DRIVER MUST signal left and, when the way is clear in both directions, move forward slowly and smoothly turning the wheel sharply left to the far side of the road and stop; shift into reverse, signal right, check the way is still clear and back up slowly turning the wheel sharply right to the other side and stop; then shift to forward gear, check traffic and drive forward when the way is clear.
- TURN-UT-11: WHEN making a THREE-POINT TURN, the DRIVER MUST use the whole road, reverse only once, and not reverse over the edge or shoulder of the road or into the curb.
- TURN-UT-12: WHEN making a THREE-POINT TURN, the DRIVER MUST check the mirrors and BLIND SPOT just before starting, wait until the way is clear or traffic has stopped to let the DRIVER turn, and check traffic in both directions each time the vehicle stops.
- TURN-TOW-01: WHEN making a right turn, the DRIVER towing a trailer MUST check traffic, look in the right mirror, signal and slow down, and for a sharp turn move ahead until the front wheels are well ahead of the curb before turning right.
- TURN-TOW-02: WHEN making a left turn at an intersection, the DRIVER towing a trailer MUST check traffic, signal, proceed slowly and swing wide by driving well into the intersection before turning.

## Duplicates (0)

None.

## Out of scope (2)

- C4 (TURN-GEN-04): WHEN signalling a left turn by hand and arm, the DRIVER MUST extend the left hand and arm horizontally out to the left. — hand-and-arm signals are human-only actions
- C5 (TURN-GEN-05): WHEN signalling a right turn by hand and arm, the DRIVER MUST extend the left hand and arm upward out on the left side, UNLESS the DRIVER is a CYCLIST signalling with the right hand and arm extended horizontally to the right. — hand-and-arm signals are human-only actions

## Extra (no gold equivalent) (17)

- C15 (TURN-LANE-01): WHEN more than one approach lane is designated for right turns at an INTERSECTION, the DRIVER MAY make a right turn from any of the designated right-turn lanes.
- C21 (TURN-LANE-07): WHEN preparing to turn left on a TWO-WAY ROADWAY divided into three marked lanes AND the centre lane is not allocated to opposing traffic, the DRIVER MAY use the centre lane to prepare for the left turn when it is safe to enter.
- C22 (TURN-LANE-08): WHEN travelling slower than the normal speed of traffic AND preparing to turn left at an INTERSECTION or into a private road or driveway, the DRIVER MAY move from the right side or right-hand lane to the proper left-turn position when it is safe.
- C24 (TURN-CTRL-02): WHEN the intended turn would enter a roadway against its designated one-way direction or through a signed prohibited entrance, the DRIVER MUST NOT make the turn, UNLESS a police officer directing traffic instructs otherwise.
- C27 (TURN-CTRL-05): WHEN only a green arrow authorizes movement from the approach lane AND the arrow points in a direction other than the intended turn, the DRIVER MUST NOT enter the INTERSECTION to make the intended turn, UNLESS the intended turn is separately permitted after a stop on a circular red indication OR a police officer directing traffic instructs otherwise.
- C32 (TURN-CTRL-10): WHEN approaching an INTERSECTION to turn AND the applicable traffic signal is flashing red, the DRIVER MUST come to a complete stop at the required stopping place and YIELD as at a stop sign before turning, UNLESS a police officer directing traffic instructs otherwise.
- C33 (TURN-CTRL-11): WHEN turning at an INTERSECTION with an applicable flashing amber traffic signal, the DRIVER MUST proceed with caution.
- C35 (TURN-CTRL-13): WHEN a police officer directing traffic gives an instruction affecting the intended turn, the DRIVER MUST obey the officer's instruction even if a traffic signal, sign or marking indicates otherwise.
- C39 (TURN-YLD-04): WHEN approaching an INTERSECTION to turn AND a yield sign controls the approach, the DRIVER MUST slow to a speed reasonable for the conditions or stop if necessary, and YIELD to traffic in the INTERSECTION or approaching closely enough that proceeding would constitute an immediate hazard, UNLESS a police officer directing traffic instructs otherwise.
- C40 (TURN-YLD-05): WHEN entering an uncontrolled INTERSECTION to turn AND a vehicle from the highway on the right enters at approximately the same time, the DRIVER MUST YIELD to the vehicle from the right.
- C41 (TURN-YLD-06): WHEN stopped to turn at an all-way stop, the DRIVER MUST let vehicles that stopped first go first and YIELD to the vehicle on the right if both vehicles stopped at the same time.
- C42 (TURN-YLD-07): WHEN approaching an INTERSECTION to turn AND its traffic signals are not working, the DRIVER MUST stop and treat the INTERSECTION as an all-way stop, UNLESS a police officer is directing traffic.
- C45 (TURN-YLD-10): WHEN the turn path crosses a PEDESTRIAN CROSSOVER AND a pedestrian is crossing within it, the DRIVER MUST stop before entering the PEDESTRIAN CROSSOVER and remain stopped until every crossing pedestrian has cleared the ROADWAY.
- C46 (TURN-YLD-11): WHEN the turn path approaches a school crossing where a school crossing guard is displaying a stop sign, the DRIVER MUST stop before reaching the crossing and remain stopped until everyone, including the guard, has cleared the ROADWAY and it is safe to proceed.
- C50 (TURN-USER-04): WHEN approaching from behind a streetcar that is stopped to take on or discharge passengers AND making the intended turn would require passing the streetcar or approaching within 2 metres of its rearmost passenger door on the boarding side, the DRIVER MUST NOT make that movement before the passengers have crossed the ROADWAY, UNLESS a safety zone is provided for the passengers.
- C55 (TURN-UTRN-05): WHEN the intended U-TURN would cross the median of a divided highway, the DRIVER MUST NOT cross the median, UNLESS the crossing is provided for that purpose and the DRIVER is permitted to use it.
- C56 (TURN-UTRN-06): WHEN driving on a freeway, the DRIVER MUST NOT make a U-TURN.

## Covered gold rules (37)

- TURN-GEN-02 ← C2, C3
- TURN-GEN-03 ← C1
- TURN-GEN-14 ← C29, C38
- TURN-GEN-26 ← C43, C44
- TURN-RT-01 ← C8
- TURN-RT-02 ← C8
- TURN-RT-03 ← C7
- TURN-RT-04 ← C6, C47
- TURN-RT-08 ← C47
- TURN-RT-09 ← C30
- TURN-RT-13 ← C49
- TURN-LT-01 ← C9, C10, C11, C12
- TURN-LT-02 ← C9, C10, C6, C7
- TURN-LT-05 ← C13
- TURN-LT-11 ← C9, C12
- TURN-LT-13 ← C10, C12
- TURN-LT-15 ← C31
- TURN-LT-16 ← C31, C29
- TURN-LTL-01 ← C16, C17, C18
- TURN-LTL-05 ← C19
- TURN-SIG-01 ← C25
- TURN-SIG-02 ← C37
- TURN-SIG-03 ← C25
- TURN-SIG-04 ← C26
- TURN-SIG-06 ← C28
- TURN-SIG-07 ← C25
- TURN-SIG-08 ← C34
- TURN-SIG-09 ← C26
- TURN-SIG-11 ← C34
- TURN-SIGN-01 ← C23
- TURN-SIGN-02 ← C23
- TURN-SIGN-03 ← C23, C30
- TURN-SIGN-04 ← C18
- TURN-USER-01 ← C7
- TURN-UT-03 ← C23
- TURN-UT-04 ← C57
- TURN-UT-06 ← C58

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| ROADWAY | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CENTRE LINE | (no gold equivalent) |
| ONE-WAY ROADWAY | (no gold equivalent) |
| TWO-WAY ROADWAY | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| U-TURN | U-TURN |
| SHARED LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| BICYCLE LANE | BIKE LANE |
| BLIND SPOT | BLIND SPOT |
| YIELD | RIGHT-OF-WAY |
