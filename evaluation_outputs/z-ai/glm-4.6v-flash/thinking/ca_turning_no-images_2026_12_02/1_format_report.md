# Format check: ca_turning_no-images_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/ca_turning_no-images_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | ca · turning · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 8 · 3 |
| **Format validity** | **0 of 8 rules without a format error (0.0%)** |
| Errors | 18 (18 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 2 | 2 | **fail** |
| 4. Ids | ids and numbering | 16 | 8 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (2)

- **TURN-RIGHT-RED-LIGHT-02 (rule 2)**: «safe, UNLESS there is a "No Turn on Red" sign posted.» → «safe.»
  - fields: `WHEN approaching a red traffic signal light to turn right, the DRIVER MAY turn right after a complete stop if there is no "No Turn on Red" sign, yield for pedestrians, and turn when it is safe, UNLESS there is a "No Turn on Red" sign posted.`
  - statement: `WHEN approaching a red traffic signal light to turn right, the DRIVER MAY turn right after a complete stop if there is no "No Turn on Red" sign, yield for pedestrians, and turn when it is safe.`
- **TURN-LEFT-RED-LIGHT-06 (rule 6)**: «safe, UNLESS there is a sign prohibiting the turn.» → «safe.»
  - fields: `WHEN turning left from a one-way street onto a one-way street, the DRIVER MAY turn against a red light if there is no sign prohibiting the turn, yield to other vehicles/pedestrians, and turn when it is safe, UNLESS there is a sign prohibiting the turn.`
  - statement: `WHEN turning left from a one-way street onto a one-way street, the DRIVER MAY turn against a red light if there is no sign prohibiting the turn, yield to other vehicles/pedestrians, and turn when it is safe.`

## 4. Ids: ids and numbering (16)

- **TURN-RIGHT-GEN-01 (rule 1)**: id is not topic-group-number (TURN-RIGHT_TURN-01)
- group code 'RIGHT_TURN' is not 2-5 capital letters: 4 rules (TURN-RIGHT-GEN-01 (rule 1), TURN-RIGHT-RED-LIGHT-02 (rule 2), TURN-RIGHT-RED-ARROW-03 (rule 3), TURN-RIGHT-DEDICATED-LANE-04 (rule 4))
- **TURN-RIGHT-RED-LIGHT-02 (rule 2)**: id is not topic-group-number (TURN-RIGHT_TURN-02)
- **TURN-RIGHT-RED-ARROW-03 (rule 3)**: id is not topic-group-number (TURN-RIGHT_TURN-03)
- **TURN-RIGHT-DEDICATED-LANE-04 (rule 4)**: id is not topic-group-number (TURN-RIGHT_TURN-04)
- **TURN-LEFT-GEN-05 (rule 5)**: id is not topic-group-number (TURN-LEFT_TURN-01)
- group code 'LEFT_TURN' is not 2-5 capital letters: 2 rules (TURN-LEFT-GEN-05 (rule 5), TURN-LEFT-RED-LIGHT-06 (rule 6))
- **TURN-LEFT-RED-LIGHT-06 (rule 6)**: id is not topic-group-number (TURN-LEFT_TURN-02)
- **TURN-U-TURN-PERMISSIONS-07 (rule 7)**: id is not topic-group-number (TURN-U_TURN-01)
- group code 'U_TURN' is not 2-5 capital letters: 2 rules (TURN-U-TURN-PERMISSIONS-07 (rule 7), TURN-U-TURN-PROHIBITIONS-08 (rule 8))
- **TURN-U-TURN-PROHIBITIONS-08 (rule 8)**: id is not topic-group-number (TURN-U_TURN-02)
