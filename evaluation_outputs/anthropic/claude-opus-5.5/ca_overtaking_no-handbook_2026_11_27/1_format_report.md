# Format check: ca_overtaking_no-handbook_2026_11_27

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_overtaking_no-handbook_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 46 · 31 |
| **Format validity** | **43 of 46 rules without a format error (93.5%)** |
| Errors | 3 (3 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:52 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 3 | 3 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 5. Force/modal: the force allows the modal (3)

- force REQUIREMENT does not allow modal MAY ONLY (allowed: MUST, MUST NOT): 3 rules (PASS-LOC-06 (rule 14), PASS-SIDE-01 (rule 23), PASS-USER-03 (rule 28))
