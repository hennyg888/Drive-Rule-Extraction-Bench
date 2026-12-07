# Format check: ca_parking_no-images_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/ca_parking_no-images_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | ca · parking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 25 · 10 |
| **Format validity** | **10 of 25 rules without a format error (40.0%)** |
| Errors | 15 (15 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:54 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 15 | 15 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (15)

- group code 'ILLEGAL' is not 2-5 capital letters: 14 rules (PARK-ILLEGAL-01 (rule 6), PARK-ILLEGAL-02 (rule 7), PARK-ILLEGAL-03 (rule 8), PARK-ILLEGAL-04 (rule 9), PARK-ILLEGAL-05 (rule 10), PARK-ILLEGAL-06 (rule 11), PARK-ILLEGAL-07 (rule 12), PARK-ILLEGAL-08 (rule 13), PARK-ILLEGAL-09 (rule 14), PARK-ILLEGAL-10 (rule 15), PARK-ILLEGAL-11 (rule 16), PARK-ILLEGAL-12 (rule 17), … (2 more))
- **PARK-FREEWAY-01 (rule 25)**: group code 'FREEWAY' is not 2-5 capital letters
