# Format check: ca_parking_no-handbook_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/ca_parking_no-handbook_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | ca · parking · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 13 · 8 |
| **Format validity** | **7 of 13 rules without a format error (53.8%)** |
| Errors | 7 (7 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:55 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 2 | 2 | **fail** |
| 4. Ids | ids and numbering | 5 | 5 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (2)

- **PARK-LOC-04 (rule 4)**: «PARK,» → «PARK»
  - fields: `WHEN PARK within 15 feet of an intersection, the DRIVER MUST NOT PARK, UNLESS the intersection is controlled by a traffic control device and PARK is on the far side.`
  - statement: `WHEN PARK within 15 feet of an intersection, the DRIVER MUST NOT PARK UNLESS the intersection is controlled by a traffic control device and PARK is on the far side.`
- **STOP-LOC-02 (rule 10)**: «STOP,» → «STOP»
  - fields: `WHEN STOP within an intersection, the DRIVER MUST NOT STOP, UNLESS STOP is necessary for safety or compliance with law.`
  - statement: `WHEN STOP within an intersection, the DRIVER MUST NOT STOP UNLESS STOP is necessary for safety or compliance with law.`

## 4. Ids: ids and numbering (5)

- **STOP-LOC-01 (rule 9)**: id is not topic-group-number (PARK-STOP-01)
- **STOP-LOC-02 (rule 10)**: id is not topic-group-number (PARK-STOP-02)
- **STOP-LOC-03 (rule 11)**: id is not topic-group-number (PARK-STOP-03)
- **STAND-LOC-01 (rule 12)**: id is not topic-group-number (PARK-STAND-01)
- **PARK-ATTEND-01 (rule 13)**: id is not topic-group-number (PARK-GEN-01)
