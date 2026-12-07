# Format check: ca_turning_full-corpus_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/ca_turning_full-corpus_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | ca · turning · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 26 · 7 |
| **Format validity** | **16 of 26 rules without a format error (61.5%)** |
| Errors | 20 (20 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:55 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 20 | 10 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (20)

- **TURN-U-01 (rule 17)**: id is not topic-group-number (TURN-U_TURN-01)
- group code 'U_TURN' is not 2-5 capital letters: 10 rules (TURN-U-01 (rule 17), TURN-U-02 (rule 18), TURN-U-03 (rule 19), TURN-U-04 (rule 20), TURN-U-05 (rule 21), TURN-U-06 (rule 22), TURN-U-07 (rule 23), TURN-U-08 (rule 24), TURN-U-09 (rule 25), TURN-U-10 (rule 26))
- **TURN-U-02 (rule 18)**: id is not topic-group-number (TURN-U_TURN-02)
- **TURN-U-03 (rule 19)**: id is not topic-group-number (TURN-U_TURN-03)
- **TURN-U-04 (rule 20)**: id is not topic-group-number (TURN-U_TURN-04)
- **TURN-U-05 (rule 21)**: id is not topic-group-number (TURN-U_TURN-05)
- **TURN-U-06 (rule 22)**: id is not topic-group-number (TURN-U_TURN-06)
- **TURN-U-07 (rule 23)**: id is not topic-group-number (TURN-U_TURN-07)
- **TURN-U-08 (rule 24)**: id is not topic-group-number (TURN-U_TURN-08)
- **TURN-U-09 (rule 25)**: id is not topic-group-number (TURN-U_TURN-09)
- **TURN-U-10 (rule 26)**: id is not topic-group-number (TURN-U_TURN-10)
