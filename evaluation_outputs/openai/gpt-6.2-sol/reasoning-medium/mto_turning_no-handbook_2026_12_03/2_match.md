# Semantic match: mto_turning_no-handbook_2026_12_03

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/mto_turning_no-handbook_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | mto · turning · no-handbook |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-042006-eval-match-all-mto-turning` |
| Gold rules | 37 covered, 7 partial, 54 missing |
| Extracted rules (54) | 36 match, 0 conflict, 0 duplicate, 5 out of scope, 13 extra |

## Partial gold rules (7)

- **TURN-GEN-21** (condition; conditions and exceptions): C13 applies only "from one of multiple lanes designated for that turn"; gold applies to every turn: "turn into the lane... that corresponds".
  - gold: WHEN making a turn, the DRIVER MUST turn into the lane on the intersecting road that corresponds to the lane turned from, without going over any lane markings or curbs, UNLESS the turn is a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons.
  - C13 (TURN-POS-07): WHEN turning right or left from one of multiple lanes designated for that turn at an INTERSECTION, the DRIVER MUST leave the INTERSECTION in the receiving lane that corresponds to the lane from which the turn began.
- **TURN-RT-05** (exception; conditions and exceptions): C39 adds "UNLESS... there is enough space to complete the turn safely"; gold says "let that rider go through the intersection before turning".
  - gold: WHEN turning right at an intersection AND a CYCLIST, limited-speed motorcycle rider or moped rider is going through the intersection, the DRIVER MUST let that rider go through the intersection before turning.
  - C39 (TURN-USER-02): WHEN turning right across the line of travel of a cyclist continuing straight, the DRIVER MUST NOT cut across the cyclist's path, UNLESS the cyclist has passed or there is enough space to complete the turn safely without interfering with the cyclist.
- **TURN-LT-10** (action; faithfulness): C9 and C11 give the lane right of the centre line; gold adds "then move into the right curb lane when possible".
  - gold: WHEN turning left from a two-way road onto a two-way road, the DRIVER MUST turn from the lane closest to the centre line to the lane just right of the centre line, following a smooth arc, then move into the right curb lane when possible.
  - C9 (TURN-POS-03): WHEN approaching an INTERSECTION on a two-way roadway to turn left, the DRIVER MUST approach in the lane immediately to the right of the centre line or, if there are no marked lanes, as close as practicable to the right of the centre of the roadway, UNLESS another lane is designated for left turns and the DRIVER approaches in that lane.
  - C11 (TURN-POS-05): WHEN turning left at an INTERSECTION into a two-way roadway, the DRIVER MUST leave the INTERSECTION in the lane immediately to the right of the centre line or, if there are no marked lanes, as close as practicable to the right of the centre of the roadway entered, UNLESS multiple lanes are designated for left turns and the DRIVER uses a designated lane that corresponds to a different receiving lane.
- **TURN-LT-12** (action; faithfulness): C10 and C11 give the lanes but omit gold's "then move into the right curb lane when possible".
  - gold: WHEN turning left from a one-way road onto a two-way road, the DRIVER MUST turn from the left curb lane to the lane just right of the centre line, then move into the right curb lane when possible.
  - C10 (TURN-POS-04): WHEN approaching an INTERSECTION on a one-way roadway to turn left, the DRIVER MUST approach in the left-hand lane or, if there are no marked lanes, as close as practicable to the left-hand curb or edge of the roadway, UNLESS another lane is designated for left turns and the DRIVER approaches in that lane.
  - C11 (TURN-POS-05): WHEN turning left at an INTERSECTION into a two-way roadway, the DRIVER MUST leave the INTERSECTION in the lane immediately to the right of the centre line or, if there are no marked lanes, as close as practicable to the right of the centre of the roadway entered, UNLESS multiple lanes are designated for left turns and the DRIVER uses a designated lane that corresponds to a different receiving lane.
- **TURN-LTL-01** (condition; conditions and exceptions): C13 keeps lane position only "from one of multiple lanes designated"; gold applies wherever "left-turn lanes are marked on the pavement".
  - gold: WHEN turning left at an intersection where left-turn lanes are marked on the pavement, the DRIVER MUST make the turn from the marked lane and keep that lane position while turning onto the other road.
  - C13 (TURN-POS-07): WHEN turning right or left from one of multiple lanes designated for that turn at an INTERSECTION, the DRIVER MUST leave the INTERSECTION in the receiving lane that corresponds to the lane from which the turn began.
  - C16 (TURN-MARK-02): WHEN proceeding from a lane whose applicable regulatory sign or pavement marking requires a specified turn, the DRIVER MUST turn in the indicated direction.
- **TURN-UT-04** (condition; conditions and exceptions): C49 requires to "see well in both directions"; gold requires seeing "at least 150 metres in both directions".
  - gold: WHEN intending to make a U-TURN, the DRIVER MUST NOT make the U-TURN, UNLESS the DRIVER can see at least 150 metres in both directions.
  - C49 (TURN-UTRN-05): WHEN considering a U-TURN, the DRIVER MUST NOT begin the U-TURN, UNLESS the DRIVER can see well in both directions and traffic is clear in both directions.
- **TURN-UT-05** (condition; conditions and exceptions): C45/C47 add "cannot be seen within 150 metres"; gold bans U-turns "on a curve" or "near a hilltop" outright.
  - gold: WHEN on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view, the DRIVER MUST NOT make a U-TURN.
  - C45 (TURN-UTRN-01): WHEN on a curve on a HIGHWAY AND traffic approaching from either direction cannot be seen by the DRIVER within 150 metres, the DRIVER MUST NOT make a U-TURN.
  - C46 (TURN-UTRN-02): WHEN on a railway crossing or within 30 metres of a railway crossing, the DRIVER MUST NOT make a U-TURN.
  - C47 (TURN-UTRN-03): WHEN on an approach to or near the crest of a grade AND the vehicle cannot be seen within 150 metres by a driver approaching from either direction, the DRIVER MUST NOT make a U-TURN.
  - C48 (TURN-UTRN-04): WHEN within 150 metres of a bridge or viaduct or tunnel AND the DRIVER's view is obstructed within that distance, the DRIVER MUST NOT make a U-TURN.

## Conflicting extracted rules (0)


## Missing gold rules (54)

- TURN-GEN-01: WHEN about to turn a corner or turn around, the DRIVER MUST check the mirrors and over the shoulder to make sure the way is clear and there is enough space to complete the move safely.
- TURN-GEN-04: WHEN turning left or right at any intersection, the DRIVER MUST yield the RIGHT-OF-WAY.
- TURN-GEN-06: WHEN about to turn, the DRIVER MUST finish braking before turning the steering wheel.
- TURN-GEN-07: WHEN approaching an intersection to make a turn or approaching the stopping point for a THREE-POINT TURN, the DRIVER MUST look all around and check the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes or, if necessary, before pulling over to the right side of the road to stop.
- TURN-GEN-08: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST turn on the signal before slowing down for the turn, UNLESS there are vehicles waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point.
- TURN-GEN-09: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST steadily reduce speed.
- TURN-GEN-10: WHEN slowing down for a turn behind another vehicle, the DRIVER MUST keep at least a two- to three-second distance behind the vehicle in front.
- TURN-GEN-11: WHEN making a turn AND the DRIVER cannot complete it without stopping because the way is not clear or there is a stop sign or red light, the DRIVER MUST come to a complete stop and not let the vehicle roll forward or backward.
- TURN-GEN-12: WHEN stopped past the STOP LINE while waiting to turn, the DRIVER MUST NOT back up.
- TURN-GEN-13: WHEN stopped behind another vehicle at an intersection while waiting to turn, the DRIVER MUST leave enough space to pull out and pass the vehicle ahead without having to back up.
- TURN-GEN-15: WHEN stopped before making a turn at an intersection AND waiting for a green light or for the way to be clear, the DRIVER MUST keep checking traffic all around.
- TURN-GEN-16: WHEN just before entering an intersection to turn, the DRIVER MUST look left, ahead and right, including any sidewalks and paths or trails, to check that the way is clear.
- TURN-GEN-17: WHEN another vehicle could overtake the DRIVER while turning, the DRIVER MUST check the BLIND SPOT before starting to turn.
- TURN-GEN-18: WHEN turning left or right at an intersection, the DRIVER MUST NOT make the turn in a way that forces another vehicle or PEDESTRIAN that has the RIGHT-OF-WAY to take action to avoid the DRIVER's vehicle.
- TURN-GEN-19: WHEN the DRIVER is waiting to make a turn AND it becomes safe to start the turn, the DRIVER MUST start the turn within four to five seconds after it becomes safe.
- TURN-GEN-20: WHEN making a left or right turn, the DRIVER MUST turn at a steady speed slow enough to keep full control of the vehicle without slowing down other traffic, increasing speed gradually as the turn is completed.
- TURN-GEN-22: WHEN returning to normal traffic speed after a turn, the DRIVER MUST check the mirrors to become aware of the traffic situation on the new road.
- TURN-GEN-23: WHEN returning to normal traffic speed after a turn, the DRIVER MUST accelerate smoothly to blend with the surrounding traffic, moderately in light traffic.
- TURN-GEN-24: WHEN in an intersection preparing to make a turn AND an EMERGENCY VEHICLE is approaching, the DRIVER SHOULD abandon the turn, clear the intersection by proceeding straight when safe to do so, then pull to the right and stop.
- TURN-GEN-25: WHEN approaching a turn or the stopping point for a THREE-POINT TURN AND vehicles are waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point, the DRIVER MUST wait until past those entrances before signalling.
- TURN-RT-03: WHEN about to start a right turn, the DRIVER MUST look ahead, left, right and left again.
- TURN-RT-08: WHEN a right turn at a corner or driveway requires entering or crossing a BIKE LANE, the DRIVER MUST take extra care, enter the BIKE LANE only after ensuring it can be done safely, and then make the turn.
- TURN-RT-11: WHEN waiting to turn right AND there is a risk of being pushed into PEDESTRIANS crossing the intersection, the DRIVER MUST keep the front wheels straight.
- TURN-RT-12: WHEN waiting to turn right at a large intersection with curved sidewalks, the DRIVER MUST angle the vehicle to follow the curb so that no other vehicle can fit between it and the curb.
- TURN-RT-14: WHEN completing a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons, the DRIVER MUST move directly to the next available lane.
- TURN-LT-02: WHEN preparing to turn left, the DRIVER MUST move into the far left lane in the DRIVER's direction, or the lane that signs or pavement markings indicate, once the way is clear, and look ahead, behind, left, right and left again and check the BLIND SPOTS.
- TURN-LT-04: WHEN turning left at an intersection AND bicycles are oncoming, the DRIVER MUST stop and wait for the oncoming bicycles to pass before turning.
- TURN-LT-06: WHEN two vehicles coming from opposite directions meet in an intersection waiting to turn left, the DRIVER of either vehicle SHOULD turn to the left of the other vehicle after yielding the RIGHT-OF-WAY to PEDESTRIANS and oncoming traffic.
- TURN-LT-07: WHEN making a left turn at an intersection behind a motorcycle, bicycle, limited-speed motorcycle or moped, the DRIVER MUST NOT pull up beside it to make the turn at the same time.
- TURN-LT-08: WHEN the DRIVER has turned left behind a motorcycle, bicycle, limited-speed motorcycle or moped (the smaller vehicle) and is still behind it, the DRIVER MUST NOT pass the smaller vehicle, UNLESS the smaller vehicle has moved right.
- TURN-LT-09: WHEN turning left in front of an oncoming motorcycle with its turn signal on, the DRIVER MUST make sure the motorcyclist is actually turning before turning.
- TURN-LT-14: WHEN having turned left onto a multi-lane road, the DRIVER MUST return to normal traffic speed and move into the curb lane when it is safe to do so.
- TURN-LT-17: WHEN a LARGE VEHICLE in front is making a left turn where there are two left-turning lanes, the DRIVER MUST stay well back until the LARGE VEHICLE has cleared the left turn and not drive up into the left one of the two left-turning lanes.
- TURN-LT-18: WHEN turning left where a left-turn lane is available, the CYCLIST MAY make the left turn from the left-turn lane.
- TURN-LTL-02: WHEN intending to turn left using a TWO-WAY LEFT-TURN LANE, the DRIVER MUST signal and move into the TWO-WAY LEFT-TURN LANE shortly before the turn and slow down.
- TURN-LTL-03: WHEN using a TWO-WAY LEFT-TURN LANE to turn left, the DRIVER MUST carefully move forward to a spot opposite the road or driveway where the DRIVER wants to turn.
- TURN-LTL-04: WHEN waiting in a TWO-WAY LEFT-TURN LANE to turn left, the DRIVER MUST NOT turn left out of the TWO-WAY LEFT-TURN LANE, UNLESS the DRIVER is sure the way is clear.
- TURN-SIG-05: WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow, the DRIVER MUST NOT start a left turn.
- TURN-SIG-06: WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow, the DRIVER turning left MUST stop, UNLESS the DRIVER cannot stop safely.
- TURN-SIG-10: WHEN at a FULLY PROTECTED LEFT TURN AND the green light has appeared for traffic going straight ahead or turning right, the DRIVER MUST NOT begin turning left.
- TURN-SIG-11: WHEN turning left at a FULLY PROTECTED LEFT TURN AND the left-turn light turns yellow while the DRIVER is in the intersection, the DRIVER MUST complete the turn with caution.
- TURN-SIG-12: WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow AND the DRIVER cannot stop safely, the DRIVER turning left MUST complete the turn with caution.
- TURN-RBT-04: WHEN exiting a multi-lane roundabout, the DRIVER MUST stay to the left if the DRIVER entered from the left lane, or stay to the right if the DRIVER entered from the right lane, and watch for vehicles on the right that continue to circulate when exiting from the left lane.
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

## Out of scope (5)

- C3 (TURN-GEN-03): WHEN giving a required turn signal, the DRIVER MAY give the signal by hand and arm or by a mechanical or electrical signalling device that complies with the applicable requirements. — about hand-and-arm versus device signalling methods
- C4 (TURN-GEN-04): WHEN signalling a left turn by hand and arm, the DRIVER MUST extend the left hand and arm horizontally beyond the left side of the vehicle. — hand-and-arm signal, a human-only action
- C5 (TURN-GEN-05): WHEN signalling a right turn by hand and arm, the DRIVER MUST extend the left hand and arm upward beyond the left side of the vehicle, UNLESS the DRIVER is riding a bicycle and extends the right hand and arm horizontally beyond the right side of the bicycle. — hand-and-arm signal, a human-only action
- C52 (TURN-RND-02): WHEN entering a ROUNDABOUT to turn right or left or make a U-TURN, the DRIVER MUST yield to traffic already circulating in the ROUNDABOUT and enter only when there is a safe gap. — entering a roundabout is out of scope per scope notes
- C53 (TURN-RND-03): WHEN circulating in a multilane ROUNDABOUT to turn right or left or make a U-TURN, the DRIVER MUST NOT change lanes within the ROUNDABOUT. — circulating in a roundabout is out of scope per scope notes

## Extra (no gold equivalent) (13)

- C18 (TURN-MARK-04): WHEN turning into a roadway designated and signed for one-way traffic, the DRIVER MUST NOT enter against the designated direction of travel.
- C25 (TURN-SIG-07): WHEN facing a circular red indication AND no applicable green arrow authorizes the intended turn AND the intended turn is not a permitted turn on red, the DRIVER MUST NOT enter the INTERSECTION to make the turn while the red indication remains applicable.
- C26 (TURN-SIG-08): WHEN approaching to turn AND the applicable signal shows a steady circular amber indication, the DRIVER MUST stop at the required stopping place, UNLESS the stop cannot be made in safety.
- C27 (TURN-SIG-09): WHEN approaching to turn AND the applicable signal shows a steady circular amber indication AND the required stop cannot be made in safety, the DRIVER MUST proceed with caution.
- C28 (TURN-SIG-10): WHEN approaching to turn AND the applicable intersection signal is flashing red, the DRIVER MUST stop at the required stopping place and yield before proceeding as at a stop sign.
- C29 (TURN-SIG-11): WHEN approaching to turn AND the applicable intersection signal is flashing amber, the DRIVER MUST proceed with caution.
- C34 (TURN-YLD-04): WHEN approaching an INTERSECTION to turn AND facing an applicable yield sign, the DRIVER MUST slow to a speed reasonable for the conditions or stop if necessary and yield to traffic in the INTERSECTION and to traffic approaching on another HIGHWAY so closely that proceeding would constitute an immediate hazard, UNLESS a police officer directs otherwise.
- C35 (TURN-YLD-05): WHEN approaching an uncontrolled INTERSECTION to turn AND a vehicle approaches from the right at approximately the same time, the DRIVER MUST yield to the vehicle approaching from the right.
- C36 (TURN-YLD-06): WHEN preparing to turn at an all-way stop AND another vehicle stopped first or a vehicle to the right stopped at the same time, the DRIVER MUST let the vehicle that stopped first or the simultaneous vehicle to the right proceed first.
- C37 (TURN-YLD-07): WHEN stopped before an INTERSECTION to turn AND an emergency vehicle approaches with its lights or siren activated, the DRIVER MUST NOT enter the INTERSECTION to make the turn before the emergency vehicle has passed.
- C42 (TURN-USER-05): WHEN the intended turn crosses a PEDESTRIAN CROSSOVER AND a pedestrian is crossing within it, the DRIVER MUST stop before entering the PEDESTRIAN CROSSOVER and wait until all crossing pedestrians have cleared the roadway.
- C43 (TURN-USER-06): WHEN the intended turn approaches a school crossing where a school crossing guard is displaying a stop sign, the DRIVER MUST stop before reaching the crossing and remain stopped until the guard and all people crossing have cleared the roadway and it is safe to proceed.
- C50 (TURN-UTRN-06): WHEN attempting a U-TURN on a divided HIGHWAY, the DRIVER MUST NOT drive across or within the dividing space, barrier or section, UNLESS using a crossover or INTERSECTION established by the road authority and open to the vehicle.

## Covered gold rules (37)

- TURN-GEN-02 ← C2, C6
- TURN-GEN-03 ← C1
- TURN-GEN-05 ← C6
- TURN-GEN-14 ← C22, C33
- TURN-GEN-26 ← C32, C41
- TURN-RT-01 ← C7, C8
- TURN-RT-02 ← C7
- TURN-RT-04 ← C38
- TURN-RT-06 ← C40
- TURN-RT-07 ← C8
- TURN-RT-09 ← C23
- TURN-RT-10 ← C22, C23
- TURN-RT-13 ← C44
- TURN-LT-01 ← C9, C10, C11, C12
- TURN-LT-03 ← C31, C40
- TURN-LT-05 ← C14
- TURN-LT-11 ← C9, C12
- TURN-LT-13 ← C10, C12
- TURN-LT-15 ← C24
- TURN-LT-16 ← C22, C24
- TURN-LTL-05 ← C17
- TURN-SIG-01 ← C19
- TURN-SIG-02 ← C19
- TURN-SIG-03 ← C21, C20
- TURN-SIG-04 ← C20
- TURN-SIG-07 ← C19
- TURN-SIG-08 ← C30
- TURN-SIG-09 ← C20
- TURN-SIGN-01 ← C15
- TURN-SIGN-02 ← C15
- TURN-SIGN-03 ← C15
- TURN-SIGN-04 ← C16
- TURN-RBT-01 ← C51
- TURN-RBT-02 ← C51
- TURN-RBT-03 ← C54
- TURN-USER-01 ← C40
- TURN-UT-03 ← C15

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| HIGHWAY | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| U-TURN | U-TURN |
| SHARED LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
