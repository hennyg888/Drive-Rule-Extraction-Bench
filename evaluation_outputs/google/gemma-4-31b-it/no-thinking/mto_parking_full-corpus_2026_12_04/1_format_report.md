# Format check: mto_parking_full-corpus_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/mto_parking_full-corpus_2026_12_04.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | mto · parking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 18 · 4 |
| **Format validity** | **16 of 18 rules without a format error (88.9%)** |
| Errors | 3 (3 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:53 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 1 | 1 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 1 | 1 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 1 | 1 | **fail** |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (1)

- **PARK-ACC-01 (rule 8)**: «space.» → «space if they display an ACCESSIBLE PARKING PERMIT in the windshield of the vehicle that belongs to the DRIVER or one of the passengers.»
  - fields: `WHEN parking in a space designated for people with disabilities, the DRIVER MAY ONLY park in the designated space.`
  - statement: `WHEN parking in a space designated for people with disabilities, the DRIVER MAY ONLY park in the designated space if they display an ACCESSIBLE PARKING PERMIT in the windshield of the vehicle that belongs to the DRIVER or one of the passengers.`

## 5. Force/modal: the force allows the modal (1)

- **PARK-ACC-01 (rule 8)**: force REQUIREMENT does not allow modal MAY ONLY (allowed: MUST, MUST NOT)

## 6. Evidence: every rule cites existing corpus ids (1)

- **PARK-SIDE-02 (rule 15)**: cited id(s) not in the corpus: 29.17 la
