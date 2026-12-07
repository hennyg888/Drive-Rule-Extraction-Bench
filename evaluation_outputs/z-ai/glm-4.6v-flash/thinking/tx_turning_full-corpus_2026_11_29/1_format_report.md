# Format check: tx_turning_full-corpus_2026_11_29

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/tx_turning_full-corpus_2026_11_29.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | tx · turning · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 5 · 3 |
| **Format validity** | **0 of 5 rules without a format error (0.0%)** |
| Errors | 5 (5 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:01 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 4 | 4 | **fail** |
| 4. Ids | ids and numbering | 1 | 1 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (4)

- **TURN-PROC-01 (rule 1)**: dropped «when»
  - fields: `WHEN when making a right turn, the DRIVER MUST signal for a lane change well ahead of the turning point, move the vehicle to the far right lane, use the right turn signal and slow down at least 100 feet from the corner, look both ways before starting to turn, keep as close as possible to the right edge of the road, and turn using both hands on the wheel.`
  - statement: `WHEN making a right turn, the DRIVER MUST signal for a lane change well ahead of the turning point, move the vehicle to the far right lane, use the right turn signal and slow down at least 100 feet from the corner, look both ways before starting to turn, keep as close as possible to the right edge of the road, and turn using both hands on the wheel.`
- **TURN-PROC-02 (rule 2)**: dropped «when»
  - fields: `WHEN when making a left turn, the DRIVER MUST well ahead of the turning point signal for a lane change, move into the center lane, use the left turn signal and slow down at least 100 feet from the corner, look in all directions before starting to turn, stay to the right of the center line as you enter the intersection, yield the right-of-way to any vehicle approaching from the opposite direction, turn to the right of the center line of the road into which you are turning by entering the lane in which you will interfere the least with other traffic, and once completed, signal and change lanes if necessary.`
  - statement: `WHEN making a left turn, the DRIVER MUST well ahead of the turning point signal for a lane change, move into the center lane, use the left turn signal and slow down at least 100 feet from the corner, look in all directions before starting to turn, stay to the right of the center line as you enter the intersection, yield the right-of-way to any vehicle approaching from the opposite direction, turn to the right of the center line of the road into which you are turning by entering the lane in which you will interfere the least with other traffic, and once completed, signal and change lanes if necessary.`
- **TURN-SPEC-01 (rule 4)**: dropped «when»
  - fields: `WHEN when turning left from a one-way street onto a two-way street, the DRIVER MUST turn from the left lane into the right lane, moving in the same direction.`
  - statement: `WHEN turning left from a one-way street onto a two-way street, the DRIVER MUST turn from the left lane into the right lane, moving in the same direction.`
- **TURN-SPEC-02 (rule 5)**: dropped «when»
  - fields: `WHEN when turning left from a two-way street onto a one-way street, the DRIVER MUST enter the street in the lane in which you will interfere the least with other traffic.`
  - statement: `WHEN turning left from a two-way street onto a one-way street, the DRIVER MUST enter the street in the lane in which you will interfere the least with other traffic.`

## 4. Ids: ids and numbering (1)

- **TURN-PROHIB-01 (rule 3)**: group code 'PROHIB' is not 2-5 capital letters
