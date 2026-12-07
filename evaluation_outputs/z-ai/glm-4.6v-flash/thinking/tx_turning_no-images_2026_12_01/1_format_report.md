# Format check: tx_turning_no-images_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/tx_turning_no-images_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | tx · turning · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 4 · 4 |
| **Format validity** | **0 of 4 rules without a format error (0.0%)** |
| Errors | 10 (10 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:01 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 4 | 4 | **fail** |
| 4. Ids | ids and numbering | 6 | 4 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (4)

- **TURN-PROC-RT-01 (rule 1)**: dropped «When»; «turn.,» → «turn,»; «Signal» → «signal»; … (2 more)
  - fields: `WHEN When preparing to make a right turn., the DRIVER MUST Signal for a lane change well ahead of the turning point, move the vehicle to the far right lane, use the right turn signal, slow down at least 100 feet from the corner, look both ways before starting to turn, keep as close as possible to the right edge of the road, turn using both hands on the wheel..`
  - statement: `WHEN preparing to make a right turn, the DRIVER MUST signal for a lane change well ahead of the turning point, move the vehicle to the far right lane, use the right turn signal, slow down at least 100 feet from the corner, look both ways before starting to turn, keep as close as possible to the right edge of the road, and turn using both hands on the wheel.`
- **TURN-PROC-LT-01 (rule 2)**: dropped «When»; «turn.,» → «turn,»; «Signal» → «signal»; … (1 more)
  - fields: `WHEN When preparing to make a left turn., the DRIVER MUST Signal for lane change well ahead of the turning point, move into the center lane, use the left turn signal, slow down at least 100 feet from the corner, look in all directions before starting to turn, stay to the right of the center line as you enter the intersection, yield the right-of-way to any vehicle approaching from the opposite direction, turn to the right of the center line into the lane that interferes the least with other traffic, and once completed, signal and change lanes if necessary..`
  - statement: `WHEN preparing to make a left turn, the DRIVER MUST signal for lane change well ahead of the turning point, move into the center lane, use the left turn signal, slow down at least 100 feet from the corner, look in all directions before starting to turn, stay to the right of the center line as you enter the intersection, yield the right-of-way to any vehicle approaching from the opposite direction, turn to the right of the center line into the lane that interferes the least with other traffic, and once completed, signal and change lanes if necessary.`
- **TURN-PROH-LT-01 (rule 3)**: «At» → «at»; «left.,» → «left,»; «Turn left..» → «turn left.»
  - fields: `WHEN At an intersection where a sign prohibits turning left., the DRIVER MUST NOT Turn left..`
  - statement: `WHEN at an intersection where a sign prohibits turning left, the DRIVER MUST NOT turn left.`
- **TURN-PROH-UT-01 (rule 4)**: «At» → «at»; «U-turn.,» → «U-turn,»; «Make» → «make»; … (1 more)
  - fields: `WHEN At an intersection where a sign prohibits a U-turn., the DRIVER MUST NOT Make a U-turn..`
  - statement: `WHEN at an intersection where a sign prohibits a U-turn, the DRIVER MUST NOT make a U-turn.`

## 4. Ids: ids and numbering (6)

- **TURN-PROC-RT-01 (rule 1)**: id is not topic-group-number (TURN-PROC-01)
- **TURN-PROC-LT-01 (rule 2)**: id is not topic-group-number (TURN-PROC-02)
- **TURN-PROH-LT-01 (rule 3)**: id is not topic-group-number (TURN-PROHIB-01)
- group code 'PROHIB' is not 2-5 capital letters: 2 rules (TURN-PROH-LT-01 (rule 3), TURN-PROH-UT-01 (rule 4))
- **TURN-PROH-UT-01 (rule 4)**: id is not topic-group-number (TURN-PROHIB-02)
