# Format check: tx_parking_full-corpus_2026_11_29

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/tx_parking_full-corpus_2026_11_29.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | tx · parking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 23 · 5 |
| **Format validity** | **0 of 23 rules without a format error (0.0%)** |
| Errors | 24 (24 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:55 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 23 | 23 | **fail** |
| 5. Force/modal | the force allows the modal | 1 | 1 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (23)

- group code 'PROHIBIT' is not 2-5 capital letters: 16 rules (PARK-PROHIBIT-01 (rule 1), PARK-PROHIBIT-02 (rule 2), PARK-PROHIBIT-03 (rule 3), PARK-PROHIBIT-04 (rule 4), PARK-PROHIBIT-05 (rule 5), PARK-PROHIBIT-06 (rule 6), PARK-PROHIBIT-07 (rule 7), PARK-PROHIBIT-08 (rule 8), PARK-PROHIBIT-09 (rule 9), PARK-PROHIBIT-10 (rule 10), PARK-PROHIBIT-11 (rule 11), PARK-PROHIBIT-12 (rule 12), … (4 more))
- group code 'DISABLED' is not 2-5 capital letters: 2 rules (PARK-DISABLED-01 (rule 17), PARK-DISABLED-02 (rule 18))
- group code 'UNATTENDED' is not 2-5 capital letters: 2 rules (PARK-UNATTENDED-01 (rule 19), PARK-UNATTENDED-02 (rule 20))
- group code 'OUTSIDE' is not 2-5 capital letters: 2 rules (PARK-OUTSIDE-01 (rule 21), PARK-OUTSIDE-02 (rule 22))
- **PARK-EXCEPTION-01 (rule 23)**: group code 'EXCEPTION' is not 2-5 capital letters

## 5. Force/modal: the force allows the modal (1)

- **PARK-EXCEPTION-01 (rule 23)**: force REQUIREMENT does not allow modal MAY (allowed: MUST, MUST NOT)
