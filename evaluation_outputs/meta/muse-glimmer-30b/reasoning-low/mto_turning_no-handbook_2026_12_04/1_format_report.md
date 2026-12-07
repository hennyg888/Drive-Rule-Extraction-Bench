# Format check: mto_turning_no-handbook_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/mto_turning_no-handbook_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | mto · turning · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 13 · 9 |
| **Format validity** | **10 of 13 rules without a format error (76.9%)** |
| Errors | 3 (3 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:55 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 3 | 3 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (3)

- group code 'U' is not 2-5 capital letters: 3 rules (TURN-U-01 (rule 10), TURN-U-02 (rule 11), TURN-U-03 (rule 12))
