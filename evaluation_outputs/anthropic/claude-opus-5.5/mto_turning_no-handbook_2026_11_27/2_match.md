# Semantic match: mto_turning_no-handbook_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/mto_turning_no-handbook_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | mto · turning · no-handbook |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-042006-eval-match-all-mto-turning` |
| Gold rules | 39 covered, 16 partial, 43 missing |
| Extracted rules (53) | 40 match, 0 conflict, 0 duplicate, 3 out of scope, 10 extra |

## Partial gold rules (16)

- **TURN-GEN-02** (condition; conditions and exceptions): C6 requires the signal only "when the operation of any other vehicle may be affected"; gold requires it whenever "intending to turn".
  - gold: WHEN intending to turn, the DRIVER MUST give the correct signal well before the turn and make sure other DRIVERS can see the signal.
  - C6 (TURN-SIG-01): WHEN about to turn left or right OR change lanes to turn AND the operation of any other vehicle may be affected by the turn, the DRIVER MUST give a signal of the intention to turn that is plainly visible to the driver or operator of the other vehicle.
  - C10 (TURN-SIG-05): WHEN intending to turn, the DRIVER SHOULD signal well before the turn and before slowing down, but not so early that other road users may think the DRIVER is turning at an earlier INTERSECTION or driveway.
- **TURN-GEN-04** (condition; conditions and exceptions): C19 and C29 require yielding only for left turns or on a green light; gold says "turning left or right at any intersection".
  - gold: WHEN turning left or right at any intersection, the DRIVER MUST yield the RIGHT-OF-WAY.
  - C19 (TURN-LFT-03): WHEN turning left at an INTERSECTION, the DRIVER MUST yield the right of way to traffic approaching from the opposite direction that is in the INTERSECTION or so close to it as to constitute an immediate hazard.
  - C29 (TURN-SIGL-01): WHEN turning left or right at an INTERSECTION facing a green light, the DRIVER MUST yield the right of way to PEDESTRIANS lawfully within a CROSSWALK and to vehicles lawfully within the INTERSECTION.
- **TURN-GEN-05** (strength; strength): C3 says "SHOULD reduce speed before reaching the turn"; gold says "MUST slow down before entering the turn".
  - gold: WHEN about to turn, the DRIVER MUST slow down before entering the turn.
  - C3 (TURN-GEN-03): WHEN approaching an INTERSECTION OR other place where the DRIVER intends to turn, the DRIVER SHOULD reduce speed before reaching the turn and turn at a safe, controlled speed.
- **TURN-GEN-08** (strength; strength): C10 says "SHOULD signal well before the turn and before slowing down"; gold says "MUST turn on the signal before slowing down".
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST turn on the signal before slowing down for the turn, UNLESS there are vehicles waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point.
  - C10 (TURN-SIG-05): WHEN intending to turn, the DRIVER SHOULD signal well before the turn and before slowing down, but not so early that other road users may think the DRIVER is turning at an earlier INTERSECTION or driveway.
- **TURN-GEN-21** (exception; conditions and exceptions): C13 has no exception; gold adds "UNLESS the right-hand lane of the road being entered is blocked".
  - gold: WHEN making a turn, the DRIVER MUST turn into the lane on the intersecting road that corresponds to the lane turned from, without going over any lane markings or curbs, UNLESS the turn is a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons.
  - C13 (TURN-RGT-02): WHEN completing a right turn onto a ROADWAY with more than one lane in the new direction, the DRIVER MUST turn into the right-hand lane and change lanes only after the turn is complete and it is safe.
  - C20 (TURN-LFT-04): WHEN completing a left turn onto a ROADWAY with more than one lane in the new direction, the DRIVER MUST turn into the left-most lane for traffic in the new direction and change lanes only after the turn is complete and it is safe.
  - C24 (TURN-LFT-08): WHEN turning from one of two or more side-by-side turning lanes, the DRIVER MUST stay in the same relative lane throughout the turn.
- **TURN-GEN-25** (strength; strength): C10 says "SHOULD" not signal so early drivers think of an earlier driveway; gold says "MUST wait until past those entrances".
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN AND vehicles are waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point, the DRIVER MUST wait until past those entrances before signalling.
  - C10 (TURN-SIG-05): WHEN intending to turn, the DRIVER SHOULD signal well before the turn and before slowing down, but not so early that other road users may think the DRIVER is turning at an earlier INTERSECTION or driveway.
