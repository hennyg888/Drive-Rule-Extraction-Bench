# Format check: tx_overtaking_full-corpus_2026_11_29

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/tx_overtaking_full-corpus_2026_11_29.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 12 · 3 |
| **Format validity** | **9 of 12 rules without a format error (75.0%)** |
| Errors | 3 (3 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 1 | 1 | **fail** |
| 4. Ids | ids and numbering | 1 | 1 | **fail** |
| 5. Force/modal | the force allows the modal | 1 | 1 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (1)

- **PASS-SIDE-01 (rule 8)**: «pass only» → «do so»; «vehicles/lane» → «vehicles or lane»; «two+» → «two or more»; … (1 more)
  - fields: `WHEN passing on the right, the PASSER MAY ONLY pass only if the road is clear of parked vehicles/lane obstructions, wide enough for two+ lanes in each direction, on a one-way road, or on a paved shoulder when the vehicle ahead is slowing/stopped/disabled/left turn.`
  - statement: `WHEN passing on the right, the PASSER MAY ONLY do so if the road is clear of parked vehicles or lane obstructions, wide enough for two or more lanes in each direction, on a one-way road, or on a paved shoulder when the vehicle ahead is slowing, stopped, disabled, or preparing to make a left turn.`

## 4. Ids: ids and numbering (1)

- **PASS-BLINDSPOT-01 (rule 12)**: group code 'BLINDSPOT' is not 2-5 capital letters

## 5. Force/modal: the force allows the modal (1)

- **PASS-PROC-02 (rule 5)**: force INSTRUCTION does not allow modal MAY (allowed: MUST, MUST NOT)
