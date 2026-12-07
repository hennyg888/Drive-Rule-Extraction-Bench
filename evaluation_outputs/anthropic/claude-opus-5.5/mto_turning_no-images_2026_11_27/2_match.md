# Semantic match: mto_turning_no-images_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/mto_turning_no-images_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | mto · turning · no-images |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-042006-eval-match-all-mto-turning` |
| Gold rules | 70 covered, 14 partial, 14 missing |
| Extracted rules (94) | 82 match, 0 conflict, 3 duplicate, 9 out of scope, 0 extra |

## Partial gold rules (14)

- **TURN-GEN-01** (condition; conditions and exceptions): C1 applies only "about to turn a corner"; gold covers "turn a corner or turn around".
  - gold: WHEN about to turn a corner or turn around, the DRIVER MUST check the mirrors and over the shoulder to make sure the way is clear and there is enough space to complete the move safely.
  - C1 (TURN-GEN-01): WHEN about to turn a corner, the DRIVER MUST check the mirrors and over the shoulder to make sure the way is clear and there is enough space to complete the turn safely.
- **TURN-GEN-02** (action; faithfulness): C2 only says "signal well before the turn"; gold adds "make sure other DRIVERS can see the signal".
  - gold: WHEN intending to turn, the DRIVER MUST give the correct signal well before the turn and make sure other DRIVERS can see the signal.
  - C2 (TURN-GEN-02): WHEN about to turn, the DRIVER MUST signal well before the turn.
- **TURN-GEN-07** (condition; conditions and exceptions): C74 covers only "approaching a turn"; gold also covers the "stopping point for a THREE-POINT TURN" and pulling over.
  - gold: WHEN approaching an intersection to make a turn or approaching the stopping point for a THREE-POINT TURN, the DRIVER MUST look all around and check the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes or, if necessary, before pulling over to the right side of the road to stop.
  - C74 (TURN-PROC-01): WHEN approaching a turn, the DRIVER MUST look all around and use the rearview and side mirrors to check traffic behind before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes.
- **TURN-GEN-08** (condition; conditions and exceptions): C75 covers only "approaching a turn"; gold also includes "the stopping point for a THREE-POINT TURN".
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST turn on the signal before slowing down for the turn, UNLESS there are vehicles waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point.
  - C75 (TURN-PROC-02): WHEN approaching a turn, the DRIVER MUST turn on the signal before slowing down for the turn, UNLESS vehicles are waiting to enter the road from side roads or driveways between the DRIVER and the intersection, in which case the DRIVER waits until past these entrances.
- **TURN-GEN-09** (condition; conditions and exceptions): C76 covers only "approaching a turn"; gold also includes "the stopping point for a THREE-POINT TURN".
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST steadily reduce speed.
  - C76 (TURN-PROC-03): WHEN approaching a turn, the DRIVER MUST steadily reduce speed.
- **TURN-GEN-16** (action; faithfulness): C84 says "look left, ahead and right"; gold adds "including any sidewalks and paths or trails".
  - gold: WHEN just before entering an intersection to turn, the DRIVER MUST look left, ahead and right, including any sidewalks and paths or trails, to check that the way is clear.
  - C84 (TURN-PROC-11): WHEN stopped waiting to turn OR about to enter the intersection to turn, the DRIVER MUST keep checking traffic all around and, just before entering, look left, ahead and right to check that the way is clear.
- **TURN-GEN-21** (exception; conditions and exceptions): C91/C92 lack gold's "UNLESS ... right-hand lane ... is blocked by parked vehicles" exception.
  - gold: WHEN making a turn, the DRIVER MUST turn into the lane on the intersecting road that corresponds to the lane turned from, without going over any lane markings or curbs, UNLESS the turn is a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons.
  - C91 (TURN-PROC-18): WHEN making a turn, the DRIVER MUST turn into the corresponding lane on the intersecting road without going over any lane markings or curbs.
  - C92 (TURN-PROC-19): WHEN completing a turn, the DRIVER MUST end the turn in the lane that corresponds to the lane turned from.