- **TURN-RT-05** (actor; scope): C15 lets "any CYCLIST approaching on the right" go through; gold also covers "limited-speed motorcycle rider or moped rider".
  - gold: WHEN turning right at an intersection AND a CYCLIST, limited-speed motorcycle rider or moped rider is going through the intersection, the DRIVER MUST let that rider go through the intersection before turning.
  - C15 (TURN-RGT-04): WHEN about to turn right, the DRIVER MUST check the right mirror and right blind spot for CYCLISTS and let any CYCLIST approaching on the right go through before turning.
- **TURN-RT-07** (exception; conditions and exceptions): C13 has no exception; gold adds "UNLESS that lane is blocked by parked vehicles ... OR signs or pavement markings indicate otherwise".
  - gold: WHEN completing a right turn AND it is safe, the DRIVER MUST turn into the right-hand lane of the road being entered, UNLESS that lane is blocked by parked vehicles or cannot be used for other reasons OR signs or pavement markings indicate otherwise.
  - C13 (TURN-RGT-02): WHEN completing a right turn onto a ROADWAY with more than one lane in the new direction, the DRIVER MUST turn into the right-hand lane and change lanes only after the turn is complete and it is safe.
- **TURN-RT-10** (action; faithfulness): C33 requires a complete stop and yielding but omits gold's "signal the turn".
  - gold: WHEN turning right while facing a red light, the DRIVER MUST come to a complete stop first and wait until the way is clear, signal the turn, and yield to PEDESTRIANS and others using the road.
  - C33 (TURN-SIGL-05): WHEN facing a red light at an INTERSECTION AND the DRIVER has come to a complete stop, the DRIVER MAY turn right, after yielding the right of way to PEDESTRIANS and to traffic lawfully using the INTERSECTION, UNLESS a sign prohibits turning on a red light.
- **TURN-LT-10** (action; faithfulness): C20 only allows changing lanes after the turn; gold requires "then move into the right curb lane when possible".
  - gold: WHEN turning left from a two-way road onto a two-way road, the DRIVER MUST turn from the lane closest to the centre line to the lane just right of the centre line, following a smooth arc, then move into the right curb lane when possible.
  - C17 (TURN-LFT-01): WHEN intending to turn left at an INTERSECTION from a HIGHWAY with traffic in both directions, the DRIVER MUST approach the INTERSECTION in the left-hand lane lawfully available to traffic in the DRIVER's direction, and turn so as to leave the INTERSECTION in a lane lawfully available to traffic moving in the new direction, UNLESS a LANE DESIGNATION SIGN permits a left turn from another lane.
  - C20 (TURN-LFT-04): WHEN completing a left turn onto a ROADWAY with more than one lane in the new direction, the DRIVER MUST turn into the left-most lane for traffic in the new direction and change lanes only after the turn is complete and it is safe.
- **TURN-LT-12** (action; faithfulness): C20 only allows changing lanes after the turn; gold requires "then move into the right curb lane when possible".
  - gold: WHEN turning left from a one-way road onto a two-way road, the DRIVER MUST turn from the left curb lane to the lane just right of the centre line, then move into the right curb lane when possible.
  - C18 (TURN-LFT-02): WHEN intending to turn left at an INTERSECTION from a ONE-WAY HIGHWAY, the DRIVER MUST approach the INTERSECTION in the left-hand lane and turn as close as practicable to the left-hand curb or edge of the ROADWAY, UNLESS a LANE DESIGNATION SIGN permits a left turn from another lane.
  - C20 (TURN-LFT-04): WHEN completing a left turn onto a ROADWAY with more than one lane in the new direction, the DRIVER MUST turn into the left-most lane for traffic in the new direction and change lanes only after the turn is complete and it is safe.
- **TURN-SIG-08** (strength; strength): C22 says the driver "MAY ... complete the turn" when the light changes; gold says "MUST complete the turn when it is safe".
  - gold: WHEN the light turns red while the DRIVER is in the intersection making a left turn, the DRIVER MUST complete the turn when it is safe.
  - C22 (TURN-LFT-06): WHEN intending to turn left at an INTERSECTION with traffic signals AND the light is green AND oncoming traffic prevents the turn, the DRIVER MAY move into the INTERSECTION, wait there, and complete the turn when oncoming traffic has cleared OR, if the light changes to amber or red, when it is safe.
