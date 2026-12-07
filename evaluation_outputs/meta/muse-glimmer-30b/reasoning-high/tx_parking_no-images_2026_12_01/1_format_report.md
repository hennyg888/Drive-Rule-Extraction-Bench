# Format check: tx_parking_no-images_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/tx_parking_no-images_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | tx · parking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 28 · 3 |
| **Format validity** | **0 of 28 rules without a format error (0.0%)** |
| Errors | 28 (28 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:54 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 28 | 28 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (28)

- group code 'PROHIBIT' is not 2-5 capital letters: 8 rules (PARK-PROHIBIT-01 (rule 1), PARK-PROHIBIT-02 (rule 2), PARK-PROHIBIT-03 (rule 3), PARK-PROHIBIT-04 (rule 4), PARK-PROHIBIT-05 (rule 5), PARK-PROHIBIT-06 (rule 6), PARK-PROHIBIT-07 (rule 7), PARK-PROHIBIT-08 (rule 8))
- group code 'PARKSTAND' is not 2-5 capital letters: 6 rules (PARK-PARKSTAND-01 (rule 9), PARK-PARKSTAND-02 (rule 10), PARK-PARKSTAND-03 (rule 11), PARK-PARKSTAND-04 (rule 12), PARK-PARKSTAND-05 (rule 13), PARK-PARKSTAND-06 (rule 14))
- group code 'PARKONLY' is not 2-5 capital letters: 2 rules (PARK-PARKONLY-01 (rule 15), PARK-PARKONLY-02 (rule 16))
- group code 'OUTSIDE' is not 2-5 capital letters: 4 rules (PARK-OUTSIDE-01 (rule 17), PARK-OUTSIDE-02 (rule 18), PARK-OUTSIDE-03 (rule 19), PARK-OUTSIDE-04 (rule 20))
- group code 'DISABLED' is not 2-5 capital letters: 5 rules (PARK-DISABLED-01 (rule 21), PARK-DISABLED-02 (rule 22), PARK-DISABLED-03 (rule 23), PARK-DISABLED-04 (rule 24), PARK-DISABLED-05 (rule 25))
- group code 'UNATTENDED' is not 2-5 capital letters: 2 rules (PARK-UNATTENDED-01 (rule 26), PARK-UNATTENDED-02 (rule 27))
- **PARK-POSITION-01 (rule 28)**: group code 'POSITION' is not 2-5 capital letters
