# Format check: ca_parking_full-corpus_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | ca · parking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 31 · 6 |
| **Format validity** | **28 of 31 rules without a format error (90.3%)** |
| Errors | 4 (4 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:54 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 2 | 2 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 2 | 2 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (2)

- **PARK-CURB-06 (rule 13)**: «the» → «a»
  - fields: `WHEN at a red zone marked for buses only, the BUS MAY stop.`
  - statement: `WHEN at a red zone marked for buses only, a BUS MAY stop.`
- **PARK-CURB-07 (rule 14)**: «park,» → «park»
  - fields: `WHEN at a blue curb, the DRIVER MAY ONLY park, UNLESS the DRIVER is a disabled person or someone driving a disabled person with a special placard or special license plate.`
  - statement: `WHEN at a blue curb, the DRIVER MAY ONLY park UNLESS the DRIVER is a disabled person or someone driving a disabled person with a special placard or special license plate.`

## 5. Force/modal: the force allows the modal (2)

- force REQUIREMENT does not allow modal MAY ONLY (allowed: MUST, MUST NOT): 2 rules (PARK-CURB-01 (rule 8), PARK-CURB-07 (rule 14))
