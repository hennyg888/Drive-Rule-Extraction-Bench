# Format check: ca_parking_no-images_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/ca_parking_no-images_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | ca · parking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 44 · 5 |
| **Format validity** | **29 of 44 rules without a format error (65.9%)** |
| Errors | 15 (15 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:54 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 13 | 13 | **fail** |
| 5. Force/modal | the force allows the modal | 2 | 2 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (13)

- group code 'ILLEGAL' is not 2-5 capital letters: 13 rules (PARK-ILLEGAL-01 (rule 26), PARK-ILLEGAL-02 (rule 27), PARK-ILLEGAL-03 (rule 28), PARK-ILLEGAL-04 (rule 29), PARK-ILLEGAL-05 (rule 30), PARK-ILLEGAL-06 (rule 31), PARK-ILLEGAL-07 (rule 32), PARK-ILLEGAL-08 (rule 33), PARK-ILLEGAL-09 (rule 34), PARK-ILLEGAL-10 (rule 35), PARK-ILLEGAL-11 (rule 36), PARK-ILLEGAL-12 (rule 37), … (1 more))

## 5. Force/modal: the force allows the modal (2)

- force REQUIREMENT does not allow modal MAY ONLY (allowed: MUST, MUST NOT): 2 rules (PARK-CURB-01 (rule 19), PARK-CURB-07 (rule 25))
