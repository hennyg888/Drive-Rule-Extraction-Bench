# Format check: tx_parking_no-images_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/tx_parking_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | tx · parking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 33 · 5 |
| **Format validity** | **25 of 33 rules without a format error (75.8%)** |
| Errors | 8 (8 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 8 | 8 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (8)

- group code 'ALL3' is not 2-5 capital letters: 8 rules (PARK-ALL3-01 (rule 2), PARK-ALL3-02 (rule 3), PARK-ALL3-03 (rule 4), PARK-ALL3-04 (rule 5), PARK-ALL3-05 (rule 6), PARK-ALL3-06 (rule 7), PARK-ALL3-07 (rule 8), PARK-ALL3-08 (rule 9))
