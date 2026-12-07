# Format check: mto_overtaking_full-corpus_2026_11_29

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/mto_overtaking_full-corpus_2026_11_29.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 25 · 3 |
| **Format validity** | **21 of 25 rules without a format error (84.0%)** |
| Errors | 4 (4 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:59 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 3 | 3 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 1 | 1 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (3)

- **PASS-GEN-02 (rule 2)**: «plows.» → «plows under any conditions.»
  - fields: `WHEN approaching moving snow plows, the PASSER MUST NOT pass moving snow plows.`
  - statement: `WHEN approaching moving snow plows, the PASSER MUST NOT pass moving snow plows under any conditions.`
- **PASS-USER-01 (rule 19)**: «right,» → «right»
  - fields: `WHEN passing a streetcar, the PASSER MUST pass on the right, UNLESS driving on a one-way road.`
  - statement: `WHEN passing a streetcar, the PASSER MUST pass on the right UNLESS driving on a one-way road.`
- **PASS-USER-02 (rule 20)**: «doors,» → «doors»
  - fields: `WHEN at a streetcar stop where passengers are getting off or on, the DRIVER MUST stay at least two metres behind the rear doors, UNLESS an area has been set aside for streetcar passengers.`
  - statement: `WHEN at a streetcar stop where passengers are getting off or on, the DRIVER MUST stay at least two metres behind the rear doors UNLESS an area has been set aside for streetcar passengers.`

## 5. Force/modal: the force allows the modal (1)

- **PASS-NIGHT-02 (rule 13)**: force INSTRUCTION does not allow modal MAY (allowed: MUST, MUST NOT)
