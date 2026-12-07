# Format check: mto_parking_full-corpus_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/mto_parking_full-corpus_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | mto · parking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 18 · 3 |
| **Format validity** | **4 of 18 rules without a format error (22.2%)** |
| Errors | 24 (23 in rules, 1 in the set as a whole) |
| Checked | 2026-12-05T21:18:55 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 24 | 14 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (24)

- **PARK-PROH-01 (rule 2)**: id is not topic-group-number (PARK-PROHIBIT-01)
- group code 'PROHIBIT' is not 2-5 capital letters: 7 rules (PARK-PROH-01 (rule 2), PARK-PROH-02 (rule 3), PARK-PROH-03 (rule 4), PARK-PROH-04 (rule 5), PARK-PROH-05 (rule 6), PARK-PROH-06 (rule 7), PARK-PROH-07 (rule 8))
- **PARK-PROH-02 (rule 3)**: id is not topic-group-number (PARK-PROHIBIT-02)
- **PARK-PROH-03 (rule 4)**: id is not topic-group-number (PARK-PROHIBIT-03)
- **PARK-PROH-04 (rule 5)**: id is not topic-group-number (PARK-PROHIBIT-04)
- **PARK-PROH-05 (rule 6)**: id is not topic-group-number (PARK-PROHIBIT-05)
- **PARK-PROH-06 (rule 7)**: id is not topic-group-number (PARK-PROHIBIT-06)
- **PARK-PROH-07 (rule 8)**: id is not topic-group-number (PARK-PROHIBIT-07)
- **PARK-DIS-01 (rule 9)**: id is not topic-group-number (PARK-DISABLE-01)
- **PARK-DIS-01 (rule 9)**: group code 'DISABLE' is not 2-5 capital letters
- **PARK-PAR-01 (rule 13)**: id is not topic-group-number (PARK-PARALLEL-01)
- **PARK-PAR-01 (rule 13)**: group code 'PARALLEL' is not 2-5 capital letters
- **PARK-AFTER-01 (rule 14)**: id is not topic-group-number (PARK-GEN-02)
- **STOP-GEN-01 (rule 15)**: id is not topic-group-number (PARK-STOP-01)
- **STOP-GEN-02 (rule 16)**: id is not topic-group-number (PARK-STOP-02)
- **STOP-SCH-01 (rule 17)**: id is not topic-group-number (PARK-STOP-03)
- **STOP-PED-01 (rule 18)**: id is not topic-group-number (PARK-STOP-04)
- group GEN is split into 2 separate runs (groups must be contiguous)
