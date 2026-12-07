# Format check: ca_turning_no-handbook_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/ca_turning_no-handbook_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | ca · turning · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 13 · 9 |
| **Format validity** | **9 of 13 rules without a format error (69.2%)** |
| Errors | 4 (4 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:55 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 1 | 1 | **fail** |
| 4. Ids | ids and numbering | 1 | 1 | **fail** |
| 5. Force/modal | the force allows the modal | 2 | 2 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (1)

- **TURN-UTURN-03 (rule 10)**: «INTERSECTION.» → «INTERSECTION, UNLESS no crosswalk is present.»
  - fields: `WHEN making a U-TURN, the DRIVER MUST NOT make the U-TURN in the INTERSECTION.`
  - statement: `WHEN making a U-TURN, the DRIVER MUST NOT make the U-TURN in the INTERSECTION, UNLESS no crosswalk is present.`

## 4. Ids: ids and numbering (1)

- **TURN-SIGNAL-01 (rule 13)**: group code 'SIGNAL' is not 2-5 capital letters

## 5. Force/modal: the force allows the modal (2)

- force REQUIREMENT does not allow modal MAY (allowed: MUST, MUST NOT): 2 rules (TURN-RIGHT-01 (rule 1), TURN-LEFT-01 (rule 4))
