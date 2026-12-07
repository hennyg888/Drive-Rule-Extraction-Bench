# Format check: ca_parking_full-corpus_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · parking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 55 · 4 |
| **Format validity** | **50 of 55 rules without a format error (90.9%)** |
| Errors | 5 (5 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:59 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 1 | 1 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 4 | 4 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (1)

- **PARK-CURB-05 (rule 39)**: dropped «of a noncommercial vehicle»
  - fields: `WHEN the DRIVER of a noncommercial vehicle stops at a yellow curb to load or unload passengers or freight, the DRIVER of a noncommercial vehicle MUST stay with the vehicle.`
  - statement: `WHEN the DRIVER of a noncommercial vehicle stops at a yellow curb to load or unload passengers or freight, the DRIVER MUST stay with the vehicle.`

## 5. Force/modal: the force allows the modal (4)

- force REQUIREMENT does not allow modal MAY ONLY (allowed: MUST, MUST NOT): 4 rules (PARK-CURB-01 (rule 35), PARK-CURB-02 (rule 36), PARK-CURB-03 (rule 37), PARK-CURB-07 (rule 41))