- **TURN-RBT-03** (condition; conditions and exceptions): C52 requires "signal right before the exit" only when turning left or making a U-turn; gold applies to any wanted exit.
  - gold: WHEN in a roundabout AND the DRIVER has passed the exit before the one the DRIVER wants, the DRIVER MUST use the right-turn signal, and watch for PEDESTRIANS when exiting.
  - C52 (TURN-RBT-02): WHEN intending to turn left OR make a U-TURN at a multi-lane ROUNDABOUT, the DRIVER MUST enter from the left-hand lane, travel counter-clockwise around the central island, and signal right before the exit.
- **TURN-RBT-04** (condition; faithfulness): C53 says "stay in the chosen lane until exiting" but omits gold's "watch for vehicles on the right that continue to circulate".
  - gold: WHEN exiting a multi-lane roundabout, the DRIVER MUST stay to the left if the DRIVER entered from the left lane, or stay to the right if the DRIVER entered from the right lane, and watch for vehicles on the right that continue to circulate when exiting from the left lane.
  - C53 (TURN-RBT-03): WHEN entering a ROUNDABOUT to turn, the DRIVER MUST yield to traffic already in the ROUNDABOUT and to PEDESTRIANS at the crossings, and stay in the chosen lane until exiting.
- **TURN-UT-04** (condition; conditions and exceptions): C45 requires only that the driver "can see well in both directions"; gold sets "at least 150 metres in both directions".
  - gold: WHEN intending to make a U-TURN, the DRIVER MUST NOT make the U-TURN, UNLESS the DRIVER can see at least 150 metres in both directions.
  - C45 (TURN-UTRN-06): WHEN intending to make a U-TURN, the DRIVER MUST NOT make the U-TURN unless the DRIVER can see well in both directions and the turn can be made without interfering with other traffic.
- **TURN-UT-05** (condition; conditions and exceptions): C40 bans U-turns on a curve only "where approaching traffic cannot be seen within 150 metres"; gold bans them "on a curve" outright.
  - gold: WHEN on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view, the DRIVER MUST NOT make a U-TURN.
  - C40 (TURN-UTRN-01): WHEN on a curve where approaching traffic cannot be seen within 150 metres in either direction, the DRIVER MUST NOT make a U-TURN.
  - C41 (TURN-UTRN-02): WHEN on a railway crossing OR within 30 metres of a railway crossing, the DRIVER MUST NOT make a U-TURN.
  - C42 (TURN-UTRN-03): WHEN on the approach to or near the crest of a grade where the vehicle cannot be seen by the driver of another vehicle approaching from either direction within 150 metres, the DRIVER MUST NOT make a U-TURN.
  - C43 (TURN-UTRN-04): WHEN within 150 metres of a bridge, viaduct or tunnel AND the DRIVER's view is obstructed within that distance, the DRIVER MUST NOT make a U-TURN.

## Conflicting extracted rules (0)


## Missing gold rules (43)

