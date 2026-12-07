# Format check: tx_parking_no-images_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/tx_parking_no-images_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | tx · parking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 25 · 2 |
| **Format validity** | **11 of 25 rules without a format error (44.0%)** |
| Errors | 16 (14 in rules, 2 in the set as a whole) |
| Checked | 2026-12-05T21:18:55 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 16 | 14 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (16)

- group code 'PROHIB' is not 2-5 capital letters: 11 rules (PARK-PROHIB-01 (rule 1), PARK-PROHIB-02 (rule 2), PARK-PROHIB-03 (rule 3), PARK-PROHIB-04 (rule 4), PARK-PROHIB-05 (rule 5), PARK-PROHIB-06 (rule 6), PARK-PROHIB-07 (rule 7), PARK-PROHIB-08 (rule 8), PARK-PROHIB-09 (rule 9), PARK-PROHIB-10 (rule 14), PARK-PROHIB-11 (rule 16))
- group code 'DISABLED' is not 2-5 capital letters: 2 rules (PARK-DISABLED-01 (rule 21), PARK-DISABLED-02 (rule 22))
- **PARK-POSITION-01 (rule 25)**: group code 'POSITION' is not 2-5 capital letters
- group PROHIB is split into 3 separate runs (groups must be contiguous)
- group DIST is split into 2 separate runs (groups must be contiguous)
