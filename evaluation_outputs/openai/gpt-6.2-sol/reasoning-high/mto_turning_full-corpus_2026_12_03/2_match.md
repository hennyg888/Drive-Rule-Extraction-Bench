# Semantic match: mto_turning_full-corpus_2026_12_03

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/mto_turning_full-corpus_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | mto · turning · full-corpus |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-042006-eval-match-all-mto-turning` |
| Gold rules | 88 covered, 3 partial, 7 missing |
| Extracted rules (123) | 77 match, 0 conflict, 0 duplicate, 23 out of scope, 23 extra |

## Partial gold rules (3)

- **TURN-GEN-07** (condition; conditions and exceptions): C101 applies only to "an instructed left or right turn"; gold also covers "the stopping point for a THREE-POINT TURN".
  - gold: WHEN approaching an intersection to make a turn or approaching the stopping point for a THREE-POINT TURN, the DRIVER MUST look all around and check the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes or, if necessary, before pulling over to the right side of the road to stop.
  - C101 (TURN-TEST-01): WHEN approaching an instructed left or right turn, the DRIVER taking the Level Two road test MUST look all around before slowing, check traffic behind in the rearview and side mirrors, and check the BLIND SPOT over the shoulder before any lane change.
- **TURN-GEN-08** (condition; conditions and exceptions): C102 applies only to "an instructed left or right turn"; gold also covers "the stopping point for a THREE-POINT TURN".
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST turn on the signal before slowing down for the turn, UNLESS there are vehicles waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point.
  - C102 (TURN-TEST-02): WHEN approaching an instructed left or right turn, the DRIVER taking the Level Two road test MUST signal before slowing for the turn, UNLESS vehicles are waiting to enter from an intervening side road or driveway, in which case wait to signal until past those entrances.
- **TURN-GEN-25** (condition; conditions and exceptions): C102 applies only to "an instructed left or right turn"; gold also covers "the stopping point for a THREE-POINT TURN".
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN AND vehicles are waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point, the DRIVER MUST wait until past those entrances before signalling.
  - C102 (TURN-TEST-02): WHEN approaching an instructed left or right turn, the DRIVER taking the Level Two road test MUST signal before slowing for the turn, UNLESS vehicles are waiting to enter from an intervening side road or driveway, in which case wait to signal until past those entrances.

## Conflicting extracted rules (0)


## Missing gold rules (7)

- TURN-GEN-04: WHEN turning left or right at any intersection, the DRIVER MUST yield the RIGHT-OF-WAY.
- TURN-GEN-18: WHEN turning left or right at an intersection, the DRIVER MUST NOT make the turn in a way that forces another vehicle or PEDESTRIAN that has the RIGHT-OF-WAY to take action to avoid the DRIVER's vehicle.
- TURN-UT-08: WHEN on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view, the DRIVER MUST NOT make a THREE-POINT TURN.
- TURN-UT-09: WHEN about to make a THREE-POINT TURN, the DRIVER MUST stop at the far right side of the road, parallel to the curb and not more than 30 centimetres away, or as far as possible off the travelled part of the road if there is no curb, without blocking an entrance or other traffic.
- TURN-UT-10: WHEN making a THREE-POINT TURN, the DRIVER MUST signal left and, when the way is clear in both directions, move forward slowly and smoothly turning the wheel sharply left to the far side of the road and stop; shift into reverse, signal right, check the way is still clear and back up slowly turning the wheel sharply right to the other side and stop; then shift to forward gear, check traffic and drive forward when the way is clear.
- TURN-UT-11: WHEN making a THREE-POINT TURN, the DRIVER MUST use the whole road, reverse only once, and not reverse over the edge or shoulder of the road or into the curb.
- TURN-UT-12: WHEN making a THREE-POINT TURN, the DRIVER MUST check the mirrors and BLIND SPOT just before starting, wait until the way is clear or traffic has stopped to let the DRIVER turn, and check traffic in both directions each time the vehicle stops.

## Duplicates (0)

None.

## Out of scope (23)

- C2 (TURN-GEN-02): WHEN preparing to turn AND the vehicle's turn signals are not working, the DRIVER MUST signal with the left arm extended straight out for a left turn or with the left arm extended out and bent upward at a right angle for a right turn. — hand-and-arm signals are carried out by a human
- C5 (TURN-GEN-05): WHEN preparing to turn at an intersection AND able to make eye contact with a nearby PEDESTRIAN, CYCLIST or other driver, the DRIVER MUST make eye contact. — eye contact is a human-only action
- C12 (TURN-GEN-12): WHEN making a sharp turn, the DRIVER MUST use HAND-OVER-HAND STEERING. — hand positions and steering technique are human-only
- C13 (TURN-GEN-13): WHEN steering through a turn, the DRIVER MUST NOT turn the steering wheel with one finger or the flat palm of the hand. — hand technique on the steering wheel is human-only
- C59 (TURN-SIG-09): WHEN facing a flashing green traffic light, the PEDESTRIAN MUST NOT begin crossing, UNLESS a pedestrian signal directs the PEDESTRIAN to walk. — pedestrian crossing rule, not a driver turning rule
- C64 (TURN-SIG-14): WHEN facing a left-turn green arrow, the PEDESTRIAN MUST NOT begin crossing, UNLESS a pedestrian signal directs the PEDESTRIAN to walk. — scope notes exclude pedestrians not crossing on a left-turn arrow
- C84 (TURN-RND-05): WHEN approaching the entry yield line of a ROUNDABOUT, the DRIVER MUST slow down, stay in the chosen lane and watch for pedestrians. — scope notes exclude entering a roundabout
- C85 (TURN-RND-06): WHEN preparing to enter a ROUNDABOUT, the DRIVER MUST check vehicles and cyclists in the ROUNDABOUT and waiting to enter, look especially to the left, and YIELD to circulating traffic by adjusting speed or stopping at the yield sign if necessary. — scope notes exclude entering a roundabout
- C86 (TURN-RND-07): WHEN preparing to enter a ROUNDABOUT, the DRIVER MUST NOT enter, UNLESS there is an adequate gap in circulating traffic AND entry will not put the vehicle directly beside a circulating vehicle. — scope notes exclude entering a roundabout
- C87 (TURN-RND-08): WHEN driving within a ROUNDABOUT, the DRIVER MUST keep to the right of the central island and travel counter-clockwise. — scope notes exclude circulating in a roundabout
- C88 (TURN-RND-09): WHEN circulating within a ROUNDABOUT, the DRIVER MUST NOT stop, UNLESS stopping is necessary to avoid a collision. — scope notes exclude circulating in a roundabout
- C89 (TURN-RND-10): WHEN circulating within a ROUNDABOUT, the DRIVER MUST NOT change lanes. — scope notes exclude circulating in a roundabout
- C90 (TURN-RND-11): WHEN in the inside lane of a ROUNDABOUT AND the intended exit has been missed, the DRIVER MUST continue around until reaching that exit again. — scope notes exclude circulating in a roundabout
- C96 (TURN-RND-17): WHEN inside a ROUNDABOUT AND an emergency vehicle approaches, the DRIVER MUST take the intended exit and proceed beyond the traffic island before pulling over. — scope notes exclude pulling over for an emergency vehicle in a roundabout
- C97 (TURN-RND-18): WHEN approaching but not yet inside a ROUNDABOUT AND an emergency vehicle approaches, the DRIVER MUST pull over to the right if possible and wait until the emergency vehicle has passed. — scope notes exclude pulling over for an emergency vehicle at a roundabout
- C104 (TURN-TEST-04): WHEN slowing on the approach to an instructed turn, the DRIVER taking the Level Two road test in a vehicle with a manual transmission MAY downshift into a lower gear. — manual gear shifting is human-only
- C105 (TURN-TEST-05): WHEN slowing on the approach to an instructed turn, the DRIVER taking the Level Two road test in a vehicle with a manual transmission MUST NOT coast with a foot on the clutch pedal. — clutch use in manual transmission is human-only
- C114 (TURN-TEST-14): WHEN making an instructed turn, the DRIVER taking the Level Two road test MUST use both hands to operate the steering wheel throughout the turn, UNLESS a disability prevents the DRIVER from using both hands. — hand positions on the wheel are human-only
- C115 (TURN-TEST-15): WHEN making an instructed turn, the DRIVER taking the Level Two road test in a vehicle with a manual transmission MUST NOT shift gears during the turn, UNLESS a shift is needed immediately after the vehicle starts moving but before it is well into the turn OR the intersection is wider than four lanes and not shifting would slow other traffic. — manual gear shifting is human-only
- C120 (TURN-SNOW-01): WHEN turning left or right, the DRIVER of a snowmobile MUST use body weight to control balance and lean in the intended turn direction. — snowmobile body-weight leaning is human-only and not a road vehicle
- C121 (TURN-SNOW-02): WHEN preparing to turn on hard-packed snow or ice, the DRIVER of a snowmobile MUST reduce speed. — snowmobile operation, not motor vehicle on the road
- C122 (TURN-SNOW-03): WHEN preparing to turn left, the DRIVER of a snowmobile MUST signal well before the turn by extending the left arm straight out and pointing in the turn direction, making sure others can see the signal. — hand-and-arm signal for snowmobiles
- C123 (TURN-SNOW-04): WHEN preparing to turn right, the DRIVER of a snowmobile MUST signal well before the turn by raising the left arm to shoulder height with the elbow bent upward, making sure others can see the signal. — hand-and-arm signal for snowmobiles

## Extra (no gold equivalent) (23)

- C11 (TURN-GEN-11): WHEN choosing a speed for a turn, the DRIVER SHOULD take sharper turns more slowly.
- C16 (TURN-GEN-16): WHEN turning on a slippery road, the DRIVER MUST drive at a reduced speed and steer gently without abrupt braking or acceleration.
- C39 (TURN-CTRL-01): WHEN preparing to turn AND a police officer is directing traffic, the DRIVER MUST follow the officer's directions even if they differ from traffic lights or signs.
- C40 (TURN-CTRL-02): WHEN approaching a turn at an intersection controlled by a yield sign on the approach, the DRIVER MUST slow down, stop if necessary, YIELD to traffic in or close to the intersection or on the intersecting road, and turn only when the way is clear.
- C41 (TURN-CTRL-03): WHEN preparing to turn at an intersection without signs or lights, the DRIVER MUST YIELD to a vehicle approaching the intersection before the DRIVER and to a vehicle approaching from the right at the same time.
- C42 (TURN-CTRL-04): WHEN stopped to turn at an intersection with stop signs at all corners, the DRIVER MUST YIELD to vehicles that came to a complete stop first and to a vehicle on the right that stopped at the same time.
- C44 (TURN-CTRL-06): WHEN stopped at a stop sign to make a turn, the DRIVER MUST NOT enter the intersection to turn, UNLESS the way is clear.
- C45 (TURN-CTRL-07): WHEN a school-crossing guard displays a red and white stop sign at a crossing the intended turn would traverse, the DRIVER MUST stop before the crossing and remain stopped until everyone including the guard has cleared the entire roadway and it is safe to proceed.
- C46 (TURN-CTRL-08): WHEN the intended turn would cross a PEDESTRIAN CROSSOVER AND a PEDESTRIAN is crossing, the DRIVER or CYCLIST MUST stop before the line, YIELD and wait until pedestrians have completely crossed the roadway and are safely on the sidewalk.
- C50 (TURN-CTRL-12): WHEN turning onto a road marked by a one-way sign, the DRIVER MUST NOT enter against the direction of the sign's arrow.
- C51 (TURN-SIG-01): WHEN waiting to turn at an intersection AND the traffic signal requires a stop on an approach with a BIKE BOX, the DRIVER MUST stop behind the BIKE BOX rather than in it.
- C53 (TURN-SIG-03): WHEN approaching a turn AND the controlling light turns steady yellow AND the DRIVER can stop safely, the DRIVER MUST stop before entering the intersection.
- C54 (TURN-SIG-04): WHEN approaching a turn AND the controlling light turns steady yellow AND the DRIVER cannot stop safely, the DRIVER MUST proceed with caution.
- C55 (TURN-SIG-05): WHEN stopped at a steady red light controlling the intended turn, the DRIVER MUST wait until the controlling signal permits the turn and the intersection is clear, UNLESS a turn on red is permitted and the conditions for that turn are met.
- C65 (TURN-SIG-15): WHEN preparing to turn at an intersection AND a TRANSIT PRIORITY SIGNAL authorizes a conflicting public transit movement, the DRIVER MUST YIELD to the public transit vehicle.
- C66 (TURN-SIG-16): WHEN facing an active TRANSIT PRIORITY SIGNAL for that vehicle, the DRIVER of a public transit vehicle MAY turn left or right.
- C70 (TURN-SIG-20): WHEN approaching a turn at an intersection AND facing a flashing red traffic light or a flashing red beacon above the intersection or stop sign, the DRIVER MUST come to a complete stop and turn only when it is safe.
- C71 (TURN-SIG-21): WHEN approaching a turn at an intersection AND facing a flashing yellow traffic light or beacon, the DRIVER SHOULD drive with caution on the approach and throughout the turn.
- C72 (TURN-SIG-22): WHEN approaching an intersection to turn AND its traffic lights are blank because of a power loss, the DRIVER MUST come to a complete stop, YIELD to vehicles already in the intersection and to vehicles entering from the right, apply all-way-stop priority and proceed cautiously.
- C80 (TURN-RND-01): WHEN approaching a ROUNDABOUT to turn right or left, the DRIVER MUST use the signs to choose the exit and select the approach lane before entering.
- C83 (TURN-RND-04): WHEN using a ROUNDABOUT to turn left or right, the CYCLIST SHOULD ride in the centre of the appropriate lane or dismount and use the ROUNDABOUT as a PEDESTRIAN would.
- C95 (TURN-RND-16): WHEN alongside a large truck or bus on the approach to or within a ROUNDABOUT, the DRIVER MUST allow extra room for the vehicle to swing wide and manoeuvre.
- C108 (TURN-TEST-08): WHEN stopped for an instructed turn AND traffic conditions allow forward movement, the DRIVER taking the Level Two road test MUST move forward to check that the way is clear or to start the turn.

## Covered gold rules (88)

- TURN-GEN-01 ← C3
- TURN-GEN-02 ← C1
- TURN-GEN-03 ← C3
- TURN-GEN-05 ← C10
- TURN-GEN-06 ← C10
- TURN-GEN-09 ← C103
- TURN-GEN-10 ← C106
- TURN-GEN-11 ← C107
- TURN-GEN-12 ← C109
- TURN-GEN-13 ← C110
- TURN-GEN-14 ← C43
- TURN-GEN-15 ← C113
- TURN-GEN-16 ← C113, C4
- TURN-GEN-17 ← C3
- TURN-GEN-19 ← C116
- TURN-GEN-20 ← C116, C14
- TURN-GEN-21 ← C117
- TURN-GEN-22 ← C119
- TURN-GEN-23 ← C119
- TURN-GEN-24 ← C15
- TURN-GEN-26 ← C8
- TURN-RT-01 ← C20
- TURN-RT-02 ← C9, C20
- TURN-RT-03 ← C21
- TURN-RT-04 ← C17, C7
- TURN-RT-05 ← C17
- TURN-RT-06 ← C6
- TURN-RT-07 ← C20, C117
- TURN-RT-08 ← C18
- TURN-RT-09 ← C56
- TURN-RT-10 ← C56
- TURN-RT-11 ← C111
- TURN-RT-12 ← C112
- TURN-RT-13 ← C19
- TURN-RT-14 ← C117
- TURN-LT-01 ← C27
- TURN-LT-02 ← C9, C28
- TURN-LT-03 ← C26, C6
- TURN-LT-04 ← C23
- TURN-LT-05 ← C29
- TURN-LT-06 ← C30
- TURN-LT-07 ← C31
- TURN-LT-08 ← C31
- TURN-LT-09 ← C24
- TURN-LT-10 ← C32
- TURN-LT-11 ← C33
- TURN-LT-12 ← C34
- TURN-LT-13 ← C35
- TURN-LT-14 ← C118
- TURN-LT-15 ← C57
- TURN-LT-16 ← C57
- TURN-LT-17 ← C25
- TURN-LT-18 ← C22
- TURN-LTL-01 ← C36
- TURN-LTL-02 ← C38
- TURN-LTL-03 ← C38
- TURN-LTL-04 ← C38
- TURN-LTL-05 ← C37
- TURN-SIG-01 ← C52
- TURN-SIG-02 ← C6
- TURN-SIG-03 ← C58
- TURN-SIG-04 ← C60
- TURN-SIG-05 ← C61
- TURN-SIG-06 ← C62
- TURN-SIG-07 ← C52
- TURN-SIG-08 ← C63
- TURN-SIG-09 ← C67
- TURN-SIG-10 ← C68
- TURN-SIG-11 ← C69
- TURN-SIG-12 ← C62
- TURN-SIGN-01 ← C47
- TURN-SIGN-02 ← C47
- TURN-SIGN-03 ← C48
- TURN-SIGN-04 ← C49
- TURN-RBT-01 ← C81
- TURN-RBT-02 ← C82
- TURN-RBT-03 ← C91, C92
- TURN-RBT-04 ← C93, C94
- TURN-USER-01 ← C4, C6
- TURN-UT-01 ← C73
- TURN-UT-02 ← C74
- TURN-UT-03 ← C79
- TURN-UT-04 ← C76
- TURN-UT-05 ← C75
- TURN-UT-06 ← C77
- TURN-UT-07 ← C78
- TURN-TOW-01 ← C98, C99
- TURN-TOW-02 ← C100

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| BLIND SPOT | BLIND SPOT |
| YIELD | RIGHT-OF-WAY |
| STOP LINE | STOP LINE |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| BIKE LANE | BIKE LANE |
| BIKE BOX | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
| U-TURN | U-TURN |
| HAND-OVER-HAND STEERING | (no gold equivalent) |
| TRANSIT PRIORITY SIGNAL | (no gold equivalent) |
