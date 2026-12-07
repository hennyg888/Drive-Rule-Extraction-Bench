# Format check: ca_turning_no-handbook_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/ca_turning_no-handbook_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | ca · turning · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 10 · 9 |
| **Format validity** | **4 of 10 rules without a format error (40.0%)** |
| Errors | 10 (8 in rules, 2 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 10 | 6 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (10)

- **TURN-SIGNAL-01 (rule 5)**: group code 'SIGNAL' is not 2-5 capital letters
- **TURN-YIELD-PED-01 (rule 6)**: id is not topic-group-number (TURN-INTER-03)
- **TURN-RED-RIGHT-01 (rule 7)**: id is not topic-group-number (TURN-INTER-04)
- **TURN-UTURN-01 (rule 8)**: id is not topic-group-number (TURN-UTURNS-01)
- group code 'UTURNS' is not 2-5 capital letters: 2 rules (TURN-UTURN-01 (rule 8), TURN-UTURN-02 (rule 9))
- **TURN-UTURN-02 (rule 9)**: id is not topic-group-number (TURN-UTURNS-02)
- **TURN-RED-LEFT-01 (rule 10)**: id is not topic-group-number (TURN-INTER-05)
- group INTER is split into 4 separate runs (groups must be contiguous)
- group LANE is split into 2 separate runs (groups must be contiguous)
