# Format check: tx_overtaking_no-images_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | tx · overtaking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 56 · 2 |
| **Format validity** | **54 of 56 rules without a format error (96.4%)** |
| Errors | 2 (2 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:59 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 2 | 2 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (2)

- **OVRT-MARK-01 (rule 32)**: «line,» → «line»
  - fields: `WHEN the center line is broken AND passing another vehicle OR the right half of the road is closed, the DRIVER MAY cross the line, UNLESS it is not safe.`
  - statement: `WHEN the center line is broken AND passing another vehicle OR the right half of the road is closed, the DRIVER MAY cross the line UNLESS it is not safe.`
- **OVRT-MARK-04 (rule 35)**: «lanes,» → «lanes»
  - fields: `WHEN broken or dashed lines are present, the DRIVER MAY pass or change lanes, UNLESS it is not safe.`
  - statement: `WHEN broken or dashed lines are present, the DRIVER MAY pass or change lanes UNLESS it is not safe.`
