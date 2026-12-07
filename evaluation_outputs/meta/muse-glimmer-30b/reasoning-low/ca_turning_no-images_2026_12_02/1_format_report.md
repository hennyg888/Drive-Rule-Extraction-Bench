# Format check: ca_turning_no-images_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/ca_turning_no-images_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | ca · turning · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 22 · 5 |
| **Format validity** | **16 of 22 rules without a format error (72.7%)** |
| Errors | 12 (12 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:55 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 12 | 6 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (12)

- **TURN-UTURN-01 (rule 16)**: id is not topic-group-number (TURN-U_TURN-01)
- group code 'U_TURN' is not 2-5 capital letters: 6 rules (TURN-UTURN-01 (rule 16), TURN-UTURN-02 (rule 17), TURN-UTURN-03 (rule 18), TURN-UTURN-04 (rule 19), TURN-UTURN-05 (rule 20), TURN-UTURN-06 (rule 21))
- **TURN-UTURN-02 (rule 17)**: id is not topic-group-number (TURN-U_TURN-02)
- **TURN-UTURN-03 (rule 18)**: id is not topic-group-number (TURN-U_TURN-03)
- **TURN-UTURN-04 (rule 19)**: id is not topic-group-number (TURN-U_TURN-04)
- **TURN-UTURN-05 (rule 20)**: id is not topic-group-number (TURN-U_TURN-05)
- **TURN-UTURN-06 (rule 21)**: id is not topic-group-number (TURN-U_TURN-06)
