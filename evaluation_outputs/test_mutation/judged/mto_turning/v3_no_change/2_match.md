# Semantic match: mto_turning_v3_no_change

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `evaluation_outputs/test_mutation/mutants/mto_turning/v3_no_change.json` |
| Extractor | mutation / v3_no_change |
| Handbook · topic · modality | mto · turning · mutant |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261217-133856-eval-match-mutation` |
| Gold rules | 98 covered, 0 partial, 0 missing |
| Extracted rules (98) | 97 match, 0 conflict, 1 duplicate, 0 out of scope, 0 extra |

## Partial gold rules (0)


## Conflicting extracted rules (0)


## Missing gold rules (0)

None.

## Duplicates (1)

- C41 (TURN-UT-06#split1): WHEN starting a DIRECTION-REVERSING TURN, the DRIVER MUST signal for a right turn and check the mirror and over the shoulder. — repeats the signal and checks already stated in C1

## Out of scope (0)

None.

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (98)

- TURN-GEN-01 ← C6
- TURN-GEN-02 ← C33
- TURN-GEN-03 ← C39
- TURN-GEN-04 ← C14
- TURN-GEN-05 ← C79
- TURN-GEN-06 ← C79
- TURN-GEN-07 ← C61
- TURN-GEN-08 ← C83
- TURN-GEN-09 ← C42
- TURN-GEN-10 ← C76
- TURN-GEN-11 ← C25
- TURN-GEN-12 ← C52
- TURN-GEN-13 ← C60
- TURN-GEN-14 ← C36
- TURN-GEN-15 ← C63
- TURN-GEN-16 ← C22
- TURN-GEN-17 ← C43
- TURN-GEN-18 ← C18
- TURN-GEN-19 ← C67
- TURN-GEN-20 ← C4
- TURN-GEN-21 ← C64
- TURN-GEN-22 ← C10
- TURN-GEN-23 ← C37
- TURN-GEN-24 ← C7
- TURN-GEN-25 ← C40
- TURN-GEN-26 ← C86
- TURN-RT-01 ← C90
- TURN-RT-02 ← C73
- TURN-RT-03 ← C35
- TURN-RT-04 ← C58
- TURN-RT-05 ← C87
- TURN-RT-06 ← C96
- TURN-RT-07 ← C95
- TURN-RT-08 ← C2
- TURN-RT-09 ← C84
- TURN-RT-10 ← C65
- TURN-RT-11 ← C29
- TURN-RT-12 ← C70
- TURN-RT-13 ← C28
- TURN-RT-14 ← C47
- TURN-LT-01 ← C44
- TURN-LT-02 ← C75
- TURN-LT-03 ← C26
- TURN-LT-04 ← C53
- TURN-LT-05 ← C24
- TURN-LT-06 ← C59
- TURN-LT-07 ← C62
- TURN-LT-08 ← C27
- TURN-LT-09 ← C20
- TURN-LT-10 ← C94
- TURN-LT-11 ← C23
- TURN-LT-12 ← C81
- TURN-LT-13 ← C51
- TURN-LT-14 ← C21, C57
- TURN-LT-15 ← C12
- TURN-LT-16 ← C19
- TURN-LT-17 ← C72
- TURN-LT-18 ← C13
- TURN-LTL-01 ← C46
- TURN-LTL-02 ← C50
- TURN-LTL-03 ← C80
- TURN-LTL-04 ← C66
- TURN-LTL-05 ← C74
- TURN-SIG-01 ← C68
- TURN-SIG-02 ← C54
- TURN-SIG-03 ← C17
- TURN-SIG-04 ← C88
- TURN-SIG-05 ← C15
- TURN-SIG-06 ← C55
- TURN-SIG-07 ← C82
- TURN-SIG-08 ← C98
- TURN-SIG-09 ← C16
- TURN-SIG-10 ← C32
- TURN-SIG-11 ← C38
- TURN-SIG-12 ← C3
- TURN-SIGN-01 ← C48
- TURN-SIGN-02 ← C9
- TURN-SIGN-03 ← C30
- TURN-SIGN-04 ← C56
- TURN-RBT-01 ← C34
- TURN-RBT-02 ← C49
- TURN-RBT-03 ← C89
- TURN-RBT-04 ← C91, C71
- TURN-USER-01 ← C78
- TURN-UT-01 ← C97
- TURN-UT-02 ← C69
- TURN-UT-03 ← C8
- TURN-UT-04 ← C77
- TURN-UT-05 ← C92
- TURN-UT-06 ← C1
- TURN-UT-07 ← C11
- TURN-UT-08 ← C92
- TURN-UT-09 ← C45
- TURN-UT-10 ← C31
- TURN-UT-11 ← C31
- TURN-UT-12 ← C5
- TURN-TOW-01 ← C93
- TURN-TOW-02 ← C85

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| BICYCLE-ONLY LANE | BIKE LANE |
| PEDESTRIAN | PEDESTRIAN |
| RIGHT-OF-WAY | RIGHT-OF-WAY |
| BLIND SPOT | BLIND SPOT |
| STOP LINE | STOP LINE |
| PEDESTRIAN CROSSING | CROSSWALK |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ADVANCE GREEN LIGHT | ADVANCE GREEN LIGHT |
| FULLY PROTECTED LEFT TURN | FULLY PROTECTED LEFT TURN |
| DIRECTION-REVERSING TURN | U-TURN |
| THREE-POINT TURN | THREE-POINT TURN |
| LARGE VEHICLE | LARGE VEHICLE |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
