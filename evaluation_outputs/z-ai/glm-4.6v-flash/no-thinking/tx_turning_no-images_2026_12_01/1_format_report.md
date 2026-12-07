# Format check: tx_turning_no-images_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/tx_turning_no-images_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | tx · turning · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 15 · 4 |
| **Format validity** | **0 of 15 rules without a format error (0.0%)** |
| Errors | 17 (17 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 2 | 2 | **fail** |
| 4. Ids | ids and numbering | 15 | 15 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (2)

- **TURN-PROC-08 (rule 8)**: added «the»; «feet,» → «feet from the corner,»; «ways,» → «ways before starting to turn,»; … (3 more)
  - fields: `WHEN making a right turn, the DRIVER MUST signal for a lane change well ahead, move to the far right lane, use right turn signal, slow down at least 100 feet, look both ways, keep close to the right edge, turn using both hands on the wheel.`
  - statement: `WHEN making a right turn, the DRIVER MUST signal for a lane change well ahead, move to the far right lane, use the right turn signal, slow down at least 100 feet from the corner, look both ways before starting to turn, keep as close as possible to the right edge of the road, and turn using both hands on the wheel.`
- **TURN-PROC-09 (rule 9)**: «point,» → «point»; added «the»; «feet,» → «feet from the corner,»; … (4 more)
  - fields: `WHEN making a left turn, the DRIVER MUST well ahead of the turning point, signal for a lane change, move into the center lane, use left turn signal, slow down at least 100 feet, look in all directions, stay to the right of the center line, yield right-of-way, turn to the right of the center line, once completed, signal and change lanes if necessary.`
  - statement: `WHEN making a left turn, the DRIVER MUST well ahead of the turning point signal for a lane change, move into the center lane, use the left turn signal, slow down at least 100 feet from the corner, look in all directions before starting to turn, stay to the right of the center line, yield the right-of-way to any vehicle approaching from the opposite direction, turn to the right of the center line of the road into which you are turning by entering the lane in which you will interfere the least with other traffic, and once you have completed your left turn, you may signal and change lanes if necessary.`

## 4. Ids: ids and numbering (15)

- **TURN-PROC-01 (rule 1)**: id is not topic-group-number (turning-PROC-01)
- **TURN-PROC-02 (rule 2)**: id is not topic-group-number (turning-PROC-02)
- **TURN-PROC-03 (rule 3)**: id is not topic-group-number (turning-PROC-03)
- **TURN-PROC-04 (rule 4)**: id is not topic-group-number (turning-PROC-04)
- **TURN-PROC-05 (rule 5)**: id is not topic-group-number (turning-PROC-05)
- **TURN-PROC-06 (rule 6)**: id is not topic-group-number (turning-PROC-06)
- **TURN-PROC-07 (rule 7)**: id is not topic-group-number (turning-PROC-07)
- **TURN-PROC-08 (rule 8)**: id is not topic-group-number (turning-PROC-08)
- **TURN-PROC-09 (rule 9)**: id is not topic-group-number (turning-PROC-09)
- **TURN-PROC-10 (rule 10)**: id is not topic-group-number (turning-PROC-10)
- **TURN-PROC-11 (rule 11)**: id is not topic-group-number (turning-PROC-11)
- **TURN-PROC-12 (rule 12)**: id is not topic-group-number (turning-PROC-12)
- **TURN-REG-01 (rule 13)**: id is not topic-group-number (turning-REG-01)
- **TURN-REG-02 (rule 14)**: id is not topic-group-number (turning-REG-02)
- **TURN-REG-03 (rule 15)**: id is not topic-group-number (turning-REG-03)
