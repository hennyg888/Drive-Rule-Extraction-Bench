# Format check: ca_turning_full-corpus_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/ca_turning_full-corpus_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | ca · turning · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 29 · 4 |
| **Format validity** | **28 of 29 rules without a format error (96.5%)** |
| Errors | 1 (1 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:53 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 1 | 1 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (1)

- **TURN-BICYCLIST-01 (rule 29)**: id is not topic-group-number (TURN-USER-01)
