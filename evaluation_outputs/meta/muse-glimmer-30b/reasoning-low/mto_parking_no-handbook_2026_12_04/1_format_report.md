# Format check: mto_parking_no-handbook_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/mto_parking_no-handbook_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | mto · parking · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 20 · 11 |
| **Format validity** | **15 of 20 rules without a format error (75.0%)** |
| Errors | 5 (5 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:55 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 5 | 5 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (5)

- **STOP-GEN-01 (rule 13)**: id is not topic-group-number (PARK-STOP-01)
- **STOP-GEN-02 (rule 14)**: id is not topic-group-number (PARK-STOP-02)
- **STOP-GEN-03 (rule 15)**: id is not topic-group-number (PARK-STOP-03)
- **STAND-GEN-01 (rule 16)**: id is not topic-group-number (PARK-STAND-01)
- **STAND-GEN-02 (rule 17)**: id is not topic-group-number (PARK-STAND-02)
