# Format check: tx_turning_no-handbook_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/tx_turning_no-handbook_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | tx · turning · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 12 · 1 |
| **Format validity** | **0 of 12 rules without a format error (0.0%)** |
| Errors | 25 (25 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:01 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 24 | 12 | **fail** |
| 5. Force/modal | the force allows the modal | 1 | 1 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (24)

- **TURN-INTERSECTIONS-01 (rule 1)**: id is not topic-group-number (turning-TURN-INTERSECTIONS-01)
- group code 'TURN-INTERSECTIONS' is not 2-5 capital letters: 2 rules (TURN-INTERSECTIONS-01 (rule 1), TURN-INTERSECTIONS-02 (rule 2))
- **TURN-INTERSECTIONS-02 (rule 2)**: id is not topic-group-number (turning-TURN-INTERSECTIONS-02)
- **TURN-LANE-USAGE-01 (rule 3)**: id is not topic-group-number (turning-TURN-LANE-USAGE-01)
- group code 'TURN-LANE-USAGE' is not 2-5 capital letters: 2 rules (TURN-LANE-USAGE-01 (rule 3), TURN-LANE-USAGE-02 (rule 4))
- **TURN-LANE-USAGE-02 (rule 4)**: id is not topic-group-number (turning-TURN-LANE-USAGE-02)
- **TURN-SIGNALING-01 (rule 5)**: id is not topic-group-number (turning-TURN-SIGNALING-01)
- group code 'TURN-SIGNALING' is not 2-5 capital letters: 2 rules (TURN-SIGNALING-01 (rule 5), TURN-SIGNALING-02 (rule 6))
- **TURN-SIGNALING-02 (rule 6)**: id is not topic-group-number (turning-TURN-SIGNALING-02)
- **RIGHT-TURN-ON-RED-01 (rule 7)**: id is not topic-group-number (turning-RIGHT-TURN-ON-RED-01)
- **RIGHT-TURN-ON-RED-01 (rule 7)**: group code 'RIGHT-TURN-ON-RED' is not 2-5 capital letters
- **LEFT-TURN-ON-RED-01 (rule 8)**: id is not topic-group-number (turning-LEFT-TURN-ON-RED-01)
- **LEFT-TURN-ON-RED-01 (rule 8)**: group code 'LEFT-TURN-ON-RED' is not 2-5 capital letters
- **U-TURNS-01 (rule 9)**: id is not topic-group-number (turning-U-TURNS-01)
- group code 'U-TURNS' is not 2-5 capital letters: 2 rules (U-TURNS-01 (rule 9), U-TURNS-02 (rule 10))
- **U-TURNS-02 (rule 10)**: id is not topic-group-number (turning-U-TURNS-02)
- **YIELD-WHILE-TURNING-01 (rule 11)**: id is not topic-group-number (turning-YIELD-WHILE-TURNING-01)
- group code 'YIELD-WHILE-TURNING' is not 2-5 capital letters: 2 rules (YIELD-WHILE-TURNING-01 (rule 11), YIELD-WHILE-TURNING-02 (rule 12))
- **YIELD-WHILE-TURNING-02 (rule 12)**: id is not topic-group-number (turning-YIELD-WHILE-TURNING-02)

## 5. Force/modal: the force allows the modal (1)

- **TURN-SIGNALING-02 (rule 6)**: force ADVICE does not allow modal MUST (allowed: SHOULD, SHOULD NOT)
