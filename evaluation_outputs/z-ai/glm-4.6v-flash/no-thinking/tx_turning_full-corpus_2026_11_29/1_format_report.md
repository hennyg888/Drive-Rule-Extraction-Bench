# Format check: tx_turning_full-corpus_2026_11_29

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/tx_turning_full-corpus_2026_11_29.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | tx · turning · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 10 · 4 |
| **Format validity** | **0 of 10 rules without a format error (0.0%)** |
| Errors | 15 (15 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 5 | 5 | **fail** |
| 4. Ids | ids and numbering | 10 | 10 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (5)

- **TURN-RIGHT-INT-01 (rule 1)**: added «the vehicle»; added «the»; «starting,» → «starting to turn,»; … (1 more)
  - fields: `WHEN approaching an INTERSECTION to make a right turn, the DRIVER MUST signal for a lane change well ahead, move to the far right lane, use right turn signal, slow down at least 100 feet from the corner, look both ways before starting, keep as close as possible to the right edge of the road, turn using both hands on the wheel.`
  - statement: `WHEN approaching an INTERSECTION to make a right turn, the DRIVER MUST signal for a lane change well ahead, move the vehicle to the far right lane, use the right turn signal, slow down at least 100 feet from the corner, look both ways before starting to turn, keep as close as possible to the right edge of the road, and turn using both hands on the wheel.`
- **TURN-LEFT-INT-02 (rule 2)**: «point,» → «point»; added «the»; «starting,» → «starting to turn,»; … (3 more)
  - fields: `WHEN approaching an INTERSECTION to make a left turn, the DRIVER MUST well ahead of the turning point, signal for a lane change, move into the center lane, use left turn signal, slow down at least 100 feet from the corner, look in all directions before starting, stay to the right of the center line as you enter the intersection, yield the right-of-way to oncoming traffic, turn to the right of the center line into the lane you are turning into, finish the turn in the proper lane.`
  - statement: `WHEN approaching an INTERSECTION to make a left turn, the DRIVER MUST well ahead of the turning point signal for a lane change, move into the center lane, use the left turn signal, slow down at least 100 feet from the corner, look in all directions before starting to turn, stay to the right of the center line as you enter the intersection, yield the right-of-way to any vehicle approaching from the opposite direction, turn to the right of the center line into the lane in which you will interfere the least with other traffic, and finish the turn in the proper lane.`
- **TURN-LEFT-INT-06 (rule 6)**: added «stop and»
  - fields: `WHEN turning left from a one-way street onto a two-way street at an INTERSECTION, the DRIVER MUST yield the right-of-way to vehicles on the through street.`
  - statement: `WHEN turning left from a one-way street onto a two-way street at an INTERSECTION, the DRIVER MUST stop and yield the right-of-way to vehicles on the through street.`
- **TURN-LEFT-ON-GREEN-09 (rule 9)**: «oncoming traffic.» → «all traffic that is approaching from the opposite direction.»
  - fields: `WHEN approaching an INTERSECTION with a steady green light to turn left, the DRIVER MUST proceed after yielding the right-of-way to oncoming traffic.`
  - statement: `WHEN approaching an INTERSECTION with a steady green light to turn left, the DRIVER MUST proceed after yielding the right-of-way to all traffic that is approaching from the opposite direction.`
- **TURN-LEFT-YIELD-ON-GREEN-10 (rule 10)**: «oncoming» → «all»; added «that is approaching from the opposite direction»
  - fields: `WHEN approaching an INTERSECTION with a 'Left Turn Yield on Green' sign or signal, the DRIVER MUST yield the right-of-way to oncoming traffic before turning.`
  - statement: `WHEN approaching an INTERSECTION with a 'Left Turn Yield on Green' sign or signal, the DRIVER MUST yield the right-of-way to all traffic that is approaching from the opposite direction before turning.`

## 4. Ids: ids and numbering (10)

- **TURN-RIGHT-INT-01 (rule 1)**: id is not topic-group-number (turning-INT-01)
- **TURN-LEFT-INT-02 (rule 2)**: id is not topic-group-number (turning-INT-02)
- **TURN-LEFT-INT-03 (rule 3)**: id is not topic-group-number (turning-INT-03)
- **TURN-LEFT-INT-04 (rule 4)**: id is not topic-group-number (turning-INT-04)
- **TURN-LEFT-INT-05 (rule 5)**: id is not topic-group-number (turning-INT-05)
- **TURN-LEFT-INT-06 (rule 6)**: id is not topic-group-number (turning-INT-06)
- **TURN-LEFT-INT-07 (rule 7)**: id is not topic-group-number (turning-INT-07)
- **TURN-U-TURN-08 (rule 8)**: id is not topic-group-number (turning-INT-08)
- **TURN-LEFT-ON-GREEN-09 (rule 9)**: id is not topic-group-number (turning-INT-09)
- **TURN-LEFT-YIELD-ON-GREEN-10 (rule 10)**: id is not topic-group-number (turning-INT-10)
