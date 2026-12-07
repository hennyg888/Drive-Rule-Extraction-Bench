# Format check: mto_overtaking_no-images_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/mto_overtaking_no-images_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | mto · overtaking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 27 · 3 |
| **Format validity** | **25 of 27 rules without a format error (92.6%)** |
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

- **PASS-TOW-01 (rule 26)**: dropped «towing a trailer»
  - fields: `WHEN passing another vehicle while towing a trailer, the PASSER towing a trailer SHOULD allow more room before moving back to the lane.`
  - statement: `WHEN passing another vehicle while towing a trailer, the PASSER SHOULD allow more room before moving back to the lane.`
- **PASS-TOW-02 (rule 27)**: dropped «towing a trailer»
  - fields: `WHEN preparing to pass while towing a trailer, the PASSER towing a trailer SHOULD make sure there is enough time and room to complete the pass.`
  - statement: `WHEN preparing to pass while towing a trailer, the PASSER SHOULD make sure there is enough time and room to complete the pass.`
