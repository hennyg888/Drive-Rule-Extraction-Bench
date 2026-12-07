# Format check: ca_turning_no-handbook_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/ca_turning_no-handbook_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | ca · turning · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 9 · 2 |
| **Format validity** | **0 of 9 rules without a format error (0.0%)** |
| Errors | 10 (10 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 9 | 9 | **fail** |
| 5. Force/modal | the force allows the modal | 1 | 1 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (9)

- **TURN-INT-01 (rule 1)**: id is not topic-group-number (turning-INT-01)
- **TURN-INT-02 (rule 2)**: id is not topic-group-number (turning-INT-02)
- **TURN-INT-03 (rule 3)**: id is not topic-group-number (turning-INT-03)
- **TURN-INT-04 (rule 4)**: id is not topic-group-number (turning-INT-04)
- **TURN-INT-05 (rule 5)**: id is not topic-group-number (turning-INT-05)
- **TURN-INT-06 (rule 6)**: id is not topic-group-number (turning-INT-06)
- **TURN-INT-07 (rule 7)**: id is not topic-group-number (turning-INT-07)
- **TURN-INT-08 (rule 8)**: id is not topic-group-number (turning-INT-08)
- **TURN-INT-09 (rule 9)**: id is not topic-group-number (turning-INT-09)

## 5. Force/modal: the force allows the modal (1)

- **TURN-INT-07 (rule 7)**: force INSTRUCTION does not allow modal SHOULD (allowed: MUST, MUST NOT)
