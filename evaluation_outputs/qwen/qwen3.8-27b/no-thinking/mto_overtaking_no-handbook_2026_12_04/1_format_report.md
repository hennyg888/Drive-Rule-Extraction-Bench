# Format check: mto_overtaking_no-handbook_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/mto_overtaking_no-handbook_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | mto · overtaking · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 9 · 6 |
| **Format validity** | **8 of 9 rules without a format error (88.9%)** |
| Errors | 1 (1 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:59 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 1 | 1 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (1)

- **PASS-PROC-01 (rule 2)**: «passed,» → «passed»
  - fields: `WHEN passing another vehicle, the PASSER MUST NOT pass on the right side of the vehicle being passed, UNLESS the vehicle being passed has given a signal to turn right AND the PASSER can pass safely.`
  - statement: `WHEN passing another vehicle, the PASSER MUST NOT pass on the right side of the vehicle being passed UNLESS the vehicle being passed has given a signal to turn right AND the PASSER can pass safely.`
