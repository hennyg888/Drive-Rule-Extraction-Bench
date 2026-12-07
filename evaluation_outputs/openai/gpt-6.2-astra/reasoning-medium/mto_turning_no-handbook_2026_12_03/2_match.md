# Semantic match: mto_turning_no-handbook_2026_12_03

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/mto_turning_no-handbook_2026_12_03.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | mto · turning · no-handbook |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-042006-eval-match-all-mto-turning` |
| Gold rules | 33 covered, 31 partial, 34 missing |
| Extracted rules (55) | 45 match, 0 conflict, 0 duplicate, 1 out of scope, 9 extra |

## Partial gold rules (31)

- **TURN-GEN-04** (condition; granularity): C19 and C22 yield only to "approaching vehicle" and "pedestrian lawfully crossing"; gold says "MUST yield the RIGHT-OF-WAY" generally.
  - gold: WHEN turning left or right at any intersection, the DRIVER MUST yield the RIGHT-OF-WAY.
  - C19 (TURN-YLD-01): WHEN intending to turn left across the path of a vehicle approaching from the opposite direction, the DRIVER MUST NOT turn until the approaching vehicle has been afforded a reasonable opportunity to avoid a collision.
  - C22 (TURN-YLD-04): WHEN turning at an INTERSECTION AND a pedestrian is lawfully crossing in the turning path, the DRIVER MUST yield the right of way to the pedestrian.
- **TURN-GEN-05** (condition; conditions and exceptions): C6 applies only "approaching an INTERSECTION to turn"; gold applies whenever "about to turn".
  - gold: WHEN about to turn, the DRIVER MUST slow down before entering the turn.
  - C6 (TURN-PREP-06): WHEN approaching an INTERSECTION to turn, the DRIVER MUST slow down before the turn and check ahead, to both sides and along the intended path for traffic and pedestrians before proceeding.
- **TURN-GEN-07** (condition; faithfulness): C4 checks mirrors and blind spot "approaching a turn"; gold requires checks "before slowing down", including the three-point-turn approach.
  - gold: WHEN approaching an intersection to make a turn or approaching the stopping point for a THREE-POINT TURN, the DRIVER MUST look all around and check the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes or, if necessary, before pulling over to the right side of the road to stop.
  - C4 (TURN-PREP-04): WHEN approaching a turn, the DRIVER MUST check the mirrors and the BLIND SPOT on the turning side, signal well before the turn and move into the proper lane when safe.
  - C6 (TURN-PREP-06): WHEN approaching an INTERSECTION to turn, the DRIVER MUST slow down before the turn and check ahead, to both sides and along the intended path for traffic and pedestrians before proceeding.
- **TURN-GEN-14** (exception; conditions and exceptions): C28/C36 add "UNLESS directed otherwise by a police officer" and omit the sidewalk-edge stopping point; gold has no exception.
  - gold: WHEN the DRIVER's vehicle is the first vehicle approaching an intersection with a red light or stop sign AND the DRIVER intends to turn at the intersection, the DRIVER MUST stop behind the STOP LINE, or at the CROSSWALK if there is no STOP LINE, or at the edge of the sidewalk if there is no CROSSWALK, or at the edge of the intersection if there is no sidewalk.
  - C28 (TURN-YLD-10): WHEN approaching a stop sign to make a turn, the DRIVER MUST stop at the stop line or, if none, immediately before the nearest CROSSWALK or, if none, immediately before entering the INTERSECTION, and yield to traffic in the INTERSECTION or approaching so closely as to constitute an immediate hazard, UNLESS directed otherwise by a police officer.
  - C36 (TURN-SIG-07): WHEN facing a red traffic light controlling the intended turn AND no green arrow authorizes that turn, the DRIVER MUST stop at the stop line or, if none, immediately before the nearest CROSSWALK or, if none, immediately before entering the INTERSECTION, UNLESS directed otherwise by a police officer.
- **TURN-GEN-21** (condition; conditions and exceptions): C14 applies only "from one of two or more lanes designated for turns"; gold applies to every turn into the corresponding lane.
  - gold: WHEN making a turn, the DRIVER MUST turn into the lane on the intersecting road that corresponds to the lane turned from, without going over any lane markings or curbs, UNLESS the turn is a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons.
  - C14 (TURN-LANE-07): WHEN turning from one of two or more lanes designated for turns in the same direction, the DRIVER MUST follow the corresponding turning path into the receiving lane for that path.
- **TURN-RT-01** (exception; conditions and exceptions): C8 adds "UNLESS ... the length of the commercial motor vehicle ... necessitates a departure"; gold excepts only signs or markings.
  - gold: WHEN making a right turn, the DRIVER MUST begin and end the turn close to the right side of the road, UNLESS signs or pavement markings indicate otherwise.
  - C8 (TURN-LANE-01): WHEN turning right into an intersecting HIGHWAY, the DRIVER MUST approach in the right-hand lane provided for traffic in the direction of travel and leave in the right-hand lane provided for traffic in the new direction, UNLESS another lane is designated for that turn OR the length of the commercial motor vehicle or combination being driven necessitates a departure from that course.
  - C9 (TURN-LANE-02): WHEN making an ordinary right turn, the DRIVER MUST NOT swing out to the left before turning.
- **TURN-RT-02** (exception; conditions and exceptions): C8 adds a commercial-vehicle length exception; gold's only exception is "signs or pavement markings indicate otherwise".
  - gold: WHEN preparing to turn right, the DRIVER MUST move into the far right lane when the way is clear, or keep as far to the right of the road as possible if the right-hand lane is not marked, UNLESS signs or pavement markings indicate otherwise.
  - C8 (TURN-LANE-01): WHEN turning right into an intersecting HIGHWAY, the DRIVER MUST approach in the right-hand lane provided for traffic in the direction of travel and leave in the right-hand lane provided for traffic in the new direction, UNLESS another lane is designated for that turn OR the length of the commercial motor vehicle or combination being driven necessitates a departure from that course.
- **TURN-RT-06** (condition; conditions and exceptions): C22 covers only pedestrians "lawfully crossing in the turning path"; gold includes pedestrians "in or approaching the DRIVER's path".
  - gold: WHEN turning right at an intersection AND PEDESTRIANS are in or approaching the DRIVER's path, the DRIVER MUST wait for them to cross.
  - C22 (TURN-YLD-04): WHEN turning at an INTERSECTION AND a pedestrian is lawfully crossing in the turning path, the DRIVER MUST yield the right of way to the pedestrian.
- **TURN-RT-07** (exception; conditions and exceptions): C8 lacks gold's "UNLESS that lane is blocked by parked vehicles" exception and adds a commercial-vehicle one.
  - gold: WHEN completing a right turn AND it is safe, the DRIVER MUST turn into the right-hand lane of the road being entered, UNLESS that lane is blocked by parked vehicles or cannot be used for other reasons OR signs or pavement markings indicate otherwise.
  - C8 (TURN-LANE-01): WHEN turning right into an intersecting HIGHWAY, the DRIVER MUST approach in the right-hand lane provided for traffic in the direction of travel and leave in the right-hand lane provided for traffic in the new direction, UNLESS another lane is designated for that turn OR the length of the commercial motor vehicle or combination being driven necessitates a departure from that course.
- **TURN-RT-10** (action; faithfulness): C36/C37 require stop and yield but omit gold's "signal the turn" requirement for right turns on red.
  - gold: WHEN turning right while facing a red light, the DRIVER MUST come to a complete stop first and wait until the way is clear, signal the turn, and yield to PEDESTRIANS and others using the road.
  - C36 (TURN-SIG-07): WHEN facing a red traffic light controlling the intended turn AND no green arrow authorizes that turn, the DRIVER MUST stop at the stop line or, if none, immediately before the nearest CROSSWALK or, if none, immediately before entering the INTERSECTION, UNLESS directed otherwise by a police officer.
  - C37 (TURN-SIG-08): WHEN the DRIVER has stopped for a red light AND a right turn is otherwise permitted from the occupied lane, the DRIVER MAY turn right after yielding to pedestrians lawfully in the CROSSWALK and traffic lawfully using the INTERSECTION, UNLESS a sign prohibits the turn on red.
- **TURN-LT-02** (action; faithfulness): C4/C10 cover the lane move, mirrors and blind spot but omit gold's "look ahead, behind, left, right and left again".
  - gold: WHEN preparing to turn left, the DRIVER MUST move into the far left lane in the DRIVER's direction, or the lane that signs or pavement markings indicate, once the way is clear, and look ahead, behind, left, right and left again and check the BLIND SPOTS.
  - C4 (TURN-PREP-04): WHEN approaching a turn, the DRIVER MUST check the mirrors and the BLIND SPOT on the turning side, signal well before the turn and move into the proper lane when safe.
  - C10 (TURN-LANE-03): WHEN approaching an INTERSECTION to turn left from a two-way HIGHWAY, the DRIVER MUST use the left-hand lane provided for traffic in the direction of travel or keep immediately to the right of the centre line where there are no marked lanes, UNLESS another lane is designated for that turn.
- **TURN-LT-03** (condition; conditions and exceptions): C22 covers pedestrians "lawfully crossing in the turning path"; gold also requires waiting for pedestrians "approaching the DRIVER's path".
  - gold: WHEN turning left at an intersection, the DRIVER MUST wait for approaching traffic to pass or turn and for PEDESTRIANS in or approaching the DRIVER's path to cross.
  - C19 (TURN-YLD-01): WHEN intending to turn left across the path of a vehicle approaching from the opposite direction, the DRIVER MUST NOT turn until the approaching vehicle has been afforded a reasonable opportunity to avoid a collision.
  - C22 (TURN-YLD-04): WHEN turning at an INTERSECTION AND a pedestrian is lawfully crossing in the turning path, the DRIVER MUST yield the right of way to the pedestrian.
- **TURN-LT-06** (strength; strength): C21 says "MUST turn to the left of the centre"; gold says "SHOULD turn to the left of the other vehicle".
  - gold: WHEN two vehicles coming from opposite directions meet in an intersection waiting to turn left, the DRIVER of either vehicle SHOULD turn to the left of the other vehicle after yielding the RIGHT-OF-WAY to PEDESTRIANS and oncoming traffic.
  - C21 (TURN-YLD-03): WHEN the DRIVER and an opposing driver are both turning left at an INTERSECTION, the DRIVER MUST turn to the left of the centre of the INTERSECTION so the vehicles pass in front of one another, UNLESS signs or markings direct a different path.
- **TURN-LT-10** (action; faithfulness): C10/C12 give the lanes but omit gold's "then move into the right curb lane when possible".
  - gold: WHEN turning left from a two-way road onto a two-way road, the DRIVER MUST turn from the lane closest to the centre line to the lane just right of the centre line, following a smooth arc, then move into the right curb lane when possible.
  - C10 (TURN-LANE-03): WHEN approaching an INTERSECTION to turn left from a two-way HIGHWAY, the DRIVER MUST use the left-hand lane provided for traffic in the direction of travel or keep immediately to the right of the centre line where there are no marked lanes, UNLESS another lane is designated for that turn.
  - C12 (TURN-LANE-05): WHEN turning left at an INTERSECTION into a two-way HIGHWAY, the DRIVER MUST leave the INTERSECTION in the left-hand lane for traffic in the new direction or immediately to the right of the centre line where there are no marked lanes, UNLESS a designated turning path leads into another lane.
- **TURN-LT-12** (action; faithfulness): C11/C12 give the lanes but omit gold's "then move into the right curb lane when possible".
  - gold: WHEN turning left from a one-way road onto a two-way road, the DRIVER MUST turn from the left curb lane to the lane just right of the centre line, then move into the right curb lane when possible.
  - C11 (TURN-LANE-04): WHEN approaching an INTERSECTION to turn left from a one-way HIGHWAY, the DRIVER MUST approach in the left-hand traffic lane or as close as practicable to the left edge of the ROADWAY if there are no marked lanes, UNLESS another lane is designated for that turn.
  - C12 (TURN-LANE-05): WHEN turning left at an INTERSECTION into a two-way HIGHWAY, the DRIVER MUST leave the INTERSECTION in the left-hand lane for traffic in the new direction or immediately to the right of the centre line where there are no marked lanes, UNLESS a designated turning path leads into another lane.
- **TURN-LTL-01** (condition; conditions and exceptions): C14 applies only to "two or more lanes designated for turns"; gold applies wherever "left-turn lanes are marked on the pavement".
  - gold: WHEN turning left at an intersection where left-turn lanes are marked on the pavement, the DRIVER MUST make the turn from the marked lane and keep that lane position while turning onto the other road.
  - C14 (TURN-LANE-07): WHEN turning from one of two or more lanes designated for turns in the same direction, the DRIVER MUST follow the corresponding turning path into the receiving lane for that path.
- **TURN-LTL-02** (action; faithfulness): C18 says signal and enter shortly before the turn but omits gold's "and slow down".
  - gold: WHEN intending to turn left using a TWO-WAY LEFT-TURN LANE, the DRIVER MUST signal and move into the TWO-WAY LEFT-TURN LANE shortly before the turn and slow down.
  - C18 (TURN-MARK-03): WHEN using a TWO-WAY LEFT-TURN LANE, the DRIVER MUST use it only for a left turn, signal and check for vehicles entering it from either direction before moving into it, and enter only shortly before the turn.
- **TURN-SIG-05** (exception; conditions and exceptions): C35 lets the driver "otherwise proceed with caution"; gold says absolutely "MUST NOT start a left turn" on the yellow arrow.
  - gold: WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow, the DRIVER MUST NOT start a left turn.
  - C35 (TURN-SIG-06): WHEN approaching to turn AND the governing signal shows steady amber, the DRIVER MUST stop at the prescribed stopping place if the vehicle can be stopped safely and otherwise proceed with caution.
- **TURN-SIG-07** (condition; faithfulness): C33 requires yielding only "to opposing traffic"; gold allows the turn when "clear of traffic and PEDESTRIANS".
  - gold: WHEN the light is green after the left-turn arrow phase AND the way is clear of traffic and PEDESTRIANS, the DRIVER MAY turn left.
  - C33 (TURN-SIG-04): WHEN the advance left arrow has ended AND a circular green light facing the left-turn lane remains on, the DRIVER MUST yield to opposing traffic before turning left.
- **TURN-SIG-10** (exception; conditions and exceptions): C34 adds "UNLESS directed otherwise by a police officer"; gold "MUST NOT begin turning left" has no exception.
  - gold: WHEN at a FULLY PROTECTED LEFT TURN AND the green light has appeared for traffic going straight ahead or turning right, the DRIVER MUST NOT begin turning left.
  - C34 (TURN-SIG-05): WHEN a separate left-turn signal governing the occupied left-turn lane shows red, the DRIVER MUST NOT enter the INTERSECTION for the left turn merely because the through signal is green, UNLESS directed otherwise by a police officer.
- **TURN-SIGN-01** (exception; conditions and exceptions): C16 adds "UNLESS directed to do so by a police officer"; gold no-left-turn prohibition has no exception.
  - gold: WHEN at an intersection with a no-left-turn sign, the DRIVER MUST NOT turn left at the intersection.
  - C16 (TURN-MARK-01): WHEN a regulatory sign prohibits the intended turn for the vehicle at that time OR the turn would enter a one-way ROADWAY against its permitted direction, the DRIVER MUST NOT make the turn, UNLESS directed to do so by a police officer.
- **TURN-SIGN-02** (exception; conditions and exceptions): C16 adds "UNLESS directed to do so by a police officer"; gold timed no-left-turn prohibition has no exception.
  - gold: WHEN a no-left-turn sign shows times or days AND the current time and day are within those shown, the DRIVER MUST NOT turn left.
  - C16 (TURN-MARK-01): WHEN a regulatory sign prohibits the intended turn for the vehicle at that time OR the turn would enter a one-way ROADWAY against its permitted direction, the DRIVER MUST NOT make the turn, UNLESS directed to do so by a police officer.
- **TURN-SIGN-03** (exception; conditions and exceptions): C16 adds "UNLESS directed to do so by a police officer"; gold no-right-turn-on-red prohibition has no exception.
  - gold: WHEN facing a red light at an intersection with a no-right-turn-on-red sign, the DRIVER MUST NOT turn right.
  - C16 (TURN-MARK-01): WHEN a regulatory sign prohibits the intended turn for the vehicle at that time OR the turn would enter a one-way ROADWAY against its permitted direction, the DRIVER MUST NOT make the turn, UNLESS directed to do so by a police officer.
- **TURN-SIGN-04** (exception; conditions and exceptions): C17 adds "UNLESS directed otherwise by a police officer"; gold "MUST travel in the direction shown" has no exception.
  - gold: WHEN lane-use arrow signs are shown above the road or on the pavement before an intersection OR a white arrow is painted on the DRIVER's lane, the DRIVER MUST travel in the direction shown for the DRIVER's lane.
  - C17 (TURN-MARK-02): WHEN a lane-use sign prescribes the movements allowed from the occupied lane, the DRIVER MUST make only a movement shown for that lane, UNLESS directed otherwise by a police officer.
- **TURN-RBT-03** (action; faithfulness): C46 says "signal right before taking the intended exit" but omits gold's "watch for PEDESTRIANS when exiting".
  - gold: WHEN in a roundabout AND the DRIVER has passed the exit before the one the DRIVER wants, the DRIVER MUST use the right-turn signal, and watch for PEDESTRIANS when exiting.
  - C46 (TURN-ROUND-02): WHEN turning at a ROUNDABOUT, the DRIVER MUST yield to circulating traffic before entering, travel counter-clockwise in the selected lane and signal right before taking the intended exit.
- **TURN-UT-03** (exception; conditions and exceptions): C16 adds "UNLESS directed to do so by a police officer"; gold "MUST NOT make a U-TURN" under a sign has no exception.
  - gold: WHEN a sign prohibits U-TURNS, the DRIVER MUST NOT make a U-TURN.
  - C16 (TURN-MARK-01): WHEN a regulatory sign prohibits the intended turn for the vehicle at that time OR the turn would enter a one-way ROADWAY against its permitted direction, the DRIVER MUST NOT make the turn, UNLESS directed to do so by a police officer.
- **TURN-UT-04** (condition; conditions and exceptions): C52 requires seeing "well in both directions" without the 150 m; C47's 150 m applies only "on a curve".
  - gold: WHEN intending to make a U-TURN, the DRIVER MUST NOT make the U-TURN, UNLESS the DRIVER can see at least 150 metres in both directions.
  - C52 (TURN-UT-06): WHEN selecting a place for a U-TURN, the DRIVER MUST choose a place where the DRIVER can see well in both directions and other drivers can see the vehicle.
  - C47 (TURN-UT-01): WHEN on a curve AND there is not a clear view of traffic for at least 150 metres in either direction, the DRIVER MUST NOT make a U-TURN.
- **TURN-UT-05** (condition; conditions and exceptions): C47 forbids U-turns on a curve only when "not a clear view ... 150 metres"; gold forbids them on any curve.
  - gold: WHEN on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view, the DRIVER MUST NOT make a U-TURN.
  - C47 (TURN-UT-01): WHEN on a curve AND there is not a clear view of traffic for at least 150 metres in either direction, the DRIVER MUST NOT make a U-TURN.
  - C48 (TURN-UT-02): WHEN on a railway crossing OR within 30 metres of a railway crossing, the DRIVER MUST NOT make a U-TURN.
  - C49 (TURN-UT-03): WHEN on an approach to or near the crest of a grade AND the vehicle cannot be seen by a driver approaching from either direction within 150 metres, the DRIVER MUST NOT make a U-TURN.
  - C50 (TURN-UT-04): WHEN within 150 metres of a bridge, viaduct or tunnel AND the DRIVER's view is obstructed within that distance, the DRIVER MUST NOT make a U-TURN.
- **TURN-UT-07** (action; faithfulness): C53 says "turn only when the way is clear" but omits gold's "turn quickly and sharply" and checking while turning.
  - gold: WHEN stopped at the right side of the road to make a U-TURN, the DRIVER MUST signal a left turn and, when traffic is clear in both directions, move forward and turn quickly and sharply into the opposite lane, checking for traffic while turning.
  - C53 (TURN-UT-07): WHEN preparing to make a permitted U-TURN from the roadside, the DRIVER MUST check the mirrors and BLIND SPOT, signal right and pull over to the right, then signal left, check all directions and turn only when the way is clear.
- **TURN-UT-10** (condition; conditions and exceptions): C55 applies only "on a road too narrow for a U-TURN in one movement"; gold applies to any three-point turn.
  - gold: WHEN making a THREE-POINT TURN, the DRIVER MUST signal left and, when the way is clear in both directions, move forward slowly and smoothly turning the wheel sharply left to the far side of the road and stop; shift into reverse, signal right, check the way is still clear and back up slowly turning the wheel sharply right to the other side and stop; then shift to forward gear, check traffic and drive forward when the way is clear.
  - C55 (TURN-UT-09): WHEN turning around by a three-point turn on a road too narrow for a U-TURN in one movement, the DRIVER MUST start from the right after signalling and checking traffic, signal left and turn across toward the opposite edge when clear, check both ways and behind before reversing while steering right, then check again before driving forward in the new direction.
- **TURN-UT-12** (action; faithfulness): C55 checks traffic at each stage but omits gold's "check the mirrors and BLIND SPOT just before starting".
  - gold: WHEN making a THREE-POINT TURN, the DRIVER MUST check the mirrors and BLIND SPOT just before starting, wait until the way is clear or traffic has stopped to let the DRIVER turn, and check traffic in both directions each time the vehicle stops.
  - C55 (TURN-UT-09): WHEN turning around by a three-point turn on a road too narrow for a U-TURN in one movement, the DRIVER MUST start from the right after signalling and checking traffic, signal left and turn across toward the opposite edge when clear, check both ways and behind before reversing while steering right, then check again before driving forward in the new direction.

## Conflicting extracted rules (0)


## Missing gold rules (34)

- TURN-GEN-06: WHEN about to turn, the DRIVER MUST finish braking before turning the steering wheel.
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
- TURN-RT-03: WHEN about to start a right turn, the DRIVER MUST look ahead, left, right and left again.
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
- TURN-RBT-04: WHEN exiting a multi-lane roundabout, the DRIVER MUST stay to the left if the DRIVER entered from the left lane, or stay to the right if the DRIVER entered from the right lane, and watch for vehicles on the right that continue to circulate when exiting from the left lane.
- TURN-UT-02: WHEN about to make a U-TURN, the DRIVER MUST check that there is no sign prohibiting it.
- TURN-UT-08: WHEN on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view, the DRIVER MUST NOT make a THREE-POINT TURN.
- TURN-UT-09: WHEN about to make a THREE-POINT TURN, the DRIVER MUST stop at the far right side of the road, parallel to the curb and not more than 30 centimetres away, or as far as possible off the travelled part of the road if there is no curb, without blocking an entrance or other traffic.
- TURN-UT-11: WHEN making a THREE-POINT TURN, the DRIVER MUST use the whole road, reverse only once, and not reverse over the edge or shoulder of the road or into the curb.
- TURN-TOW-01: WHEN making a right turn, the DRIVER towing a trailer MUST check traffic, look in the right mirror, signal and slow down, and for a sharp turn move ahead until the front wheels are well ahead of the curb before turning right.
- TURN-TOW-02: WHEN making a left turn at an intersection, the DRIVER towing a trailer MUST check traffic, signal, proceed slowly and swing wide by driving well into the intersection before turning.

## Duplicates (0)

None.

## Out of scope (1)

- C3 (TURN-PREP-03): WHEN giving a hand-and-arm signal for a turn, the DRIVER MUST extend the left hand and arm horizontally beyond the left side for a left turn or upward beyond the left side for a right turn, UNLESS the DRIVER is a CYCLIST signalling a right turn by extending the right hand and arm horizontally to the right. — hand-and-arm signals are human-only actions

## Extra (no gold equivalent) (9)

- C7 (TURN-PREP-07): WHEN a turn is complete, the DRIVER MUST check that the turn signal is off and cancel it if it has not cancelled automatically.
- C15 (TURN-LANE-08): WHEN a left turn is complete on a multi-lane road AND the DRIVER wants to move to the right, the DRIVER MUST make a separate signalled lane change after checking that the lane is clear.
- C23 (TURN-YLD-05): WHEN the turning path crosses a PEDESTRIAN CROSSOVER AND a pedestrian is crossing within it, the DRIVER MUST stop before entering the crossover and remain stopped until the pedestrian is no longer on the ROADWAY.
- C24 (TURN-YLD-06): WHEN approaching a school crossing in the turning path AND a school crossing guard is displaying the stop sign, the DRIVER MUST stop before reaching the crossing and remain stopped until all persons including the guard have cleared the ROADWAY.
- C27 (TURN-YLD-09): WHEN approaching an uncontrolled INTERSECTION to turn, the DRIVER MUST yield to a vehicle that has already entered from a different HIGHWAY and, if two vehicles approach at approximately the same time from different highways, yield to the vehicle on the right.
- C29 (TURN-YLD-11): WHEN approaching a yield sign on a turning approach, the DRIVER MUST slow to a speed reasonable for the conditions or stop if necessary and yield to traffic in the INTERSECTION or approaching so closely as to constitute an immediate hazard.
- C43 (TURN-USER-04): WHEN a turn crosses streetcar tracks, the DRIVER MUST check for streetcars in both directions and wait until the turn can be completed without cutting off a streetcar.
- C44 (TURN-USER-05): WHEN intending to turn left at an INTERSECTION without turning across traffic as a vehicle, the CYCLIST MAY dismount and walk the bicycle across as a pedestrian using the crossings in succession.
- C51 (TURN-UT-05): WHEN driving on a freeway, the DRIVER MUST NOT make a U-TURN or use an emergency median opening to reverse direction, UNLESS authorized to use the opening.

## Covered gold rules (33)

- TURN-GEN-01 ← C1, C4
- TURN-GEN-02 ← C2, C4
- TURN-GEN-03 ← C1
- TURN-GEN-16 ← C6
- TURN-GEN-17 ← C4
- TURN-GEN-25 ← C5
- TURN-GEN-26 ← C25, C26
- TURN-RT-04 ← C40
- TURN-RT-05 ← C40
- TURN-RT-08 ← C41
- TURN-RT-09 ← C37
- TURN-RT-13 ← C42
- TURN-LT-01 ← C10, C11, C12, C13
- TURN-LT-05 ← C20
- TURN-LT-11 ← C10, C13
- TURN-LT-13 ← C11, C13
- TURN-LT-15 ← C38
- TURN-LT-16 ← C36, C38
- TURN-LTL-05 ← C18
- TURN-SIG-01 ← C30
- TURN-SIG-02 ← C22
- TURN-SIG-03 ← C32
- TURN-SIG-04 ← C31
- TURN-SIG-06 ← C35
- TURN-SIG-08 ← C39
- TURN-SIG-09 ← C31
- TURN-SIG-11 ← C39
- TURN-SIG-12 ← C35
- TURN-RBT-01 ← C45
- TURN-RBT-02 ← C45
- TURN-USER-01 ← C22
- TURN-UT-01 ← C54
- TURN-UT-06 ← C53

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| BLIND SPOT | BLIND SPOT |
| U-TURN | U-TURN |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
