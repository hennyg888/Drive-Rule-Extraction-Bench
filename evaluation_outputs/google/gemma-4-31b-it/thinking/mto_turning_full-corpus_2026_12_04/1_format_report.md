# Format check: mto_turning_full-corpus_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/mto_turning_full-corpus_2026_12_04.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | mto · turning · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 51 · 8 |
| **Format validity** | **46 of 51 rules without a format error (90.2%)** |
| Errors | 5 (5 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:54 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 4 | 4 | **fail** |
| 5. Force/modal | the force allows the modal | 1 | 1 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (4)

- group code 'U3P' is not 2-5 capital letters: 4 rules (TURN-U3P-01 (rule 35), TURN-U3P-02 (rule 36), TURN-U3P-03 (rule 37), TURN-U3P-04 (rule 38))

## 5. Force/modal: the force allows the modal (1)

- **TURN-INT-07 (rule 45)**: force INSTRUCTION does not allow modal SHOULD (allowed: MUST, MUST NOT)
