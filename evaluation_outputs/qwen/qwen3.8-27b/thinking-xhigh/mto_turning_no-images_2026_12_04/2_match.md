# Semantic match: mto_turning_no-images_2026_12_04

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/mto_turning_no-images_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | mto · turning · no-images |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-042006-eval-match-all-mto-turning` |
| Gold rules | 48 covered, 10 partial, 40 missing |
| Extracted rules (63) | 49 match, 0 conflict, 2 duplicate, 5 out of scope, 7 extra |

## Partial gold rules (10)

- **TURN-GEN-21** (exception; conditions and exceptions): C52 has no exception; gold adds "UNLESS the turn is a right turn AND the right-hand lane ... is blocked".
  - gold: WHEN making a turn, the DRIVER MUST turn into the lane on the intersecting road that corresponds to the lane turned from, without going over any lane markings or curbs, UNLESS the turn is a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons.
  - C52 (TURN-PROC-05): WHEN completing a turn, the DRIVER MUST end the turn in the lane that corresponds to the lane turned from, without going over any lane markings or curbs.
- **TURN-RT-02** (exception; conditions and exceptions): C15 and C5 lack gold's "UNLESS signs or pavement markings indicate otherwise".
  - gold: WHEN preparing to turn right, the DRIVER MUST move into the far right lane when the way is clear, or keep as far to the right of the road as possible if the right-hand lane is not marked, UNLESS signs or pavement markings indicate otherwise.
  - C15 (TURN-RGT-04): WHEN making a right turn, the DRIVER MUST move into the right-hand lane when the way is clear, keep as far to the right of the road as possible if the right-hand lane is not marked, look ahead, left, right and left again before starting the turn, and check the right rear blind spot.
  - C5 (TURN-GEN-05): WHEN about to make a turn AND the way is clear, the DRIVER MUST move into the proper lane, the far right lane for a right turn or the far left lane in the DRIVER's direction for a left turn.
- **TURN-RT-04** (condition; scope): C12 limits to "at an intersection" and a CYCLIST; gold covers any right turn, "CYCLISTS and other smaller vehicles" in bike lanes, sidewalks.
  - gold: WHEN turning right, the DRIVER MUST check the mirrors and the right rear BLIND SPOT for CYCLISTS and other smaller vehicles, including CYCLISTS approaching from behind in a BIKE LANE, on a sidewalk or on a trail, so as not to cut them off.
  - C12 (TURN-RGT-01): WHEN turning right at an intersection, the DRIVER MUST check the mirrors and the blind spot to the right so as not to cut off a CYCLIST.
  - C15 (TURN-RGT-04): WHEN making a right turn, the DRIVER MUST move into the right-hand lane when the way is clear, keep as far to the right of the road as possible if the right-hand lane is not marked, look ahead, left, right and left again before starting the turn, and check the right rear blind spot.
- **TURN-RT-07** (exception; conditions and exceptions): C17 lacks gold's exception "OR signs or pavement markings indicate otherwise".
  - gold: WHEN completing a right turn AND it is safe, the DRIVER MUST turn into the right-hand lane of the road being entered, UNLESS that lane is blocked by parked vehicles or cannot be used for other reasons OR signs or pavement markings indicate otherwise.
  - C17 (TURN-RGT-06): WHEN making a right turn AND it is safe, the DRIVER MUST complete the turn into the right-hand lane of the road entered.
  - C20 (TURN-RGT-09): WHEN turning right onto a road AND the right lane is blocked by parked vehicles or cannot be used, the DRIVER MUST move directly to the next available lane.
- **TURN-LTL-05** (action; scope): C47 forbids only "passing"; gold forbids using the lane "for anything other than left turns".
  - gold: WHEN on a road with a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use that lane for anything other than left turns.
  - C47 (TURN-LT-04): WHEN in a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use the lane for passing.
- **TURN-SIG-08** (strength; strength): C41 says "MAY complete the turn"; gold says "MUST complete the turn when it is safe".
  - gold: WHEN the light turns red while the DRIVER is in the intersection making a left turn, the DRIVER MUST complete the turn when it is safe.
  - C41 (TURN-SIG-07): WHEN in the intersection completing a turn AND the light turns red or yellow, the DRIVER MAY complete the turn when it is safe.
- **TURN-SIG-11** (strength; strength): C41 says "MAY complete the turn" on yellow; gold says "MUST complete the turn with caution".
  - gold: WHEN turning left at a FULLY PROTECTED LEFT TURN AND the left-turn light turns yellow while the DRIVER is in the intersection, the DRIVER MUST complete the turn with caution.
  - C41 (TURN-SIG-07): WHEN in the intersection completing a turn AND the light turns red or yellow, the DRIVER MAY complete the turn when it is safe.
- **TURN-SIGN-04** (condition; conditions and exceptions): C11 covers only "a white arrow ... painted on the lane"; gold also covers "lane-use arrow signs ... above the road".
  - gold: WHEN lane-use arrow signs are shown above the road or on the pavement before an intersection OR a white arrow is painted on the DRIVER's lane, the DRIVER MUST travel in the direction shown for the DRIVER's lane.
  - C11 (TURN-GEN-11): WHEN a white arrow is painted on the lane, the DRIVER MAY ONLY move in the direction of the arrow.
- **TURN-RBT-03** (action; faithfulness): C62 only requires "the right-turn signal"; gold also requires to "watch for PEDESTRIANS when exiting".
  - gold: WHEN in a roundabout AND the DRIVER has passed the exit before the one the DRIVER wants, the DRIVER MUST use the right-turn signal, and watch for PEDESTRIANS when exiting.
  - C62 (TURN-RND-03): WHEN in a ROUNDABOUT AND the DRIVER has passed the exit before the intended exit, the DRIVER MUST use the right-turn signal to show intent to exit.
- **TURN-UT-10** (condition; conditions and exceptions): C59 moves forward without "when the way is clear in both directions" as gold requires before the first movement.
  - gold: WHEN making a THREE-POINT TURN, the DRIVER MUST signal left and, when the way is clear in both directions, move forward slowly and smoothly turning the wheel sharply left to the far side of the road and stop; shift into reverse, signal right, check the way is still clear and back up slowly turning the wheel sharply right to the other side and stop; then shift to forward gear, check traffic and drive forward when the way is clear.
  - C59 (TURN-TP3-02): WHEN making a THREE-POINT TURN, the DRIVER MUST start from the far right side of the road, signal a left turn, move forward turning sharply left to the far side and stop, shift into reverse, signal a right turn, back slowly to the other side while checking that the way is clear, stop, then drive forward when the way is clear.

## Conflicting extracted rules (0)


## Missing gold rules (40)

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
- TURN-GEN-26: WHEN entering a road from a private road or driveway, the DRIVER MUST yield to vehicles on the road and PEDESTRIANS on the sidewalk.
- TURN-RT-08: WHEN a right turn at a corner or driveway requires entering or crossing a BIKE LANE, the DRIVER MUST take extra care, enter the BIKE LANE only after ensuring it can be done safely, and then make the turn.
- TURN-RT-13: WHEN a LARGE VEHICLE in front is making a right turn, the DRIVER MUST stay well back until the LARGE VEHICLE has completely cleared the lane and not move up into the space that opens up in the right lane.
- TURN-LT-08: WHEN the DRIVER has turned left behind a motorcycle, bicycle, limited-speed motorcycle or moped (the smaller vehicle) and is still behind it, the DRIVER MUST NOT pass the smaller vehicle, UNLESS the smaller vehicle has moved right.
- TURN-LT-09: WHEN turning left in front of an oncoming motorcycle with its turn signal on, the DRIVER MUST make sure the motorcyclist is actually turning before turning.
- TURN-LT-10: WHEN turning left from a two-way road onto a two-way road, the DRIVER MUST turn from the lane closest to the centre line to the lane just right of the centre line, following a smooth arc, then move into the right curb lane when possible.
- TURN-LT-11: WHEN turning left from a two-way road onto a one-way road, the DRIVER MUST turn from the lane closest to the centre line to the left curb lane.
- TURN-LT-12: WHEN turning left from a one-way road onto a two-way road, the DRIVER MUST turn from the left curb lane to the lane just right of the centre line, then move into the right curb lane when possible.
- TURN-LT-13: WHEN turning left from a one-way road onto a one-way road, the DRIVER MUST turn from the left curb lane to the left curb lane.
- TURN-LT-17: WHEN a LARGE VEHICLE in front is making a left turn where there are two left-turning lanes, the DRIVER MUST stay well back until the LARGE VEHICLE has cleared the left turn and not drive up into the left one of the two left-turning lanes.
- TURN-LT-18: WHEN turning left where a left-turn lane is available, the CYCLIST MAY make the left turn from the left-turn lane.
- TURN-SIGN-01: WHEN at an intersection with a no-left-turn sign, the DRIVER MUST NOT turn left at the intersection.
- TURN-SIGN-02: WHEN a no-left-turn sign shows times or days AND the current time and day are within those shown, the DRIVER MUST NOT turn left.
- TURN-SIGN-03: WHEN facing a red light at an intersection with a no-right-turn-on-red sign, the DRIVER MUST NOT turn right.
- TURN-RBT-04: WHEN exiting a multi-lane roundabout, the DRIVER MUST stay to the left if the DRIVER entered from the left lane, or stay to the right if the DRIVER entered from the right lane, and watch for vehicles on the right that continue to circulate when exiting from the left lane.
- TURN-USER-01: WHEN turning at an intersection across a CROSSWALK, the DRIVER MUST watch for PEDESTRIANS crossing.
- TURN-UT-01: WHEN needing to turn around to go in the opposite direction, the DRIVER SHOULD drive around the block, UNLESS driving around the block is not possible.
- TURN-UT-03: WHEN a sign prohibits U-TURNS, the DRIVER MUST NOT make a U-TURN.
- TURN-UT-09: WHEN about to make a THREE-POINT TURN, the DRIVER MUST stop at the far right side of the road, parallel to the curb and not more than 30 centimetres away, or as far as possible off the travelled part of the road if there is no curb, without blocking an entrance or other traffic.
- TURN-UT-11: WHEN making a THREE-POINT TURN, the DRIVER MUST use the whole road, reverse only once, and not reverse over the edge or shoulder of the road or into the curb.
- TURN-UT-12: WHEN making a THREE-POINT TURN, the DRIVER MUST check the mirrors and BLIND SPOT just before starting, wait until the way is clear or traffic has stopped to let the DRIVER turn, and check traffic in both directions each time the vehicle stops.
- TURN-TOW-01: WHEN making a right turn, the DRIVER towing a trailer MUST check traffic, look in the right mirror, signal and slow down, and for a sharp turn move ahead until the front wheels are well ahead of the curb before turning right.
- TURN-TOW-02: WHEN making a left turn at an intersection, the DRIVER towing a trailer MUST check traffic, signal, proceed slowly and swing wide by driving well into the intersection before turning.

## Duplicates (2)

- C9 (TURN-GEN-09): WHEN making a turn, the DRIVER SHOULD NOT brake and steer at the same time. — weaker repeat of C6's finish-braking-before-steering
- C54 (TURN-UTR-02): WHEN making a U-TURN, the DRIVER MUST be able to see well in both directions. — vaguer repeat of C56's visibility requirement

## Out of scope (5)

- C2 (TURN-GEN-02): WHEN about to make a turn AND the turn signals and brake lights are not working, the DRIVER MUST use hand and arm signals. — hand-and-arm signals are human-only actions
- C8 (TURN-GEN-08): WHEN turning the steering wheel, the DRIVER MUST NOT turn the steering wheel with one finger or the flat palm of the hand. — hand position on the steering wheel
- C49 (TURN-PROC-02): WHEN slowing down for a turn in a vehicle with a manual transmission, the DRIVER MUST NOT coast with the foot on the clutch pedal. — manual transmission clutch use is a human gear-shifting task
- C50 (TURN-PROC-03): WHEN making a turn, the DRIVER MUST use both hands to turn the steering wheel throughout the turn, UNLESS the DRIVER has a disability that prevents using both hands. — hand positions on the steering wheel
- C51 (TURN-PROC-04): WHEN making a turn in a vehicle with a manual transmission, the DRIVER MUST NOT shift gears during the turn, UNLESS the vehicle has just started moving and is not well into the turn OR the intersection is wider than four lanes and not shifting would slow other traffic. — manual gear shifting

## Extra (no gold equivalent) (7)

- C3 (TURN-GEN-03): WHEN driving through an intersection, the DRIVER SHOULD scan for CYCLISTS waiting to turn left.
- C7 (TURN-GEN-07): WHEN completing a turn, the DRIVER MUST gradually increase speed as the turn is completed.
- C28 (TURN-LFT-08): WHEN making a left turn, the DRIVER SHOULD turn from the lane closest to the centre line to the lane right of the centre line following a smooth arc, then move into the right curb lane when possible.
- C29 (TURN-LFT-09): WHEN making a left turn, the DRIVER SHOULD turn from the lane closest to the centre line to the left curb lane.
- C30 (TURN-LFT-10): WHEN making a left turn, the DRIVER SHOULD turn from the left curb lane to the lane just right of the centre line, then move into the right curb lane when possible.
- C31 (TURN-LFT-11): WHEN making a left turn, the DRIVER SHOULD turn from the left curb lane to the left curb lane.
- C63 (TURN-RND-04): WHEN exiting a ROUNDABOUT from the left lane, the DRIVER SHOULD watch for vehicles on the right that continue to circulate around the ROUNDABOUT.

## Covered gold rules (48)

- TURN-GEN-01 ← C4
- TURN-GEN-02 ← C1
- TURN-GEN-03 ← C4
- TURN-GEN-05 ← C6
- TURN-GEN-06 ← C6
- TURN-GEN-24 ← C10
- TURN-GEN-25 ← C48
- TURN-RT-01 ← C14
- TURN-RT-03 ← C15
- TURN-RT-05 ← C16
- TURN-RT-06 ← C13
- TURN-RT-09 ← C33
- TURN-RT-10 ← C33
- TURN-RT-11 ← C18
- TURN-RT-12 ← C19
- TURN-RT-14 ← C20
- TURN-LT-01 ← C23
- TURN-LT-02 ← C24
- TURN-LT-03 ← C22
- TURN-LT-04 ← C21
- TURN-LT-05 ← C25
- TURN-LT-06 ← C26
- TURN-LT-07 ← C27
- TURN-LT-14 ← C32
- TURN-LT-15 ← C34
- TURN-LT-16 ← C34
- TURN-LTL-01 ← C44
- TURN-LTL-02 ← C45
- TURN-LTL-03 ← C45
- TURN-LTL-04 ← C45, C46
- TURN-SIG-01 ← C35
- TURN-SIG-02 ← C36
- TURN-SIG-03 ← C37
- TURN-SIG-04 ← C38
- TURN-SIG-05 ← C39
- TURN-SIG-06 ← C39
- TURN-SIG-07 ← C40
- TURN-SIG-09 ← C42
- TURN-SIG-10 ← C43
- TURN-SIG-12 ← C39
- TURN-RBT-01 ← C61, C60
- TURN-RBT-02 ← C60
- TURN-UT-02 ← C53
- TURN-UT-04 ← C56
- TURN-UT-05 ← C55
- TURN-UT-06 ← C57
- TURN-UT-07 ← C57
- TURN-UT-08 ← C58

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PEDESTRIAN | PEDESTRIAN |
| CYCLIST | CYCLIST |
| MOTORCYCLE | (no gold equivalent) |
| LEFT-TURN LANE | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| U-TURN | U-TURN |
| THREE-POINT TURN | THREE-POINT TURN |
| ROUNDABOUT | (no gold equivalent) |
