# Format check: ca_overtaking_no-images_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/ca_overtaking_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | ca · overtaking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 15 · 2 |
| **Format validity** | **11 of 15 rules without a format error (73.3%)** |
| Errors | 4 (4 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:59 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 1 | 1 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 2 | 2 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 1 | 1 | **fail** |

## 3. Statement: statement is the fields filled into the grammar (1)

- **PASS-SIDE-01 (rule 5)**: «right.» → «right WHEN an open highway has two or more lanes going in the DRIVER's direction OR the driver ahead is turning left and the DRIVER can safely pass on the right OR the DRIVER is on a one-way street.»
  - fields: `WHEN the DRIVER wants to PASS on the right, the DRIVER MAY ONLY PASS on the right.`
  - statement: `WHEN the DRIVER wants to PASS on the right, the DRIVER MAY ONLY PASS on the right WHEN an open highway has two or more lanes going in the DRIVER's direction OR the driver ahead is turning left and the DRIVER can safely pass on the right OR the DRIVER is on a one-way street.`

## 5. Force/modal: the force allows the modal (2)

- force INSTRUCTION does not allow modal SHOULD (allowed: MUST, MUST NOT): 2 rules (PASS-PROC-01 (rule 4), PASS-BEING-01 (rule 10))

## 7. Vague terms: vague terms appear in the statement (1)

- **PASS-GEN-03 (rule 3)**: vague term 'it is safe' is not in the statement
