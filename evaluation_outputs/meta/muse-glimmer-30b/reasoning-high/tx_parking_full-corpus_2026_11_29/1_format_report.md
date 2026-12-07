# Format check: tx_parking_full-corpus_2026_11_29

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/tx_parking_full-corpus_2026_11_29.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | tx · parking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 27 · 5 |
| **Format validity** | **10 of 27 rules without a format error (37.0%)** |
| Errors | 17 (17 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:54 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 17 | 17 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (17)

- group code 'PARKSTAND' is not 2-5 capital letters: 6 rules (PARK-PARKSTAND-01 (rule 9), PARK-PARKSTAND-02 (rule 10), PARK-PARKSTAND-03 (rule 11), PARK-PARKSTAND-04 (rule 12), PARK-PARKSTAND-05 (rule 13), PARK-PARKSTAND-06 (rule 14))
- group code 'OUTSIDE' is not 2-5 capital letters: 4 rules (PARK-OUTSIDE-01 (rule 17), PARK-OUTSIDE-02 (rule 18), PARK-OUTSIDE-03 (rule 19), PARK-OUTSIDE-04 (rule 20))
- **PARK-PERMISSION-01 (rule 21)**: group code 'PERMISSION' is not 2-5 capital letters
- group code 'DISABLED' is not 2-5 capital letters: 5 rules (PARK-DISABLED-01 (rule 22), PARK-DISABLED-02 (rule 23), PARK-DISABLED-03 (rule 24), PARK-DISABLED-04 (rule 25), PARK-DISABLED-05 (rule 26))
- **PARK-UNATTENDED-01 (rule 27)**: group code 'UNATTENDED' is not 2-5 capital letters
