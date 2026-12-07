# Format check: ca_overtaking_full-corpus_2026_11_18

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_overtaking_full-corpus_2026_11_18.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 42 · 14 |
| **Format validity** | **41 of 42 rules without a format error (97.6%)** |
| Errors | 1 (1 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:52 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 1 | 1 | **fail** |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 6. Evidence: every rule cites existing corpus ids (1)

- **PASS-USER-07 (rule 24)**: cited id(s) not in the corpus: 13.111-c
