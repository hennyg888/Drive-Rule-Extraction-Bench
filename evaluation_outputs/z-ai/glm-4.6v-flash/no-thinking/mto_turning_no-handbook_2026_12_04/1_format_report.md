# Format check: mto_turning_no-handbook_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/mto_turning_no-handbook_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | mto · turning · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 10 · 2 |
| **Format validity** | **0 of 10 rules without a format error (0.0%)** |
| Errors | 28 (26 in rules, 2 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 5 | 5 | **fail** |
| 4. Ids | ids and numbering | 22 | 10 | **fail** |
| 5. Force/modal | the force allows the modal | 1 | 1 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (5)

- **TURN-YIELD-04 (rule 4)**: «yield to» → «proceed until»; dropped «to»; «before proceeding.» → «have been yielded to.»
  - fields: `WHEN turning right at an INTERSECTION, the DRIVER MUST NOT yield to all pedestrians crossing the intersection and to any oncoming traffic before proceeding.`
  - statement: `WHEN turning right at an INTERSECTION, the DRIVER MUST NOT proceed until all pedestrians crossing the intersection and any oncoming traffic have been yielded to.`
- **TURN-YIELD-05 (rule 5)**: «yield to» → «proceed until»; dropped «to»; «before proceeding.» → «have been yielded to.»
  - fields: `WHEN turning left at an INTERSECTION, the DRIVER MUST NOT yield to all pedestrians crossing the intersection and to any oncoming traffic before proceeding.`
  - statement: `WHEN turning left at an INTERSECTION, the DRIVER MUST NOT proceed until all pedestrians crossing the intersection and any oncoming traffic have been yielded to.`
- **TURN-U-TURN-06 (rule 6)**: «U-turn,» → «U-turn»
  - fields: `WHEN at an INTERSECTION, the DRIVER MUST NOT make a U-turn, UNLESS on a road specifically designated for U-turns or where a U-turn sign permits it.`
  - statement: `WHEN at an INTERSECTION, the DRIVER MUST NOT make a U-turn UNLESS on a road specifically designated for U-turns or where a U-turn sign permits it.`
- **TURN-PEDESTRIAN-CROSS-09 (rule 9)**: «stopping.» → «stopping to yield to pedestrians.»
  - fields: `WHEN at an INTERSECTION with a PEDESTRIAN CROSSOVER and the traffic light shows a green left turn arrow, the DRIVER MUST NOT proceed without stopping.`
  - statement: `WHEN at an INTERSECTION with a PEDESTRIAN CROSSOVER and the traffic light shows a green left turn arrow, the DRIVER MUST NOT proceed without stopping to yield to pedestrians.`
- **TURN-PEDESTRIAN-CROSS-10 (rule 10)**: «stopping.» → «stopping to yield to pedestrians.»
  - fields: `WHEN at an INTERSECTION with a PEDESTRIAN CROSSOVER and the traffic light shows a green right turn arrow, the DRIVER MUST NOT proceed without stopping.`
  - statement: `WHEN at an INTERSECTION with a PEDESTRIAN CROSSOVER and the traffic light shows a green right turn arrow, the DRIVER MUST NOT proceed without stopping to yield to pedestrians.`

## 4. Ids: ids and numbering (22)

- **TURN-LANE-POS-01 (rule 1)**: id is not topic-group-number (turning-lane_position-01)
- **TURN-LANE-POS-01 (rule 1)**: group code 'lane_position' is not 2-5 capital letters
- **TURN-SIGNAL-02 (rule 2)**: id is not topic-group-number (turning-signalling-02)
- group code 'signalling' is not 2-5 capital letters: 2 rules (TURN-SIGNAL-02 (rule 2), TURN-SIGNAL-03 (rule 3))
- **TURN-SIGNAL-03 (rule 3)**: id is not topic-group-number (turning-signalling-03)
- **TURN-YIELD-04 (rule 4)**: id is not topic-group-number (turning-yielding-04)
- group code 'yielding' is not 2-5 capital letters: 2 rules (TURN-YIELD-04 (rule 4), TURN-YIELD-05 (rule 5))
- **TURN-YIELD-05 (rule 5)**: id is not topic-group-number (turning-yielding-05)
- **TURN-U-TURN-06 (rule 6)**: id is not topic-group-number (turning-u_turn-01)
- **TURN-U-TURN-06 (rule 6)**: group code 'u_turn' is not 2-5 capital letters
- **TURN-PEDESTRIAN-CROSS-07 (rule 7)**: id is not topic-group-number (turning-pedestrian_crossings-01)
- group code 'pedestrian_crossings' is not 2-5 capital letters: 4 rules (TURN-PEDESTRIAN-CROSS-07 (rule 7), TURN-PEDESTRIAN-CROSS-08 (rule 8), TURN-PEDESTRIAN-CROSS-09 (rule 9), TURN-PEDESTRIAN-CROSS-10 (rule 10))
- **TURN-PEDESTRIAN-CROSS-08 (rule 8)**: id is not topic-group-number (turning-pedestrian_crossings-02)
- **TURN-PEDESTRIAN-CROSS-09 (rule 9)**: id is not topic-group-number (turning-pedestrian_crossings-03)
- **TURN-PEDESTRIAN-CROSS-10 (rule 10)**: id is not topic-group-number (turning-pedestrian_crossings-04)
- group signalling: numbers 02, 03 (expected 01, 02)
- group yielding: numbers 04, 05 (expected 01, 02)

## 5. Force/modal: the force allows the modal (1)

- **TURN-LANE-POS-01 (rule 1)**: force INSTRUCTION does not allow modal SHOULD (allowed: MUST, MUST NOT)
