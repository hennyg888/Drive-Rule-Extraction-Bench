# Format check: ca_turning_no-images_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/ca_turning_no-images_2026_12_02.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | ca · turning · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 34 · 3 |
| **Format validity** | **28 of 34 rules without a format error (82.3%)** |
| Errors | 6 (6 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:59 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 6 | 6 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (6)

- **TURN-RGT-05 (rule 8)**: «stop,» → «stop»
  - fields: `WHEN facing a solid red traffic signal light, the DRIVER MAY turn right after a complete stop, UNLESS there is a NO TURN ON RED sign posted.`
  - statement: `WHEN facing a solid red traffic signal light, the DRIVER MAY turn right after a complete stop UNLESS there is a NO TURN ON RED sign posted.`
- **TURN-LFT-06 (rule 16)**: «left,» → «left»
  - fields: `WHEN turning from a one-way street onto a one-way street against a red light, the DRIVER MAY turn left, UNLESS there is a sign prohibiting the turn.`
  - statement: `WHEN turning from a one-way street onto a one-way street against a red light, the DRIVER MAY turn left UNLESS there is a sign prohibiting the turn.`
- **TURN-UTN-03 (rule 19)**: «U-turn,» → «U-turn»
  - fields: `WHEN in a residential district, the DRIVER MAY make a U-turn, UNLESS any vehicles are approaching within 200 feet.`
  - statement: `WHEN in a residential district, the DRIVER MAY make a U-turn UNLESS any vehicles are approaching within 200 feet.`
- **TURN-UTN-04 (rule 20)**: «U-turn,» → «U-turn»
  - fields: `WHEN at an intersection with a green traffic light or green arrow, the DRIVER MAY make a U-turn, UNLESS a NO U-TURN sign is posted.`
  - statement: `WHEN at an intersection with a green traffic light or green arrow, the DRIVER MAY make a U-turn UNLESS a NO U-TURN sign is posted.`
- **TURN-UTN-05 (rule 21)**: «U-turn,» → «U-turn»
  - fields: `WHEN on a divided highway, the DRIVER MAY make a U-turn, UNLESS no center divider opening is provided.`
  - statement: `WHEN on a divided highway, the DRIVER MAY make a U-turn UNLESS no center divider opening is provided.`
- **TURN-UTN-11 (rule 27)**: «U-turn,» → «U-turn»
  - fields: `WHEN in a business district, the DRIVER MUST NOT make a U-turn, UNLESS at an intersection OR on a divided highway where an opening has been provided.`
  - statement: `WHEN in a business district, the DRIVER MUST NOT make a U-turn UNLESS at an intersection OR on a divided highway where an opening has been provided.`
