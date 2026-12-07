# Format check: mto_turning_full-corpus_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/mto_turning_full-corpus_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | mto · turning · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 6 · 4 |
| **Format validity** | **0 of 6 rules without a format error (0.0%)** |
| Errors | 19 (19 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 6 | 6 | **fail** |
| 4. Ids | ids and numbering | 8 | 6 | **fail** |
| 5. Force/modal | the force allows the modal | 5 | 5 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (6)

- **TURN-RT-01 (rule 1)**: added «the way is»; «ahead/left/right/over shoulder,» → «ahead, left, right and left again,»; «cyclists/pedestrians,» → «cyclists and pedestrians, and»; … (2 more)
  - fields: `WHEN making a right turn, the DRIVER SHOULD signal well before the turn, move into the right-hand lane when clear, look ahead/left/right/over shoulder, yield to cyclists/pedestrians, complete turn into right lane.`
  - statement: `WHEN making a right turn, the DRIVER SHOULD signal well before the turn, move into the right-hand lane when the way is clear, look ahead, left, right and left again, yield to cyclists and pedestrians, and complete the turn into the right-hand lane of the road being entered.`
- **TURN-RT-02 (rule 2)**: «intersection,» → «intersection and»; «come» → «turn right after coming»; «stop, wait» → «stop and waiting»; … (1 more)
  - fields: `WHEN facing a red light at an intersection, intending to turn right, the DRIVER MAY ONLY come to a complete stop, wait until the way is clear, then turn right.`
  - statement: `WHEN facing a red light at an intersection and intending to turn right, the DRIVER MAY ONLY turn right after coming to a complete stop and waiting until the way is clear.`
- **TURN-LT-01 (rule 3)**: added «the way is»; «ahead/behind/left/right/over shoulder,» → «ahead, behind, left, right and left again,»; «traffic/pedestrians,» → «traffic and pedestrians, and»; … (3 more)
  - fields: `WHEN making a left turn, the DRIVER SHOULD signal well before the turn, move into the far left lane when clear, look ahead/behind/left/right/over shoulder, yield to oncoming traffic/pedestrians, complete turn into left lane.`
  - statement: `WHEN making a left turn, the DRIVER SHOULD signal well before the turn, move into the far left lane when the way is clear, look ahead, behind, left, right and left again, yield to oncoming traffic and pedestrians, and complete the turn into the left lane of the road being entered.`
- **TURN-LT-02 (rule 4)**: «road,» → «road and»; «come» → «turn left after coming»; «stop, wait» → «stop and waiting»; … (1 more)
  - fields: `WHEN moving from a one-way road to a one-way road, facing a red light at an intersection, intending to turn left, the DRIVER MAY ONLY come to a complete stop, wait until the way is clear, then turn left.`
  - statement: `WHEN moving from a one-way road to a one-way road and facing a red light at an intersection, intending to turn left, the DRIVER MAY ONLY turn left after coming to a complete stop and waiting until the way is clear.`
- **TURN-U-01 (rule 5)**: «check for signs prohibiting U-turns, ensure visibility (at» → «make a U-turn on a curve in the road, on or near a railway crossing or hilltop, or near a bridge or tunnel that blocks your view, and must be able to see at»; «directions), avoid curves/railway crossings/hills/tunnels blocking view.» → «directions.»
  - fields: `WHEN intending to make a U-turn, the DRIVER MUST NOT check for signs prohibiting U-turns, ensure visibility (at least 150 metres in both directions), avoid curves/railway crossings/hills/tunnels blocking view.`
  - statement: `WHEN intending to make a U-turn, the DRIVER MUST NOT make a U-turn on a curve in the road, on or near a railway crossing or hilltop, or near a bridge or tunnel that blocks your view, and must be able to see at least 150 metres in both directions.`
- **TURN-U-02 (rule 6)**: added «for a»; added «the»; «side,» → «side of the road,»; … (7 more)
  - fields: `WHEN making a U-turn, the DRIVER SHOULD signal right turn, pull over to right side, stop, signal left turn, move forward and turn sharply left into opposite lane, check traffic, reverse if needed, align with curb, drive forward.`
  - statement: `WHEN making a U-turn, the DRIVER SHOULD signal for a right turn, pull over to the right side of the road, stop, signal a left turn, move forward and turn quickly and sharply into the opposite lane, check for traffic, reverse if needed, align with the curb, and drive forward.`

## 4. Ids: ids and numbering (8)

- **TURN-RT-01 (rule 1)**: id is not topic-group-number (turning-RT-01)
- **TURN-RT-02 (rule 2)**: id is not topic-group-number (turning-RT-02)
- **TURN-LT-01 (rule 3)**: id is not topic-group-number (turning-LT-01)
- **TURN-LT-02 (rule 4)**: id is not topic-group-number (turning-LT-02)
- **TURN-U-01 (rule 5)**: id is not topic-group-number (turning-U-01)
- group code 'U' is not 2-5 capital letters: 2 rules (TURN-U-01 (rule 5), TURN-U-02 (rule 6))
- **TURN-U-02 (rule 6)**: id is not topic-group-number (turning-U-02)

## 5. Force/modal: the force allows the modal (5)

- force INSTRUCTION does not allow modal SHOULD (allowed: MUST, MUST NOT): 3 rules (TURN-RT-01 (rule 1), TURN-LT-01 (rule 3), TURN-U-02 (rule 6))
- force INSTRUCTION does not allow modal MAY ONLY (allowed: MUST, MUST NOT): 2 rules (TURN-RT-02 (rule 2), TURN-LT-02 (rule 4))
