# Semantic match: mto_turning_full-corpus_2026_11_27

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/mto_turning_full-corpus_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | mto · turning · full-corpus |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261206-153723-eval-match-all` |
| Gold rules | 84 covered, 11 partial, 3 missing |
| Extracted rules (101) | 94 match, 0 conflict, 0 duplicate, 7 out of scope, 0 extra |

## Partial gold rules (11)

- **TURN-GEN-07** (condition; conditions and exceptions): C13 covers only "approaching an intersection to make a turn"; gold also covers "the stopping point for a THREE-POINT TURN" and pulling over.
  - gold: WHEN approaching an intersection to make a turn or approaching the stopping point for a THREE-POINT TURN, the DRIVER MUST look all around and check the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes or, if necessary, before pulling over to the right side of the road to stop.
  - C13 (TURN-GEN-13): WHEN approaching an intersection to make a turn, the DRIVER MUST look all around and check the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes.
- **TURN-GEN-08** (condition; conditions and exceptions): C14 says only "approaching a turn"; gold also applies to "the stopping point for a THREE-POINT TURN".
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST turn on the signal before slowing down for the turn, UNLESS there are vehicles waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point.
  - C14 (TURN-GEN-14): WHEN approaching a turn, the DRIVER MUST turn on the signal before slowing down for the turn, UNLESS there are vehicles waiting to enter the road from side roads or driveways between the DRIVER and the intersection, in which case the signal is turned on only after passing those entrances.
- **TURN-GEN-09** (condition; conditions and exceptions): C15 says only "approaching a turn"; gold also applies to "the stopping point for a THREE-POINT TURN".
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST steadily reduce speed.
  - C15 (TURN-GEN-15): WHEN approaching a turn, the DRIVER MUST steadily reduce speed and not coast with a foot on the clutch pedal.
- **TURN-GEN-21** (exception; conditions and exceptions): C28 has no exception; gold adds "UNLESS the turn is a right turn AND the right-hand lane ... is blocked".
  - gold: WHEN making a turn, the DRIVER MUST turn into the lane on the intersecting road that corresponds to the lane turned from, without going over any lane markings or curbs, UNLESS the turn is a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons.
  - C28 (TURN-GEN-28): WHEN making a turn, the DRIVER MUST turn into the lane on the intersecting road that corresponds to the lane turned from, without going over any lane markings or curbs.
- **TURN-GEN-25** (condition; conditions and exceptions): C14 says only "approaching a turn"; gold also covers "the stopping point for a THREE-POINT TURN".
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN AND vehicles are waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point, the DRIVER MUST wait until past those entrances before signalling.
  - C14 (TURN-GEN-14): WHEN approaching a turn, the DRIVER MUST turn on the signal before slowing down for the turn, UNLESS there are vehicles waiting to enter the road from side roads or driveways between the DRIVER and the intersection, in which case the signal is turned on only after passing those entrances.
- **TURN-RT-02** (exception; conditions and exceptions): C33 has no exception; gold adds "UNLESS signs or pavement markings indicate otherwise".
  - gold: WHEN preparing to turn right, the DRIVER MUST move into the far right lane when the way is clear, or keep as far to the right of the road as possible if the right-hand lane is not marked, UNLESS signs or pavement markings indicate otherwise.
  - C33 (TURN-RT-02): WHEN preparing to turn right, the DRIVER MUST move into the right-hand lane when the way is clear, or keep as far to the right of the road as possible if the right-hand lane is not marked.
- **TURN-RT-07** (exception; conditions and exceptions): C38 omits gold's exception "OR signs or pavement markings indicate otherwise".
  - gold: WHEN completing a right turn AND it is safe, the DRIVER MUST turn into the right-hand lane of the road being entered, UNLESS that lane is blocked by parked vehicles or cannot be used for other reasons OR signs or pavement markings indicate otherwise.
  - C38 (TURN-RT-07): WHEN completing a right turn, the DRIVER MUST turn into the right-hand lane of the road being entered, UNLESS that lane is blocked by parked vehicles or cannot be used for other reasons, in which case the DRIVER moves directly to the next available lane.
- **TURN-LT-02** (exception; conditions and exceptions): C46 says only "far left lane"; gold adds "or the lane that signs or pavement markings indicate".
  - gold: WHEN preparing to turn left, the DRIVER MUST move into the far left lane in the DRIVER's direction, or the lane that signs or pavement markings indicate, once the way is clear, and look ahead, behind, left, right and left again and check the BLIND SPOTS.
  - C46 (TURN-LT-02): WHEN preparing to turn left, the DRIVER MUST move into the far left lane when the way is clear, look ahead, behind, left, right and left again, and check the BLIND SPOTS.
- **TURN-LT-09** (strength; strength): C53 says "SHOULD make sure the motorcyclist is actually turning"; gold says "MUST make sure".
  - gold: WHEN turning left in front of an oncoming motorcycle with its turn signal on, the DRIVER MUST make sure the motorcyclist is actually turning before turning.
  - C53 (TURN-LT-09): WHEN turning left in front of an oncoming motorcycle with its turn signal on, the DRIVER SHOULD make sure the motorcyclist is actually turning before turning.
- **TURN-SIGN-02** (condition; conditions and exceptions): C81 says "shows times"; gold says "shows times or days", so day-only restrictions are not covered.
  - gold: WHEN a no-left-turn sign shows times or days AND the current time and day are within those shown, the DRIVER MUST NOT turn left.
  - C81 (TURN-SIGN-02): WHEN a no-left-turn sign shows times AND the current time is within the times shown, the DRIVER MUST NOT turn left.
- **TURN-USER-01** (strength; strength): C87 says "SHOULD watch for PEDESTRIANS crossing"; gold says "MUST watch for PEDESTRIANS crossing".
  - gold: WHEN turning at an intersection across a CROSSWALK, the DRIVER MUST watch for PEDESTRIANS crossing.
  - C87 (TURN-USER-01): WHEN turning at a crosswalk, including a signalled crosswalk, especially when turning left, the DRIVER SHOULD watch for PEDESTRIANS crossing.

## Conflicting extracted rules (0)


## Missing gold rules (3)

- TURN-GEN-26: WHEN entering a road from a private road or driveway, the DRIVER MUST yield to vehicles on the road and PEDESTRIANS on the sidewalk.
- TURN-RBT-03: WHEN in a roundabout AND the DRIVER has passed the exit before the one the DRIVER wants, the DRIVER MUST use the right-turn signal, and watch for PEDESTRIANS when exiting.
- TURN-RBT-04: WHEN exiting a multi-lane roundabout, the DRIVER MUST stay to the left if the DRIVER entered from the left lane, or stay to the right if the DRIVER entered from the right lane, and watch for vehicles on the right that continue to circulate when exiting from the left lane.

## Duplicates (0)

None.

## Out of scope (7)

- C3 (TURN-GEN-03): WHEN intending to turn AND the turn signals are not working, the DRIVER MUST use hand and arm signals: for a left turn the left arm extended straight out, for a right turn the left arm extended out and bent up at a right angle. — hand-and-arm signals are human-only actions
- C8 (TURN-GEN-08): WHEN making a sharp turn, the DRIVER MUST turn the steering wheel hand over hand: turn with one hand, cross the other hand over it, grip the wheel on the other side and continue turning. — hand positions on the steering wheel
- C9 (TURN-GEN-09): WHEN turning the steering wheel, the DRIVER MUST NOT turn it with one finger or the flat palm of a hand. — hand positions on the steering wheel
- C10 (TURN-GEN-10): WHEN the turn is completed, the DRIVER MUST relax the grip and let the steering wheel slip or feed it gently through the hands back to the straight-ahead position, and gradually increase speed. — hand technique for returning the steering wheel
- C11 (TURN-GEN-11): WHEN making a turn, the DRIVER MUST use both hands to turn the steering wheel throughout the turn, UNLESS the DRIVER has a disability that prevents using both hands. — hand use on the steering wheel
- C12 (TURN-GEN-12): WHEN making a turn, the DRIVER of a vehicle with manual transmission MUST NOT shift gears during the turn, UNLESS the shift is made immediately after the vehicle starts moving and before it is well into the turn OR the intersection is wider than four lanes and not shifting would slow down other traffic. — manual gear shifting
- C23 (TURN-GEN-23): WHEN there is doubt about the RIGHT-OF-WAY while turning, the DRIVER SHOULD try to make eye contact with nearby drivers or PEDESTRIANS. — eye contact is a human-only action

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (84)

- TURN-GEN-01 ← C1
- TURN-GEN-02 ← C2
- TURN-GEN-03 ← C4
- TURN-GEN-04 ← C5
- TURN-GEN-05 ← C6
- TURN-GEN-06 ← C7
- TURN-GEN-10 ← C16
- TURN-GEN-11 ← C17
- TURN-GEN-12 ← C18
- TURN-GEN-13 ← C19
- TURN-GEN-14 ← C20
- TURN-GEN-15 ← C21
- TURN-GEN-16 ← C22
- TURN-GEN-17 ← C24
- TURN-GEN-18 ← C25
- TURN-GEN-19 ← C26
- TURN-GEN-20 ← C27
- TURN-GEN-22 ← C29
- TURN-GEN-23 ← C30
- TURN-GEN-24 ← C31
- TURN-RT-01 ← C32
- TURN-RT-03 ← C34
- TURN-RT-04 ← C35
- TURN-RT-05 ← C36
- TURN-RT-06 ← C37
- TURN-RT-08 ← C39
- TURN-RT-09 ← C40
- TURN-RT-10 ← C40, C41
- TURN-RT-11 ← C42
- TURN-RT-12 ← C43
- TURN-RT-13 ← C44
- TURN-RT-14 ← C38
- TURN-LT-01 ← C45
- TURN-LT-03 ← C47
- TURN-LT-04 ← C48
- TURN-LT-05 ← C49
- TURN-LT-06 ← C50
- TURN-LT-07 ← C51
- TURN-LT-08 ← C52
- TURN-LT-10 ← C54
- TURN-LT-11 ← C55
- TURN-LT-12 ← C56
- TURN-LT-13 ← C57
- TURN-LT-14 ← C58
- TURN-LT-15 ← C59
- TURN-LT-16 ← C59, C60
- TURN-LT-17 ← C61
- TURN-LT-18 ← C62
- TURN-LTL-01 ← C63
- TURN-LTL-02 ← C64
- TURN-LTL-03 ← C65
- TURN-LTL-04 ← C66
- TURN-LTL-05 ← C67, C68
- TURN-SIG-01 ← C69
- TURN-SIG-02 ← C70
- TURN-SIG-03 ← C71
- TURN-SIG-04 ← C72
- TURN-SIG-05 ← C73
- TURN-SIG-06 ← C74
- TURN-SIG-07 ← C75
- TURN-SIG-08 ← C76
- TURN-SIG-09 ← C77
- TURN-SIG-10 ← C78
- TURN-SIG-11 ← C79
- TURN-SIG-12 ← C74
- TURN-SIGN-01 ← C80
- TURN-SIGN-03 ← C82
- TURN-SIGN-04 ← C83, C84
- TURN-RBT-01 ← C85
- TURN-RBT-02 ← C86
- TURN-UT-01 ← C88
- TURN-UT-02 ← C89
- TURN-UT-03 ← C90
- TURN-UT-04 ← C91
- TURN-UT-05 ← C92
- TURN-UT-06 ← C93
- TURN-UT-07 ← C94
- TURN-UT-08 ← C95
- TURN-UT-09 ← C96
- TURN-UT-10 ← C97
- TURN-UT-11 ← C98
- TURN-UT-12 ← C99
- TURN-TOW-01 ← C100
- TURN-TOW-02 ← C101

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| RIGHT-OF-WAY | RIGHT-OF-WAY |
| BLIND SPOT | BLIND SPOT |
| STOP LINE | STOP LINE |
| CROSSWALK | CROSSWALK |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ADVANCE GREEN LIGHT | ADVANCE GREEN LIGHT |
| FULLY PROTECTED LEFT TURN | FULLY PROTECTED LEFT TURN |
| U-TURN | U-TURN |
| THREE-POINT TURN | THREE-POINT TURN |
| LARGE VEHICLE | LARGE VEHICLE |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
