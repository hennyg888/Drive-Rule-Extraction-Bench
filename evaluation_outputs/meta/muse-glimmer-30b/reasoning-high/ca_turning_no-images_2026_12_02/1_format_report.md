# Format check: ca_turning_no-images_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/ca_turning_no-images_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | ca · turning · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 40 · 7 |
| **Format validity** | **29 of 40 rules without a format error (72.5%)** |
| Errors | 11 (11 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:54 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 11 | 11 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (11)

- group code 'U-TURN' is not 2-5 capital letters: 11 rules (TURN-U-TURN-01 (rule 29), TURN-U-TURN-02 (rule 30), TURN-U-TURN-03 (rule 31), TURN-U-TURN-04 (rule 32), TURN-U-TURN-05 (rule 33), TURN-U-TURN-06 (rule 34), TURN-U-TURN-07 (rule 35), TURN-U-TURN-08 (rule 36), TURN-U-TURN-09 (rule 37), TURN-U-TURN-10 (rule 38), TURN-U-TURN-11 (rule 39))
