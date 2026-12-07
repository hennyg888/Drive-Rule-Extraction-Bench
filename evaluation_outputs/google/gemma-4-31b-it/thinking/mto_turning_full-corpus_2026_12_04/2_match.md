# Semantic match: mto_turning_full-corpus_2026_12_04

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/mto_turning_full-corpus_2026_12_04.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | mto · turning · full-corpus |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-042006-eval-match-all-mto-turning` |
| Gold rules | 36 covered, 13 partial, 49 missing |
| Extracted rules (51) | 44 match, 0 conflict, 0 duplicate, 7 out of scope, 0 extra |

## Partial gold rules (13)

- **TURN-GEN-02** (action; faithfulness): C1 says only "signal well before the turn"; gold adds "make sure other DRIVERS can see the signal".
  - gold: WHEN intending to turn, the DRIVER MUST give the correct signal well before the turn and make sure other DRIVERS can see the signal.
  - C1 (TURN-GEN-01): WHEN turning a corner, the DRIVER MUST signal well before the turn.
- **TURN-GEN-06** (strength; strength): C4 says "SHOULD NOT brake and steer at the same time"; gold says "MUST finish braking before turning the steering wheel".
  - gold: WHEN about to turn, the DRIVER MUST finish braking before turning the steering wheel.
  - C4 (TURN-GEN-04): WHEN turning a corner, the DRIVER SHOULD NOT brake and steer at the same time.
- **TURN-RT-02** (condition; conditions and exceptions): C2 only says "move into the far right lane"; gold adds "keep as far to the right... if the right-hand lane is not marked".
  - gold: WHEN preparing to turn right, the DRIVER MUST move into the far right lane when the way is clear, or keep as far to the right of the road as possible if the right-hand lane is not marked, UNLESS signs or pavement markings indicate otherwise.
  - C2 (TURN-GEN-02): WHEN turning a corner, the DRIVER MUST move into the proper lane, either the far right lane for a right turn or the far left lane in their direction for a left turn, UNLESS signs or pavement markings tell the DRIVER otherwise.
- **TURN-RT-10** (action; faithfulness): C10 and C11 require stopping, waiting and yielding; gold also requires the DRIVER to "signal the turn".
  - gold: WHEN turning right while facing a red light, the DRIVER MUST come to a complete stop first and wait until the way is clear, signal the turn, and yield to PEDESTRIANS and others using the road.
  - C10 (TURN-RIGHT-05): WHEN facing a red light at an intersection AND no sign prohibits the turn, the DRIVER MAY make a right turn after coming to a complete stop and waiting until the way is clear.
  - C11 (TURN-RIGHT-06): WHEN making a right turn on a red light, the DRIVER MUST yield to pedestrians and others using the road.
- **TURN-LT-06** (strength; strength): C15 says "MUST turn to the left of the other vehicle"; gold says "SHOULD turn to the left".
  - gold: WHEN two vehicles coming from opposite directions meet in an intersection waiting to turn left, the DRIVER of either vehicle SHOULD turn to the left of the other vehicle after yielding the RIGHT-OF-WAY to PEDESTRIANS and oncoming traffic.
  - C15 (TURN-LEFT-04): WHEN two vehicles from opposite directions meet in an intersection waiting to turn left, the DRIVER MUST turn to the left of the other vehicle after yielding the right-of-way to pedestrians and oncoming traffic.
- **TURN-LT-10** (action; faithfulness): C17 ends at "the lane right of the centre line"; gold adds "then move into the right curb lane when possible".
  - gold: WHEN turning left from a two-way road onto a two-way road, the DRIVER MUST turn from the lane closest to the centre line to the lane just right of the centre line, following a smooth arc, then move into the right curb lane when possible.
  - C17 (TURN-LEFT-06): WHEN turning left from a two-way road to a two-way road, the DRIVER MUST turn from the lane closest to the centre line to the lane right of the centre line, following a smooth arc.
- **TURN-LT-12** (action; faithfulness): C19 ends at "the lane just right of the centre line"; gold adds "then move into the right curb lane when possible".
  - gold: WHEN turning left from a one-way road onto a two-way road, the DRIVER MUST turn from the left curb lane to the lane just right of the centre line, then move into the right curb lane when possible.
  - C19 (TURN-LEFT-08): WHEN turning left from a one-way road to a two-way road, the DRIVER MUST turn from the left curb lane to the lane just right of the centre line.
- **TURN-LT-16** (action; faithfulness): C24 requires stopping and making sure way is clear; gold also requires "yield to PEDESTRIANS and traffic".
  - gold: WHEN turning left on a red light from a one-way road onto a one-way road, the DRIVER MUST come to a complete stop first, wait until the way is clear, and yield to PEDESTRIANS and traffic.
  - C24 (TURN-LEFT-13): WHEN moving from a one-way road onto a one-way road AND facing a red light, the DRIVER MAY turn left after coming to a complete stop and making sure the way is clear.
- **TURN-LTL-05** (action; faithfulness): C23 forbids only "using the lane for passing"; gold forbids using it "for anything other than left turns".
  - gold: WHEN on a road with a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use that lane for anything other than left turns.
  - C23 (TURN-LEFT-12): WHEN using a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use the lane for passing.
- **TURN-SIG-05** (exception; conditions and exceptions): C49 adds exception "UNLESS... they cannot stop safely"; gold says "MUST NOT start a left turn" with no exception.
  - gold: WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow, the DRIVER MUST NOT start a left turn.
  - C49 (TURN-LGT-04): WHEN a yellow arrow appears after a left-turn green arrow, the DRIVER MUST NOT start their left turn, UNLESS they can only complete the turn with caution if they cannot stop safely.
- **TURN-SIG-12** (strength; strength): C49 only allows completing "with caution" as an exception; gold says "MUST complete the turn with caution".
  - gold: WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow AND the DRIVER cannot stop safely, the DRIVER turning left MUST complete the turn with caution.
  - C49 (TURN-LGT-04): WHEN a yellow arrow appears after a left-turn green arrow, the DRIVER MUST NOT start their left turn, UNLESS they can only complete the turn with caution if they cannot stop safely.
- **TURN-RBT-03** (condition; conditions and exceptions): C33 says "signal the exit" without timing; gold says signal right "when passed the exit before the one the DRIVER wants".
  - gold: WHEN in a roundabout AND the DRIVER has passed the exit before the one the DRIVER wants, the DRIVER MUST use the right-turn signal, and watch for PEDESTRIANS when exiting.
  - C33 (TURN-RND-09): WHEN exiting a ROUNDABOUT, the DRIVER MUST signal the exit and watch for pedestrians.
- **TURN-RBT-04** (action; faithfulness): C34 omits gold's "watch for vehicles on the right that continue to circulate when exiting from the left lane".
  - gold: WHEN exiting a multi-lane roundabout, the DRIVER MUST stay to the left if the DRIVER entered from the left lane, or stay to the right if the DRIVER entered from the right lane, and watch for vehicles on the right that continue to circulate when exiting from the left lane.
  - C34 (TURN-RND-10): WHEN exiting a ROUNDABOUT, the DRIVER MUST stay to the left if they entered from the left lane, or stay to the right if they entered from the right lane.

## Conflicting extracted rules (0)


## Missing gold rules (49)

- TURN-GEN-01: WHEN about to turn a corner or turn around, the DRIVER MUST check the mirrors and over the shoulder to make sure the way is clear and there is enough space to complete the move safely.
- TURN-GEN-03: WHEN having signalled a turn, the DRIVER MUST make sure the way is clear before turning.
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
- TURN-GEN-25: WHEN approaching a turn or the stopping point for a THREE-POINT TURN AND vehicles are waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point, the DRIVER MUST wait until past those entrances before signalling.
- TURN-GEN-26: WHEN entering a road from a private road or driveway, the DRIVER MUST yield to vehicles on the road and PEDESTRIANS on the sidewalk.
- TURN-RT-07: WHEN completing a right turn AND it is safe, the DRIVER MUST turn into the right-hand lane of the road being entered, UNLESS that lane is blocked by parked vehicles or cannot be used for other reasons OR signs or pavement markings indicate otherwise.
- TURN-RT-11: WHEN waiting to turn right AND there is a risk of being pushed into PEDESTRIANS crossing the intersection, the DRIVER MUST keep the front wheels straight.
- TURN-RT-12: WHEN waiting to turn right at a large intersection with curved sidewalks, the DRIVER MUST angle the vehicle to follow the curb so that no other vehicle can fit between it and the curb.
- TURN-RT-13: WHEN a LARGE VEHICLE in front is making a right turn, the DRIVER MUST stay well back until the LARGE VEHICLE has completely cleared the lane and not move up into the space that opens up in the right lane.
- TURN-RT-14: WHEN completing a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons, the DRIVER MUST move directly to the next available lane.
- TURN-LT-08: WHEN the DRIVER has turned left behind a motorcycle, bicycle, limited-speed motorcycle or moped (the smaller vehicle) and is still behind it, the DRIVER MUST NOT pass the smaller vehicle, UNLESS the smaller vehicle has moved right.
- TURN-LT-09: WHEN turning left in front of an oncoming motorcycle with its turn signal on, the DRIVER MUST make sure the motorcyclist is actually turning before turning.
- TURN-LT-14: WHEN having turned left onto a multi-lane road, the DRIVER MUST return to normal traffic speed and move into the curb lane when it is safe to do so.
- TURN-LT-17: WHEN a LARGE VEHICLE in front is making a left turn where there are two left-turning lanes, the DRIVER MUST stay well back until the LARGE VEHICLE has cleared the left turn and not drive up into the left one of the two left-turning lanes.
- TURN-LT-18: WHEN turning left where a left-turn lane is available, the CYCLIST MAY make the left turn from the left-turn lane.
- TURN-SIG-07: WHEN the light is green after the left-turn arrow phase AND the way is clear of traffic and PEDESTRIANS, the DRIVER MAY turn left.
- TURN-SIG-08: WHEN the light turns red while the DRIVER is in the intersection making a left turn, the DRIVER MUST complete the turn when it is safe.
- TURN-SIG-11: WHEN turning left at a FULLY PROTECTED LEFT TURN AND the left-turn light turns yellow while the DRIVER is in the intersection, the DRIVER MUST complete the turn with caution.
- TURN-SIGN-01: WHEN at an intersection with a no-left-turn sign, the DRIVER MUST NOT turn left at the intersection.
- TURN-SIGN-02: WHEN a no-left-turn sign shows times or days AND the current time and day are within those shown, the DRIVER MUST NOT turn left.
- TURN-SIGN-03: WHEN facing a red light at an intersection with a no-right-turn-on-red sign, the DRIVER MUST NOT turn right.
- TURN-SIGN-04: WHEN lane-use arrow signs are shown above the road or on the pavement before an intersection OR a white arrow is painted on the DRIVER's lane, the DRIVER MUST travel in the direction shown for the DRIVER's lane.
- TURN-USER-01: WHEN turning at an intersection across a CROSSWALK, the DRIVER MUST watch for PEDESTRIANS crossing.
- TURN-UT-01: WHEN needing to turn around to go in the opposite direction, the DRIVER SHOULD drive around the block, UNLESS driving around the block is not possible.
- TURN-UT-02: WHEN about to make a U-TURN, the DRIVER MUST check that there is no sign prohibiting it.
- TURN-UT-06: WHEN starting a U-TURN, the DRIVER MUST signal for a right turn, check the mirror and over the shoulder, pull over to the right side of the road and stop.
- TURN-UT-07: WHEN stopped at the right side of the road to make a U-TURN, the DRIVER MUST signal a left turn and, when traffic is clear in both directions, move forward and turn quickly and sharply into the opposite lane, checking for traffic while turning.
- TURN-UT-09: WHEN about to make a THREE-POINT TURN, the DRIVER MUST stop at the far right side of the road, parallel to the curb and not more than 30 centimetres away, or as far as possible off the travelled part of the road if there is no curb, without blocking an entrance or other traffic.
- TURN-UT-10: WHEN making a THREE-POINT TURN, the DRIVER MUST signal left and, when the way is clear in both directions, move forward slowly and smoothly turning the wheel sharply left to the far side of the road and stop; shift into reverse, signal right, check the way is still clear and back up slowly turning the wheel sharply right to the other side and stop; then shift to forward gear, check traffic and drive forward when the way is clear.
- TURN-UT-11: WHEN making a THREE-POINT TURN, the DRIVER MUST use the whole road, reverse only once, and not reverse over the edge or shoulder of the road or into the curb.
- TURN-UT-12: WHEN making a THREE-POINT TURN, the DRIVER MUST check the mirrors and BLIND SPOT just before starting, wait until the way is clear or traffic has stopped to let the DRIVER turn, and check traffic in both directions each time the vehicle stops.
- TURN-TOW-01: WHEN making a right turn, the DRIVER towing a trailer MUST check traffic, look in the right mirror, signal and slow down, and for a sharp turn move ahead until the front wheels are well ahead of the curb before turning right.
- TURN-TOW-02: WHEN making a left turn at an intersection, the DRIVER towing a trailer MUST check traffic, signal, proceed slowly and swing wide by driving well into the intersection before turning.

## Duplicates (0)

None.

## Out of scope (7)

- C5 (TURN-GEN-05): WHEN turning the steering wheel, the DRIVER MUST NOT turn the wheel with one finger or the flat palm of their hand. — hand position on the steering wheel is a human-only action
- C27 (TURN-RND-03): WHEN on the approach to the yield line at the entrance of a ROUNDABOUT, the DRIVER MUST slow down and watch for pedestrians. — entering a roundabout is out of scope per scope notes
- C28 (TURN-RND-04): WHEN preparing to enter a ROUNDABOUT, the DRIVER MUST yield the right-of-way to traffic already in the ROUNDABOUT. — entering a roundabout is out of scope per scope notes
- C29 (TURN-RND-05): WHEN entering a ROUNDABOUT, the DRIVER MUST enter only when there is an adequate gap in the circulating traffic flow. — entering a roundabout is out of scope per scope notes
- C30 (TURN-RND-06): WHEN in a ROUNDABOUT, the DRIVER MUST keep to the right of the central island and travel in a counter-clockwise direction. — circulating in a roundabout is out of scope per scope notes
- C31 (TURN-RND-07): WHEN in a ROUNDABOUT, the DRIVER MUST NOT stop, UNLESS it is necessary to avoid a collision. — circulating in a roundabout is out of scope per scope notes
- C32 (TURN-RND-08): WHEN in a ROUNDABOUT, the DRIVER MUST NOT change lanes. — circulating in a roundabout is out of scope per scope notes

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (36)

- TURN-GEN-04 ← C39
- TURN-GEN-05 ← C3
- TURN-GEN-24 ← C45
- TURN-RT-01 ← C6
- TURN-RT-03 ← C7
- TURN-RT-04 ← C8, C42
- TURN-RT-05 ← C9
- TURN-RT-06 ← C41
- TURN-RT-08 ← C44
- TURN-RT-09 ← C10
- TURN-LT-01 ← C12
- TURN-LT-02 ← C2, C13
- TURN-LT-03 ← C40
- TURN-LT-04 ← C43
- TURN-LT-05 ← C14
- TURN-LT-07 ← C16
- TURN-LT-11 ← C18
- TURN-LT-13 ← C20
- TURN-LT-15 ← C24
- TURN-LTL-01 ← C21
- TURN-LTL-02 ← C22
- TURN-LTL-03 ← C22
- TURN-LTL-04 ← C22
- TURN-SIG-01 ← C46
- TURN-SIG-02 ← C40, C41
- TURN-SIG-03 ← C47
- TURN-SIG-04 ← C48
- TURN-SIG-06 ← C49
- TURN-SIG-09 ← C50
- TURN-SIG-10 ← C51
- TURN-RBT-01 ← C25, C26
- TURN-RBT-02 ← C25
- TURN-UT-03 ← C37
- TURN-UT-04 ← C35
- TURN-UT-05 ← C36
- TURN-UT-08 ← C38

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| BICYCLE | (no gold equivalent) |
| LEFT-TURN LANE | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
| U-TURN | U-TURN |
| THREE-POINT TURN | THREE-POINT TURN |
