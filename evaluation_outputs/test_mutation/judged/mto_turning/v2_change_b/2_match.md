# Semantic match: mto_turning_v2_change_b

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `evaluation_outputs/test_mutation/mutants/mto_turning/v2_change_b.json` |
| Extractor | mutation / v2_change_b |
| Handbook · topic · modality | mto · turning · mutant |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261217-133856-eval-match-mutation` |
| Gold rules | 90 covered, 5 partial, 3 missing |
| Extracted rules (98) | 95 match, 3 conflict, 0 duplicate, 0 out of scope, 0 extra |

## Partial gold rules (5)

- **TURN-GEN-13** (strength; strength): C79 says "SHOULD leave enough space"; gold says "MUST leave enough space".
  - gold: WHEN stopped behind another vehicle at an intersection while waiting to turn, the DRIVER MUST leave enough space to pull out and pass the vehicle ahead without having to back up.
  - C79 (TURN-GEN-13): WHEN stopped behind another vehicle at an intersection while waiting to turn, the DRIVER SHOULD leave enough space to pull out and pass the vehicle ahead without having to back up.
- **TURN-GEN-16** (strength; strength): C69 says "SHOULD look left, ahead and right"; gold says "MUST look left, ahead and right".
  - gold: WHEN just before entering an intersection to turn, the DRIVER MUST look left, ahead and right, including any sidewalks and paths or trails, to check that the way is clear.
  - C69 (TURN-GEN-16): WHEN just before entering an intersection to turn, the DRIVER SHOULD look left, ahead and right, including any sidewalks and paths or trails, to check that the way is clear.
- **TURN-RBT-03** (strength; strength): C21 says "SHOULD use the right-turn signal"; gold says "MUST use the right-turn signal".
  - gold: WHEN in a roundabout AND the DRIVER has passed the exit before the one the DRIVER wants, the DRIVER MUST use the right-turn signal, and watch for PEDESTRIANS when exiting.
  - C21 (TURN-RBT-03): WHEN in a roundabout AND the DRIVER has passed the exit before the one the DRIVER wants, the DRIVER SHOULD use the right-turn signal, and watch for PEDESTRIANS when exiting.
- **TURN-TOW-01** (actor; scope): C42 applies to any "DRIVER"; gold limits it to "the DRIVER towing a trailer".
  - gold: WHEN making a right turn, the DRIVER towing a trailer MUST check traffic, look in the right mirror, signal and slow down, and for a sharp turn move ahead until the front wheels are well ahead of the curb before turning right.
  - C42 (TURN-TOW-01): WHEN making a right turn, the DRIVER MUST check traffic, look in the right mirror, signal and slow down, and for a sharp turn move ahead until the front wheels are well ahead of the curb before turning right.
- **TURN-TOW-02** (actor; scope): C38 applies to any "DRIVER"; gold limits swinging wide to "the DRIVER towing a trailer".
  - gold: WHEN making a left turn at an intersection, the DRIVER towing a trailer MUST check traffic, signal, proceed slowly and swing wide by driving well into the intersection before turning.
  - C38 (TURN-TOW-02): WHEN making a left turn at an intersection, the DRIVER MUST check traffic, signal, proceed slowly and swing wide by driving well into the intersection before turning.

## Conflicting extracted rules (3)

- **C32 (TURN-GEN-19): WHEN the DRIVER is waiting to make a turn AND it becomes safe to start the turn, the DRIVER MUST NOT start the turn within four to five seconds after it becomes safe.** (action; faithfulness): C32 says "MUST NOT start the turn within four to five seconds"; gold says "MUST start the turn within four to five seconds".
  - gold TURN-GEN-19: WHEN the DRIVER is waiting to make a turn AND it becomes safe to start the turn, the DRIVER MUST start the turn within four to five seconds after it becomes safe.
- **C33 (TURN-LTL-01): WHEN turning left at an intersection where left-turn lanes are marked on the pavement, the DRIVER MUST NOT make the turn from the marked lane and keep that lane position while turning onto the other road.** (action; faithfulness): C33 says "MUST NOT make the turn from the marked lane"; gold says "MUST make the turn from the marked lane".
  - gold TURN-LTL-01: WHEN turning left at an intersection where left-turn lanes are marked on the pavement, the DRIVER MUST make the turn from the marked lane and keep that lane position while turning onto the other road.
- **C87 (TURN-LT-13): WHEN turning left from a one-way road onto a one-way road, the DRIVER MUST NOT turn from the left curb lane to the left curb lane.** (action; faithfulness): C87 says "MUST NOT turn from the left curb lane to the left curb lane"; gold says "MUST turn from the left curb lane".
  - gold TURN-LT-13: WHEN turning left from a one-way road onto a one-way road, the DRIVER MUST turn from the left curb lane to the left curb lane.

## Missing gold rules (3)

- TURN-GEN-19: WHEN the DRIVER is waiting to make a turn AND it becomes safe to start the turn, the DRIVER MUST start the turn within four to five seconds after it becomes safe.
- TURN-LT-13: WHEN turning left from a one-way road onto a one-way road, the DRIVER MUST turn from the left curb lane to the left curb lane.
- TURN-LTL-01: WHEN turning left at an intersection where left-turn lanes are marked on the pavement, the DRIVER MUST make the turn from the marked lane and keep that lane position while turning onto the other road.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (90)

- TURN-GEN-01 ← C12
- TURN-GEN-02 ← C22
- TURN-GEN-03 ← C58
- TURN-GEN-04 ← C24
- TURN-GEN-05 ← C36
- TURN-GEN-06 ← C57
- TURN-GEN-07 ← C6
- TURN-GEN-08 ← C76
- TURN-GEN-09 ← C13
- TURN-GEN-10 ← C35
- TURN-GEN-11 ← C29
- TURN-GEN-12 ← C91
- TURN-GEN-14 ← C90
- TURN-GEN-15 ← C98
- TURN-GEN-17 ← C23
- TURN-GEN-18 ← C14
- TURN-GEN-20 ← C47
- TURN-GEN-21 ← C51
- TURN-GEN-22 ← C18
- TURN-GEN-23 ← C5
- TURN-GEN-24 ← C94
- TURN-GEN-25 ← C31
- TURN-GEN-26 ← C19
- TURN-RT-01 ← C75
- TURN-RT-02 ← C67
- TURN-RT-03 ← C26
- TURN-RT-04 ← C63
- TURN-RT-05 ← C44
- TURN-RT-06 ← C17
- TURN-RT-07 ← C16
- TURN-RT-08 ← C83
- TURN-RT-09 ← C46
- TURN-RT-10 ← C89
- TURN-RT-11 ← C97
- TURN-RT-12 ← C78
- TURN-RT-13 ← C2
- TURN-RT-14 ← C34
- TURN-LT-01 ← C30
- TURN-LT-02 ← C95
- TURN-LT-03 ← C54
- TURN-LT-04 ← C77
- TURN-LT-05 ← C80
- TURN-LT-06 ← C20
- TURN-LT-07 ← C59
- TURN-LT-08 ← C52
- TURN-LT-09 ← C81
- TURN-LT-10 ← C74
- TURN-LT-11 ← C68
- TURN-LT-12 ← C96
- TURN-LT-14 ← C55
- TURN-LT-15 ← C93
- TURN-LT-16 ← C50
- TURN-LT-17 ← C39
- TURN-LT-18 ← C72
- TURN-LTL-02 ← C53
- TURN-LTL-03 ← C11
- TURN-LTL-04 ← C15
- TURN-LTL-05 ← C10
- TURN-SIG-01 ← C60
- TURN-SIG-02 ← C92
- TURN-SIG-03 ← C45
- TURN-SIG-04 ← C86
- TURN-SIG-05 ← C27
- TURN-SIG-06 ← C82
- TURN-SIG-07 ← C41
- TURN-SIG-08 ← C71
- TURN-SIG-09 ← C84
- TURN-SIG-10 ← C64
- TURN-SIG-11 ← C40
- TURN-SIG-12 ← C70
- TURN-SIGN-01 ← C65
- TURN-SIGN-02 ← C62
- TURN-SIGN-03 ← C66
- TURN-SIGN-04 ← C7
- TURN-RBT-01 ← C4
- TURN-RBT-02 ← C9
- TURN-RBT-04 ← C8
- TURN-USER-01 ← C3
- TURN-UT-01 ← C37
- TURN-UT-02 ← C61
- TURN-UT-03 ← C48
- TURN-UT-04 ← C1
- TURN-UT-05 ← C73
- TURN-UT-06 ← C88
- TURN-UT-07 ← C85
- TURN-UT-08 ← C28
- TURN-UT-09 ← C49
- TURN-UT-10 ← C56
- TURN-UT-11 ← C43
- TURN-UT-12 ← C25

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
