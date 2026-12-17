# Semantic match: mto_turning_v1_change_a

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `evaluation_outputs/test_mutation/mutants/mto_turning/v1_change_a.json` |
| Extractor | mutation / v1_change_a |
| Handbook · topic · modality | mto · turning · mutant |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261217-133856-eval-match-mutation` |
| Gold rules | 87 covered, 8 partial, 3 missing |
| Extracted rules (98) | 95 match, 0 conflict, 2 duplicate, 0 out of scope, 1 extra |

## Partial gold rules (8)

- **TURN-GEN-08** (exception; conditions and exceptions): C72 has no exception; gold adds "UNLESS there are vehicles waiting to enter the road from side roads or driveways".
  - gold: WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST turn on the signal before slowing down for the turn, UNLESS there are vehicles waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point.
  - C72 (TURN-GEN-08): WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST turn on the signal before slowing down for the turn.
- **TURN-RT-01** (exception; conditions and exceptions): C86 has no exception; gold adds "UNLESS signs or pavement markings indicate otherwise".
  - gold: WHEN making a right turn, the DRIVER MUST begin and end the turn close to the right side of the road, UNLESS signs or pavement markings indicate otherwise.
  - C86 (TURN-RT-01): WHEN making a right turn, the DRIVER MUST begin and end the turn close to the right side of the road.
- **TURN-RT-06** (condition; scope): C87 applies whenever "PEDESTRIANS are in or approaching the DRIVER's path"; gold limits it to "turning right at an intersection".
  - gold: WHEN turning right at an intersection AND PEDESTRIANS are in or approaching the DRIVER's path, the DRIVER MUST wait for them to cross.
  - C87 (TURN-RT-06): WHEN PEDESTRIANS are in or approaching the DRIVER's path, the DRIVER MUST wait for them to cross.
- **TURN-RT-07** (condition; conditions and exceptions): C4's condition is only "WHEN it is safe"; gold requires "completing a right turn AND it is safe".
  - gold: WHEN completing a right turn AND it is safe, the DRIVER MUST turn into the right-hand lane of the road being entered, UNLESS that lane is blocked by parked vehicles or cannot be used for other reasons OR signs or pavement markings indicate otherwise.
  - C4 (TURN-RT-07): WHEN it is safe, the DRIVER MUST turn into the right-hand lane of the road being entered, UNLESS that lane is blocked by parked vehicles or cannot be used for other reasons OR signs or pavement markings indicate otherwise.
- **TURN-LT-09** (condition; conditions and exceptions): C51 adds "AND it is dusk"; gold applies whenever "turning left in front of an oncoming motorcycle with its turn signal on".
  - gold: WHEN turning left in front of an oncoming motorcycle with its turn signal on, the DRIVER MUST make sure the motorcyclist is actually turning before turning.
  - C51 (TURN-LT-09): WHEN turning left in front of an oncoming motorcycle with its turn signal on AND it is dusk, the DRIVER MUST make sure the motorcyclist is actually turning before turning.
- **TURN-LT-16** (condition; conditions and exceptions): C41 adds "AND the pavement is wet"; gold applies to any left turn on red from one-way onto one-way.
  - gold: WHEN turning left on a red light from a one-way road onto a one-way road, the DRIVER MUST come to a complete stop first, wait until the way is clear, and yield to PEDESTRIANS and traffic.
  - C41 (TURN-LT-16): WHEN turning left on a red light from a one-way road onto a one-way road AND the pavement is wet, the DRIVER MUST come to a complete stop first, wait until the way is clear, and yield to PEDESTRIANS and traffic.
- **TURN-LTL-03** (condition; conditions and exceptions): C68 adds "AND the intended turn is into a driveway"; gold applies to any turn "using a TWO-WAY LEFT-TURN LANE".
  - gold: WHEN using a TWO-WAY LEFT-TURN LANE to turn left, the DRIVER MUST carefully move forward to a spot opposite the road or driveway where the DRIVER wants to turn.
  - C68 (TURN-LTL-03): WHEN using a TWO-WAY LEFT-TURN LANE to turn left AND the intended turn is into a driveway, the DRIVER MUST carefully move forward to a spot opposite the road or driveway where the DRIVER wants to turn.
- **TURN-SIG-09** (condition; conditions and exceptions): C58 says "WHEN facing a left-turn green arrow"; gold requires "at a FULLY PROTECTED LEFT TURN AND facing a left-turn green arrow".
  - gold: WHEN at a FULLY PROTECTED LEFT TURN AND facing a left-turn green arrow, the DRIVER MAY turn left from the left-turn lane.
  - C58 (TURN-SIG-09): WHEN facing a left-turn green arrow, the DRIVER MAY turn left from the left-turn lane.

## Conflicting extracted rules (0)


## Missing gold rules (3)

- TURN-GEN-26: WHEN entering a road from a private road or driveway, the DRIVER MUST yield to vehicles on the road and PEDESTRIANS on the sidewalk.
- TURN-LT-10: WHEN turning left from a two-way road onto a two-way road, the DRIVER MUST turn from the lane closest to the centre line to the lane just right of the centre line, following a smooth arc, then move into the right curb lane when possible.
- TURN-SIGN-02: WHEN a no-left-turn sign shows times or days AND the current time and day are within those shown, the DRIVER MUST NOT turn left.

## Duplicates (2)

- C1 (INJECT:tx:TURN-LT-04): WHEN turning left, the DRIVER MUST YIELD the RIGHT-OF-WAY to ONCOMING TRAFFIC. — repeats the approaching-traffic part of C8
- C50 (INJECT:tx:TURN-RT-02): WHEN about to start a right turn, the DRIVER MUST look both ways. — vaguer restatement of C5's look ahead, left, right and left again

## Out of scope (0)

None.

## Extra (no gold equivalent) (1)

- C92 (INJECT:tx:TURN-USER-09): WHEN changing lanes to make a left turn, the CYCLIST SHOULD follow the same path any other vehicle would take traveling in the same direction.

## Covered gold rules (87)

- TURN-GEN-01 ← C7
- TURN-GEN-02 ← C12
- TURN-GEN-03 ← C38
- TURN-GEN-04 ← C43
- TURN-GEN-05 ← C95
- TURN-GEN-06 ← C48
- TURN-GEN-07 ← C28
- TURN-GEN-09 ← C34
- TURN-GEN-10 ← C74
- TURN-GEN-11 ← C80
- TURN-GEN-12 ← C35
- TURN-GEN-13 ← C42
- TURN-GEN-14 ← C79
- TURN-GEN-15 ← C52
- TURN-GEN-16 ← C84
- TURN-GEN-17 ← C71
- TURN-GEN-18 ← C54
- TURN-GEN-19 ← C20
- TURN-GEN-20 ← C33
- TURN-GEN-21 ← C6
- TURN-GEN-22 ← C11
- TURN-GEN-23 ← C40
- TURN-GEN-24 ← C67
- TURN-GEN-25 ← C91
- TURN-RT-02 ← C18
- TURN-RT-03 ← C5
- TURN-RT-04 ← C64
- TURN-RT-05 ← C53
- TURN-RT-08 ← C3
- TURN-RT-09 ← C85, C88
- TURN-RT-10 ← C16
- TURN-RT-11 ← C65
- TURN-RT-12 ← C76
- TURN-RT-13 ← C31
- TURN-RT-14 ← C55
- TURN-LT-01 ← C56
- TURN-LT-02 ← C73
- TURN-LT-03 ← C8
- TURN-LT-04 ← C45
- TURN-LT-05 ← C19
- TURN-LT-06 ← C15
- TURN-LT-07 ← C36
- TURN-LT-08 ← C62
- TURN-LT-11 ← C66
- TURN-LT-12 ← C21
- TURN-LT-13 ← C98
- TURN-LT-14 ← C57
- TURN-LT-15 ← C61
- TURN-LT-17 ← C81
- TURN-LT-18 ← C39
- TURN-LTL-01 ← C70
- TURN-LTL-02 ← C13
- TURN-LTL-04 ← C83
- TURN-LTL-05 ← C9
- TURN-SIG-01 ← C17
- TURN-SIG-02 ← C30
- TURN-SIG-03 ← C93
- TURN-SIG-04 ← C23
- TURN-SIG-05 ← C97
- TURN-SIG-06 ← C94
- TURN-SIG-07 ← C90
- TURN-SIG-08 ← C22
- TURN-SIG-10 ← C78
- TURN-SIG-11 ← C77
- TURN-SIG-12 ← C59
- TURN-SIGN-01 ← C96
- TURN-SIGN-03 ← C88
- TURN-SIGN-04 ← C75
- TURN-RBT-01 ← C89
- TURN-RBT-02 ← C37
- TURN-RBT-03 ← C10
- TURN-RBT-04 ← C63
- TURN-USER-01 ← C27
- TURN-UT-01 ← C29
- TURN-UT-02 ← C47
- TURN-UT-03 ← C26
- TURN-UT-04 ← C14
- TURN-UT-05 ← C60
- TURN-UT-06 ← C25
- TURN-UT-07 ← C46
- TURN-UT-08 ← C2
- TURN-UT-09 ← C24
- TURN-UT-10 ← C82
- TURN-UT-11 ← C69
- TURN-UT-12 ← C44
- TURN-TOW-01 ← C32
- TURN-TOW-02 ← C49

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| BIKE LANE | BIKE LANE |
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
| YIELD | (no gold equivalent) |
| ONCOMING TRAFFIC | (no gold equivalent) |
