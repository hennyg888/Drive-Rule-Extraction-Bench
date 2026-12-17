# Semantic match: ca_parking_v3_no_change

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `evaluation_outputs/test_mutation/mutants/ca_parking/v3_no_change.json` |
| Extractor | mutation / v3_no_change |
| Handbook · topic · modality | ca · parking · mutant |
| Gold set | `gold_set/ca/parking/gold_set.json` (64 rules) |
| Scope notes | `gold_set/ca/parking/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (sync) · run `20261217-133856-eval-match-mutation` |
| Gold rules | 64 covered, 0 partial, 0 missing |
| Extracted rules (67) | 67 match, 0 conflict, 0 duplicate, 0 out of scope, 0 extra |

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

## Covered gold rules (64)

- PARK-GEN-01 ← C39
- PARK-GEN-02 ← C12, C48
- PARK-GEN-03 ← C52
- PARK-GEN-04 ← C26
- PARK-GEN-05 ← C15
- PARK-GEN-06 ← C43
- PARK-GEN-07 ← C31
- PARK-GEN-08 ← C6
- PARK-PAR-01 ← C18
- PARK-PAR-02 ← C64
- PARK-PAR-03 ← C30
- PARK-PAR-04 ← C54
- PARK-PAR-05 ← C58
- PARK-PAR-06 ← C42
- PARK-PAR-07 ← C2
- PARK-HILL-01 ← C19
- PARK-HILL-02 ← C35
- PARK-HILL-03 ← C45
- PARK-HILL-04 ← C37
- PARK-HILL-05 ← C49
- PARK-HILL-06 ← C34
- PARK-CURB-01 ← C62
- PARK-CURB-02 ← C59
- PARK-CURB-03 ← C29
- PARK-CURB-04 ← C46
- PARK-CURB-05 ← C33
- PARK-CURB-06 ← C23
- PARK-CURB-07 ← C32
- PARK-PROH-01 ← C5
- PARK-PROH-02 ← C10
- PARK-PROH-03 ← C56, C61
- PARK-PROH-04 ← C50
- PARK-PROH-05 ← C36
- PARK-PROH-06 ← C65
- PARK-PROH-07 ← C20
- PARK-PROH-08 ← C9
- PARK-PROH-09 ← C24
- PARK-PROH-10 ← C17, C4
- PARK-PROH-11 ← C67
- PARK-PROH-12 ← C1
- PARK-PROH-13 ← C66
- PARK-PROH-14 ← C22
- PARK-NOSTP-01 ← C3
- PARK-NOSTP-02 ← C53
- PARK-NOSTP-03 ← C55
- PARK-NOSTP-04 ← C16
- PARK-NOSTP-05 ← C38
- PARK-NOSTP-06 ← C51
- PARK-EMER-01 ← C7
- PARK-EMER-02 ← C8
- PARK-EMER-03 ← C21
- PARK-EMER-04 ← C11
- PARK-EMER-05 ← C63
- PARK-EMER-06 ← C44
- PARK-EMER-07 ← C40
- PARK-EMER-08 ← C25
- PARK-EMER-09 ← C27
- PARK-EMER-10 ← C13
- PARK-EMER-11 ← C57
- PARK-EMER-12 ← C14
- PARK-EMER-13 ← C41
- PARK-EMER-14 ← C60
- PARK-EMER-15 ← C28
- PARK-EMER-16 ← C47

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARK IN LINE WITH THE ROAD | PARALLEL PARK |
| PEDESTRIAN CROSSING | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| ROAD JUNCTION | INTERSECTION |
| ROUNDABOUT | ROUNDABOUT |