- **TURN-GEN-25** (condition; conditions and exceptions): C75 covers only "approaching a turn"; gold also includes "the stopping point for a THREE-POINT TURN".
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN AND vehicles are waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point, the DRIVER MUST wait until past those entrances before signalling.
  - C75 (TURN-PROC-02): WHEN approaching a turn, the DRIVER MUST turn on the signal before slowing down for the turn, UNLESS vehicles are waiting to enter the road from side roads or driveways between the DRIVER and the intersection, in which case the DRIVER waits until past these entrances.
- **TURN-RT-02** (exception; conditions and exceptions): C3/C17 lack gold's "UNLESS signs or pavement markings indicate otherwise".
  - gold: WHEN preparing to turn right, the DRIVER MUST move into the far right lane when the way is clear, or keep as far to the right of the road as possible if the right-hand lane is not marked, UNLESS signs or pavement markings indicate otherwise.
  - C3 (TURN-GEN-03): WHEN preparing to turn AND the way is clear, the DRIVER MUST move into the far right lane for a right turn or the far left lane in the direction of travel for a left turn.
  - C17 (TURN-RT-02): WHEN preparing to make a right turn AND the right-hand lane is not marked, the DRIVER MUST keep as far to the right of the road as possible.
- **TURN-RT-07** (exception; conditions and exceptions): C21 has no exception; gold adds "UNLESS that lane is blocked ... OR signs or pavement markings indicate otherwise".
  - gold: WHEN completing a right turn AND it is safe, the DRIVER MUST turn into the right-hand lane of the road being entered, UNLESS that lane is blocked by parked vehicles or cannot be used for other reasons OR signs or pavement markings indicate otherwise.
  - C21 (TURN-RT-06): WHEN making a right turn AND it is safe, the DRIVER MUST complete the turn into the right-hand lane of the road being entered.
- **TURN-LT-02** (exception; conditions and exceptions): C3 requires "the far left lane" only; gold allows "or the lane that signs or pavement markings indicate".
  - gold: WHEN preparing to turn left, the DRIVER MUST move into the far left lane in the DRIVER's direction, or the lane that signs or pavement markings indicate, once the way is clear, and look ahead, behind, left, right and left again and check the BLIND SPOTS.
  - C3 (TURN-GEN-03): WHEN preparing to turn AND the way is clear, the DRIVER MUST move into the far right lane for a right turn or the far left lane in the direction of travel for a left turn.
  - C30 (TURN-LT-02): WHEN about to make a left turn, the DRIVER MUST look ahead, behind, left, right and left again, check the BLIND SPOTs, and make the turn only when the way is clear.
- **TURN-LTL-05** (action; faithfulness): C48 forbids only "for passing"; gold forbids use "for anything other than left turns".
  - gold: WHEN on a road with a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use that lane for anything other than left turns.
  - C48 (TURN-LTL-05): WHEN on a road with a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use the TWO-WAY LEFT-TURN LANE for passing.
- **TURN-SIGN-04** (condition; conditions and exceptions): C15 covers only "a white arrow painted on it"; gold also covers "lane-use arrow signs ... above the road".
  - gold: WHEN lane-use arrow signs are shown above the road or on the pavement before an intersection OR a white arrow is painted on the DRIVER's lane, the DRIVER MUST travel in the direction shown for the DRIVER's lane.
  - C15 (TURN-GEN-15): WHEN in a lane with a white arrow painted on it, the DRIVER MAY ONLY move in the direction of the arrow.
- **TURN-USER-01** (condition; conditions and exceptions): C59 is limited to "a signalled CROSSWALK"; gold applies to turning "across a CROSSWALK" of any kind.
  - gold: WHEN turning at an intersection across a CROSSWALK, the DRIVER MUST watch for PEDESTRIANS crossing.
  - C59 (TURN-USER-01): WHEN turning at an intersection with a signalled CROSSWALK, especially when turning left, the DRIVER MUST watch for pedestrians crossing.

## Conflicting extracted rules (0)


## Missing gold rules (14)

