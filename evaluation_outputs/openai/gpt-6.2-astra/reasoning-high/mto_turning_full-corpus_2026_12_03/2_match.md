# Semantic match: mto_turning_full-corpus_2026_12_03

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/mto_turning_full-corpus_2026_12_03.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | mto · turning · full-corpus |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-042006-eval-match-all-mto-turning` |
| Gold rules | 85 covered, 6 partial, 7 missing |
| Extracted rules (114) | 74 match, 0 conflict, 0 duplicate, 25 out of scope, 15 extra |

## Partial gold rules (6)

- **TURN-GEN-01** (condition; conditions and exceptions): C7 applies only "when preparing to turn a corner"; gold also covers "or turn around".
  - gold: WHEN about to turn a corner or turn around, the DRIVER MUST check the mirrors and over the shoulder to make sure the way is clear and there is enough space to complete the move safely.
  - C7 (TURN-PREP-01): WHEN preparing to turn a corner, the DRIVER MUST check the mirrors and look over the shoulder to check the BLIND SPOTS and confirm there is enough space to complete the turn safely.
- **TURN-GEN-07** (condition; conditions and exceptions): C8 applies to "approaching a left or right turn" only; gold also covers "the stopping point for a THREE-POINT TURN".
  - gold: WHEN approaching an intersection to make a turn or approaching the stopping point for a THREE-POINT TURN, the DRIVER MUST look all around and check the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes or, if necessary, before pulling over to the right side of the road to stop.
  - C8 (TURN-PREP-02): WHEN approaching a left or right turn, the DRIVER MUST look all around before slowing, check rear traffic in the inside and side mirrors, and look over the shoulder into the BLIND SPOT before changing lanes.
- **TURN-GEN-08** (condition; conditions and exceptions): C1 covers "preparing to turn left or right"; gold also covers approaching "the stopping point for a THREE-POINT TURN".
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST turn on the signal before slowing down for the turn, UNLESS there are vehicles waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point.
  - C1 (TURN-SIG-01): WHEN preparing to turn left or right, the DRIVER MUST give the corresponding signal where other drivers can see it, well before turning and before slowing for the turn, delaying the signal until past any intervening side-road or driveway entrance where a vehicle is waiting to enter.
- **TURN-GEN-09** (condition; conditions and exceptions): C9 covers "approaching a turn"; gold also covers approaching "the stopping point for a THREE-POINT TURN".
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST steadily reduce speed.
  - C9 (TURN-PREP-03): WHEN approaching a turn, the DRIVER MUST reduce speed steadily before entering the turn and finish braking before turning the steering wheel.
- **TURN-GEN-25** (condition; conditions and exceptions): C1 delays the signal only for "preparing to turn left or right"; gold also covers the "THREE-POINT TURN" stopping point.
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN AND vehicles are waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point, the DRIVER MUST wait until past those entrances before signalling.
  - C1 (TURN-SIG-01): WHEN preparing to turn left or right, the DRIVER MUST give the corresponding signal where other drivers can see it, well before turning and before slowing for the turn, delaying the signal until past any intervening side-road or driveway entrance where a vehicle is waiting to enter.
- **TURN-LT-17** (condition; conditions and exceptions): C102 limits it to "an expressway off-ramp with two left-turn lanes"; gold applies "where there are two left-turning lanes".
  - gold: WHEN a LARGE VEHICLE in front is making a left turn where there are two left-turning lanes, the DRIVER MUST stay well back until the LARGE VEHICLE has cleared the left turn and not drive up into the left one of the two left-turning lanes.
  - C102 (TURN-WIDE-02): WHEN a large vehicle ahead is turning left on an expressway off-ramp with two left-turn lanes, the DRIVER MUST stay well back rather than driving up into the left lane until the large vehicle has cleared the turn.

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

## Out of scope (25)

- C2 (TURN-SIG-02): WHEN the vehicle's signal lights are not working AND the DRIVER intends to turn left, the DRIVER MUST extend the left arm straight out to signal the turn. — hand-and-arm signal, a human-only action
- C3 (TURN-SIG-03): WHEN the vehicle's signal lights are not working AND the DRIVER intends to turn right, the DRIVER MUST extend the left arm out with the forearm bent upward at a right angle. — hand-and-arm signal, a human-only action
- C5 (TURN-SIG-05): WHEN signalling a right turn, the CYCLIST MAY extend the right arm straight out. — cyclist hand signal, a human-only action
- C6 (TURN-SIG-06): WHEN a CYCLIST is using the road, the DRIVER MUST watch for hand signals, including a right arm extended straight out to indicate a right turn. — recognising cyclists' hand signals is out of scope per notes
- C11 (TURN-PREP-05): WHEN slowing for a turn, the DRIVER of a manual-transmission vehicle MAY downshift to a lower gear. — manual gear shifting
- C12 (TURN-PREP-06): WHEN slowing for a turn, the DRIVER of a manual-transmission vehicle MUST NOT coast with a foot on the clutch pedal. — manual clutch use
- C29 (TURN-STOP-07): WHEN preparing to turn at an intersection AND priority is in doubt, the DRIVER MUST try to make eye contact with nearby drivers or pedestrians. — eye contact is a human-only action
- C52 (TURN-CTRL-02): WHEN approaching an intersection on a main road AND the intersection is blocked with traffic, the DRIVER MUST stop before entering and wait for the traffic ahead to move on, UNLESS turning left or right. — turning exception to blocked-intersection rule is out of scope per notes
- C73 (TURN-EXEC-01): WHEN steering through a sharp turn, the DRIVER MUST turn the wheel with one hand, cross the other hand over to grip the opposite side and continue turning, then relax the grip and let the wheel slip or gently feed it back to straight ahead as the turn ends. — hand positions on the steering wheel
- C74 (TURN-EXEC-02): WHEN turning the steering wheel, the DRIVER MUST NOT turn it with one finger or with the flat palm of a hand. — hand positions on the steering wheel
- C78 (TURN-EXEC-06): WHEN steering through a turn, the DRIVER MUST use both hands to turn the steering wheel throughout the turn, UNLESS a disability prevents the use of both hands. — hand positions on the steering wheel
- C79 (TURN-EXEC-07): WHEN turning at an intersection, the DRIVER of a manual-transmission vehicle MUST NOT shift gears during the turn, UNLESS a shift is needed immediately after starting to move but before the vehicle is well into the turn OR the intersection is wider than four lanes and not shifting would slow other traffic. — manual gear shifting
- C85 (TURN-RND-03): WHEN approaching the yield line to make a turn at a ROUNDABOUT, the DRIVER MUST stay in the chosen lane, slow down and watch for pedestrians. — entering a roundabout is out of scope per notes
- C86 (TURN-RND-04): WHEN entering a ROUNDABOUT to make a turn, the DRIVER MUST check circulating and waiting vehicles including cyclists, look especially to the left, YIELD to circulating traffic, adjust speed or stop as necessary and enter an adequate gap rather than entering directly beside another vehicle. — entering a roundabout is out of scope per notes
- C87 (TURN-RND-05): WHEN making a turn through a ROUNDABOUT, the DRIVER MUST keep right of the central island and travel counter-clockwise. — circulating in a roundabout is out of scope per notes
- C88 (TURN-RND-06): WHEN circulating in a ROUNDABOUT to reach the intended turn exit, the DRIVER MUST NOT stop, UNLESS stopping is necessary to avoid a collision. — circulating in a roundabout is out of scope per notes
- C90 (TURN-RND-08): WHEN in the inside lane of a ROUNDABOUT AND the intended exit is missed, the DRIVER MUST continue around until reaching that exit again. — circulating in a roundabout is out of scope per notes
- C103 (TURN-WIDE-03): WHEN proceeding through an intersection AND the lane is blocked by a vehicle turning left, the DRIVER MUST slow down or stop instead of pulling out to go around the turning vehicle in the intersection. — passing a left-turning vehicle is overtaking, out of scope per notes
- C104 (TURN-EMRG-01): WHEN already in a ROUNDABOUT when an emergency vehicle approaches, the DRIVER MUST take the intended exit and proceed beyond the traffic island before pulling over. — pulling over for emergency vehicle in roundabout is out of scope per notes
- C105 (TURN-EMRG-02): WHEN approaching but not yet in a ROUNDABOUT to make a turn AND an emergency vehicle approaches, the DRIVER MUST pull over to the right if possible and wait until the emergency vehicle has passed. — pulling over for emergency vehicle at roundabout is out of scope per notes
- C107 (TURN-EMRG-04): WHEN an enforcement officer requires a stop AND a side street with less traffic is in the immediate vicinity, the DRIVER MAY turn onto the side street and stop there, UNLESS the officer directs the DRIVER to stop elsewhere. — about stopping for enforcement officers, not turning
- C111 (TURN-SNOW-01): WHEN making a turn, the DRIVER of a snowmobile MUST use body weight to control balance by leaning in the direction of the turn. — snowmobile body-weight control, human-only and off-road
- C112 (TURN-SNOW-02): WHEN turning on hard-packed snow or ice, the DRIVER of a snowmobile MUST reduce speed to allow greater distance for the turn. — snowmobile operation, not motor vehicle on road
- C113 (TURN-SNOW-03): WHEN preparing to turn left, the DRIVER of a snowmobile MUST extend the left arm straight out and point in the direction of the turn well before turning, making sure others can see the signal. — snowmobile hand signal, human-only action
- C114 (TURN-SNOW-04): WHEN preparing to turn right, the DRIVER of a snowmobile MUST raise the left arm to shoulder height with the elbow bent and forearm upright well before turning, making sure others can see the signal. — snowmobile hand signal, human-only action

## Extra (no gold equivalent) (15)

- C10 (TURN-PREP-04): WHEN selecting the speed for a turn, the DRIVER SHOULD take a sharper turn more slowly.
- C16 (TURN-YLD-03): WHEN driving through an intersection, the DRIVER SHOULD scan for cyclists waiting to turn left.
- C22 (TURN-YLD-09): WHEN preparing to turn AND in doubt about right-of-way with another driver, the DRIVER MUST let the other driver go first.
- C25 (TURN-STOP-03): WHEN stopped on the approach to a turn AND traffic conditions allow moving forward, the DRIVER MUST move forward to check that the way is clear or to start the turn.
- C51 (TURN-CTRL-01): WHEN a police officer directing traffic gives a direction about a turn, the DRIVER MUST follow the officer's direction even if it differs from the traffic light or sign.
- C56 (TURN-CTRL-06): WHEN facing a sign showing a straight-ahead arrow crossed by a red slash inside a red circle, the DRIVER MUST NOT drive straight through the intersection.
- C59 (TURN-CTRL-09): WHEN turning onto a road marked by a one-way arrow, the DRIVER MUST travel in the direction of the arrow.
- C60 (TURN-CTRL-10): WHEN a checkerboard-bordered arrow warns of a sharp turn ahead, the DRIVER MUST slow down and take care through the turn in the direction shown.
- C62 (TURN-LIGHT-02): WHEN approaching a turn facing a steady yellow light, the DRIVER MUST stop if it is safe to do so and otherwise proceed with caution.
- C63 (TURN-LIGHT-03): WHEN facing red before a turn that is not permitted on red and is not authorized by a separate signal, the DRIVER MUST remain stopped until a green indication permits the turn and the intersection is clear.
- C68 (TURN-LIGHT-08): WHEN a TRANSIT PRIORITY SIGNAL authorizes the vehicle to proceed, the DRIVER of a public transit vehicle MAY turn right or left.
- C69 (TURN-LIGHT-09): WHEN the intended turn conflicts with a public transit vehicle proceeding on a TRANSIT PRIORITY SIGNAL, the DRIVER MUST YIELD to the public transit vehicle.
- C77 (TURN-EXEC-05): WHEN turning on a slippery road, the DRIVER MUST reduce speed, operate the controls smoothly and make the turn gently.
- C84 (TURN-RND-02): WHEN making a turn at a ROUNDABOUT, the CYCLIST SHOULD ride in the centre of the appropriate lane or dismount and use the crossing as a pedestrian.
- C93 (TURN-RND-11): WHEN beside a truck or bus approaching or turning through a ROUNDABOUT, the DRIVER MUST allow extra room for the large vehicle to swing wide.

## Covered gold rules (85)

- TURN-GEN-02 ← C1
- TURN-GEN-03 ← C4
- TURN-GEN-05 ← C9
- TURN-GEN-06 ← C9
- TURN-GEN-10 ← C13
- TURN-GEN-11 ← C23
- TURN-GEN-12 ← C26
- TURN-GEN-13 ← C27
- TURN-GEN-14 ← C24
- TURN-GEN-15 ← C28
- TURN-GEN-16 ← C28, C14
- TURN-GEN-17 ← C28
- TURN-GEN-19 ← C80
- TURN-GEN-20 ← C80, C75
- TURN-GEN-21 ← C81
- TURN-GEN-22 ← C82
- TURN-GEN-23 ← C75
- TURN-GEN-24 ← C106
- TURN-GEN-26 ← C20
- TURN-RT-01 ← C32
- TURN-RT-02 ← C32
- TURN-RT-03 ← C33
- TURN-RT-04 ← C30
- TURN-RT-05 ← C21
- TURN-RT-06 ← C19
- TURN-RT-07 ← C32
- TURN-RT-08 ← C31
- TURN-RT-09 ← C53
- TURN-RT-10 ← C53
- TURN-RT-11 ← C34
- TURN-RT-12 ← C35
- TURN-RT-13 ← C101
- TURN-RT-14 ← C36
- TURN-LT-01 ← C38
- TURN-LT-02 ← C38, C39
- TURN-LT-03 ← C18, C19
- TURN-LT-04 ← C15
- TURN-LT-05 ← C40
- TURN-LT-06 ← C41
- TURN-LT-07 ← C42
- TURN-LT-08 ← C42
- TURN-LT-09 ← C17
- TURN-LT-10 ← C43, C76
- TURN-LT-11 ← C44
- TURN-LT-12 ← C45, C76
- TURN-LT-13 ← C46
- TURN-LT-14 ← C76
- TURN-LT-15 ← C54
- TURN-LT-16 ← C54
- TURN-LT-18 ← C37
- TURN-LTL-01 ← C47
- TURN-LTL-02 ← C48
- TURN-LTL-03 ← C48
- TURN-LTL-04 ← C49
- TURN-LTL-05 ← C50
- TURN-SIG-01 ← C61
- TURN-SIG-02 ← C19, C61
- TURN-SIG-03 ← C64
- TURN-SIG-04 ← C65
- TURN-SIG-05 ← C66
- TURN-SIG-06 ← C66
- TURN-SIG-07 ← C61
- TURN-SIG-08 ← C67
- TURN-SIG-09 ← C70
- TURN-SIG-10 ← C72
- TURN-SIG-11 ← C71
- TURN-SIG-12 ← C66
- TURN-SIGN-01 ← C55
- TURN-SIGN-02 ← C55
- TURN-SIGN-03 ← C57
- TURN-SIGN-04 ← C58
- TURN-RBT-01 ← C83
- TURN-RBT-02 ← C83
- TURN-RBT-03 ← C91
- TURN-RBT-04 ← C89, C92
- TURN-USER-01 ← C14
- TURN-UT-01 ← C94
- TURN-UT-02 ← C95
- TURN-UT-03 ← C96
- TURN-UT-04 ← C98
- TURN-UT-05 ← C97
- TURN-UT-06 ← C99
- TURN-UT-07 ← C100
- TURN-TOW-01 ← C108, C109
- TURN-TOW-02 ← C110

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| BLIND SPOT | BLIND SPOT |
| YIELD | RIGHT-OF-WAY |
| CROSSWALK | CROSSWALK |
| STOP POSITION | (no gold equivalent) |
| BIKE LANE | BIKE LANE |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ADVANCE GREEN | ADVANCE GREEN LIGHT |
| PROTECTED LEFT-TURN SIGNAL | FULLY PROTECTED LEFT TURN |
| TRANSIT PRIORITY SIGNAL | (no gold equivalent) |
| ROUNDABOUT | (no gold equivalent) |
| U-TURN | U-TURN |
