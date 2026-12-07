# Semantic match: mto_turning_no-images_2026_12_03

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/mto_turning_no-images_2026_12_03.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | mto · turning · no-images |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-042006-eval-match-all-mto-turning` |
| Gold rules | 82 covered, 4 partial, 12 missing |
| Extracted rules (83) | 62 match, 0 conflict, 0 duplicate, 17 out of scope, 4 extra |

## Partial gold rules (4)

- **TURN-GEN-01** (condition; conditions and exceptions): C1 requires the over-shoulder check only "before changing lanes"; gold requires "check the mirrors and over the shoulder" before any turn.
  - gold: WHEN about to turn a corner or turn around, the DRIVER MUST check the mirrors and over the shoulder to make sure the way is clear and there is enough space to complete the move safely.
  - C1 (TURN-APP-01): WHEN preparing to turn, the DRIVER MUST look all around before slowing, check rearview and side mirrors, and check over the shoulder before changing lanes to confirm there is enough space.
- **TURN-LT-17** (condition; conditions and exceptions): C65 limits it to "on an expressway off-ramp"; gold applies wherever "there are two left-turning lanes".
  - gold: WHEN a LARGE VEHICLE in front is making a left turn where there are two left-turning lanes, the DRIVER MUST stay well back until the LARGE VEHICLE has cleared the left turn and not drive up into the left one of the two left-turning lanes.
  - C65 (TURN-USR-07): WHEN a large vehicle ahead is turning left on an expressway off-ramp with two left-turn lanes, the DRIVER MUST stay well back without moving up into the left lane until the large vehicle has cleared the turn.
- **TURN-LTL-05** (action; faithfulness): C38 forbids only "using the lane for passing"; gold forbids using it "for anything other than left turns".
  - gold: WHEN on a road with a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use that lane for anything other than left turns.
  - C38 (TURN-LT-08): WHEN using a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use the lane for passing.
- **TURN-SIGN-04** (condition; conditions and exceptions): C5 covers only "a lane marked with a white directional arrow"; gold also covers "lane-use arrow signs shown above the road".
  - gold: WHEN lane-use arrow signs are shown above the road or on the pavement before an intersection OR a white arrow is painted on the DRIVER's lane, the DRIVER MUST travel in the direction shown for the DRIVER's lane.
  - C5 (TURN-APP-05): WHEN choosing a turning movement from a lane marked with a white directional arrow, the DRIVER MUST move only in a direction shown by the arrow.

## Conflicting extracted rules (0)


## Missing gold rules (12)

- TURN-GEN-04: WHEN turning left or right at any intersection, the DRIVER MUST yield the RIGHT-OF-WAY.
- TURN-GEN-18: WHEN turning left or right at an intersection, the DRIVER MUST NOT make the turn in a way that forces another vehicle or PEDESTRIAN that has the RIGHT-OF-WAY to take action to avoid the DRIVER's vehicle.
- TURN-LT-10: WHEN turning left from a two-way road onto a two-way road, the DRIVER MUST turn from the lane closest to the centre line to the lane just right of the centre line, following a smooth arc, then move into the right curb lane when possible.
- TURN-LT-11: WHEN turning left from a two-way road onto a one-way road, the DRIVER MUST turn from the lane closest to the centre line to the left curb lane.
- TURN-LT-12: WHEN turning left from a one-way road onto a two-way road, the DRIVER MUST turn from the left curb lane to the lane just right of the centre line, then move into the right curb lane when possible.
- TURN-LT-13: WHEN turning left from a one-way road onto a one-way road, the DRIVER MUST turn from the left curb lane to the left curb lane.
- TURN-SIGN-02: WHEN a no-left-turn sign shows times or days AND the current time and day are within those shown, the DRIVER MUST NOT turn left.
- TURN-UT-08: WHEN on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view, the DRIVER MUST NOT make a THREE-POINT TURN.
- TURN-UT-09: WHEN about to make a THREE-POINT TURN, the DRIVER MUST stop at the far right side of the road, parallel to the curb and not more than 30 centimetres away, or as far as possible off the travelled part of the road if there is no curb, without blocking an entrance or other traffic.
- TURN-UT-10: WHEN making a THREE-POINT TURN, the DRIVER MUST signal left and, when the way is clear in both directions, move forward slowly and smoothly turning the wheel sharply left to the far side of the road and stop; shift into reverse, signal right, check the way is still clear and back up slowly turning the wheel sharply right to the other side and stop; then shift to forward gear, check traffic and drive forward when the way is clear.
- TURN-UT-11: WHEN making a THREE-POINT TURN, the DRIVER MUST use the whole road, reverse only once, and not reverse over the edge or shoulder of the road or into the curb.
- TURN-UT-12: WHEN making a THREE-POINT TURN, the DRIVER MUST check the mirrors and BLIND SPOT just before starting, wait until the way is clear or traffic has stopped to let the DRIVER turn, and check traffic in both directions each time the vehicle stops.

## Duplicates (0)

None.

## Out of scope (17)

- C3 (TURN-APP-03): WHEN signalling a turn AND the turn signals and brake lights are not working, the DRIVER MUST use hand and arm signals. — hand-and-arm signals are a human-only action
- C9 (TURN-APP-09): WHEN slowing for a turn, the DRIVER of a manual vehicle MAY downshift to a lower gear. — manual gear shifting
- C10 (TURN-APP-10): WHEN slowing for a turn, the DRIVER of a manual vehicle MUST NOT coast with a foot on the clutch pedal. — manual clutch operation
- C12 (TURN-WAIT-01): WHEN approaching a traffic-blocked intersection on a main road to turn left or right AND the intended turning path is clear, the DRIVER MAY make the turn without waiting for through traffic ahead to move on. — turning exception to the blocked-intersection rule is out of scope
- C18 (TURN-WAIT-07): WHEN there is doubt about priority before an intersection turn, the DRIVER MUST try to make eye contact with nearby drivers or pedestrians and let the other driver go first if still in doubt. — relies on eye contact, a human-only action
- C40 (TURN-MOVE-01): WHEN making a sharp turn, the DRIVER MUST steer hand over hand, crossing one hand over the other to grip and continue turning, then let the wheel slip or feed it gently through the hands back to straight ahead. — hand positions on the steering wheel
- C41 (TURN-MOVE-02): WHEN turning the steering wheel, the DRIVER MUST NOT turn it with one finger or the flat palm of the hand. — hand positions on the steering wheel
- C42 (TURN-MOVE-03): WHEN steering through a turn, the DRIVER MUST use both hands throughout the turn, UNLESS a disability prevents the use of both hands. — hand positions on the steering wheel
- C43 (TURN-MOVE-04): WHEN turning through an intersection, the DRIVER of a manual vehicle MUST NOT shift gears during the turn, UNLESS a shift is needed immediately after starting and before the vehicle is well into the turn OR the intersection is wider than four lanes and not shifting would slow other traffic. — manual gear shifting
- C58 (TURN-SIG-12): WHEN facing a flashing green light or left-turn green arrow, the PEDESTRIAN MUST NOT begin crossing, UNLESS a pedestrian signal directs the PEDESTRIAN to cross. — pedestrians not crossing on a left-turn arrow is out of scope
- C59 (TURN-USR-01): WHEN signalling a right turn, the CYCLIST MAY extend the right arm straight out. — cyclist hand signals are out of scope
- C67 (TURN-USR-09): WHEN going through an intersection AND a left-turning vehicle blocks the lane, the DRIVER MUST slow down or stop rather than pulling out to go around the vehicle. — going around a left-turning vehicle is overtaking, out of scope
- C70 (TURN-RND-03): WHEN in the inside lane of a roundabout AND the intended exit has been missed, the DRIVER MUST continue around to the intended exit again. — circulating in a roundabout is out of scope
- C80 (TURN-SPEC-04): WHEN turning the snowmobile, the DRIVER of a snowmobile MUST use body weight for balance and lean in the intended direction of the turn. — snowmobile body lean is a human-only action
- C81 (TURN-SPEC-05): WHEN travelling on hard-packed snow or ice, the DRIVER of a snowmobile MUST reduce speed to allow greater distance for turns and stops. — snowmobile speed on snow, outside road-vehicle turning
- C82 (TURN-SPEC-06): WHEN preparing to turn left, the DRIVER of a snowmobile MUST give a visible hand signal well before the turn by extending the left arm straight out and pointing in the direction of the turn. — hand signals are a human-only action
- C83 (TURN-SPEC-07): WHEN preparing to turn right, the DRIVER of a snowmobile MUST give a visible hand signal well before the turn by raising the left arm to shoulder height with the elbow bent. — hand signals are a human-only action

## Extra (no gold equivalent) (4)

- C8 (TURN-APP-08): WHEN selecting speed for a turn, the DRIVER SHOULD go more slowly for a sharper turn.
- C54 (TURN-SIG-08): WHEN the TRANSIT PRIORITY SIGNAL is displayed for the vehicle, the DRIVER of a public transit vehicle MAY turn right or left.
- C62 (TURN-USR-04): WHEN driving through an intersection, the DRIVER MUST scan for cyclists waiting to turn left.
- C77 (TURN-SPEC-01): WHEN turning on a slippery road, the DRIVER MUST reduce speed, operate the controls smoothly and make the turn gently.

## Covered gold rules (82)

- TURN-GEN-02 ← C2
- TURN-GEN-03 ← C4
- TURN-GEN-05 ← C7
- TURN-GEN-06 ← C7
- TURN-GEN-07 ← C1
- TURN-GEN-08 ← C2
- TURN-GEN-09 ← C7
- TURN-GEN-10 ← C11
- TURN-GEN-11 ← C13
- TURN-GEN-12 ← C14
- TURN-GEN-13 ← C15
- TURN-GEN-14 ← C16
- TURN-GEN-15 ← C17
- TURN-GEN-16 ← C17
- TURN-GEN-17 ← C19
- TURN-GEN-19 ← C44
- TURN-GEN-20 ← C44
- TURN-GEN-21 ← C45
- TURN-GEN-22 ← C46
- TURN-GEN-23 ← C46
- TURN-GEN-24 ← C66
- TURN-GEN-25 ← C2
- TURN-GEN-26 ← C23
- TURN-RT-01 ← C24
- TURN-RT-02 ← C24
- TURN-RT-03 ← C25
- TURN-RT-04 ← C25
- TURN-RT-05 ← C27
- TURN-RT-06 ← C21
- TURN-RT-07 ← C45, C24
- TURN-RT-08 ← C26
- TURN-RT-09 ← C47
- TURN-RT-10 ← C47, C13
- TURN-RT-11 ← C28
- TURN-RT-12 ← C29
- TURN-RT-13 ← C64
- TURN-RT-14 ← C30, C45
- TURN-LT-01 ← C31
- TURN-LT-02 ← C31, C32
- TURN-LT-03 ← C22, C21
- TURN-LT-04 ← C61
- TURN-LT-05 ← C33
- TURN-LT-06 ← C34
- TURN-LT-07 ← C35
- TURN-LT-08 ← C35
- TURN-LT-09 ← C63
- TURN-LT-14 ← C39
- TURN-LT-15 ← C48
- TURN-LT-16 ← C48
- TURN-LT-18 ← C60
- TURN-LTL-01 ← C36
- TURN-LTL-02 ← C37
- TURN-LTL-03 ← C37
- TURN-LTL-04 ← C37
- TURN-SIG-01 ← C49
- TURN-SIG-02 ← C21, C49
- TURN-SIG-03 ← C50
- TURN-SIG-04 ← C51
- TURN-SIG-05 ← C52
- TURN-SIG-06 ← C52
- TURN-SIG-07 ← C49
- TURN-SIG-08 ← C53
- TURN-SIG-09 ← C55
- TURN-SIG-10 ← C57
- TURN-SIG-11 ← C56
- TURN-SIG-12 ← C52
- TURN-SIGN-01 ← C6
- TURN-SIGN-03 ← C6
- TURN-RBT-01 ← C68
- TURN-RBT-02 ← C68
- TURN-RBT-03 ← C71
- TURN-RBT-04 ← C69, C71
- TURN-USER-01 ← C20
- TURN-UT-01 ← C72
- TURN-UT-02 ← C73
- TURN-UT-03 ← C6
- TURN-UT-04 ← C75
- TURN-UT-05 ← C74
- TURN-UT-06 ← C76
- TURN-UT-07 ← C76
- TURN-TOW-01 ← C78
- TURN-TOW-02 ← C79

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| BLIND SPOT | BLIND SPOT |
| STOP POSITION | (no gold equivalent) |
| BIKE LANE | BIKE LANE |
| BIKE BOX | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ADVANCE GREEN | ADVANCE GREEN LIGHT |
| PROTECTED LEFT SIGNAL | FULLY PROTECTED LEFT TURN |
| TRANSIT PRIORITY SIGNAL | (no gold equivalent) |
| U-TURN | U-TURN |
