# Format check: tx_parking_full-corpus_2026_11_29

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/tx_parking_full-corpus_2026_11_29.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | tx · parking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 53 · 3 |
| **Format validity** | **52 of 53 rules without a format error (98.1%)** |
| Errors | 2 (2 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 1 | 1 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 1 | 1 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (1)

- **PARK-EMERG-03 (rule 53)**: «stop.» → «stop because of mechanical breakdown, tire trouble, lack of fuel, or other emergencies.»
  - fields: `WHEN an emergency stopping only sign designates the shoulder of the road, the DRIVER MAY ONLY use the shoulder to stop.`
  - statement: `WHEN an emergency stopping only sign designates the shoulder of the road, the DRIVER MAY ONLY use the shoulder to stop because of mechanical breakdown, tire trouble, lack of fuel, or other emergencies.`

## 5. Force/modal: the force allows the modal (1)

- **PARK-EMERG-03 (rule 53)**: force REQUIREMENT does not allow modal MAY ONLY (allowed: MUST, MUST NOT)
