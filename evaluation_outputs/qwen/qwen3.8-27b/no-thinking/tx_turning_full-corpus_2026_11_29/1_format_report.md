# Format check: tx_turning_full-corpus_2026_11_29

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/tx_turning_full-corpus_2026_11_29.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | tx · turning · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 13 · 2 |
| **Format validity** | **11 of 13 rules without a format error (84.6%)** |
| Errors | 3 (3 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:59 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 2 | 2 | **fail** |
| 4. Ids | ids and numbering | 1 | 1 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (2)

- **TURN-RIGHT-03 (rule 7)**: «intersection,» → «INTERSECTION,»; «intersection.» → «INTERSECTION.»
  - fields: `WHEN turning right at an intersection, the DRIVER MUST yield the right-of-way to all pedestrians and other traffic lawfully using the intersection.`
  - statement: `WHEN turning right at an INTERSECTION, the DRIVER MUST yield the right-of-way to all pedestrians and other traffic lawfully using the INTERSECTION.`
- **TURN-U-01 (rule 13)**: «intersection» → «INTERSECTION»
  - fields: `WHEN at an intersection with a No U-Turn sign, the DRIVER MUST NOT make a U-turn.`
  - statement: `WHEN at an INTERSECTION with a No U-Turn sign, the DRIVER MUST NOT make a U-turn.`

## 4. Ids: ids and numbering (1)

- **TURN-U-01 (rule 13)**: group code 'U' is not 2-5 capital letters
