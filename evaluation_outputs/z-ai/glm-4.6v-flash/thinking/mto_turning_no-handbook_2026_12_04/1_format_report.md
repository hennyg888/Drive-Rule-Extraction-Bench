# Format check: mto_turning_no-handbook_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/mto_turning_no-handbook_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | mto · turning · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 11 · 8 |
| **Format validity** | **0 of 11 rules without a format error (0.0%)** |
| Errors | 28 (28 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 6 | 6 | **fail** |
| 4. Ids | ids and numbering | 22 | 11 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (6)

- **TURN_RIGHT-PED_CROSS-01 (rule 1)**: «crosswalk.» → «crosswalk until all pedestrians have cleared it.»
  - fields: `WHEN within a PEDESTRIAN CROSSING, the DRIVER turning right MUST NOT enter the crosswalk.`
  - statement: `WHEN within a PEDESTRIAN CROSSING, the DRIVER turning right MUST NOT enter the crosswalk until all pedestrians have cleared it.`
- **TURN_RIGHT-STOP_SIGN-01 (rule 2)**: «oncoming traffic» → «ONCOMING TRAFFIC»
  - fields: `WHEN at a STOP SIGN CONTROLLED INTERSECTION, the DRIVER turning right MUST yield to oncoming traffic before entering the intersection.`
  - statement: `WHEN at a STOP SIGN CONTROLLED INTERSECTION, the DRIVER turning right MUST yield to ONCOMING TRAFFIC before entering the intersection.`
- **TURN_RIGHT-ON_RED-01 (rule 4)**: «right,» → «right»
  - fields: `WHEN at a TRAFFIC LIGHT CONTROLLED INTERSECTION after the traffic light has turned red, the DRIVER MUST NOT turn right, UNLESS a sign permits right turn on red.`
  - statement: `WHEN at a TRAFFIC LIGHT CONTROLLED INTERSECTION after the traffic light has turned red, the DRIVER MUST NOT turn right UNLESS a sign permits right turn on red.`
- **TURN_LEFT-STOP_SIGN-01 (rule 6)**: «oncoming traffic» → «ONCOMING TRAFFIC»; «pedestrians» → «PEDESTRIANS»
  - fields: `WHEN at a STOP SIGN CONTROLLED INTERSECTION, the DRIVER turning left MUST yield to oncoming traffic and pedestrians before entering the intersection.`
  - statement: `WHEN at a STOP SIGN CONTROLLED INTERSECTION, the DRIVER turning left MUST yield to ONCOMING TRAFFIC and PEDESTRIANS before entering the intersection.`
- **TURN_LEFT-PED_CROSS-01 (rule 7)**: «crosswalk.» → «crosswalk until all pedestrians have cleared it.»
  - fields: `WHEN within a PEDESTRIAN CROSSING, the DRIVER turning left MUST NOT enter the crosswalk.`
  - statement: `WHEN within a PEDESTRIAN CROSSING, the DRIVER turning left MUST NOT enter the crosswalk until all pedestrians have cleared it.`
- **TURN_LEFT-ON_RED-01 (rule 8)**: «left,» → «left»
  - fields: `WHEN at a TRAFFIC LIGHT CONTROLLED INTERSECTION after the traffic light has turned red, the DRIVER MUST NOT turn left, UNLESS a sign permits left turn on red.`
  - statement: `WHEN at a TRAFFIC LIGHT CONTROLLED INTERSECTION after the traffic light has turned red, the DRIVER MUST NOT turn left UNLESS a sign permits left turn on red.`

## 4. Ids: ids and numbering (22)

- **TURN_RIGHT-PED_CROSS-01 (rule 1)**: id is not topic-group-number (TURN-TURN_RIGHT-01)
- group code 'TURN_RIGHT' is not 2-5 capital letters: 4 rules (TURN_RIGHT-PED_CROSS-01 (rule 1), TURN_RIGHT-STOP_SIGN-01 (rule 2), TURN_RIGHT-LIGHT-01 (rule 3), TURN_RIGHT-ON_RED-01 (rule 4))
- **TURN_RIGHT-STOP_SIGN-01 (rule 2)**: id is not topic-group-number (TURN-TURN_RIGHT-02)
- **TURN_RIGHT-LIGHT-01 (rule 3)**: id is not topic-group-number (TURN-TURN_RIGHT-03)
- **TURN_RIGHT-ON_RED-01 (rule 4)**: id is not topic-group-number (TURN-TURN_RIGHT-04)
- **TURN_LEFT-LIGHT-01 (rule 5)**: id is not topic-group-number (TURN-TURN_LEFT-01)
- group code 'TURN_LEFT' is not 2-5 capital letters: 4 rules (TURN_LEFT-LIGHT-01 (rule 5), TURN_LEFT-STOP_SIGN-01 (rule 6), TURN_LEFT-PED_CROSS-01 (rule 7), TURN_LEFT-ON_RED-01 (rule 8))
- **TURN_LEFT-STOP_SIGN-01 (rule 6)**: id is not topic-group-number (TURN-TURN_LEFT-02)
- **TURN_LEFT-PED_CROSS-01 (rule 7)**: id is not topic-group-number (TURN-TURN_LEFT-03)
- **TURN_LEFT-ON_RED-01 (rule 8)**: id is not topic-group-number (TURN-TURN_LEFT-04)
- **U_TURN-LIGHT-01 (rule 9)**: id is not topic-group-number (TURN-U_TURN-01)
- group code 'U_TURN' is not 2-5 capital letters: 2 rules (U_TURN-LIGHT-01 (rule 9), U_TURN-STOP_SIGN-01 (rule 10))
- **U_TURN-STOP_SIGN-01 (rule 10)**: id is not topic-group-number (TURN-U_TURN-02)
- **SIGNALING-BEFORE_TURNS-01 (rule 11)**: id is not topic-group-number (TURN-SIGNALING-01)
- **SIGNALING-BEFORE_TURNS-01 (rule 11)**: group code 'SIGNALING' is not 2-5 capital letters
