# Format check: mto_parking_no-images_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/mto_parking_no-images_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | mto · parking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 21 · 2 |
| **Format validity** | **20 of 21 rules without a format error (95.2%)** |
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
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (1)

- **PARK-DIS-01 (rule 13)**: «windshield,» → «windshield»
  - fields: `WHEN parking in a space designated for people with disabilities, the DRIVER MUST NOT park without displaying an ACCESSIBLE PARKING PERMIT in the windshield, UNLESS the permit belongs to the driver or one of the passengers.`
  - statement: `WHEN parking in a space designated for people with disabilities, the DRIVER MUST NOT park without displaying an ACCESSIBLE PARKING PERMIT in the windshield UNLESS the permit belongs to the driver or one of the passengers.`
