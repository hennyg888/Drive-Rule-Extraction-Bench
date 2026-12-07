# Semantic match: mto_turning_no-images_2026_12_04

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/mto_turning_no-images_2026_12_04.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | mto · turning · no-images |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-042006-eval-match-all-mto-turning` |
| Gold rules | 36 covered, 9 partial, 53 missing |
| Extracted rules (57) | 42 match, 0 conflict, 1 duplicate, 13 out of scope, 1 extra |

## Partial gold rules (9)

- **TURN-GEN-01** (action; faithfulness): C3 says "look from side to side and check blind spots"; gold also requires "check the mirrors".
  - gold: WHEN about to turn a corner or turn around, the DRIVER MUST check the mirrors and over the shoulder to make sure the way is clear and there is enough space to complete the move safely.
  - C3 (TURN-GEN-03): WHEN preparing to turn a corner, the DRIVER MUST signal the turn, look from side to side and check blind spots to make sure the way is clear.
- **TURN-GEN-02** (action; faithfulness): C1 says only "signal well before the turn"; gold adds "make sure other DRIVERS can see the signal".
  - gold: WHEN intending to turn, the DRIVER MUST give the correct signal well before the turn and make sure other DRIVERS can see the signal.
  - C1 (TURN-GEN-01): WHEN preparing to turn a corner, the DRIVER MUST signal well before the turn.
- **TURN-GEN-21** (exception; conditions and exceptions): C10 has no exception; gold adds "UNLESS the turn is a right turn AND the right-hand lane... is blocked".
  - gold: WHEN making a turn, the DRIVER MUST turn into the lane on the intersecting road that corresponds to the lane turned from, without going over any lane markings or curbs, UNLESS the turn is a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons.
  - C10 (TURN-GEN-10): WHEN completing a turn, the DRIVER MUST turn into the CORRESPONDING LANE without going over any lane markings or curbs.
- **TURN-RT-02** (exception; conditions and exceptions): C2/C12 say "move into the far right lane" with no exception; gold adds "UNLESS signs or pavement markings indicate otherwise".
  - gold: WHEN preparing to turn right, the DRIVER MUST move into the far right lane when the way is clear, or keep as far to the right of the road as possible if the right-hand lane is not marked, UNLESS signs or pavement markings indicate otherwise.
  - C2 (TURN-GEN-02): WHEN preparing to turn a corner AND the way is clear, the DRIVER MUST move into the far right lane for a right turn or the far left lane in their direction for a left turn.
  - C12 (TURN-RIGHT-02): WHEN making a right turn, the DRIVER MUST signal well before the turn, move into the right-hand lane when the way is clear, look ahead, left, right and left again before starting to turn, and check the right rear blind spot.
- **TURN-LT-06** (strength; strength): C19 says "MUST turn to the left of the other vehicle"; gold says "SHOULD turn to the left".
  - gold: WHEN two vehicles coming from opposite directions meet in an intersection waiting to turn left, the DRIVER of either vehicle SHOULD turn to the left of the other vehicle after yielding the RIGHT-OF-WAY to PEDESTRIANS and oncoming traffic.
  - C19 (TURN-LEFT-04): WHEN two vehicles coming from opposite directions meet in an intersection waiting to turn left, the DRIVER MUST turn to the left of the other vehicle after yielding the right-of-way to pedestrians and oncoming traffic.
- **TURN-LTL-05** (condition; conditions and exceptions): C23 forbids only "use the lane for passing"; gold forbids use "for anything other than left turns".
  - gold: WHEN on a road with a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use that lane for anything other than left turns.
  - C23 (TURN-LEFT-08): WHEN in a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use the lane for passing.
- **TURN-UT-06** (action; faithfulness): C45 says "signal for a right turn, pull over... and stop"; gold also requires "check the mirror and over the shoulder".
  - gold: WHEN starting a U-TURN, the DRIVER MUST signal for a right turn, check the mirror and over the shoulder, pull over to the right side of the road and stop.
  - C45 (TURN-U-04): WHEN making a U-TURN, the DRIVER MUST signal for a right turn, pull over to the right side of the road and stop, then signal a left turn and turn quickly and sharply into the opposite lane when traffic is clear in both directions.
- **TURN-UT-09** (action; faithfulness): C47 says only "start from the far right side"; gold requires "parallel to the curb and not more than 30 centimetres away".
  - gold: WHEN about to make a THREE-POINT TURN, the DRIVER MUST stop at the far right side of the road, parallel to the curb and not more than 30 centimetres away, or as far as possible off the travelled part of the road if there is no curb, without blocking an entrance or other traffic.
  - C47 (TURN-U-06): WHEN making a THREE-POINT TURN, the DRIVER MUST start from the far right side of the road, signal left, move forward turning sharply left to the far side and stop, reverse turning sharply right while checking the way is clear, and then drive forward.
- **TURN-UT-10** (action; faithfulness): C47 omits "signal right" before reversing that gold requires in the three-point turn procedure.
  - gold: WHEN making a THREE-POINT TURN, the DRIVER MUST signal left and, when the way is clear in both directions, move forward slowly and smoothly turning the wheel sharply left to the far side of the road and stop; shift into reverse, signal right, check the way is still clear and back up slowly turning the wheel sharply right to the other side and stop; then shift to forward gear, check traffic and drive forward when the way is clear.
  - C47 (TURN-U-06): WHEN making a THREE-POINT TURN, the DRIVER MUST start from the far right side of the road, signal left, move forward turning sharply left to the far side and stop, reverse turning sharply right while checking the way is clear, and then drive forward.

## Conflicting extracted rules (0)


## Missing gold rules (53)

- TURN-GEN-04: WHEN turning left or right at any intersection, the DRIVER MUST yield the RIGHT-OF-WAY.
- TURN-GEN-07: WHEN approaching an intersection to make a turn or approaching the stopping point for a THREE-POINT TURN, the DRIVER MUST look all around and check the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes or, if necessary, before pulling over to the right side of the road to stop.
- TURN-GEN-08: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST turn on the signal before slowing down for the turn, UNLESS there are vehicles waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point.
- TURN-GEN-09: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST steadily reduce speed.
- TURN-GEN-10: WHEN slowing down for a turn behind another vehicle, the DRIVER MUST keep at least a two- to three-second distance behind the vehicle in front.
- TURN-GEN-11: WHEN making a turn AND the DRIVER cannot complete it without stopping because the way is not clear or there is a stop sign or red light, the DRIVER MUST come to a complete stop and not let the vehicle roll forward or backward.
- TURN-GEN-12: WHEN stopped past the STOP LINE while waiting to turn, the DRIVER MUST NOT back up.
- TURN-GEN-13: WHEN stopped behind another vehicle at an intersection while waiting to turn, the DRIVER MUST leave enough space to pull out and pass the vehicle ahead without having to back up.
- TURN-GEN-14: WHEN the DRIVER's vehicle is the first vehicle approaching an intersection with a red light or stop sign AND the DRIVER intends to turn at the intersection, the DRIVER MUST stop behind the STOP LINE, or at the CROSSWALK if there is no STOP LINE, or at the edge of the sidewalk if there is no CROSSWALK, or at the edge of the intersection if there is no sidewalk.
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
- TURN-GEN-26: WHEN entering a road from a private road or driveway, the DRIVER MUST yield to vehicles on the road and PEDESTRIANS on the sidewalk.
- TURN-RT-06: WHEN turning right at an intersection AND PEDESTRIANS are in or approaching the DRIVER's path, the DRIVER MUST wait for them to cross.
- TURN-RT-07: WHEN completing a right turn AND it is safe, the DRIVER MUST turn into the right-hand lane of the road being entered, UNLESS that lane is blocked by parked vehicles or cannot be used for other reasons OR signs or pavement markings indicate otherwise.
- TURN-RT-11: WHEN waiting to turn right AND there is a risk of being pushed into PEDESTRIANS crossing the intersection, the DRIVER MUST keep the front wheels straight.
- TURN-RT-12: WHEN waiting to turn right at a large intersection with curved sidewalks, the DRIVER MUST angle the vehicle to follow the curb so that no other vehicle can fit between it and the curb.
- TURN-RT-13: WHEN a LARGE VEHICLE in front is making a right turn, the DRIVER MUST stay well back until the LARGE VEHICLE has completely cleared the lane and not move up into the space that opens up in the right lane.
- TURN-RT-14: WHEN completing a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons, the DRIVER MUST move directly to the next available lane.
- TURN-LT-03: WHEN turning left at an intersection, the DRIVER MUST wait for approaching traffic to pass or turn and for PEDESTRIANS in or approaching the DRIVER's path to cross.
- TURN-LT-08: WHEN the DRIVER has turned left behind a motorcycle, bicycle, limited-speed motorcycle or moped (the smaller vehicle) and is still behind it, the DRIVER MUST NOT pass the smaller vehicle, UNLESS the smaller vehicle has moved right.
- TURN-LT-09: WHEN turning left in front of an oncoming motorcycle with its turn signal on, the DRIVER MUST make sure the motorcyclist is actually turning before turning.
- TURN-LT-10: WHEN turning left from a two-way road onto a two-way road, the DRIVER MUST turn from the lane closest to the centre line to the lane just right of the centre line, following a smooth arc, then move into the right curb lane when possible.
- TURN-LT-11: WHEN turning left from a two-way road onto a one-way road, the DRIVER MUST turn from the lane closest to the centre line to the left curb lane.
- TURN-LT-12: WHEN turning left from a one-way road onto a two-way road, the DRIVER MUST turn from the left curb lane to the lane just right of the centre line, then move into the right curb lane when possible.
- TURN-LT-13: WHEN turning left from a one-way road onto a one-way road, the DRIVER MUST turn from the left curb lane to the left curb lane.
- TURN-LT-14: WHEN having turned left onto a multi-lane road, the DRIVER MUST return to normal traffic speed and move into the curb lane when it is safe to do so.
- TURN-LT-17: WHEN a LARGE VEHICLE in front is making a left turn where there are two left-turning lanes, the DRIVER MUST stay well back until the LARGE VEHICLE has cleared the left turn and not drive up into the left one of the two left-turning lanes.
- TURN-LT-18: WHEN turning left where a left-turn lane is available, the CYCLIST MAY make the left turn from the left-turn lane.
- TURN-SIG-02: WHEN turning left or right on a green light, the DRIVER MUST yield the RIGHT-OF-WAY to PEDESTRIANS crossing the intersection.
- TURN-SIG-06: WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow, the DRIVER turning left MUST stop, UNLESS the DRIVER cannot stop safely.
- TURN-SIG-07: WHEN the light is green after the left-turn arrow phase AND the way is clear of traffic and PEDESTRIANS, the DRIVER MAY turn left.
- TURN-SIG-08: WHEN the light turns red while the DRIVER is in the intersection making a left turn, the DRIVER MUST complete the turn when it is safe.
- TURN-SIG-11: WHEN turning left at a FULLY PROTECTED LEFT TURN AND the left-turn light turns yellow while the DRIVER is in the intersection, the DRIVER MUST complete the turn with caution.
- TURN-SIG-12: WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow AND the DRIVER cannot stop safely, the DRIVER turning left MUST complete the turn with caution.
- TURN-SIGN-01: WHEN at an intersection with a no-left-turn sign, the DRIVER MUST NOT turn left at the intersection.
- TURN-SIGN-02: WHEN a no-left-turn sign shows times or days AND the current time and day are within those shown, the DRIVER MUST NOT turn left.
- TURN-SIGN-03: WHEN facing a red light at an intersection with a no-right-turn-on-red sign, the DRIVER MUST NOT turn right.
- TURN-SIGN-04: WHEN lane-use arrow signs are shown above the road or on the pavement before an intersection OR a white arrow is painted on the DRIVER's lane, the DRIVER MUST travel in the direction shown for the DRIVER's lane.
- TURN-USER-01: WHEN turning at an intersection across a CROSSWALK, the DRIVER MUST watch for PEDESTRIANS crossing.
- TURN-UT-01: WHEN needing to turn around to go in the opposite direction, the DRIVER SHOULD drive around the block, UNLESS driving around the block is not possible.
- TURN-UT-03: WHEN a sign prohibits U-TURNS, the DRIVER MUST NOT make a U-TURN.
- TURN-UT-11: WHEN making a THREE-POINT TURN, the DRIVER MUST use the whole road, reverse only once, and not reverse over the edge or shoulder of the road or into the curb.
- TURN-UT-12: WHEN making a THREE-POINT TURN, the DRIVER MUST check the mirrors and BLIND SPOT just before starting, wait until the way is clear or traffic has stopped to let the DRIVER turn, and check traffic in both directions each time the vehicle stops.
- TURN-TOW-01: WHEN making a right turn, the DRIVER towing a trailer MUST check traffic, look in the right mirror, signal and slow down, and for a sharp turn move ahead until the front wheels are well ahead of the curb before turning right.
- TURN-TOW-02: WHEN making a left turn at an intersection, the DRIVER towing a trailer MUST check traffic, signal, proceed slowly and swing wide by driving well into the intersection before turning.

## Duplicates (1)

- C7 (TURN-GEN-07): WHEN executing a turn, the DRIVER SHOULD NOT brake and steer at the same time. — repeats C5's finish braking before steering at weaker strength

## Out of scope (13)

- C6 (TURN-GEN-06): WHEN making a sharp turn, the DRIVER SHOULD turn the steering wheel with one hand and cross the other hand over it. — hand-over-hand steering technique is a human hand position
- C8 (TURN-GEN-08): WHEN executing a turn, the DRIVER MUST use both hands to turn the steering wheel throughout the turn, UNLESS the DRIVER has a disability that prevents using both hands. — hand positions on the steering wheel
- C9 (TURN-GEN-09): WHEN executing a turn, the DRIVER of a vehicle with manual transmission MUST NOT shift gears during the turn. — manual gear shifting
- C28 (TURN-ROUND-03): WHEN approaching the yield line at the entrance of a ROUNDABOUT, the DRIVER MUST slow down, watch for pedestrians, and stay in their lane. — entering a roundabout is out of scope per scope notes
- C29 (TURN-ROUND-04): WHEN entering a ROUNDABOUT, the DRIVER MUST do visual checks of all vehicles already in the roundabout and those waiting to enter. — entering a roundabout is out of scope per scope notes
- C30 (TURN-ROUND-05): WHEN preparing to enter a ROUNDABOUT, the DRIVER MUST pay special attention to vehicles to their left and adjust speed or stop at the yield sign if necessary. — entering a roundabout is out of scope per scope notes
- C31 (TURN-ROUND-06): WHEN entering a ROUNDABOUT, the DRIVER MUST enter when there is an adequate gap in the circulating traffic flow and not enter directly beside another vehicle. — entering a roundabout is out of scope per scope notes
- C32 (TURN-ROUND-07): WHEN in a ROUNDABOUT, the DRIVER MUST keep to the right of the central island and travel in a counter-clockwise direction. — circulating in a roundabout is out of scope per scope notes
- C33 (TURN-ROUND-08): WHEN in a ROUNDABOUT, the DRIVER MUST NOT stop, UNLESS to avoid a collision. — circulating in a roundabout is out of scope per scope notes
- C34 (TURN-ROUND-09): WHEN in a ROUNDABOUT, the DRIVER MUST NOT change lanes. — circulating in a roundabout is out of scope per scope notes
- C39 (TURN-ROUND-14): WHEN sharing a ROUNDABOUT with large vehicles, the DRIVER SHOULD allow extra room alongside large vehicles. — circulating with large vehicles in a roundabout is out of scope
- C40 (TURN-ROUND-15): WHEN in a ROUNDABOUT when an emergency vehicle approaches, the DRIVER MUST exit at their intended exit and proceed beyond the traffic island before pulling over. — pulling over for an emergency vehicle in a roundabout is out of scope
- C41 (TURN-ROUND-16): WHEN sharing a ROUNDABOUT with a large vehicle, the DRIVER SHOULD give large vehicles plenty of room to manoeuvre, as they may use the full width of the roadway including the apron. — circulating with large vehicles in a roundabout is out of scope

## Extra (no gold equivalent) (1)

- C49 (TURN-LIGHT-02): WHEN facing a yellow light, the DRIVER MUST stop if they can do so safely, otherwise go with caution.

## Covered gold rules (36)

- TURN-GEN-03 ← C3
- TURN-GEN-05 ← C4
- TURN-GEN-06 ← C5
- TURN-RT-01 ← C11
- TURN-RT-03 ← C12
- TURN-RT-04 ← C55, C12
- TURN-RT-05 ← C13
- TURN-RT-08 ← C57
- TURN-RT-09 ← C14
- TURN-RT-10 ← C14, C15
- TURN-LT-01 ← C16
- TURN-LT-02 ← C17
- TURN-LT-04 ← C56
- TURN-LT-05 ← C18
- TURN-LT-07 ← C20
- TURN-LT-15 ← C24
- TURN-LT-16 ← C24, C25
- TURN-LTL-01 ← C21
- TURN-LTL-02 ← C22
- TURN-LTL-03 ← C22
- TURN-LTL-04 ← C22
- TURN-SIG-01 ← C48
- TURN-SIG-03 ← C50
- TURN-SIG-04 ← C51
- TURN-SIG-05 ← C52
- TURN-SIG-09 ← C53
- TURN-SIG-10 ← C54
- TURN-RBT-01 ← C27, C26
- TURN-RBT-02 ← C26
- TURN-RBT-03 ← C37, C35
- TURN-RBT-04 ← C36, C38
- TURN-UT-02 ← C42
- TURN-UT-04 ← C43
- TURN-UT-05 ← C44
- TURN-UT-07 ← C45
- TURN-UT-08 ← C46

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CORRESPONDING LANE | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
| U-TURN | U-TURN |
| THREE-POINT TURN | THREE-POINT TURN |
| Slowing down | (no gold equivalent) |
