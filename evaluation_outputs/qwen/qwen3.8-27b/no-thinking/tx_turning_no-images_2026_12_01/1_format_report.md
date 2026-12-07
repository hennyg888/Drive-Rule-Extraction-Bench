# Format check: tx_turning_no-images_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/tx_turning_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | tx · turning · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 19 · 2 |
| **Format validity** | **12 of 19 rules without a format error (63.2%)** |
| Errors | 7 (7 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:59 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 3 | 3 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 4 | 4 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (3)

- **TURN-SIG-01 (rule 10)**: dropped «law, UNLESS prohibited by»
  - fields: `WHEN facing a steady red light at an INTERSECTION, the DRIVER MAY turn right, unless prohibited by law, UNLESS prohibited by law.`
  - statement: `WHEN facing a steady red light at an INTERSECTION, the DRIVER MAY turn right, unless prohibited by law.`
- **TURN-SIG-02 (rule 11)**: dropped «law, UNLESS prohibited by»
  - fields: `WHEN facing a steady red light at an INTERSECTION where both streets are one-way, the DRIVER MAY turn left, unless prohibited by law, UNLESS prohibited by law.`
  - statement: `WHEN facing a steady red light at an INTERSECTION where both streets are one-way, the DRIVER MAY turn left, unless prohibited by law.`
- **TURN-LANE-02 (rule 19)**: dropped «point, UNLESS the sign indicates a different turning»
  - fields: `WHEN driving in the right lane at an INTERSECTION where a sign indicates that vehicles in the right lane must turn right, the DRIVER MUST turn right at the next intersection, unless the sign indicates a different turning point, UNLESS the sign indicates a different turning point.`
  - statement: `WHEN driving in the right lane at an INTERSECTION where a sign indicates that vehicles in the right lane must turn right, the DRIVER MUST turn right at the next intersection, unless the sign indicates a different turning point.`

## 5. Force/modal: the force allows the modal (4)

- force INSTRUCTION does not allow modal SHOULD (allowed: MUST, MUST NOT): 3 rules (TURN-LFT-02 (rule 7), TURN-LFT-03 (rule 8), TURN-LFT-04 (rule 9))
- **TURN-LANE-01 (rule 18)**: force INSTRUCTION does not allow modal SHOULD NOT (allowed: MUST, MUST NOT)