- TURN-GEN-18: WHEN turning left or right at an intersection, the DRIVER MUST NOT make the turn in a way that forces another vehicle or PEDESTRIAN that has the RIGHT-OF-WAY to take action to avoid the DRIVER's vehicle.
- TURN-GEN-26: WHEN entering a road from a private road or driveway, the DRIVER MUST yield to vehicles on the road and PEDESTRIANS on the sidewalk.
- TURN-LT-18: WHEN turning left where a left-turn lane is available, the CYCLIST MAY make the left turn from the left-turn lane.
- TURN-SIGN-01: WHEN at an intersection with a no-left-turn sign, the DRIVER MUST NOT turn left at the intersection.
- TURN-SIGN-02: WHEN a no-left-turn sign shows times or days AND the current time and day are within those shown, the DRIVER MUST NOT turn left.
- TURN-RBT-03: WHEN in a roundabout AND the DRIVER has passed the exit before the one the DRIVER wants, the DRIVER MUST use the right-turn signal, and watch for PEDESTRIANS when exiting.
- TURN-RBT-04: WHEN exiting a multi-lane roundabout, the DRIVER MUST stay to the left if the DRIVER entered from the left lane, or stay to the right if the DRIVER entered from the right lane, and watch for vehicles on the right that continue to circulate when exiting from the left lane.
- TURN-UT-01: WHEN needing to turn around to go in the opposite direction, the DRIVER SHOULD drive around the block, UNLESS driving around the block is not possible.
- TURN-UT-03: WHEN a sign prohibits U-TURNS, the DRIVER MUST NOT make a U-TURN.
- TURN-UT-08: WHEN on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view, the DRIVER MUST NOT make a THREE-POINT TURN.
- TURN-UT-09: WHEN about to make a THREE-POINT TURN, the DRIVER MUST stop at the far right side of the road, parallel to the curb and not more than 30 centimetres away, or as far as possible off the travelled part of the road if there is no curb, without blocking an entrance or other traffic.
- TURN-UT-10: WHEN making a THREE-POINT TURN, the DRIVER MUST signal left and, when the way is clear in both directions, move forward slowly and smoothly turning the wheel sharply left to the far side of the road and stop; shift into reverse, signal right, check the way is still clear and back up slowly turning the wheel sharply right to the other side and stop; then shift to forward gear, check traffic and drive forward when the way is clear.
- TURN-UT-11: WHEN making a THREE-POINT TURN, the DRIVER MUST use the whole road, reverse only once, and not reverse over the edge or shoulder of the road or into the curb.
- TURN-UT-12: WHEN making a THREE-POINT TURN, the DRIVER MUST check the mirrors and BLIND SPOT just before starting, wait until the way is clear or traffic has stopped to let the DRIVER turn, and check traffic in both directions each time the vehicle stops.

## Duplicates (3)

- C4 (TURN-GEN-04): WHEN about to turn a corner, the DRIVER MUST look from side to side and check the BLIND SPOTs to make sure the way is clear. — repeats C1's pre-turn check that the way is clear
- C7 (TURN-GEN-07): WHEN making a turn, the DRIVER SHOULD NOT brake and steer at the same time. — weaker restatement of C6's finish braking before steering
- C64 (TURN-UT-02): WHEN making a U-TURN, the DRIVER MUST be able to see well in both directions. — general visibility requirement repeated more specifically by C66

## Out of scope (9)

- C8 (TURN-GEN-08): WHEN making a sharp turn, the DRIVER MUST use hand-over-hand steering, turning the wheel with one hand and crossing the other hand over it to grip the other side and continue turning. — hand-over-hand steering is a hand technique
- C9 (TURN-GEN-09): WHEN turning the steering wheel during a turn, the DRIVER MUST NOT turn the steering wheel with one finger or the flat palm of the hand. — hand position on the steering wheel
- C10 (TURN-GEN-10): WHEN completing a turn, the DRIVER MUST relax the grip and let the steering wheel slip or feed it through the hands back to the straight-ahead position, and gradually increase speed. — hand grip technique for returning the wheel
- C13 (TURN-GEN-13): WHEN approaching an intersection on a main road AND the intersection is blocked with traffic, the DRIVER MUST stop before entering the intersection and wait until the traffic ahead moves on, UNLESS the DRIVER is turning left or right. — blocked-intersection rule's turning exception is out of scope per scope notes
- C77 (TURN-PROC-04): WHEN slowing down approaching a turn, the DRIVER of a vehicle with manual transmission MAY downshift into a lower gear. — manual gear shifting
- C78 (TURN-PROC-05): WHEN slowing down approaching a turn, the DRIVER of a vehicle with manual transmission MUST NOT coast with a foot on the clutch pedal. — manual clutch use
- C85 (TURN-PROC-12): WHEN turning AND there is doubt about the right-of-way, the DRIVER SHOULD try to make eye contact with nearby drivers or pedestrians. — eye contact is a human-only action
- C87 (TURN-PROC-14): WHEN making a turn, the DRIVER MUST use both hands to turn the steering wheel throughout the turn, UNLESS the DRIVER has a disability that prevents using both hands. — hand positions on the steering wheel
- C88 (TURN-PROC-15): WHEN making a turn, the DRIVER of a vehicle with manual transmission MUST NOT shift gears during the turn, UNLESS the shift is made immediately after the vehicle starts moving but before it is well into the turn, OR the intersection is wider than four lanes AND not shifting would slow down other traffic. — manual gear shifting during turns

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (70)

