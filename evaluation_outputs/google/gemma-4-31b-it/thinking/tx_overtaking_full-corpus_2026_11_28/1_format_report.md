# Format check: tx_overtaking_full-corpus_2026_11_28

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/tx_overtaking_full-corpus_2026_11_28.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 31 · 6 |
| **Format validity** | **31 of 31 rules without a format error (100.0%)** |
| Errors | 2 (0 in rules, 2 in the set as a whole) |
| Checked | 2026-12-05T21:18:54 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 2 | 0 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (2)

- group BEING is split into 2 separate runs (groups must be contiguous)
- group USER is split into 2 separate runs (groups must be contiguous)
