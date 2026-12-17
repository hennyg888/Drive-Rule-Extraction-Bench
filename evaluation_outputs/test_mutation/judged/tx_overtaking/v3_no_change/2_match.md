# Semantic match: tx_overtaking_v3_no_change

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `evaluation_outputs/test_mutation/mutants/tx_overtaking/v3_no_change.json` |
| Extractor | mutation / v3_no_change |
| Handbook · topic · modality | tx · overtaking · mutant |
| Gold set | `gold_set/tx/overtaking/gold_set.json` (58 rules) |
| Scope notes | `gold_set/tx/overtaking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261217-133856-eval-match-mutation` |
| Gold rules | 58 covered, 0 partial, 0 missing |
| Extracted rules (58) | 58 match, 0 conflict, 0 duplicate, 0 out of scope, 0 extra |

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

## Covered gold rules (58)

- PASS-GEN-01 ← C10
- PASS-GEN-02 ← C54
- PASS-GEN-03 ← C48
- PASS-GEN-04 ← C28
- PASS-GEN-05 ← C40
- PASS-GEN-06 ← C20
- PASS-GEN-07 ← C51
- PASS-GEN-08 ← C11
- PASS-GEN-09 ← C12
- PASS-PROC-01 ← C50
- PASS-PROC-02 ← C50
- PASS-PROC-03 ← C23
- PASS-PROC-04 ← C42
- PASS-PROC-05 ← C15
- PASS-PROC-06 ← C19
- PASS-PROC-07 ← C7
- PASS-LOC-01 ← C47
- PASS-LOC-02 ← C52
- PASS-LOC-03 ← C25
- PASS-LOC-04 ← C30
- PASS-LOC-05 ← C39
- PASS-MARK-01 ← C32
- PASS-MARK-02 ← C27
- PASS-MARK-03 ← C33
- PASS-SIGN-01 ← C5
- PASS-SIGN-02 ← C45
- PASS-SIGN-03 ← C22
- PASS-SIGN-04 ← C29
- PASS-SIDE-01 ← C21
- PASS-SIDE-02 ← C13
- PASS-SIDE-03 ← C31
- PASS-USER-01 ← C58
- PASS-USER-02 ← C8
- PASS-USER-03 ← C2, C14
- PASS-USER-04 ← C35, C55
- PASS-USER-05 ← C37
- PASS-USER-06 ← C37
- PASS-USER-07 ← C18
- PASS-USER-08 ← C9
- PASS-USER-09 ← C17
- PASS-USER-10 ← C1
- PASS-USER-11 ← C34
- PASS-USER-12 ← C41
- PASS-USER-13 ← C44
- PASS-USER-14 ← C56
- PASS-USER-15 ← C36, C57
- PASS-USER-16 ← C49
- PASS-USER-17 ← C26
- PASS-BEING-01 ← C43
- PASS-BEING-02 ← C4
- PASS-BEING-03 ← C53
- PASS-BEING-04 ← C4
- PASS-BEING-05 ← C24
- PASS-BEING-06 ← C6
- PASS-BEING-07 ← C38
- PASS-BEING-08 ← C46
- PASS-BEING-09 ← C3
- PASS-BEING-10 ← C16

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| DRIVER | DRIVER |
| NO-PASSING ZONE | NO-PASSING ZONE |
| BROKEN LINE | BROKEN LINE |
| SOLID YELLOW LINE | SOLID YELLOW LINE |
| DOUBLE YELLOW LINE | DOUBLE YELLOW LINE |
| BLIND SPOT | BLIND SPOT |
| CENTER LEFT-TURN LANE | CENTER LEFT-TURN LANE |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| PUBLIC VEHICULAR WAY | HIGHWAY |
| CYCLIST | CYCLIST |
| MOTORCYCLE | MOTORCYCLE |
| TRUCK | TRUCK |
| EXPRESSWAY-CLASS ROAD | FREEWAY |
| EMERGENCY OR ROAD SERVICE VEHICLE | SERVICE VEHICLE |
