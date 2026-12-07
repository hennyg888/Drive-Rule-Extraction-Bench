# Format check: ca_turning_no-handbook_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/ca_turning_no-handbook_2026_12_02.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | ca · turning · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 20 · 8 |
| **Format validity** | **14 of 20 rules without a format error (70.0%)** |
| Errors | 6 (6 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:59 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 4 | 4 | **fail** |
| 4. Ids | ids and numbering | 2 | 2 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (4)

- **TURN-SIGL-01 (rule 8)**: «turn,» → «turn»
  - fields: `WHEN facing a steady RED TRAFFIC SIGNAL, the DRIVER MUST NOT proceed through the intersection to turn, UNLESS the TRAFFIC SIGNAL displays a green arrow indicating the direction of the turn.`
  - statement: `WHEN facing a steady RED TRAFFIC SIGNAL, the DRIVER MUST NOT proceed through the intersection to turn UNLESS the TRAFFIC SIGNAL displays a green arrow indicating the direction of the turn.`
- **TURN-SIGL-03 (rule 10)**: «intersection,» → «intersection»
  - fields: `WHEN facing a YELLOW TRAFFIC SIGNAL AND the vehicle has not yet entered the intersection, the DRIVER SHOULD stop before entering the intersection, UNLESS it is unsafe to stop.`
  - statement: `WHEN facing a YELLOW TRAFFIC SIGNAL AND the vehicle has not yet entered the intersection, the DRIVER SHOULD stop before entering the intersection UNLESS it is unsafe to stop.`
- **TURN-RIGHT-01 (rule 11)**: «CYCLISTS,» → «CYCLISTS»
  - fields: `WHEN facing a steady RED TRAFFIC SIGNAL at an INTERSECTION, the DRIVER MAY turn right after coming to a complete stop and yielding the right-of-way to all traffic having the right-of-way, including PEDESTRIANS and CYCLISTS, UNLESS a sign prohibits right turns on red.`
  - statement: `WHEN facing a steady RED TRAFFIC SIGNAL at an INTERSECTION, the DRIVER MAY turn right after coming to a complete stop and yielding the right-of-way to all traffic having the right-of-way, including PEDESTRIANS and CYCLISTS UNLESS a sign prohibits right turns on red.`
- **TURN-LEFT-01 (rule 13)**: «left,» → «left»
  - fields: `WHEN facing a steady RED TRAFFIC SIGNAL, the DRIVER MUST NOT turn left, UNLESS the TRAFFIC SIGNAL displays a green arrow indicating a left turn.`
  - statement: `WHEN facing a steady RED TRAFFIC SIGNAL, the DRIVER MUST NOT turn left UNLESS the TRAFFIC SIGNAL displays a green arrow indicating a left turn.`

## 4. Ids: ids and numbering (2)

- group code 'U' is not 2-5 capital letters: 2 rules (TURN-U-01 (rule 15), TURN-U-02 (rule 16))
