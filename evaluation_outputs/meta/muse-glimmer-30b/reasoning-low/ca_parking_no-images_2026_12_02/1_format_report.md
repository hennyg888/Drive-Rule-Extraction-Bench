# Format check: ca_parking_no-images_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/ca_parking_no-images_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | ca · parking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 29 · 5 |
| **Format validity** | **6 of 29 rules without a format error (20.7%)** |
| Errors | 23 (23 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:55 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 19 | 19 | **fail** |
| 5. Force/modal | the force allows the modal | 4 | 4 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (19)

- group code 'PARALLEL' is not 2-5 capital letters: 5 rules (PARK-PARALLEL-01 (rule 1), PARK-PARALLEL-02 (rule 2), PARK-PARALLEL-03 (rule 3), PARK-PARALLEL-04 (rule 4), PARK-PARALLEL-05 (rule 5))
- group code 'ILLEGAL' is not 2-5 capital letters: 13 rules (PARK-ILLEGAL-01 (rule 15), PARK-ILLEGAL-02 (rule 16), PARK-ILLEGAL-03 (rule 17), PARK-ILLEGAL-04 (rule 18), PARK-ILLEGAL-05 (rule 19), PARK-ILLEGAL-06 (rule 20), PARK-ILLEGAL-07 (rule 21), PARK-ILLEGAL-08 (rule 22), PARK-ILLEGAL-09 (rule 23), PARK-ILLEGAL-10 (rule 24), PARK-ILLEGAL-11 (rule 25), PARK-ILLEGAL-12 (rule 26), … (1 more))
- **PARK-FREEWAY-01 (rule 28)**: group code 'FREEWAY' is not 2-5 capital letters

## 5. Force/modal: the force allows the modal (4)

- force REQUIREMENT does not allow modal MAY ONLY (allowed: MUST, MUST NOT): 4 rules (PARK-CURB-01 (rule 10), PARK-CURB-02 (rule 11), PARK-CURB-03 (rule 12), PARK-CURB-05 (rule 14))
