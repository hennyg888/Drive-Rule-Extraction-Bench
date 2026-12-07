# Format check: tx_parking_no-images_2026_11_27

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/tx_parking_no-images_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | tx · parking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 61 · 7 |
| **Format validity** | **52 of 61 rules without a format error (85.2%)** |
| Errors | 9 (9 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:53 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 9 | 9 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (9)

- group code 'NOSTOP' is not 2-5 capital letters: 9 rules (PARK-NOSTOP-01 (rule 13), PARK-NOSTOP-02 (rule 14), PARK-NOSTOP-03 (rule 15), PARK-NOSTOP-04 (rule 16), PARK-NOSTOP-05 (rule 17), PARK-NOSTOP-06 (rule 18), PARK-NOSTOP-07 (rule 19), PARK-NOSTOP-08 (rule 20), PARK-NOSTOP-09 (rule 21))
