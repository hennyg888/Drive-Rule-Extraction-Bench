# Format check: mto_parking_full-corpus_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/mto_parking_full-corpus_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | mto · parking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 33 · 4 |
| **Format validity** | **17 of 33 rules without a format error (51.5%)** |
| Errors | 17 (17 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:54 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 16 | 16 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 1 | 1 | **fail** |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (16)

- group code 'ROADSIDE' is not 2-5 capital letters: 3 rules (PARK-ROADSIDE-01 (rule 17), PARK-ROADSIDE-02 (rule 18), PARK-ROADSIDE-03 (rule 19))
- **STOP-REQ-01 (rule 21)**: id is not topic-group-number (PARK-STOP-01)
- **STOP-REQ-02 (rule 22)**: id is not topic-group-number (PARK-STOP-02)
- **STOP-REQ-03 (rule 23)**: id is not topic-group-number (PARK-STOP-03)
- **STOP-REQ-04 (rule 24)**: id is not topic-group-number (PARK-STOP-04)
- **STOP-REQ-05 (rule 25)**: id is not topic-group-number (PARK-STOP-05)
- **STOP-RAIL-01 (rule 26)**: id is not topic-group-number (PARK-STOP-06)
- **STOP-RAIL-02 (rule 27)**: id is not topic-group-number (PARK-STOP-07)
- **STOP-SCHOOL-01 (rule 28)**: id is not topic-group-number (PARK-STOP-08)
- **STOP-SCHOOL-02 (rule 29)**: id is not topic-group-number (PARK-STOP-09)
- **STOP-SCHOOL-03 (rule 30)**: id is not topic-group-number (PARK-STOP-10)
- **STOP-PEDEST-01 (rule 31)**: id is not topic-group-number (PARK-STOP-11)
- **STOP-PEDEST-02 (rule 32)**: id is not topic-group-number (PARK-STOP-12)
- **STOP-POLICE-01 (rule 33)**: id is not topic-group-number (PARK-STOP-13)

## 6. Evidence: every rule cites existing corpus ids (1)

- **STOP-SCHOOL-03 (rule 30)**: cited id(s) not in the corpus: 8.88
