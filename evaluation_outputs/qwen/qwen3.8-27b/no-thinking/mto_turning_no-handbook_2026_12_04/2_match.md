# Semantic match: mto_turning_no-handbook_2026_12_04

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/mto_turning_no-handbook_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | mto · turning · no-handbook |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-042006-eval-match-all-mto-turning` |
| Gold rules | 7 covered, 9 partial, 82 missing |
| Extracted rules (17) | 12 match, 0 conflict, 0 duplicate, 0 out of scope, 5 extra |

## Partial gold rules (9)

- **TURN-GEN-02** (action; faithfulness): C2 says "signal... for at least the last 30 metres" but omits gold's "make sure other DRIVERS can see the signal".
  - gold: WHEN intending to turn, the DRIVER MUST give the correct signal well before the turn and make sure other DRIVERS can see the signal.
  - C2 (TURN-GEN-02): WHEN before making a turn, the DRIVER MUST signal the intention to turn using the appropriate turn signal for at least the last 30 metres of travel or longer if necessary.
- **TURN-RT-01** (condition; conditions and exceptions): C6 limits to "without a TURN LANE" and adds "UNLESS traffic conditions prevent"; gold applies to any right turn, excepting only signs or markings.
  - gold: WHEN making a right turn, the DRIVER MUST begin and end the turn close to the right side of the road, UNLESS signs or pavement markings indicate otherwise.
  - C6 (TURN-RIGHT-01): WHEN making a right turn at an INTERSECTION without a TURN LANE, the DRIVER MUST approach the INTERSECTION in the rightmost lane available for traffic moving in the direction of travel UNLESS traffic conditions prevent safe positioning.
  - C7 (TURN-RIGHT-02): WHEN completing a right turn, the DRIVER MUST enter the rightmost lane available for traffic moving in the same direction as the turn, unless otherwise directed by road markings or signs.
- **TURN-RT-02** (condition; conditions and exceptions): C6 applies only "without a TURN LANE"; gold applies whenever "preparing to turn right".
  - gold: WHEN preparing to turn right, the DRIVER MUST move into the far right lane when the way is clear, or keep as far to the right of the road as possible if the right-hand lane is not marked, UNLESS signs or pavement markings indicate otherwise.
  - C6 (TURN-RIGHT-01): WHEN making a right turn at an INTERSECTION without a TURN LANE, the DRIVER MUST approach the INTERSECTION in the rightmost lane available for traffic moving in the direction of travel UNLESS traffic conditions prevent safe positioning.
- **TURN-RT-07** (exception; conditions and exceptions): C7 lacks gold's exception "UNLESS that lane is blocked by parked vehicles or cannot be used".
  - gold: WHEN completing a right turn AND it is safe, the DRIVER MUST turn into the right-hand lane of the road being entered, UNLESS that lane is blocked by parked vehicles or cannot be used for other reasons OR signs or pavement markings indicate otherwise.
  - C7 (TURN-RIGHT-02): WHEN completing a right turn, the DRIVER MUST enter the rightmost lane available for traffic moving in the same direction as the turn, unless otherwise directed by road markings or signs.
- **TURN-RT-10** (action; faithfulness): C8 requires "complete stop and yielding" but omits gold's "signal the turn".
  - gold: WHEN turning right while facing a red light, the DRIVER MUST come to a complete stop first and wait until the way is clear, signal the turn, and yield to PEDESTRIANS and others using the road.
  - C8 (TURN-RIGHT-03): WHEN at an INTERSECTION with a solid red TRAFFIC SIGNAL AND no sign prohibiting the turn, the DRIVER MAY ONLY make a right turn after coming to a complete stop and yielding to all pedestrians and other traffic UNLESS a sign prohibits the turn.
- **TURN-LT-01** (condition; conditions and exceptions): C3 limits to "without a TURN LANE" and adds "UNLESS traffic conditions prevent"; gold applies to any left turn.
  - gold: WHEN making a left turn, the DRIVER MUST begin and end the turn in the far left lane in the DRIVER's direction, UNLESS signs or pavement markings indicate otherwise.
  - C3 (TURN-LEFT-01): WHEN making a left turn at an INTERSECTION without a TURN LANE, the DRIVER MUST approach the INTERSECTION in the leftmost lane available for traffic moving in the direction of travel UNLESS traffic conditions prevent safe positioning.
  - C4 (TURN-LEFT-02): WHEN completing a left turn, the DRIVER MUST enter the leftmost lane available for traffic moving in the same direction as the turn, unless otherwise directed by road markings or signs.
- **TURN-LT-15** (condition; conditions and exceptions): C5 allows a left "into a one-way street" from any road; gold requires turning "from a one-way road onto a one-way road".
  - gold: WHEN facing a red light AND turning from a one-way road onto a one-way road AND having come to a complete stop AND the way is clear, the DRIVER MAY turn left.
  - C5 (TURN-LEFT-03): WHEN at an INTERSECTION with a solid red TRAFFIC SIGNAL AND no sign prohibiting the turn, the DRIVER MAY ONLY make a left turn into a one-way street after coming to a complete stop UNLESS a sign prohibits the turn.
- **TURN-SIG-05** (strength; strength): C10 says "SHOULD NOT enter the INTERSECTION to make the turn"; gold says "MUST NOT start a left turn".
  - gold: WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow, the DRIVER MUST NOT start a left turn.
  - C10 (TURN-SIG-02): WHEN the TRAFFIC SIGNAL displays a yellow arrow AND the vehicle has not yet entered the INTERSECTION, the DRIVER SHOULD NOT enter the INTERSECTION to make the turn UNLESS it is unsafe to stop.
- **TURN-SIG-06** (strength; strength): C10 says "SHOULD NOT enter... UNLESS it is unsafe to stop"; gold says "MUST stop, UNLESS the DRIVER cannot stop safely".
  - gold: WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow, the DRIVER turning left MUST stop, UNLESS the DRIVER cannot stop safely.
  - C10 (TURN-SIG-02): WHEN the TRAFFIC SIGNAL displays a yellow arrow AND the vehicle has not yet entered the INTERSECTION, the DRIVER SHOULD NOT enter the INTERSECTION to make the turn UNLESS it is unsafe to stop.

## Conflicting extracted rules (0)


## Missing gold rules (82)

- TURN-GEN-01: WHEN about to turn a corner or turn around, the DRIVER MUST check the mirrors and over the shoulder to make sure the way is clear and there is enough space to complete the move safely.
- TURN-GEN-03: WHEN having signalled a turn, the DRIVER MUST make sure the way is clear before turning.
- TURN-GEN-05: WHEN about to turn, the DRIVER MUST slow down before entering the turn.
- TURN-GEN-06: WHEN about to turn, the DRIVER MUST finish braking before turning the steering wheel.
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
- TURN-GEN-21: WHEN making a turn, the DRIVER MUST turn into the lane on the intersecting road that corresponds to the lane turned from, without going over any lane markings or curbs, UNLESS the turn is a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons.
- TURN-GEN-22: WHEN returning to normal traffic speed after a turn, the DRIVER MUST check the mirrors to become aware of the traffic situation on the new road.
- TURN-GEN-23: WHEN returning to normal traffic speed after a turn, the DRIVER MUST accelerate smoothly to blend with the surrounding traffic, moderately in light traffic.
- TURN-GEN-24: WHEN in an intersection preparing to make a turn AND an EMERGENCY VEHICLE is approaching, the DRIVER SHOULD abandon the turn, clear the intersection by proceeding straight when safe to do so, then pull to the right and stop.
- TURN-GEN-25: WHEN approaching a turn or the stopping point for a THREE-POINT TURN AND vehicles are waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point, the DRIVER MUST wait until past those entrances before signalling.
- TURN-GEN-26: WHEN entering a road from a private road or driveway, the DRIVER MUST yield to vehicles on the road and PEDESTRIANS on the sidewalk.
- TURN-RT-03: WHEN about to start a right turn, the DRIVER MUST look ahead, left, right and left again.
- TURN-RT-04: WHEN turning right, the DRIVER MUST check the mirrors and the right rear BLIND SPOT for CYCLISTS and other smaller vehicles, including CYCLISTS approaching from behind in a BIKE LANE, on a sidewalk or on a trail, so as not to cut them off.
- TURN-RT-05: WHEN turning right at an intersection AND a CYCLIST, limited-speed motorcycle rider or moped rider is going through the intersection, the DRIVER MUST let that rider go through the intersection before turning.
- TURN-RT-06: WHEN turning right at an intersection AND PEDESTRIANS are in or approaching the DRIVER's path, the DRIVER MUST wait for them to cross.
- TURN-RT-08: WHEN a right turn at a corner or driveway requires entering or crossing a BIKE LANE, the DRIVER MUST take extra care, enter the BIKE LANE only after ensuring it can be done safely, and then make the turn.
- TURN-RT-11: WHEN waiting to turn right AND there is a risk of being pushed into PEDESTRIANS crossing the intersection, the DRIVER MUST keep the front wheels straight.
- TURN-RT-12: WHEN waiting to turn right at a large intersection with curved sidewalks, the DRIVER MUST angle the vehicle to follow the curb so that no other vehicle can fit between it and the curb.
- TURN-RT-13: WHEN a LARGE VEHICLE in front is making a right turn, the DRIVER MUST stay well back until the LARGE VEHICLE has completely cleared the lane and not move up into the space that opens up in the right lane.
- TURN-RT-14: WHEN completing a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons, the DRIVER MUST move directly to the next available lane.
- TURN-LT-02: WHEN preparing to turn left, the DRIVER MUST move into the far left lane in the DRIVER's direction, or the lane that signs or pavement markings indicate, once the way is clear, and look ahead, behind, left, right and left again and check the BLIND SPOTS.
- TURN-LT-03: WHEN turning left at an intersection, the DRIVER MUST wait for approaching traffic to pass or turn and for PEDESTRIANS in or approaching the DRIVER's path to cross.
- TURN-LT-04: WHEN turning left at an intersection AND bicycles are oncoming, the DRIVER MUST stop and wait for the oncoming bicycles to pass before turning.
- TURN-LT-05: WHEN stopped at an intersection waiting to turn left, the DRIVER MUST NOT turn the steering wheel to the left until the turn can be completed.
- TURN-LT-06: WHEN two vehicles coming from opposite directions meet in an intersection waiting to turn left, the DRIVER of either vehicle SHOULD turn to the left of the other vehicle after yielding the RIGHT-OF-WAY to PEDESTRIANS and oncoming traffic.
- TURN-LT-07: WHEN making a left turn at an intersection behind a motorcycle, bicycle, limited-speed motorcycle or moped, the DRIVER MUST NOT pull up beside it to make the turn at the same time.
- TURN-LT-08: WHEN the DRIVER has turned left behind a motorcycle, bicycle, limited-speed motorcycle or moped (the smaller vehicle) and is still behind it, the DRIVER MUST NOT pass the smaller vehicle, UNLESS the smaller vehicle has moved right.
- TURN-LT-09: WHEN turning left in front of an oncoming motorcycle with its turn signal on, the DRIVER MUST make sure the motorcyclist is actually turning before turning.
- TURN-LT-10: WHEN turning left from a two-way road onto a two-way road, the DRIVER MUST turn from the lane closest to the centre line to the lane just right of the centre line, following a smooth arc, then move into the right curb lane when possible.
- TURN-LT-11: WHEN turning left from a two-way road onto a one-way road, the DRIVER MUST turn from the lane closest to the centre line to the left curb lane.
- TURN-LT-12: WHEN turning left from a one-way road onto a two-way road, the DRIVER MUST turn from the left curb lane to the lane just right of the centre line, then move into the right curb lane when possible.
- TURN-LT-13: WHEN turning left from a one-way road onto a one-way road, the DRIVER MUST turn from the left curb lane to the left curb lane.
- TURN-LT-14: WHEN having turned left onto a multi-lane road, the DRIVER MUST return to normal traffic speed and move into the curb lane when it is safe to do so.
- TURN-LT-16: WHEN turning left on a red light from a one-way road onto a one-way road, the DRIVER MUST come to a complete stop first, wait until the way is clear, and yield to PEDESTRIANS and traffic.
- TURN-LT-17: WHEN a LARGE VEHICLE in front is making a left turn where there are two left-turning lanes, the DRIVER MUST stay well back until the LARGE VEHICLE has cleared the left turn and not drive up into the left one of the two left-turning lanes.
- TURN-LT-18: WHEN turning left where a left-turn lane is available, the CYCLIST MAY make the left turn from the left-turn lane.
- TURN-LTL-01: WHEN turning left at an intersection where left-turn lanes are marked on the pavement, the DRIVER MUST make the turn from the marked lane and keep that lane position while turning onto the other road.
- TURN-LTL-02: WHEN intending to turn left using a TWO-WAY LEFT-TURN LANE, the DRIVER MUST signal and move into the TWO-WAY LEFT-TURN LANE shortly before the turn and slow down.
- TURN-LTL-03: WHEN using a TWO-WAY LEFT-TURN LANE to turn left, the DRIVER MUST carefully move forward to a spot opposite the road or driveway where the DRIVER wants to turn.
- TURN-LTL-04: WHEN waiting in a TWO-WAY LEFT-TURN LANE to turn left, the DRIVER MUST NOT turn left out of the TWO-WAY LEFT-TURN LANE, UNLESS the DRIVER is sure the way is clear.
- TURN-LTL-05: WHEN on a road with a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use that lane for anything other than left turns.
- TURN-SIG-01: WHEN facing a green light AND having yielded to vehicles and PEDESTRIANS already in the intersection, the DRIVER MAY turn left or turn right.
- TURN-SIG-03: WHEN facing an ADVANCE GREEN LIGHT, the DRIVER MAY turn left, go straight ahead or turn right from the proper lane.
- TURN-SIG-07: WHEN the light is green after the left-turn arrow phase AND the way is clear of traffic and PEDESTRIANS, the DRIVER MAY turn left.
- TURN-SIG-08: WHEN the light turns red while the DRIVER is in the intersection making a left turn, the DRIVER MUST complete the turn when it is safe.
- TURN-SIG-10: WHEN at a FULLY PROTECTED LEFT TURN AND the green light has appeared for traffic going straight ahead or turning right, the DRIVER MUST NOT begin turning left.
- TURN-SIG-11: WHEN turning left at a FULLY PROTECTED LEFT TURN AND the left-turn light turns yellow while the DRIVER is in the intersection, the DRIVER MUST complete the turn with caution.
- TURN-SIG-12: WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow AND the DRIVER cannot stop safely, the DRIVER turning left MUST complete the turn with caution.
- TURN-SIGN-01: WHEN at an intersection with a no-left-turn sign, the DRIVER MUST NOT turn left at the intersection.
- TURN-SIGN-02: WHEN a no-left-turn sign shows times or days AND the current time and day are within those shown, the DRIVER MUST NOT turn left.
- TURN-RBT-01: WHEN approaching a multi-lane roundabout intending to turn left, the DRIVER MUST NOT enter the roundabout from the right lane.
- TURN-RBT-02: WHEN approaching a multi-lane roundabout intending to turn right, the DRIVER MUST use the right lane.
- TURN-RBT-03: WHEN in a roundabout AND the DRIVER has passed the exit before the one the DRIVER wants, the DRIVER MUST use the right-turn signal, and watch for PEDESTRIANS when exiting.
- TURN-RBT-04: WHEN exiting a multi-lane roundabout, the DRIVER MUST stay to the left if the DRIVER entered from the left lane, or stay to the right if the DRIVER entered from the right lane, and watch for vehicles on the right that continue to circulate when exiting from the left lane.
- TURN-USER-01: WHEN turning at an intersection across a CROSSWALK, the DRIVER MUST watch for PEDESTRIANS crossing.
- TURN-UT-01: WHEN needing to turn around to go in the opposite direction, the DRIVER SHOULD drive around the block, UNLESS driving around the block is not possible.
- TURN-UT-02: WHEN about to make a U-TURN, the DRIVER MUST check that there is no sign prohibiting it.
- TURN-UT-03: WHEN a sign prohibits U-TURNS, the DRIVER MUST NOT make a U-TURN.
- TURN-UT-04: WHEN intending to make a U-TURN, the DRIVER MUST NOT make the U-TURN, UNLESS the DRIVER can see at least 150 metres in both directions.
- TURN-UT-05: WHEN on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view, the DRIVER MUST NOT make a U-TURN.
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

## Out of scope (0)

None.

## Extra (no gold equivalent) (5)

- C11 (TURN-SIG-03): WHEN the TRAFFIC SIGNAL displays a red arrow indicating the direction of the turn, the DRIVER MUST NOT make the turn in the direction of the arrow.
- C12 (TURN-STOP-01): WHEN approaching an INTERSECTION controlled by a STOP SIGN, the DRIVER MUST come to a complete stop behind the stop line or before entering the crosswalk, then yield to all traffic and pedestrians before proceeding.
- C13 (TURN-YIELD-01): WHEN approaching an INTERSECTION controlled by a YIELD SIGN, the DRIVER MUST slow down and yield to all traffic and pedestrians, stopping if necessary, before proceeding.
- C14 (TURN-U-01): WHEN on a public road AND no sign prohibits the maneuver AND the way is clear, the DRIVER MAY make a U-turn UNLESS a sign prohibits the maneuver OR the maneuver would interfere with other traffic.
- C15 (TURN-U-02): WHEN within 50 metres of an INTERSECTION OR a PEDESTRIAN CROSSING, the DRIVER MUST NOT make a U-turn UNLESS a sign explicitly permits it.

## Covered gold rules (7)

- TURN-GEN-04 ← C1
- TURN-RT-09 ← C8
- TURN-SIG-02 ← C1
- TURN-SIG-04 ← C9
- TURN-SIG-09 ← C9
- TURN-SIGN-03 ← C8
- TURN-SIGN-04 ← C16, C17

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| INTERSECTION | (no gold equivalent) |
| TRAFFIC SIGNAL | (no gold equivalent) |
| STOP SIGN | (no gold equivalent) |
| YIELD SIGN | (no gold equivalent) |
| PEDESTRIAN CROSSING | CROSSWALK |
| LANE POSITION | (no gold equivalent) |
| TURN LANE | (no gold equivalent) |
