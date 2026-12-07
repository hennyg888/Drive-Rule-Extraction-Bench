# Format check: tx_turning_no-handbook_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/tx_turning_no-handbook_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | tx · turning · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 10 · 2 |
| **Format validity** | **0 of 10 rules without a format error (0.0%)** |
| Errors | 20 (20 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 7 | 7 | **fail** |
| 4. Ids | ids and numbering | 10 | 10 | **fail** |
| 5. Force/modal | the force allows the modal | 3 | 3 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (7)

- **TURN-INT-02 (rule 2)**: «yield to» → «proceed until»; «before proceeding.» → «have been yielded to.»
  - fields: `WHEN turning right at an INTERSECTION, the DRIVER MUST NOT yield to all traffic and pedestrians before proceeding.`
  - statement: `WHEN turning right at an INTERSECTION, the DRIVER MUST NOT proceed until all traffic and pedestrians have been yielded to.`
- **TURN-INT-04 (rule 4)**: «yield to» → «proceed until»; «before proceeding.» → «have been yielded to.»
  - fields: `WHEN turning left at an INTERSECTION, the DRIVER MUST NOT yield to all traffic and pedestrians before proceeding.`
  - statement: `WHEN turning left at an INTERSECTION, the DRIVER MUST NOT proceed until all traffic and pedestrians have been yielded to.`
- **TURN-INT-06 (rule 6)**: «yield to» → «proceed until»; «before proceeding.» → «have been yielded to.»
  - fields: `WHEN performing a U-turn at an INTERSECTION, the DRIVER MUST NOT yield to all traffic and pedestrians before proceeding.`
  - statement: `WHEN performing a U-turn at an INTERSECTION, the DRIVER MUST NOT proceed until all traffic and pedestrians have been yielded to.`
- **TURN-INT-07 (rule 7)**: «stop» → «proceed until stopped»; «yield» → «having yielded»; «pedestrians, and then turn right.» → «pedestrians.»
  - fields: `WHEN turning right at an INTERSECTION on a red light, the DRIVER MUST NOT stop completely before entering the intersection, yield to all traffic and pedestrians, and then turn right.`
  - statement: `WHEN turning right at an INTERSECTION on a red light, the DRIVER MUST NOT proceed until stopped completely before entering the intersection, having yielded to all traffic and pedestrians.`
- **TURN-INT-08 (rule 8)**: «stop» → «proceed until stopped»; «yield» → «having yielded»; «pedestrians, and then turn left.» → «pedestrians.»
  - fields: `WHEN turning left at an INTERSECTION on a red light, the DRIVER MUST NOT stop completely before entering the intersection, yield to all traffic and pedestrians, and then turn left.`
  - statement: `WHEN turning left at an INTERSECTION on a red light, the DRIVER MUST NOT proceed until stopped completely before entering the intersection, having yielded to all traffic and pedestrians.`
- **TURN-INT-09 (rule 9)**: «stop» → «proceed until stopped»; «yield» → «having yielded»; «pedestrians, and then perform a U-turn.» → «pedestrians.»
  - fields: `WHEN performing a U-turn at an INTERSECTION on a red light, the DRIVER MUST NOT stop completely before entering the intersection, yield to all traffic and pedestrians, and then perform a U-turn.`
  - statement: `WHEN performing a U-turn at an INTERSECTION on a red light, the DRIVER MUST NOT proceed until stopped completely before entering the intersection, having yielded to all traffic and pedestrians.`
- **TURN-INT-10 (rule 10)**: «stop» → «proceed until stopped»; «yield» → «having yielded»; «CROSSING, and then proceed with the turn.» → «CROSSING.»
  - fields: `WHEN turning at an INTERSECTION where a PEDESTRIAN CROSSING is present, the DRIVER MUST NOT stop completely before entering the intersection, yield to all pedestrians crossing the PEDESTRIAN CROSSING, and then proceed with the turn.`
  - statement: `WHEN turning at an INTERSECTION where a PEDESTRIAN CROSSING is present, the DRIVER MUST NOT proceed until stopped completely before entering the intersection, having yielded to all pedestrians crossing the PEDESTRIAN CROSSING.`

## 4. Ids: ids and numbering (10)

- **TURN-INT-01 (rule 1)**: id is not topic-group-number (turning-INT-01)
- **TURN-INT-02 (rule 2)**: id is not topic-group-number (turning-INT-02)
- **TURN-INT-03 (rule 3)**: id is not topic-group-number (turning-INT-03)
- **TURN-INT-04 (rule 4)**: id is not topic-group-number (turning-INT-04)
- **TURN-INT-05 (rule 5)**: id is not topic-group-number (turning-INT-05)
- **TURN-INT-06 (rule 6)**: id is not topic-group-number (turning-INT-06)
- **TURN-INT-07 (rule 7)**: id is not topic-group-number (turning-INT-07)
- **TURN-INT-08 (rule 8)**: id is not topic-group-number (turning-INT-08)
- **TURN-INT-09 (rule 9)**: id is not topic-group-number (turning-INT-09)
- **TURN-INT-10 (rule 10)**: id is not topic-group-number (turning-INT-10)

## 5. Force/modal: the force allows the modal (3)

- force INSTRUCTION does not allow modal SHOULD (allowed: MUST, MUST NOT): 3 rules (TURN-INT-01 (rule 1), TURN-INT-03 (rule 3), TURN-INT-05 (rule 5))
