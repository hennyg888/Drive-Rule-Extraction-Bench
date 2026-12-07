# Semantic match: mto_turning_full-corpus_2026_12_03

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/mto_turning_full-corpus_2026_12_03.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | mto · turning · full-corpus |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-042006-eval-match-all-mto-turning` |
| Gold rules | 86 covered, 5 partial, 7 missing |
| Extracted rules (81) | 62 match, 0 conflict, 0 duplicate, 17 out of scope, 2 extra |

## Partial gold rules (5)

- **TURN-GEN-16** (action; faithfulness): C12 says only "look left, ahead and right just before entry"; gold adds "including any sidewalks and paths or trails".
  - gold: WHEN just before entering an intersection to turn, the DRIVER MUST look left, ahead and right, including any sidewalks and paths or trails, to check that the way is clear.
  - C12 (TURN-WAIT-05): WHEN waiting to turn at an intersection, the DRIVER MUST keep checking surrounding traffic, look left, ahead and right just before entry, and check the BLIND SPOT if another vehicle could overtake during the turn.
- **TURN-GEN-21** (exception; conditions and exceptions): C26 adds exception "UNLESS signs or pavement markings direct otherwise"; gold excepts only a right turn with a blocked right lane.
  - gold: WHEN making a turn, the DRIVER MUST turn into the lane on the intersecting road that corresponds to the lane turned from, without going over any lane markings or curbs, UNLESS the turn is a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons.
  - C26 (TURN-MOVE-07): WHEN turning onto an intersecting road, the DRIVER MUST turn into the corresponding lane without going over lane markings or curbs, UNLESS signs or pavement markings direct otherwise OR the turn is right and the right lane cannot be used, in which case the turn is made directly into the next available lane.
- **TURN-RT-10** (strength; strength): C50 frames stop, signal and yield as conditions of "MAY turn right"; gold says "MUST come to a complete stop first... signal... yield".
  - gold: WHEN turning right while facing a red light, the DRIVER MUST come to a complete stop first and wait until the way is clear, signal the turn, and yield to PEDESTRIANS and others using the road.
  - C50 (TURN-LIGHT-02): WHEN facing a steady red light AND stopped completely at the STOP POSITION AND the right turn has been signalled AND the way is clear after yielding to pedestrians and other traffic, the DRIVER MAY turn right, UNLESS a sign prohibits the turn.
- **TURN-LT-16** (strength; strength): C51 frames stop and yield as conditions of "MAY turn left"; gold says "MUST come to a complete stop first... and yield".
  - gold: WHEN turning left on a red light from a one-way road onto a one-way road, the DRIVER MUST come to a complete stop first, wait until the way is clear, and yield to PEDESTRIANS and traffic.
  - C51 (TURN-LIGHT-03): WHEN facing a steady red light on a one-way road AND turning left onto a one-way road AND stopped completely at the STOP POSITION AND the way is clear after yielding to pedestrians and traffic, the DRIVER MAY turn left, UNLESS a sign prohibits the turn.
- **TURN-LT-17** (condition; conditions and exceptions): C74 limited to "at an expressway off-ramp with two left-turn lanes"; gold applies "where there are two left-turning lanes" generally.
  - gold: WHEN a LARGE VEHICLE in front is making a left turn where there are two left-turning lanes, the DRIVER MUST stay well back until the LARGE VEHICLE has cleared the left turn and not drive up into the left one of the two left-turning lanes.
  - C74 (TURN-OTHER-05): WHEN a large vehicle ahead is turning left at an expressway off-ramp with two left-turn lanes, the DRIVER MUST stay well back and do not drive up into the left lane until the large vehicle has cleared the turn.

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

## Out of scope (17)

- C2 (TURN-PREP-02): WHEN preparing to turn AND the turn signals and brake lights are not working, the DRIVER MUST signal a left turn with the left arm extended straight out or a right turn with the left arm extended and bent upward at a right angle. — hand-and-arm signals are human-only actions
- C5 (TURN-PREP-05): WHEN slowing for a turn, the DRIVER of a manual-transmission vehicle MAY downshift into a lower gear. — manual gear shifting
- C6 (TURN-PREP-06): WHEN slowing for a turn, the DRIVER of a manual-transmission vehicle MUST NOT coast with a foot on the clutch pedal. — manual clutch operation
- C13 (TURN-WAIT-06): WHEN preparing to turn AND in doubt about the right-of-way, the DRIVER MUST try to make eye contact with nearby drivers or pedestrians and let the other driver go first if in doubt. — centres on eye contact, a human-only action
- C20 (TURN-MOVE-01): WHEN making a sharp turn, the DRIVER MUST turn the wheel with one hand, cross the other hand over, grip the other side and continue turning. — hand positions on the wheel
- C21 (TURN-MOVE-02): WHEN completing a turn, the DRIVER MUST relax the grip and let the wheel slip or gently feed it through the hands to return it to straight ahead. — hand positions on the wheel
- C22 (TURN-MOVE-03): WHEN turning the steering wheel, the DRIVER MUST NOT turn it with one finger or the flat palm of the hand. — hand positions on the wheel
- C23 (TURN-MOVE-04): WHEN steering through a turn, the DRIVER MUST use both hands throughout the turn, UNLESS a disability prevents use of both hands. — hand positions on the wheel
- C24 (TURN-MOVE-05): WHEN making an intersection turn, the DRIVER of a manual-transmission vehicle MUST NOT shift gears during the turn, UNLESS a shift is needed immediately after starting but before the vehicle is well into the turn OR the intersection is wider than four lanes and not shifting would slow other traffic. — manual gear shifting
- C66 (TURN-ROUND-02): WHEN entering a roundabout to make a turn, the DRIVER MUST check circulating and entering vehicles including cyclists, look left, yield to circulating traffic, stop if necessary and enter in an adequate gap rather than directly beside a circulating vehicle. — entering a roundabout is out of scope per scope notes
- C67 (TURN-ROUND-03): WHEN making a turn through a roundabout, the DRIVER MUST circulate counter-clockwise to the right of the central island, staying in the entry lane and keeping moving except to avoid a collision. — circulating in a roundabout is out of scope per scope notes
- C68 (TURN-ROUND-04): WHEN in the inside lane of a roundabout AND the intended exit has been missed, the DRIVER MUST continue around until reaching that exit again. — circulating in a roundabout is out of scope per scope notes
- C72 (TURN-OTHER-03): WHEN signalling a right turn, the CYCLIST MAY extend the right arm straight out. — cyclist hand signals are out of scope
- C76 (TURN-OTHER-07): WHEN facing a flashing green light or a green left-turn arrow, the PEDESTRIAN MUST NOT cross the road, UNLESS a pedestrian signal directs the PEDESTRIAN to cross. — pedestrians not crossing on a left-turn arrow is out of scope per notes
- C79 (TURN-SNOW-01): WHEN turning the snowmobile, the DRIVER of a snowmobile MUST use body weight to control balance and lean in the intended direction of the turn. — snowmobile body-weight balance is a human action
- C80 (TURN-SNOW-02): WHEN preparing to turn left, the DRIVER of a snowmobile MUST give a visible hand signal well before turning by extending the left arm straight out and pointing in the direction of the turn. — snowmobile hand signals are human-only actions
- C81 (TURN-SNOW-03): WHEN preparing to turn right, the DRIVER of a snowmobile MUST give a visible hand signal well before turning by raising the left arm to shoulder height with the elbow bent and forearm pointing up. — snowmobile hand signals are human-only actions

## Extra (no gold equivalent) (2)

- C56 (TURN-LIGHT-08): WHEN a TRANSIT PRIORITY SIGNAL permits a public transit vehicle to turn across the driver's path, the DRIVER MUST yield to the transit vehicle.
- C71 (TURN-OTHER-02): WHEN driving through an intersection, the DRIVER MUST scan for cyclists waiting to turn left.

## Covered gold rules (86)

- TURN-GEN-01 ← C3
- TURN-GEN-02 ← C1
- TURN-GEN-03 ← C14
- TURN-GEN-05 ← C4
- TURN-GEN-06 ← C4
- TURN-GEN-07 ← C3
- TURN-GEN-08 ← C1
- TURN-GEN-09 ← C4
- TURN-GEN-10 ← C7
- TURN-GEN-11 ← C8
- TURN-GEN-12 ← C10
- TURN-GEN-13 ← C11
- TURN-GEN-14 ← C9
- TURN-GEN-15 ← C12
- TURN-GEN-17 ← C12
- TURN-GEN-19 ← C25
- TURN-GEN-20 ← C25, C27
- TURN-GEN-22 ← C27
- TURN-GEN-23 ← C27
- TURN-GEN-24 ← C75
- TURN-GEN-25 ← C1
- TURN-GEN-26 ← C19
- TURN-RT-01 ← C28
- TURN-RT-02 ← C28
- TURN-RT-03 ← C29
- TURN-RT-04 ← C29, C18
- TURN-RT-05 ← C29
- TURN-RT-06 ← C15
- TURN-RT-07 ← C28
- TURN-RT-08 ← C30
- TURN-RT-09 ← C50
- TURN-RT-11 ← C31
- TURN-RT-12 ← C32
- TURN-RT-13 ← C73
- TURN-RT-14 ← C26, C28
- TURN-LT-01 ← C33
- TURN-LT-02 ← C33, C34
- TURN-LT-03 ← C16, C15
- TURN-LT-04 ← C16
- TURN-LT-05 ← C35
- TURN-LT-06 ← C36
- TURN-LT-07 ← C37
- TURN-LT-08 ← C37
- TURN-LT-09 ← C17
- TURN-LT-10 ← C38, C42
- TURN-LT-11 ← C39
- TURN-LT-12 ← C40, C42
- TURN-LT-13 ← C41
- TURN-LT-14 ← C42
- TURN-LT-15 ← C51
- TURN-LT-18 ← C70
- TURN-LTL-01 ← C43
- TURN-LTL-02 ← C44
- TURN-LTL-03 ← C44
- TURN-LTL-04 ← C44
- TURN-LTL-05 ← C45
- TURN-SIG-01 ← C49
- TURN-SIG-02 ← C15
- TURN-SIG-03 ← C52
- TURN-SIG-04 ← C53
- TURN-SIG-05 ← C54
- TURN-SIG-06 ← C54
- TURN-SIG-07 ← C49
- TURN-SIG-08 ← C55
- TURN-SIG-09 ← C53
- TURN-SIG-10 ← C57
- TURN-SIG-11 ← C58
- TURN-SIG-12 ← C54
- TURN-SIGN-01 ← C47
- TURN-SIGN-02 ← C47
- TURN-SIGN-03 ← C48
- TURN-SIGN-04 ← C46
- TURN-RBT-01 ← C65
- TURN-RBT-02 ← C65
- TURN-RBT-03 ← C69
- TURN-RBT-04 ← C69
- TURN-USER-01 ← C15
- TURN-UT-01 ← C59
- TURN-UT-02 ← C60
- TURN-UT-03 ← C61
- TURN-UT-04 ← C63
- TURN-UT-05 ← C62
- TURN-UT-06 ← C64
- TURN-UT-07 ← C64
- TURN-TOW-01 ← C77
- TURN-TOW-02 ← C78

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| BLIND SPOT | BLIND SPOT |
| BIKE LANE | BIKE LANE |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| U-TURN | U-TURN |
| STOP POSITION | (no gold equivalent) |
| ADVANCE GREEN | ADVANCE GREEN LIGHT |
| PROTECTED LEFT SIGNAL | FULLY PROTECTED LEFT TURN |
| TRANSIT PRIORITY SIGNAL | (no gold equivalent) |
