# Format check: mto_overtaking_full-corpus_2026_11_29

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/mto_overtaking_full-corpus_2026_11_29.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 39 · 12 |
| **Format validity** | **36 of 39 rules without a format error (92.3%)** |
| Errors | 3 (3 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:59 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 3 | 3 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (3)

- **PASS-GEN-01 (rule 1)**: «vehicle,» → «vehicle»
  - fields: `WHEN the PASSER intends to overtake and pass another vehicle, the PASSER MUST NOT pass the other vehicle, UNLESS the PASSER is sure the pass can be completed without danger to the PASSER or others.`
  - statement: `WHEN the PASSER intends to overtake and pass another vehicle, the PASSER MUST NOT pass the other vehicle UNLESS the PASSER is sure the pass can be completed without danger to the PASSER or others.`
- **PASS-USER-07 (rule 25)**: «right,» → «right»
  - fields: `WHEN the DRIVER passes a STREETCAR, the DRIVER MUST pass the STREETCAR on the right, UNLESS the DRIVER is driving on a one-way road.`
  - statement: `WHEN the DRIVER passes a STREETCAR, the DRIVER MUST pass the STREETCAR on the right UNLESS the DRIVER is driving on a one-way road.`
- **PASS-USER-08 (rule 26)**: «doors,» → «doors»
  - fields: `WHEN the DRIVER is at a streetcar stop where passengers are getting off or on, the DRIVER MUST stay at least two metres behind the rear doors, UNLESS an area has been set aside for streetcar passengers at the stop.`
  - statement: `WHEN the DRIVER is at a streetcar stop where passengers are getting off or on, the DRIVER MUST stay at least two metres behind the rear doors UNLESS an area has been set aside for streetcar passengers at the stop.`
