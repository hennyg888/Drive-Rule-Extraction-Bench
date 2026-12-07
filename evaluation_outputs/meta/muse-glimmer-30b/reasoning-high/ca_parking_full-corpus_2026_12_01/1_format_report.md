# Format check: ca_parking_full-corpus_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | ca · parking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 32 · 1 |
| **Format validity** | **12 of 32 rules without a format error (37.5%)** |
| Errors | 20 (20 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:54 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 20 | 20 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (20)

- group code 'PROHIB' is not 2-5 capital letters: 13 rules (PARK-PROHIB-01 (rule 8), PARK-PROHIB-02 (rule 9), PARK-PROHIB-03 (rule 10), PARK-PROHIB-04 (rule 11), PARK-PROHIB-05 (rule 12), PARK-PROHIB-06 (rule 13), PARK-PROHIB-07 (rule 14), PARK-PROHIB-08 (rule 15), PARK-PROHIB-09 (rule 16), PARK-PROHIB-10 (rule 17), PARK-PROHIB-11 (rule 18), PARK-PROHIB-12 (rule 19), … (1 more))
- **PARK-BUSLANE-01 (rule 26)**: group code 'BUSLANE' is not 2-5 capital letters
- **PARK-FREEWAY-01 (rule 27)**: group code 'FREEWAY' is not 2-5 capital letters
- group code 'TROUBLE' is not 2-5 capital letters: 5 rules (PARK-TROUBLE-01 (rule 28), PARK-TROUBLE-02 (rule 29), PARK-TROUBLE-03 (rule 30), PARK-TROUBLE-04 (rule 31), PARK-TROUBLE-05 (rule 32))