- TURN-GEN-03 ← C12
- TURN-GEN-04 ← C11
- TURN-GEN-05 ← C5
- TURN-GEN-06 ← C6
- TURN-GEN-10 ← C79
- TURN-GEN-11 ← C80
- TURN-GEN-12 ← C81
- TURN-GEN-13 ← C82
- TURN-GEN-14 ← C83
- TURN-GEN-15 ← C84
- TURN-GEN-17 ← C86
- TURN-GEN-19 ← C89
- TURN-GEN-20 ← C90
- TURN-GEN-22 ← C93
- TURN-GEN-23 ← C94
- TURN-GEN-24 ← C14
- TURN-RT-01 ← C16
- TURN-RT-03 ← C18
- TURN-RT-04 ← C19
- TURN-RT-05 ← C20
- TURN-RT-06 ← C22
- TURN-RT-08 ← C25
- TURN-RT-09 ← C23
- TURN-RT-10 ← C23, C24
- TURN-RT-11 ← C26
- TURN-RT-12 ← C27
- TURN-RT-13 ← C61
- TURN-RT-14 ← C28
- TURN-LT-01 ← C29
- TURN-LT-03 ← C31
- TURN-LT-04 ← C32
- TURN-LT-05 ← C33
- TURN-LT-06 ← C34
- TURN-LT-07 ← C35
- TURN-LT-08 ← C36
- TURN-LT-09 ← C60
- TURN-LT-10 ← C37
- TURN-LT-11 ← C38
- TURN-LT-12 ← C39
- TURN-LT-13 ← C40
- TURN-LT-14 ← C41
- TURN-LT-15 ← C42
- TURN-LT-16 ← C42, C43
- TURN-LT-17 ← C62
- TURN-LTL-01 ← C44
- TURN-LTL-02 ← C45
- TURN-LTL-03 ← C46
- TURN-LTL-04 ← C47
- TURN-SIG-01 ← C49
- TURN-SIG-02 ← C50
- TURN-SIG-03 ← C51
- TURN-SIG-04 ← C52
- TURN-SIG-05 ← C53
- TURN-SIG-06 ← C53
- TURN-SIG-07 ← C55
- TURN-SIG-08 ← C56
- TURN-SIG-09 ← C52
- TURN-SIG-10 ← C57
- TURN-SIG-11 ← C58
- TURN-SIG-12 ← C54
- TURN-SIGN-03 ← C23
- TURN-RBT-01 ← C69
- TURN-RBT-02 ← C70
- TURN-UT-02 ← C63
- TURN-UT-04 ← C66
- TURN-UT-05 ← C65
- TURN-UT-06 ← C67
- TURN-UT-07 ← C68
- TURN-TOW-01 ← C71, C72
- TURN-TOW-02 ← C73

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BLIND SPOT | BLIND SPOT |
| CROSSWALK | CROSSWALK |
| STOP LINE | STOP LINE |
| LEFT-TURN LANE | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ADVANCE GREEN LIGHT | ADVANCE GREEN LIGHT |
| FULLY PROTECTED LEFT-TURN INTERSECTION | FULLY PROTECTED LEFT TURN |
| U-TURN | U-TURN |
| BIKE LANE | BIKE LANE |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
| LARGE VEHICLE | LARGE VEHICLE |
| ROUNDABOUT | (no gold equivalent) |
