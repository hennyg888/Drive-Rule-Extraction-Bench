# Format check: tx_turning_no-handbook_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/tx_turning_no-handbook_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | tx · turning · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 13 · 6 |
| **Format validity** | **10 of 13 rules without a format error (76.9%)** |
| Errors | 7 (7 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:55 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 2 | 2 | **fail** |
| 3. Statement | statement is the fields filled into the grammar | 2 | 2 | **fail** |
| 4. Ids | ids and numbering | 1 | 1 | **fail** |
| 5. Force/modal | the force allows the modal | 2 | 2 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 2. Schema: matches the prompt's schema (2)

- modal: "MUST YIELD" is not one of MUST, MUST NOT, SHOULD, SHOULD NOT, MAY, MAY ONLY: 2 rules (TURN-RIGHT-03 (rule 6), TURN-LEFT-02 (rule 8))

## 3. Statement: statement is the fields filled into the grammar (2)

- **TURN-RIGHT-03 (rule 6)**: dropped «yield»
  - fields: `WHEN making a right turn, the DRIVER MUST YIELD yield the right of way to a PEDESTRIAN in the crosswalk.`
  - statement: `WHEN making a right turn, the DRIVER MUST YIELD the right of way to a PEDESTRIAN in the crosswalk.`
- **TURN-LEFT-02 (rule 8)**: dropped «yield»
  - fields: `WHEN making a left turn on a green signal, the DRIVER MUST YIELD yield the right of way to oncoming traffic and to PEDESTRIANS.`
  - statement: `WHEN making a left turn on a green signal, the DRIVER MUST YIELD the right of way to oncoming traffic and to PEDESTRIANS.`

## 4. Ids: ids and numbering (1)

- **TURN-ADVICE-01 (rule 13)**: group code 'ADVICE' is not 2-5 capital letters

## 5. Force/modal: the force allows the modal (2)

- force REQUIREMENT does not allow modal MUST YIELD (allowed: MUST, MUST NOT): 2 rules (TURN-RIGHT-03 (rule 6), TURN-LEFT-02 (rule 8))
