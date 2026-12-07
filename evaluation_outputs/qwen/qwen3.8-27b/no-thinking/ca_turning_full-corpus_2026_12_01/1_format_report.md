# Format check: ca_turning_full-corpus_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/ca_turning_full-corpus_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | ca · turning · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 36 · 2 |
| **Format validity** | **33 of 36 rules without a format error (91.7%)** |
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

- **TURN-RGT-10 (rule 10)**: «stopping,» → «stopping»
  - fields: `WHEN turning right onto a road with a dedicated right turn lane AND the main traffic signal is RED, the DRIVER MAY make the right turn without stopping, UNLESS there is a traffic light or sign on the right curb of the right turn lane requiring a stop.`
  - statement: `WHEN turning right onto a road with a dedicated right turn lane AND the main traffic signal is RED, the DRIVER MAY make the right turn without stopping UNLESS there is a traffic light or sign on the right curb of the right turn lane requiring a stop.`
- **TURN-UTN-03 (rule 21)**: «U-turn,» → «U-turn»
  - fields: `WHEN at an intersection AND the traffic signal is GREEN or a GREEN ARROW, the DRIVER MAY make a U-turn, UNLESS a NO U-TURN sign is posted.`
  - statement: `WHEN at an intersection AND the traffic signal is GREEN or a GREEN ARROW, the DRIVER MAY make a U-turn UNLESS a NO U-TURN sign is posted.`
- **TURN-UTN-11 (rule 29)**: «U-turn,» → «U-turn»
  - fields: `WHEN in a business district, the DRIVER MUST NOT make a U-turn, UNLESS at an intersection OR on a divided highway where an opening has been provided.`
  - statement: `WHEN in a business district, the DRIVER MUST NOT make a U-turn UNLESS at an intersection OR on a divided highway where an opening has been provided.`
