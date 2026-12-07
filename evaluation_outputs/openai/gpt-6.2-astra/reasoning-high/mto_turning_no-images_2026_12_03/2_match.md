# Semantic match: mto_turning_no-images_2026_12_03

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/mto_turning_no-images_2026_12_03.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | mto · turning · no-images |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-042006-eval-match-all-mto-turning` |
| Gold rules | 86 covered, 4 partial, 8 missing |
| Extracted rules (103) | 71 match, 0 conflict, 0 duplicate, 21 out of scope, 11 extra |

## Partial gold rules (4)

- **TURN-GEN-07** (condition; conditions and exceptions): C10 applies only to "slow down for a left or right turn"; gold also covers the "stopping point for a THREE-POINT TURN" and pulling over.
  - gold: WHEN approaching an intersection to make a turn or approaching the stopping point for a THREE-POINT TURN, the DRIVER MUST look all around and check the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes or, if necessary, before pulling over to the right side of the road to stop.
  - C10 (TURN-APP-06): WHEN about to slow down for a left or right turn, the DRIVER MUST look all around, use the rearview and side mirrors to check behind and check the BLIND SPOT over the shoulder if changing lanes.
- **TURN-LT-17** (condition; conditions and exceptions): C93 limited to "on an expressway off-ramp with two left-turn lanes"; gold applies wherever "there are two left-turning lanes".
  - gold: WHEN a LARGE VEHICLE in front is making a left turn where there are two left-turning lanes, the DRIVER MUST stay well back until the LARGE VEHICLE has cleared the left turn and not drive up into the left one of the two left-turning lanes.
  - C93 (TURN-OTHER-04): WHEN on an expressway off-ramp with two left-turn lanes AND a large vehicle in front is turning left, the DRIVER MUST stay well back and do not drive up into the left lane until the large vehicle has cleared the turn.
- **TURN-LTL-05** (action; faithfulness): C37 forbids only "use that lane for passing"; gold forbids using it "for anything other than left turns".
  - gold: WHEN on a road with a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use that lane for anything other than left turns.
  - C37 (TURN-LT-12): WHEN on a road with a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use that lane for passing.
- **TURN-SIGN-04** (condition; conditions and exceptions): C65 covers only "a lane with a white directional arrow painted on it"; gold also covers "lane-use arrow signs shown above the road".
  - gold: WHEN lane-use arrow signs are shown above the road or on the pavement before an intersection OR a white arrow is painted on the DRIVER's lane, the DRIVER MUST travel in the direction shown for the DRIVER's lane.
  - C65 (TURN-CTRL-17): WHEN using a lane with a white directional arrow painted on it, the DRIVER MAY ONLY move in the direction of the arrow.

## Conflicting extracted rules (0)


## Missing gold rules (8)

- TURN-GEN-04: WHEN turning left or right at any intersection, the DRIVER MUST yield the RIGHT-OF-WAY.
- TURN-GEN-18: WHEN turning left or right at an intersection, the DRIVER MUST NOT make the turn in a way that forces another vehicle or PEDESTRIAN that has the RIGHT-OF-WAY to take action to avoid the DRIVER's vehicle.
- TURN-SIGN-02: WHEN a no-left-turn sign shows times or days AND the current time and day are within those shown, the DRIVER MUST NOT turn left.
- TURN-UT-08: WHEN on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view, the DRIVER MUST NOT make a THREE-POINT TURN.
- TURN-UT-09: WHEN about to make a THREE-POINT TURN, the DRIVER MUST stop at the far right side of the road, parallel to the curb and not more than 30 centimetres away, or as far as possible off the travelled part of the road if there is no curb, without blocking an entrance or other traffic.
- TURN-UT-10: WHEN making a THREE-POINT TURN, the DRIVER MUST signal left and, when the way is clear in both directions, move forward slowly and smoothly turning the wheel sharply left to the far side of the road and stop; shift into reverse, signal right, check the way is still clear and back up slowly turning the wheel sharply right to the other side and stop; then shift to forward gear, check traffic and drive forward when the way is clear.
- TURN-UT-11: WHEN making a THREE-POINT TURN, the DRIVER MUST use the whole road, reverse only once, and not reverse over the edge or shoulder of the road or into the curb.
- TURN-UT-12: WHEN making a THREE-POINT TURN, the DRIVER MUST check the mirrors and BLIND SPOT just before starting, wait until the way is clear or traffic has stopped to let the DRIVER turn, and check traffic in both directions each time the vehicle stops.

## Duplicates (0)

None.

## Out of scope (21)

- C2 (TURN-SIG-02): WHEN signalling a turn AND the vehicle's turn signals and brake lights are not working, the DRIVER MUST use hand and arm signals. — hand-and-arm signals are human-only actions
- C3 (TURN-SIG-03): WHEN signalling a right turn, the CYCLIST MAY extend the right arm straight out. — cyclist hand signal, human-only action
- C11 (TURN-APP-07): WHEN slowing for a turn in a vehicle with manual transmission, the DRIVER MAY downshift to a lower gear. — manual gear shifting
- C12 (TURN-APP-08): WHEN slowing for a turn in a vehicle with manual transmission, the DRIVER MUST NOT coast with the foot on the clutch pedal. — manual clutch operation
- C38 (TURN-WAIT-01): WHEN approaching an intersection on a main road AND the intersection is blocked with traffic, the DRIVER MUST stop before entering and wait until traffic ahead moves on, UNLESS turning left or right. — turning exception to the blocked-intersection rule is out of scope
- C47 (TURN-WAIT-10): WHEN about to turn AND there is doubt about right-of-way, the DRIVER MUST try to make eye contact with nearby drivers or pedestrians and let the other driver go first if in doubt. — relies on eye contact, a human-only action
- C57 (TURN-CTRL-09): WHEN facing a flashing green light OR facing a left-turn green arrow, the PEDESTRIAN MUST NOT cross on that light or arrow, UNLESS a pedestrian signal directs the PEDESTRIAN to cross. — pedestrians not crossing on a left-turn arrow is out of scope
- C66 (TURN-EXEC-01): WHEN making a sharp turn, the DRIVER MUST turn the wheel with one hand, cross the other hand over it, grip the other side and continue turning, UNLESS a disability prevents use of both hands. — hand positions on the wheel
- C67 (TURN-EXEC-02): WHEN a cornering turn is completed, the DRIVER MUST relax the grip and let the wheel slip or gently feed it through the hands to the straight-ahead position. — hand technique on the wheel
- C68 (TURN-EXEC-03): WHEN turning the steering wheel to make a turn, the DRIVER MUST NOT turn the wheel with one finger or the flat palm of the hand. — hand technique on the wheel
- C70 (TURN-EXEC-05): WHEN making a turn, the DRIVER MUST use both hands to turn the steering wheel throughout the turn, UNLESS a disability prevents use of both hands. — hand positions on the wheel
- C71 (TURN-EXEC-06): WHEN making a turn in a vehicle with manual transmission, the DRIVER MUST NOT shift gears during the turn, UNLESS a shift is needed immediately after the vehicle starts moving but before it is well into the turn OR the intersection is wider than four lanes and not shifting would slow other traffic. — manual gear shifting
- C80 (TURN-RND-03): WHEN making a turn through a roundabout, the DRIVER MUST travel counter-clockwise to the right of the central island without changing lanes. — circulating in a roundabout is out of scope
- C81 (TURN-RND-04): WHEN in the inside lane of a roundabout AND the intended exit has been missed, the DRIVER MUST continue around until reaching that exit again. — circulating in a roundabout is out of scope
- C91 (TURN-OTHER-02): WHEN driving near cyclists, the DRIVER MUST watch for hand signals indicating an intended turn, including a right arm extended for a right turn. — recognising cyclists' hand signals is out of scope
- C95 (TURN-OTHER-06): WHEN preparing to pass another vehicle, the DRIVER MUST watch for vehicles that may turn left in front of the passing vehicle. — about overtaking, not turning
- C96 (TURN-OTHER-07): WHEN overtaking a left-turning vehicle AND the pass can be made without danger, the DRIVER MAY pass it on the right, using the right shoulder only if it is paved. — passing a left-turning vehicle on the shoulder is overtaking
- C100 (TURN-SNOW-01): WHEN turning a snowmobile, the DRIVER of a snowmobile MUST use body weight to control balance and lean in the intended direction of the turn. — snowmobile body-weight technique, not road driving
- C101 (TURN-SNOW-02): WHEN riding on hard-packed snow or ice, the DRIVER of a snowmobile MUST reduce speed to allow the extra distance needed to turn. — snowmobile riding, outside topic
- C102 (TURN-SNOW-03): WHEN preparing to turn left, the DRIVER of a snowmobile MUST signal well before the turn by extending the left arm straight out and pointing in the direction of the turn, making sure others can see the signal. — snowmobile arm signal, human-only action
- C103 (TURN-SNOW-04): WHEN preparing to turn right, the DRIVER of a snowmobile MUST signal well before the turn by raising the left arm to shoulder height with the elbow bent, making sure others can see the signal. — snowmobile arm signal, human-only action

## Extra (no gold equivalent) (11)

- C5 (TURN-APP-01): WHEN driving along a road, the DRIVER MUST keep to the right of the road or in the right-hand lane on a multi-lane road, UNLESS intending to turn left OR intending to pass another vehicle.
- C9 (TURN-APP-05): WHEN choosing a speed for a turn, the DRIVER SHOULD go slower the sharper the turn.
- C49 (TURN-CTRL-01): WHEN a police officer is directing traffic at a turn, the DRIVER MUST follow the officer's directions even if they differ from the lights or signs.
- C54 (TURN-CTRL-06): WHEN approaching a turn controlled by a traffic light that changes to yellow, the DRIVER MUST stop if able to do so safely, otherwise proceed with caution.
- C61 (TURN-CTRL-13): WHEN a TRANSIT PRIORITY SIGNAL gives a public transit vehicle priority across the DRIVER's path, the DRIVER MUST yield to the transit vehicle, including when it turns right or left.
- C62 (TURN-CTRL-14): WHEN a TRANSIT PRIORITY SIGNAL gives the public transit vehicle priority, the DRIVER of a public transit vehicle MAY turn right or left.
- C69 (TURN-EXEC-04): WHEN turning on a slippery road, the DRIVER MUST reduce speed, operate the controls smoothly and make the turn gently.
- C79 (TURN-RND-02): WHEN using a roundabout to make a turn, the CYCLIST SHOULD keep to the centre of the appropriate lane or dismount and use the roundabout as a pedestrian.
- C90 (TURN-OTHER-01): WHEN driving through an intersection, the DRIVER SHOULD scan for cyclists waiting to turn left.
- C94 (TURN-OTHER-05): WHEN alongside a large vehicle approaching or negotiating a roundabout, the DRIVER MUST give it extra room to swing wide and manoeuvre.
- C97 (TURN-OTHER-08): WHEN driving through an intersection AND a vehicle turning left blocks the lane, the DRIVER MUST slow down or stop instead of pulling out to go around the turning vehicle.

## Covered gold rules (86)

- TURN-GEN-01 ← C7
- TURN-GEN-02 ← C1
- TURN-GEN-03 ← C4
- TURN-GEN-05 ← C8
- TURN-GEN-06 ← C8
- TURN-GEN-08 ← C1
- TURN-GEN-09 ← C8
- TURN-GEN-10 ← C13
- TURN-GEN-11 ← C41
- TURN-GEN-12 ← C42
- TURN-GEN-13 ← C43
- TURN-GEN-14 ← C39
- TURN-GEN-15 ← C46
- TURN-GEN-16 ← C46, C6
- TURN-GEN-17 ← C48
- TURN-GEN-19 ← C72
- TURN-GEN-20 ← C73
- TURN-GEN-21 ← C74
- TURN-GEN-22 ← C76
- TURN-GEN-23 ← C77
- TURN-GEN-24 ← C20
- TURN-GEN-25 ← C1
- TURN-GEN-26 ← C18
- TURN-RT-01 ← C23
- TURN-RT-02 ← C23, C24
- TURN-RT-03 ← C25
- TURN-RT-04 ← C21
- TURN-RT-05 ← C19
- TURN-RT-06 ← C16
- TURN-RT-07 ← C23
- TURN-RT-08 ← C22
- TURN-RT-09 ← C50
- TURN-RT-10 ← C50, C55
- TURN-RT-11 ← C44
- TURN-RT-12 ← C45
- TURN-RT-13 ← C92
- TURN-RT-14 ← C23, C74
- TURN-LT-01 ← C27
- TURN-LT-02 ← C27, C28
- TURN-LT-03 ← C17, C16
- TURN-LT-04 ← C14
- TURN-LT-05 ← C40
- TURN-LT-06 ← C29
- TURN-LT-07 ← C30
- TURN-LT-08 ← C30
- TURN-LT-09 ← C15
- TURN-LT-10 ← C31
- TURN-LT-11 ← C32
- TURN-LT-12 ← C33
- TURN-LT-13 ← C34
- TURN-LT-14 ← C75
- TURN-LT-15 ← C51
- TURN-LT-16 ← C51, C55
- TURN-LT-18 ← C26
- TURN-LTL-01 ← C35
- TURN-LTL-02 ← C36
- TURN-LTL-03 ← C36
- TURN-LTL-04 ← C36
- TURN-SIG-01 ← C53
- TURN-SIG-02 ← C16
- TURN-SIG-03 ← C56
- TURN-SIG-04 ← C58
- TURN-SIG-05 ← C59
- TURN-SIG-06 ← C59
- TURN-SIG-07 ← C53
- TURN-SIG-08 ← C60
- TURN-SIG-09 ← C58
- TURN-SIG-10 ← C64
- TURN-SIG-11 ← C63
- TURN-SIG-12 ← C59
- TURN-SIGN-01 ← C52
- TURN-SIGN-03 ← C52, C50
- TURN-RBT-01 ← C78
- TURN-RBT-02 ← C78
- TURN-RBT-03 ← C82
- TURN-RBT-04 ← C83, C84
- TURN-USER-01 ← C6
- TURN-UT-01 ← C85
- TURN-UT-02 ← C86
- TURN-UT-03 ← C52
- TURN-UT-04 ← C88
- TURN-UT-05 ← C87
- TURN-UT-06 ← C89
- TURN-UT-07 ← C89
- TURN-TOW-01 ← C98
- TURN-TOW-02 ← C99

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| BLIND SPOT | BLIND SPOT |
| BIKE LANE | BIKE LANE |
| CROSSWALK | CROSSWALK |
| STOP LINE | STOP LINE |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ADVANCE GREEN | ADVANCE GREEN LIGHT |
| TRANSIT PRIORITY SIGNAL | (no gold equivalent) |
| U-TURN | U-TURN |
