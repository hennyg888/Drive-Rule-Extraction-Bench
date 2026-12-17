# Semantic match: mto_turning_v0_unmodified

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `evaluation_outputs/test_mutation/mutants/mto_turning/v0_unmodified.json` |
| Extractor | mutation / v0_unmodified |
| Handbook · topic · modality | mto · turning · mutant |
| Gold set | `gold_set/mto/turning/gold_set.json` (98 rules) |
| Scope notes | `gold_set/mto/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261217-133856-eval-match-mutation` |
| Gold rules | 98 covered, 0 partial, 0 missing |
| Extracted rules (98) | 98 match, 0 conflict, 0 duplicate, 0 out of scope, 0 extra |

## Partial gold rules (0)


## Conflicting extracted rules (0)


## Missing gold rules (0)

None.

## Duplicates (0)

None.

## Out of scope (0)

None.

## Extra (no gold equivalent) (0)

None.

## Covered gold rules (98)

- TURN-GEN-01 ← C45
- TURN-GEN-02 ← C62
- TURN-GEN-03 ← C80
- TURN-GEN-04 ← C60
- TURN-GEN-05 ← C26
- TURN-GEN-06 ← C23
- TURN-GEN-07 ← C22
- TURN-GEN-08 ← C7
- TURN-GEN-09 ← C20
- TURN-GEN-10 ← C46
- TURN-GEN-11 ← C3
- TURN-GEN-12 ← C93
- TURN-GEN-13 ← C89
- TURN-GEN-14 ← C92
- TURN-GEN-15 ← C9
- TURN-GEN-16 ← C11
- TURN-GEN-17 ← C76
- TURN-GEN-18 ← C74
- TURN-GEN-19 ← C14
- TURN-GEN-20 ← C98
- TURN-GEN-21 ← C96
- TURN-GEN-22 ← C81
- TURN-GEN-23 ← C4
- TURN-GEN-24 ← C67
- TURN-GEN-25 ← C91
- TURN-GEN-26 ← C35
- TURN-RT-01 ← C5
- TURN-RT-02 ← C69
- TURN-RT-03 ← C25
- TURN-RT-04 ← C13
- TURN-RT-05 ← C79
- TURN-RT-06 ← C15
- TURN-RT-07 ← C61
- TURN-RT-08 ← C83
- TURN-RT-09 ← C12
- TURN-RT-10 ← C63
- TURN-RT-11 ← C37
- TURN-RT-12 ← C44
- TURN-RT-13 ← C6
- TURN-RT-14 ← C38
- TURN-LT-01 ← C58
- TURN-LT-02 ← C90
- TURN-LT-03 ← C75
- TURN-LT-04 ← C2
- TURN-LT-05 ← C18
- TURN-LT-06 ← C97
- TURN-LT-07 ← C30
- TURN-LT-08 ← C77
- TURN-LT-09 ← C56
- TURN-LT-10 ← C71
- TURN-LT-11 ← C28
- TURN-LT-12 ← C32
- TURN-LT-13 ← C17
- TURN-LT-14 ← C16
- TURN-LT-15 ← C54
- TURN-LT-16 ← C53
- TURN-LT-17 ← C1
- TURN-LT-18 ← C70
- TURN-LTL-01 ← C21
- TURN-LTL-02 ← C73
- TURN-LTL-03 ← C64
- TURN-LTL-04 ← C34
- TURN-LTL-05 ← C57
- TURN-SIG-01 ← C31
- TURN-SIG-02 ← C50
- TURN-SIG-03 ← C78
- TURN-SIG-04 ← C95
- TURN-SIG-05 ← C72
- TURN-SIG-06 ← C94
- TURN-SIG-07 ← C40
- TURN-SIG-08 ← C10
- TURN-SIG-09 ← C41
- TURN-SIG-10 ← C87
- TURN-SIG-11 ← C29
- TURN-SIG-12 ← C55
- TURN-SIGN-01 ← C36
- TURN-SIGN-02 ← C52
- TURN-SIGN-03 ← C48
- TURN-SIGN-04 ← C27
- TURN-RBT-01 ← C84
- TURN-RBT-02 ← C33
- TURN-RBT-03 ← C59
- TURN-RBT-04 ← C85
- TURN-USER-01 ← C82
- TURN-UT-01 ← C49
- TURN-UT-02 ← C39
- TURN-UT-03 ← C86
- TURN-UT-04 ← C68
- TURN-UT-05 ← C42
- TURN-UT-06 ← C43
- TURN-UT-07 ← C88
- TURN-UT-08 ← C47
- TURN-UT-09 ← C66
- TURN-UT-10 ← C8
- TURN-UT-11 ← C19
- TURN-UT-12 ← C65
- TURN-TOW-01 ← C51
- TURN-TOW-02 ← C24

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