- TURN-GEN-06: WHEN about to turn, the DRIVER MUST finish braking before turning the steering wheel.
- TURN-GEN-07: WHEN approaching an intersection to make a turn or approaching the stopping point for a THREE-POINT TURN, the DRIVER MUST look all around and check the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes or, if necessary, before pulling over to the right side of the road to stop.
- TURN-GEN-09: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST steadily reduce speed.
- TURN-GEN-10: WHEN slowing down for a turn behind another vehicle, the DRIVER MUST keep at least a two- to three-second distance behind the vehicle in front.
- TURN-GEN-11: WHEN making a turn AND the DRIVER cannot complete it without stopping because the way is not clear or there is a stop sign or red light, the DRIVER MUST come to a complete stop and not let the vehicle roll forward or backward.
- TURN-GEN-12: WHEN stopped past the STOP LINE while waiting to turn, the DRIVER MUST NOT back up.
- TURN-GEN-13: WHEN stopped behind another vehicle at an intersection while waiting to turn, the DRIVER MUST leave enough space to pull out and pass the vehicle ahead without having to back up.
- TURN-GEN-14: WHEN the DRIVER's vehicle is the first vehicle approaching an intersection with a red light or stop sign AND the DRIVER intends to turn at the intersection, the DRIVER MUST stop behind the STOP LINE, or at the CROSSWALK if there is no STOP LINE, or at the edge of the sidewalk if there is no CROSSWALK, or at the edge of the intersection if there is no sidewalk.
- TURN-GEN-15: WHEN stopped before making a turn at an intersection AND waiting for a green light or for the way to be clear, the DRIVER MUST keep checking traffic all around.
- TURN-GEN-18: WHEN turning left or right at an intersection, the DRIVER MUST NOT make the turn in a way that forces another vehicle or PEDESTRIAN that has the RIGHT-OF-WAY to take action to avoid the DRIVER's vehicle.
- TURN-GEN-19: WHEN the DRIVER is waiting to make a turn AND it becomes safe to start the turn, the DRIVER MUST start the turn within four to five seconds after it becomes safe.
- TURN-GEN-20: WHEN making a left or right turn, the DRIVER MUST turn at a steady speed slow enough to keep full control of the vehicle without slowing down other traffic, increasing speed gradually as the turn is completed.
- TURN-GEN-22: WHEN returning to normal traffic speed after a turn, the DRIVER MUST check the mirrors to become aware of the traffic situation on the new road.
- TURN-GEN-23: WHEN returning to normal traffic speed after a turn, the DRIVER MUST accelerate smoothly to blend with the surrounding traffic, moderately in light traffic.
- TURN-GEN-24: WHEN in an intersection preparing to make a turn AND an EMERGENCY VEHICLE is approaching, the DRIVER SHOULD abandon the turn, clear the intersection by proceeding straight when safe to do so, then pull to the right and stop.
- TURN-RT-03: WHEN about to start a right turn, the DRIVER MUST look ahead, left, right and left again.
- TURN-RT-11: WHEN waiting to turn right AND there is a risk of being pushed into PEDESTRIANS crossing the intersection, the DRIVER MUST keep the front wheels straight.
- TURN-RT-12: WHEN waiting to turn right at a large intersection with curved sidewalks, the DRIVER MUST angle the vehicle to follow the curb so that no other vehicle can fit between it and the curb.
- TURN-RT-14: WHEN completing a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons, the DRIVER MUST move directly to the next available lane.
- TURN-LT-06: WHEN two vehicles coming from opposite directions meet in an intersection waiting to turn left, the DRIVER of either vehicle SHOULD turn to the left of the other vehicle after yielding the RIGHT-OF-WAY to PEDESTRIANS and oncoming traffic.
- TURN-LT-07: WHEN making a left turn at an intersection behind a motorcycle, bicycle, limited-speed motorcycle or moped, the DRIVER MUST NOT pull up beside it to make the turn at the same time.
- TURN-LT-08: WHEN the DRIVER has turned left behind a motorcycle, bicycle, limited-speed motorcycle or moped (the smaller vehicle) and is still behind it, the DRIVER MUST NOT pass the smaller vehicle, UNLESS the smaller vehicle has moved right.
- TURN-LT-09: WHEN turning left in front of an oncoming motorcycle with its turn signal on, the DRIVER MUST make sure the motorcyclist is actually turning before turning.
- TURN-LT-14: WHEN having turned left onto a multi-lane road, the DRIVER MUST return to normal traffic speed and move into the curb lane when it is safe to do so.
- TURN-LT-17: WHEN a LARGE VEHICLE in front is making a left turn where there are two left-turning lanes, the DRIVER MUST stay well back until the LARGE VEHICLE has cleared the left turn and not drive up into the left one of the two left-turning lanes.
- TURN-LTL-02: WHEN intending to turn left using a TWO-WAY LEFT-TURN LANE, the DRIVER MUST signal and move into the TWO-WAY LEFT-TURN LANE shortly before the turn and slow down.
- TURN-LTL-03: WHEN using a TWO-WAY LEFT-TURN LANE to turn left, the DRIVER MUST carefully move forward to a spot opposite the road or driveway where the DRIVER wants to turn.
- TURN-LTL-04: WHEN waiting in a TWO-WAY LEFT-TURN LANE to turn left, the DRIVER MUST NOT turn left out of the TWO-WAY LEFT-TURN LANE, UNLESS the DRIVER is sure the way is clear.
- TURN-SIG-07: WHEN the light is green after the left-turn arrow phase AND the way is clear of traffic and PEDESTRIANS, the DRIVER MAY turn left.
- TURN-SIG-10: WHEN at a FULLY PROTECTED LEFT TURN AND the green light has appeared for traffic going straight ahead or turning right, the DRIVER MUST NOT begin turning left.
- TURN-SIG-11: WHEN turning left at a FULLY PROTECTED LEFT TURN AND the left-turn light turns yellow while the DRIVER is in the intersection, the DRIVER MUST complete the turn with caution.
- TURN-SIG-12: WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow AND the DRIVER cannot stop safely, the DRIVER turning left MUST complete the turn with caution.
- TURN-UT-01: WHEN needing to turn around to go in the opposite direction, the DRIVER SHOULD drive around the block, UNLESS driving around the block is not possible.
- TURN-UT-02: WHEN about to make a U-TURN, the DRIVER MUST check that there is no sign prohibiting it.
- TURN-UT-06: WHEN starting a U-TURN, the DRIVER MUST signal for a right turn, check the mirror and over the shoulder, pull over to the right side of the road and stop.
- TURN-UT-07: WHEN stopped at the right side of the road to make a U-TURN, the DRIVER MUST signal a left turn and, when traffic is clear in both directions, move forward and turn quickly and sharply into the opposite lane, checking for traffic while turning.
- TURN-UT-08: WHEN on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view, the DRIVER MUST NOT make a THREE-POINT TURN.
- TURN-UT-09: WHEN about to make a THREE-POINT TURN, the DRIVER MUST stop at the far right side of the road, parallel to the curb and not more than 30 centimetres away, or as far as possible off the travelled part of the road if there is no curb, without blocking an entrance or other traffic.
- TURN-UT-10: WHEN making a THREE-POINT TURN, the DRIVER MUST signal left and, when the way is clear in both directions, move forward slowly and smoothly turning the wheel sharply left to the far side of the road and stop; shift into reverse, signal right, check the way is still clear and back up slowly turning the wheel sharply right to the other side and stop; then shift to forward gear, check traffic and drive forward when the way is clear.
- TURN-UT-11: WHEN making a THREE-POINT TURN, the DRIVER MUST use the whole road, reverse only once, and not reverse over the edge or shoulder of the road or into the curb.
- TURN-UT-12: WHEN making a THREE-POINT TURN, the DRIVER MUST check the mirrors and BLIND SPOT just before starting, wait until the way is clear or traffic has stopped to let the DRIVER turn, and check traffic in both directions each time the vehicle stops.
- TURN-TOW-01: WHEN making a right turn, the DRIVER towing a trailer MUST check traffic, look in the right mirror, signal and slow down, and for a sharp turn move ahead until the front wheels are well ahead of the curb before turning right.
- TURN-TOW-02: WHEN making a left turn at an intersection, the DRIVER towing a trailer MUST check traffic, signal, proceed slowly and swing wide by driving well into the intersection before turning.

