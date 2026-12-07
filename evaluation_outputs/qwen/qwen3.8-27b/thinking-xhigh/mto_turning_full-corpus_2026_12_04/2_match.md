# Semantic match: mto_turning_full-corpus_2026_12_04

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/mto_turning_full-corpus_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | mto · turning · full-corpus |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-042006-eval-match-all-mto-turning` |
| Gold rules | 58 covered, 6 partial, 34 missing |
| Extracted rules (70) | 58 match, 0 conflict, 2 duplicate, 7 out of scope, 3 extra |

## Partial gold rules (6)

- **TURN-RT-02** (exception; conditions and exceptions): C15 has no exception; gold adds "UNLESS signs or pavement markings indicate otherwise".
  - gold: WHEN preparing to turn right, the DRIVER MUST move into the far right lane when the way is clear, or keep as far to the right of the road as possible if the right-hand lane is not marked, UNLESS signs or pavement markings indicate otherwise.
  - C15 (TURN-RIGHT-02): WHEN the DRIVER makes a RIGHT TURN, the DRIVER MUST move into the right-hand lane when the way is clear, and if the right-hand lane is not marked keep as far to the right of the road as possible.
- **TURN-RT-07** (exception; conditions and exceptions): C17 lacks gold's exception "OR signs or pavement markings indicate otherwise"; blocked-lane case is in C21.
  - gold: WHEN completing a right turn AND it is safe, the DRIVER MUST turn into the right-hand lane of the road being entered, UNLESS that lane is blocked by parked vehicles or cannot be used for other reasons OR signs or pavement markings indicate otherwise.
  - C17 (TURN-RIGHT-04): WHEN the DRIVER completes a RIGHT TURN, the DRIVER MUST complete the TURN into the right-hand lane of the road entered.
  - C21 (TURN-RIGHT-08): WHEN the DRIVER makes a RIGHT TURN onto a road where the right-hand lane is blocked or cannot be used, the DRIVER MUST move directly into the next available lane.
- **TURN-LT-02** (exception; conditions and exceptions): C23 says only "far left lane"; gold allows "or the lane that signs or pavement markings indicate".
  - gold: WHEN preparing to turn left, the DRIVER MUST move into the far left lane in the DRIVER's direction, or the lane that signs or pavement markings indicate, once the way is clear, and look ahead, behind, left, right and left again and check the BLIND SPOTS.
  - C23 (TURN-LEFT-02): WHEN the DRIVER makes a LEFT TURN, the DRIVER MUST move into the far left lane when the way is clear, look ahead, behind, left, right and left again, check the blind spots, and make the TURN when the way is clear.
- **TURN-SIG-06** (condition; conditions and exceptions): C42 applies only when the driver "has started the TURN"; gold applies to any driver turning left facing the yellow arrow.
  - gold: WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow, the DRIVER turning left MUST stop, UNLESS the DRIVER cannot stop safely.
  - C42 (TURN-LIGHT-06): WHEN the DRIVER faces a YELLOW ARROW and has started the TURN, the DRIVER MUST stop if it can be done safely, and if it cannot complete the TURN with caution.
- **TURN-USER-01** (strength; strength): C4 says "SHOULD be aware of PEDESTRIANS"; gold says "MUST watch for PEDESTRIANS crossing".
  - gold: WHEN turning at an intersection across a CROSSWALK, the DRIVER MUST watch for PEDESTRIANS crossing.
  - C4 (TURN-GEN-04): WHEN the DRIVER makes a TURN at a CROSSWALK, the DRIVER SHOULD be aware of PEDESTRIANS in the CROSSWALK.
- **TURN-UT-06** (action; faithfulness): C60 omits gold's "check the mirror and over the shoulder" before pulling over to start the U-turn.
  - gold: WHEN starting a U-TURN, the DRIVER MUST signal for a right turn, check the mirror and over the shoulder, pull over to the right side of the road and stop.
  - C60 (TURN-UTURN-04): WHEN the DRIVER makes a U-TURN, the DRIVER MUST signal a RIGHT TURN, pull over to the right side of the road and stop, then signal a LEFT TURN and when traffic is clear in both directions turn into the opposite lane, checking for traffic as the DRIVER turns.

## Conflicting extracted rules (0)


## Missing gold rules (34)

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
- TURN-RT-08: WHEN a right turn at a corner or driveway requires entering or crossing a BIKE LANE, the DRIVER MUST take extra care, enter the BIKE LANE only after ensuring it can be done safely, and then make the turn.
- TURN-RT-13: WHEN a LARGE VEHICLE in front is making a right turn, the DRIVER MUST stay well back until the LARGE VEHICLE has completely cleared the lane and not move up into the space that opens up in the right lane.
- TURN-LT-08: WHEN the DRIVER has turned left behind a motorcycle, bicycle, limited-speed motorcycle or moped (the smaller vehicle) and is still behind it, the DRIVER MUST NOT pass the smaller vehicle, UNLESS the smaller vehicle has moved right.
- TURN-LT-09: WHEN turning left in front of an oncoming motorcycle with its turn signal on, the DRIVER MUST make sure the motorcyclist is actually turning before turning.
- TURN-LT-14: WHEN having turned left onto a multi-lane road, the DRIVER MUST return to normal traffic speed and move into the curb lane when it is safe to do so.
- TURN-LT-17: WHEN a LARGE VEHICLE in front is making a left turn where there are two left-turning lanes, the DRIVER MUST stay well back until the LARGE VEHICLE has cleared the left turn and not drive up into the left one of the two left-turning lanes.
- TURN-LT-18: WHEN turning left where a left-turn lane is available, the CYCLIST MAY make the left turn from the left-turn lane.
- TURN-RBT-01: WHEN approaching a multi-lane roundabout intending to turn left, the DRIVER MUST NOT enter the roundabout from the right lane.
- TURN-RBT-02: WHEN approaching a multi-lane roundabout intending to turn right, the DRIVER MUST use the right lane.
- TURN-RBT-03: WHEN in a roundabout AND the DRIVER has passed the exit before the one the DRIVER wants, the DRIVER MUST use the right-turn signal, and watch for PEDESTRIANS when exiting.
- TURN-RBT-04: WHEN exiting a multi-lane roundabout, the DRIVER MUST stay to the left if the DRIVER entered from the left lane, or stay to the right if the DRIVER entered from the right lane, and watch for vehicles on the right that continue to circulate when exiting from the left lane.
- TURN-UT-01: WHEN needing to turn around to go in the opposite direction, the DRIVER SHOULD drive around the block, UNLESS driving around the block is not possible.
- TURN-UT-09: WHEN about to make a THREE-POINT TURN, the DRIVER MUST stop at the far right side of the road, parallel to the curb and not more than 30 centimetres away, or as far as possible off the travelled part of the road if there is no curb, without blocking an entrance or other traffic.
- TURN-UT-11: WHEN making a THREE-POINT TURN, the DRIVER MUST use the whole road, reverse only once, and not reverse over the edge or shoulder of the road or into the curb.
- TURN-UT-12: WHEN making a THREE-POINT TURN, the DRIVER MUST check the mirrors and BLIND SPOT just before starting, wait until the way is clear or traffic has stopped to let the DRIVER turn, and check traffic in both directions each time the vehicle stops.
- TURN-TOW-01: WHEN making a right turn, the DRIVER towing a trailer MUST check traffic, look in the right mirror, signal and slow down, and for a sharp turn move ahead until the front wheels are well ahead of the curb before turning right.
- TURN-TOW-02: WHEN making a left turn at an intersection, the DRIVER towing a trailer MUST check traffic, signal, proceed slowly and swing wide by driving well into the intersection before turning.

## Duplicates (2)

- C3 (TURN-GEN-03): WHEN the DRIVER has signalled a TURN, the DRIVER MUST move only when it is safe to do so. — repeats C55's move-only-when-clear after signalling
- C33 (TURN-LEFT-12): WHEN the DRIVER is in a LEFT TURN lane, the DRIVER MUST NOT use the lane for passing. — no-passing use is already covered by C68's left-turns-only rule

## Out of scope (7)

- C2 (TURN-GEN-02): WHEN the DRIVER's TURN SIGNAL and brake lights are not working, the DRIVER MUST use a HAND SIGNAL to indicate the TURN. — hand-and-arm signals are human-only actions
- C11 (TURN-GEN-11): WHEN the DRIVER makes a TURN, the DRIVER MUST keep both hands on the steering wheel. — hand positions on the wheel are human-only
- C12 (TURN-GEN-12): WHEN the DRIVER makes a TURN, the DRIVER of a manual-transmission vehicle MUST NOT shift gears during the TURN. — manual gear shifting is human-only
- C48 (TURN-YIELD-01): WHEN a vehicle has already approached an UNCONTROLLED INTERSECTION before the DRIVER, the DRIVER MUST yield the right-of-way to that vehicle. — uncontrolled-intersection right-of-way, not turning
- C49 (TURN-YIELD-02): WHEN two vehicles arrive at an UNCONTROLLED INTERSECTION at the same time, the DRIVER MUST yield the right-of-way to the vehicle on the right if the DRIVER is on the left. — uncontrolled-intersection right-of-way, not turning
- C50 (TURN-YIELD-03): WHEN the DRIVER and other vehicles come to a complete stop at an INTERSECTION with STOP SIGNS at all corners, the DRIVER MUST yield the right-of-way to the first vehicle to stop, and if two vehicles stop at the same time yield to the vehicle on the right. — all-way stop right-of-way, not turning
- C56 (TURN-YIELD-09): WHEN the INTERSECTION ahead is blocked with traffic, the DRIVER MUST stop before entering and wait until the traffic moves on, UNLESS the DRIVER is turning left or right. — scope notes exclude the turning exception to the blocked-intersection rule

## Extra (no gold equivalent) (3)

- C7 (TURN-GEN-07): WHEN the TURN is sharp, the DRIVER SHOULD drive more slowly.
- C8 (TURN-GEN-08): WHEN the DRIVER completes a TURN, the DRIVER MUST gradually increase speed.
- C9 (TURN-GEN-09): WHEN the DRIVER makes a TURN, the DRIVER SHOULD NOT brake and steer at the same time.

## Covered gold rules (58)

- TURN-GEN-01 ← C5
- TURN-GEN-02 ← C1
- TURN-GEN-03 ← C55
- TURN-GEN-05 ← C6
- TURN-GEN-06 ← C6
- TURN-GEN-21 ← C13, C21
- TURN-GEN-24 ← C70
- TURN-GEN-25 ← C10
- TURN-GEN-26 ← C54
- TURN-RT-01 ← C14
- TURN-RT-03 ← C16
- TURN-RT-04 ← C18, C16, C53
- TURN-RT-05 ← C16
- TURN-RT-06 ← C52
- TURN-RT-09 ← C35
- TURN-RT-10 ← C35
- TURN-RT-11 ← C19
- TURN-RT-12 ← C20
- TURN-RT-14 ← C21
- TURN-LT-01 ← C22
- TURN-LT-03 ← C51
- TURN-LT-04 ← C34
- TURN-LT-05 ← C24
- TURN-LT-06 ← C25
- TURN-LT-07 ← C26
- TURN-LT-10 ← C27
- TURN-LT-11 ← C28
- TURN-LT-12 ← C29
- TURN-LT-13 ← C30
- TURN-LT-15 ← C36
- TURN-LT-16 ← C36
- TURN-LTL-01 ← C31
- TURN-LTL-02 ← C32
- TURN-LTL-03 ← C32
- TURN-LTL-04 ← C32
- TURN-LTL-05 ← C68
- TURN-SIG-01 ← C37
- TURN-SIG-02 ← C38
- TURN-SIG-03 ← C39
- TURN-SIG-04 ← C40
- TURN-SIG-05 ← C41
- TURN-SIG-07 ← C43
- TURN-SIG-08 ← C44
- TURN-SIG-09 ← C45
- TURN-SIG-10 ← C46
- TURN-SIG-11 ← C47
- TURN-SIG-12 ← C42
- TURN-SIGN-01 ← C63
- TURN-SIGN-02 ← C66
- TURN-SIGN-03 ← C65
- TURN-SIGN-04 ← C67, C69
- TURN-UT-02 ← C57
- TURN-UT-03 ← C64
- TURN-UT-04 ← C58
- TURN-UT-05 ← C59
- TURN-UT-07 ← C60
- TURN-UT-08 ← C61
- TURN-UT-10 ← C62

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| RIGHT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| INTERSECTION | (no gold equivalent) |
| UNCONTROLLED INTERSECTION | (no gold equivalent) |
| STOP SIGN | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| ONE-WAY ROAD | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| GREEN LIGHT | (no gold equivalent) |
| RED LIGHT | (no gold equivalent) |
| GREEN ARROW | (no gold equivalent) |
| YELLOW ARROW | (no gold equivalent) |
| FLASHING GREEN LIGHT | (no gold equivalent) |
| PEDESTRIAN | PEDESTRIAN |
| CYCLIST | CYCLIST |
| BIKE LANE | BIKE LANE |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
| TURN SIGNAL | (no gold equivalent) |
| HAND SIGNAL | (no gold equivalent) |
