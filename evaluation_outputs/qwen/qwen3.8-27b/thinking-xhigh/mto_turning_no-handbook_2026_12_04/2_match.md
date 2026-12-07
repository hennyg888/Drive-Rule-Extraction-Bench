# Semantic match: mto_turning_no-handbook_2026_12_04

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/mto_turning_no-handbook_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | mto · turning · no-handbook |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-042006-eval-match-all-mto-turning` |
| Gold rules | 10 covered, 15 partial, 73 missing |
| Extracted rules (47) | 28 match, 2 conflict, 0 duplicate, 2 out of scope, 15 extra |

## Partial gold rules (15)

- **TURN-GEN-02** (action; faithfulness): C12-C15 require signalling "for at least 30/60 metres"; gold also requires "make sure other DRIVERS can see the signal".
  - gold: WHEN intending to turn, the DRIVER MUST give the correct signal well before the turn and make sure other DRIVERS can see the signal.
  - C12 (TURN-SIGL-01): WHEN the speed of the vehicle does not exceed 60 km/h AND the DRIVER desires to make a LEFT TURN OR U-TURN, the DRIVER MUST signal the intention with the left turn signal for at least 30 metres.
  - C13 (TURN-SIGL-02): WHEN the speed of the vehicle exceeds 60 km/h AND the DRIVER desires to make a LEFT TURN OR U-TURN, the DRIVER MUST signal the intention with the left turn signal for at least 60 metres.
  - C14 (TURN-SIGL-03): WHEN the speed of the vehicle does not exceed 60 km/h AND the DRIVER desires to make a RIGHT TURN, the DRIVER MUST signal the intention with the right turn signal for at least 30 metres.
  - C15 (TURN-SIGL-04): WHEN the speed of the vehicle exceeds 60 km/h AND the DRIVER desires to make a RIGHT TURN, the DRIVER MUST signal the intention with the right turn signal for at least 60 metres.
- **TURN-GEN-14** (action; faithfulness): C18 says stop "before entering the INTERSECTION or the CROSSWALK" at red; gold requires stopping "behind the STOP LINE" first.
  - gold: WHEN the DRIVER's vehicle is the first vehicle approaching an intersection with a red light or stop sign AND the DRIVER intends to turn at the intersection, the DRIVER MUST stop behind the STOP LINE, or at the CROSSWALK if there is no STOP LINE, or at the edge of the sidewalk if there is no CROSSWALK, or at the edge of the intersection if there is no sidewalk.
  - C29 (TURN-CTRL-01): WHEN the DRIVER is at a STOP SIGN AND the DRIVER is making a turn, the DRIVER MUST stop before the stop line or the CROSSWALK or the INTERSECTION and yield to pedestrians and cyclists and traffic lawfully in or approaching the INTERSECTION and then make the turn only if it is safe.
  - C18 (TURN-SIG-01): WHEN the DRIVER is at a RED LIGHT, the DRIVER MUST stop before entering the INTERSECTION or the CROSSWALK.
- **TURN-GEN-26** (action; faithfulness): C9 yields to pedestrians "in the CROSSWALK"; gold requires yielding to "PEDESTRIANS on the sidewalk".
  - gold: WHEN entering a road from a private road or driveway, the DRIVER MUST yield to vehicles on the road and PEDESTRIANS on the sidewalk.
  - C9 (TURN-GEN-09): WHEN the DRIVER is turning into or out of a PRIVATE DRIVEWAY OR ALLEY OR PARKING LOT, the DRIVER MUST yield to traffic lawfully in or approaching the road and to pedestrians and cyclists in the CROSSWALK before completing the turn.
- **TURN-RT-01** (exception; conditions and exceptions): C2/C4 have no exception; gold adds "UNLESS signs or pavement markings indicate otherwise".
  - gold: WHEN making a right turn, the DRIVER MUST begin and end the turn close to the right side of the road, UNLESS signs or pavement markings indicate otherwise.
  - C2 (TURN-GEN-02): WHEN the DRIVER is making a RIGHT TURN, the DRIVER MUST approach the turn from as near the right-hand side of the roadway as is practicable.
  - C4 (TURN-GEN-04): WHEN the DRIVER is making a RIGHT TURN, the DRIVER MUST use the lane closest to the right-hand side of the roadway.
- **TURN-RT-02** (exception; conditions and exceptions): C4 "use the lane closest to the right-hand side" lacks gold's "UNLESS signs or pavement markings indicate otherwise".
  - gold: WHEN preparing to turn right, the DRIVER MUST move into the far right lane when the way is clear, or keep as far to the right of the road as possible if the right-hand lane is not marked, UNLESS signs or pavement markings indicate otherwise.
  - C2 (TURN-GEN-02): WHEN the DRIVER is making a RIGHT TURN, the DRIVER MUST approach the turn from as near the right-hand side of the roadway as is practicable.
  - C4 (TURN-GEN-04): WHEN the DRIVER is making a RIGHT TURN, the DRIVER MUST use the lane closest to the right-hand side of the roadway.
- **TURN-RT-05** (strength; strength): C42 says "SHOULD not make the turn until the cyclist is clear"; gold says "MUST let that rider go through".
  - gold: WHEN turning right at an intersection AND a CYCLIST, limited-speed motorcycle rider or moped rider is going through the intersection, the DRIVER MUST let that rider go through the intersection before turning.
  - C42 (TURN-USER-03): WHEN the DRIVER is making a RIGHT TURN OR LEFT TURN AND a cyclist is in the lane to be entered or in a bike lane, the DRIVER SHOULD not make the turn until the cyclist is clear or the turn can be made safely without cutting off the cyclist.
- **TURN-RT-06** (condition; conditions and exceptions): C40 covers pedestrians "lawfully in the CROSSWALK"; gold also covers pedestrians "in or approaching the DRIVER's path".
  - gold: WHEN turning right at an intersection AND PEDESTRIANS are in or approaching the DRIVER's path, the DRIVER MUST wait for them to cross.
  - C40 (TURN-USER-01): WHEN the DRIVER is making a turn AND a pedestrian or cyclist is lawfully in the CROSSWALK, the DRIVER MUST yield before completing the turn.
  - C22 (TURN-SIG-05): WHEN the DRIVER is at a GREEN LIGHT AND the DRIVER is making a RIGHT TURN, the DRIVER MUST yield to pedestrians and cyclists in the CROSSWALK and to traffic lawfully in the INTERSECTION before completing the RIGHT TURN.
- **TURN-RT-07** (exception; conditions and exceptions): C4/C6 lack gold's exceptions "UNLESS that lane is blocked by parked vehicles" or signs indicate otherwise.
  - gold: WHEN completing a right turn AND it is safe, the DRIVER MUST turn into the right-hand lane of the road being entered, UNLESS that lane is blocked by parked vehicles or cannot be used for other reasons OR signs or pavement markings indicate otherwise.
  - C4 (TURN-GEN-04): WHEN the DRIVER is making a RIGHT TURN, the DRIVER MUST use the lane closest to the right-hand side of the roadway.
  - C6 (TURN-GEN-06): WHEN the DRIVER is making a RIGHT TURN onto a ONE-WAY STREET, the DRIVER MUST enter the lane nearest the right-hand curb.
- **TURN-RT-10** (action; faithfulness): C19 requires "stopping and yielding" but omits gold's "signal the turn".
  - gold: WHEN turning right while facing a red light, the DRIVER MUST come to a complete stop first and wait until the way is clear, signal the turn, and yield to PEDESTRIANS and others using the road.
  - C19 (TURN-SIG-02): WHEN the DRIVER is at a RED LIGHT, the DRIVER MAY make a RIGHT TURN after stopping and yielding to pedestrians and cyclists and traffic lawfully in the INTERSECTION, UNLESS a TRAFFIC CONTROL DEVICE prohibits the RIGHT TURN.
- **TURN-LT-01** (exception; conditions and exceptions): C1/C3 have no exception; gold adds "UNLESS signs or pavement markings indicate otherwise".
  - gold: WHEN making a left turn, the DRIVER MUST begin and end the turn in the far left lane in the DRIVER's direction, UNLESS signs or pavement markings indicate otherwise.
  - C1 (TURN-GEN-01): WHEN the DRIVER is making a LEFT TURN OR U-TURN, the DRIVER MUST approach the turn from as near the left-hand side of the roadway as is practicable.
  - C3 (TURN-GEN-03): WHEN the DRIVER is making a LEFT TURN OR U-TURN, the DRIVER MUST use the lane closest to the left-hand side of the roadway.
- **TURN-LT-03** (condition; conditions and exceptions): C23/C40 cover pedestrians "in the CROSSWALK"; gold also covers pedestrians "approaching the DRIVER's path".
  - gold: WHEN turning left at an intersection, the DRIVER MUST wait for approaching traffic to pass or turn and for PEDESTRIANS in or approaching the DRIVER's path to cross.
  - C7 (TURN-GEN-07): WHEN the DRIVER is making a LEFT TURN at an INTERSECTION, the DRIVER MUST yield to oncoming traffic lawfully in or approaching the INTERSECTION before completing the LEFT TURN.
  - C23 (TURN-SIG-06): WHEN the DRIVER is at a GREEN LIGHT AND the DRIVER is making a LEFT TURN, the DRIVER MUST yield to oncoming traffic lawfully in or approaching the INTERSECTION and to pedestrians and cyclists in the CROSSWALK before completing the LEFT TURN.
  - C40 (TURN-USER-01): WHEN the DRIVER is making a turn AND a pedestrian or cyclist is lawfully in the CROSSWALK, the DRIVER MUST yield before completing the turn.
- **TURN-SIG-04** (condition; conditions and exceptions): C24 covers any "GREEN ARROW" without gold's "from the left-turn lane" and "shown with a red light".
  - gold: WHEN facing a left-turn green arrow shown with a red light, the DRIVER MAY turn left from the left-turn lane.
  - C24 (TURN-SIG-07): WHEN a GREEN ARROW is displayed for a direction, the DRIVER MAY make a turn in that direction after yielding to pedestrians and cyclists in the CROSSWALK.
- **TURN-SIG-09** (condition; conditions and exceptions): C24 permits turning on any "GREEN ARROW"; gold limits to "FULLY PROTECTED LEFT TURN" "from the left-turn lane".
  - gold: WHEN at a FULLY PROTECTED LEFT TURN AND facing a left-turn green arrow, the DRIVER MAY turn left from the left-turn lane.
  - C24 (TURN-SIG-07): WHEN a GREEN ARROW is displayed for a direction, the DRIVER MAY make a turn in that direction after yielding to pedestrians and cyclists in the CROSSWALK.
- **TURN-SIGN-04** (condition; conditions and exceptions): C34/C35 cover only turn-only lanes; gold covers all "lane-use arrow signs" and painted arrows, e.g. left-or-straight.
  - gold: WHEN lane-use arrow signs are shown above the road or on the pavement before an intersection OR a white arrow is painted on the DRIVER's lane, the DRIVER MUST travel in the direction shown for the DRIVER's lane.
  - C34 (TURN-MARK-01): WHEN the DRIVER is in a RIGHT TURN ONLY LANE, the DRIVER MUST make a RIGHT TURN at the next INTERSECTION.
  - C35 (TURN-MARK-02): WHEN the DRIVER is in a LEFT TURN ONLY LANE, the DRIVER MUST make a LEFT TURN at the next INTERSECTION, UNLESS a TRAFFIC CONTROL DEVICE permits a U-TURN in the lane.
- **TURN-UT-04** (condition; conditions and exceptions): C45 applies only "in a curve or on a hill"; gold requires 150 metres visibility for every U-TURN.
  - gold: WHEN intending to make a U-TURN, the DRIVER MUST NOT make the U-TURN, UNLESS the DRIVER can see at least 150 metres in both directions.
  - C45 (TURN-UTRN-03): WHEN the road is in a curve or on a hill AND visibility is less than 150 metres, the DRIVER MUST NOT make a U-TURN.

## Conflicting extracted rules (2)

- **C5 (TURN-GEN-05): WHEN the DRIVER is making a LEFT TURN onto a ONE-WAY STREET, the DRIVER MUST enter the lane nearest the centre line.** (action; faithfulness): C5 says left turn onto one-way "enter the lane nearest the centre line"; gold says turn "to the left curb lane".
  - gold TURN-LT-11: WHEN turning left from a two-way road onto a one-way road, the DRIVER MUST turn from the lane closest to the centre line to the left curb lane.
  - gold TURN-LT-13: WHEN turning left from a one-way road onto a one-way road, the DRIVER MUST turn from the left curb lane to the left curb lane.
- **C47 (TURN-UTRN-05): WHEN the road is not an EXPRESSWAY AND no TRAFFIC CONTROL DEVICE prohibits a U-TURN AND visibility is not less than 150 metres where the road is in a curve or on a hill AND the U-TURN is not within 15 metres of a RAILWAY CROSSING, the DRIVER MAY make a U-TURN if it is safe.** (condition; conditions and exceptions): C47 "MAY make a U-TURN" on a curve or hill with 150 m visibility; gold says on a curve or hilltop "MUST NOT make a U-TURN".
  - gold TURN-UT-05: WHEN on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view, the DRIVER MUST NOT make a U-TURN.

## Missing gold rules (73)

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
- TURN-RT-03: WHEN about to start a right turn, the DRIVER MUST look ahead, left, right and left again.
- TURN-RT-04: WHEN turning right, the DRIVER MUST check the mirrors and the right rear BLIND SPOT for CYCLISTS and other smaller vehicles, including CYCLISTS approaching from behind in a BIKE LANE, on a sidewalk or on a trail, so as not to cut them off.
- TURN-RT-08: WHEN a right turn at a corner or driveway requires entering or crossing a BIKE LANE, the DRIVER MUST take extra care, enter the BIKE LANE only after ensuring it can be done safely, and then make the turn.
- TURN-RT-11: WHEN waiting to turn right AND there is a risk of being pushed into PEDESTRIANS crossing the intersection, the DRIVER MUST keep the front wheels straight.
- TURN-RT-12: WHEN waiting to turn right at a large intersection with curved sidewalks, the DRIVER MUST angle the vehicle to follow the curb so that no other vehicle can fit between it and the curb.
- TURN-RT-13: WHEN a LARGE VEHICLE in front is making a right turn, the DRIVER MUST stay well back until the LARGE VEHICLE has completely cleared the lane and not move up into the space that opens up in the right lane.
- TURN-RT-14: WHEN completing a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons, the DRIVER MUST move directly to the next available lane.
- TURN-LT-02: WHEN preparing to turn left, the DRIVER MUST move into the far left lane in the DRIVER's direction, or the lane that signs or pavement markings indicate, once the way is clear, and look ahead, behind, left, right and left again and check the BLIND SPOTS.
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
- TURN-LT-17: WHEN a LARGE VEHICLE in front is making a left turn where there are two left-turning lanes, the DRIVER MUST stay well back until the LARGE VEHICLE has cleared the left turn and not drive up into the left one of the two left-turning lanes.
- TURN-LT-18: WHEN turning left where a left-turn lane is available, the CYCLIST MAY make the left turn from the left-turn lane.
- TURN-LTL-01: WHEN turning left at an intersection where left-turn lanes are marked on the pavement, the DRIVER MUST make the turn from the marked lane and keep that lane position while turning onto the other road.
- TURN-LTL-02: WHEN intending to turn left using a TWO-WAY LEFT-TURN LANE, the DRIVER MUST signal and move into the TWO-WAY LEFT-TURN LANE shortly before the turn and slow down.
- TURN-LTL-03: WHEN using a TWO-WAY LEFT-TURN LANE to turn left, the DRIVER MUST carefully move forward to a spot opposite the road or driveway where the DRIVER wants to turn.
- TURN-LTL-04: WHEN waiting in a TWO-WAY LEFT-TURN LANE to turn left, the DRIVER MUST NOT turn left out of the TWO-WAY LEFT-TURN LANE, UNLESS the DRIVER is sure the way is clear.
- TURN-LTL-05: WHEN on a road with a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use that lane for anything other than left turns.
- TURN-SIG-01: WHEN facing a green light AND having yielded to vehicles and PEDESTRIANS already in the intersection, the DRIVER MAY turn left or turn right.
- TURN-SIG-03: WHEN facing an ADVANCE GREEN LIGHT, the DRIVER MAY turn left, go straight ahead or turn right from the proper lane.
- TURN-SIG-05: WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow, the DRIVER MUST NOT start a left turn.
- TURN-SIG-06: WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow, the DRIVER turning left MUST stop, UNLESS the DRIVER cannot stop safely.
- TURN-SIG-07: WHEN the light is green after the left-turn arrow phase AND the way is clear of traffic and PEDESTRIANS, the DRIVER MAY turn left.
- TURN-SIG-08: WHEN the light turns red while the DRIVER is in the intersection making a left turn, the DRIVER MUST complete the turn when it is safe.
- TURN-SIG-10: WHEN at a FULLY PROTECTED LEFT TURN AND the green light has appeared for traffic going straight ahead or turning right, the DRIVER MUST NOT begin turning left.
- TURN-SIG-11: WHEN turning left at a FULLY PROTECTED LEFT TURN AND the left-turn light turns yellow while the DRIVER is in the intersection, the DRIVER MUST complete the turn with caution.
- TURN-SIG-12: WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow AND the DRIVER cannot stop safely, the DRIVER turning left MUST complete the turn with caution.
- TURN-RBT-01: WHEN approaching a multi-lane roundabout intending to turn left, the DRIVER MUST NOT enter the roundabout from the right lane.
- TURN-RBT-02: WHEN approaching a multi-lane roundabout intending to turn right, the DRIVER MUST use the right lane.
- TURN-RBT-03: WHEN in a roundabout AND the DRIVER has passed the exit before the one the DRIVER wants, the DRIVER MUST use the right-turn signal, and watch for PEDESTRIANS when exiting.
- TURN-RBT-04: WHEN exiting a multi-lane roundabout, the DRIVER MUST stay to the left if the DRIVER entered from the left lane, or stay to the right if the DRIVER entered from the right lane, and watch for vehicles on the right that continue to circulate when exiting from the left lane.
- TURN-UT-01: WHEN needing to turn around to go in the opposite direction, the DRIVER SHOULD drive around the block, UNLESS driving around the block is not possible.
- TURN-UT-02: WHEN about to make a U-TURN, the DRIVER MUST check that there is no sign prohibiting it.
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

## Out of scope (2)

- C11 (TURN-GEN-11): WHEN the DRIVER is making a turn at an INTERSECTION, the DRIVER MUST NOT enter the INTERSECTION, UNLESS the vehicle can clear it without blocking the CROSSWALK or other traffic. — blocked-intersection rule for turning is out of scope per scope notes
- C16 (TURN-SIGL-05): WHEN the turn signals of the vehicle are not functioning AND the DRIVER desires to make a LEFT TURN OR RIGHT TURN OR U-TURN, the DRIVER MUST signal by a hand or arm movement that shows the intended turn. — hand-and-arm signals are human-only actions

## Extra (no gold equivalent) (15)

- C10 (TURN-GEN-10): WHEN the DRIVER is turning at an INTERSECTION without a TRAFFIC CONTROL DEVICE giving right-of-way, the DRIVER MUST yield to traffic already in the INTERSECTION and to the vehicle on the right if arriving at the same time.
- C17 (TURN-SIGL-06): WHEN the DRIVER has begun a LEFT TURN OR RIGHT TURN OR U-TURN, the DRIVER SHOULD keep the turn signal on until the turn is completed.
- C25 (TURN-SIG-08): WHEN a RED ARROW is displayed for a direction, the DRIVER MUST NOT make a turn in that direction.
- C26 (TURN-SIG-09): WHEN the DRIVER is at a YELLOW LIGHT, the DRIVER MUST stop before entering the INTERSECTION if it is safe to do so and otherwise proceed with caution.
- C27 (TURN-SIG-10): WHEN the DRIVER is at a FLASHING RED LIGHT, the DRIVER MUST stop and yield to pedestrians and cyclists and traffic lawfully in the INTERSECTION and then make a turn only if it is safe.
- C28 (TURN-SIG-11): WHEN the DRIVER is at a FLASHING YELLOW LIGHT, the DRIVER SHOULD slow down and proceed with caution when making a turn.
- C30 (TURN-CTRL-02): WHEN the DRIVER is at a YIELD SIGN AND the DRIVER is making a turn, the DRIVER MUST yield to pedestrians and cyclists and traffic lawfully in or approaching the INTERSECTION before making the turn.
- C32 (TURN-CTRL-04): WHEN a TRAFFIC CONTROL DEVICE prohibits a RIGHT TURN, the DRIVER MUST NOT make a RIGHT TURN.
- C36 (TURN-MARK-03): WHEN a CENTRE TURN LANE is provided, the DRIVER MAY use it to make a LEFT TURN OR U-TURN, UNLESS a TRAFFIC CONTROL DEVICE prohibits the movement.
- C37 (TURN-MARK-04): WHEN a DOUBLE SOLID LINE separates opposing traffic AND no TRAFFIC CONTROL DEVICE prohibits a LEFT TURN, the DRIVER MAY cross it to make a LEFT TURN into or out of a PRIVATE DRIVEWAY OR ALLEY OR PARKING LOT if it is safe.
- C38 (TURN-MARK-05): WHEN a DOUBLE SOLID LINE separates opposing traffic, the DRIVER MUST NOT cross it to make a U-TURN.
- C39 (TURN-MARK-06): WHEN a broken yellow line separates opposing traffic AND the way is clear AND no TRAFFIC CONTROL DEVICE prohibits the LEFT TURN OR U-TURN, the DRIVER MAY cross it to make a LEFT TURN OR U-TURN.
- C41 (TURN-USER-02): WHEN a turn would require a pedestrian or cyclist to slow down or change direction, the DRIVER SHOULD NOT make the turn until it is safe.
- C44 (TURN-UTRN-02): WHEN the road is an EXPRESSWAY, the DRIVER MUST NOT make a U-TURN.
- C46 (TURN-UTRN-04): WHEN the U-TURN is within 15 metres of a RAILWAY CROSSING, the DRIVER MUST NOT make a U-TURN.

## Covered gold rules (10)

- TURN-GEN-04 ← C7, C8
- TURN-RT-09 ← C19
- TURN-LT-15 ← C20, C21
- TURN-LT-16 ← C21, C20
- TURN-SIG-02 ← C22, C23
- TURN-SIGN-01 ← C31
- TURN-SIGN-02 ← C31
- TURN-SIGN-03 ← C33
- TURN-USER-01 ← C40
- TURN-UT-03 ← C43

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| LEFT TURN | (no gold equivalent) |
| RIGHT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| TRAFFIC CONTROL DEVICE | (no gold equivalent) |
| STOP SIGN | (no gold equivalent) |
| YIELD SIGN | (no gold equivalent) |
| RED LIGHT | (no gold equivalent) |
| GREEN LIGHT | (no gold equivalent) |
| YELLOW LIGHT | (no gold equivalent) |
| FLASHING RED LIGHT | (no gold equivalent) |
| FLASHING YELLOW LIGHT | (no gold equivalent) |
| RED ARROW | (no gold equivalent) |
| GREEN ARROW | (no gold equivalent) |
| ONE-WAY STREET | (no gold equivalent) |
| RIGHT TURN ONLY LANE | (no gold equivalent) |
| LEFT TURN ONLY LANE | (no gold equivalent) |
| CENTRE TURN LANE | TWO-WAY LEFT-TURN LANE |
| DOUBLE SOLID LINE | (no gold equivalent) |
| PRIVATE DRIVEWAY | (no gold equivalent) |
| ALLEY | (no gold equivalent) |
| PARKING LOT | (no gold equivalent) |
| EXPRESSWAY | (no gold equivalent) |
| RAILWAY CROSSING | (no gold equivalent) |