## Duplicates (0)

None.

## Out of scope (3)

- C7 (TURN-SIG-02): WHEN signalling a left turn by hand and arm, the DRIVER MUST extend the left hand and arm horizontally beyond the left side of the vehicle. — hand-and-arm signal, a human-only action
- C8 (TURN-SIG-03): WHEN signalling a right turn by hand and arm, the DRIVER MUST extend the left hand and arm out and upward beyond the left side of the vehicle. — hand-and-arm signal, a human-only action
- C9 (TURN-SIG-04): WHEN signalling a right turn, the CYCLIST MAY extend the right hand and arm horizontally beyond the right side of the bicycle. — cyclist hand-and-arm signal, a human-only action

## Extra (no gold equivalent) (10)

- C5 (TURN-GEN-05): WHEN turning at an INTERSECTION where markings on the ROADWAY OR signs indicate the course to be followed by turning vehicles, the DRIVER MUST follow the course indicated.
- C11 (TURN-SIG-06): WHEN a turn has been completed AND the turn signal is still on, the DRIVER MUST turn off the signal.
- C14 (TURN-RGT-03): WHEN turning right, the DRIVER of a passenger vehicle MUST NOT swing wide into another lane before or during the turn.
- C23 (TURN-LFT-07): WHEN turning left from a HIGHWAY into a private road or driveway, the DRIVER MUST yield the right of way to approaching traffic that is so close as to constitute an immediate hazard.
- C26 (TURN-LANE-02): WHEN travelling in either direction on a ROADWAY with a TWO-WAY LEFT-TURN LANE AND intending to turn left, the DRIVER MAY move into the TWO-WAY LEFT-TURN LANE shortly before the turn and wait there to turn left.
- C28 (TURN-LANE-04): WHEN in a TWO-WAY LEFT-TURN LANE, the DRIVER SHOULD watch for vehicles entering the same lane from the opposite direction.
- C36 (TURN-YLD-01): WHEN turning at or approaching a PEDESTRIAN CROSSOVER OR a crossing where a SCHOOL CROSSING GUARD displays a school crossing stop sign AND a PEDESTRIAN is on the crossing, the DRIVER MUST stop before entering the crossing and not proceed until the PEDESTRIAN and the SCHOOL CROSSING GUARD, if any, have completely crossed the ROADWAY.
- C46 (TURN-UTRN-07): WHEN on a freeway or divided HIGHWAY AND a median crossover is signed for authorized or emergency vehicles only, the DRIVER MUST NOT use the median crossover to make a U-TURN, UNLESS the DRIVER is driving an authorized or emergency vehicle.
- C47 (TURN-UTRN-08): WHEN needing to turn around on a ROADWAY that is too narrow for a U-TURN, the DRIVER SHOULD make a THREE-POINT TURN only where it is legal, where the DRIVER can see clearly in both directions, and after signalling and checking for traffic, PEDESTRIANS and CYCLISTS.
- C49 (TURN-USER-02): WHEN stopped at an INTERSECTION into which a large truck or bus is turning, the DRIVER SHOULD stay behind the stop line and leave room for the large vehicle to complete its turn.

