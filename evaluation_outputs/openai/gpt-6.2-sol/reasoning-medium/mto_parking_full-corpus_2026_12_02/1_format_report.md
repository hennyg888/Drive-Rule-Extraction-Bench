# Format check: mto_parking_full-corpus_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/mto_parking_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | mto · parking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 89 · 9 |
| **Format validity** | **88 of 89 rules without a format error (98.9%)** |
| Errors | 1 (1 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:58 |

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

- **PARK-ACCS-03 (rule 18)**: «and take» → «with»; «along.» → «travelling with its holder.»
  - fields: `WHEN using an accessible traveller permit to leave the vehicle parked at an Ontario airport, the DRIVER MUST display the traveller permit on the dashboard or sun visor and take the regular permit along.`
  - statement: `WHEN using an accessible traveller permit to leave the vehicle parked at an Ontario airport, the DRIVER MUST display the traveller permit on the dashboard or sun visor with the regular permit travelling with its holder.`