## Covered gold rules (39)

- TURN-GEN-01 ← C4
- TURN-GEN-03 ← C1
- TURN-GEN-16 ← C4
- TURN-GEN-17 ← C4
- TURN-GEN-26 ← C38, C39
- TURN-RT-01 ← C12
- TURN-RT-02 ← C12
- TURN-RT-04 ← C15
- TURN-RT-06 ← C29, C37
- TURN-RT-08 ← C16
- TURN-RT-09 ← C33
- TURN-RT-13 ← C48
- TURN-LT-01 ← C17, C18, C20
- TURN-LT-02 ← C17, C4
- TURN-LT-03 ← C19, C29, C37
- TURN-LT-04 ← C19
- TURN-LT-05 ← C21
- TURN-LT-11 ← C17, C20
- TURN-LT-13 ← C18, C20
- TURN-LT-15 ← C34
- TURN-LT-16 ← C34
- TURN-LT-18 ← C50
- TURN-LTL-01 ← C24, C25
- TURN-LTL-05 ← C27
- TURN-SIG-01 ← C29
- TURN-SIG-02 ← C29
- TURN-SIG-03 ← C31
- TURN-SIG-04 ← C30
- TURN-SIG-05 ← C32
- TURN-SIG-06 ← C32
- TURN-SIG-09 ← C30
- TURN-SIGN-01 ← C2
- TURN-SIGN-02 ← C2
- TURN-SIGN-03 ← C35
- TURN-SIGN-04 ← C25
- TURN-RBT-01 ← C52
- TURN-RBT-02 ← C51
- TURN-USER-01 ← C4
- TURN-UT-03 ← C44

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| SCHOOL CROSSING GUARD | (no gold equivalent) |
| PEDESTRIAN | PEDESTRIAN |
| CYCLIST | CYCLIST |
| BICYCLE LANE | BIKE LANE |
| ONE-WAY HIGHWAY | (no gold equivalent) |
| GREEN ARROW | (no gold equivalent) |
| ADVANCE GREEN | ADVANCE GREEN LIGHT |
| LANE DESIGNATION SIGN | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| U-TURN | U-TURN |
| THREE-POINT TURN | THREE-POINT TURN |
| ROUNDABOUT | (no gold equivalent) |
