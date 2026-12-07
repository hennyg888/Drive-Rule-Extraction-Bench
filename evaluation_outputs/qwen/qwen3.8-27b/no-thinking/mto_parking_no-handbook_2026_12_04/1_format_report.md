# Format check: mto_parking_no-handbook_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/mto_parking_no-handbook_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | mto · parking · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 17 · 11 |
| **Format validity** | **11 of 17 rules without a format error (64.7%)** |
| Errors | 6 (6 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:59 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 5 | 5 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 1 | 1 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (5)

- **PARK-LOC-01 (rule 2)**: «VEHICLE,» → «VEHICLE»
  - fields: `WHEN on a public highway AND there is no designated PARKING SPACE, the DRIVER MUST NOT PARK the VEHICLE, UNLESS in an emergency OR when directed by a police officer.`
  - statement: `WHEN on a public highway AND there is no designated PARKING SPACE, the DRIVER MUST NOT PARK the VEHICLE UNLESS in an emergency OR when directed by a police officer.`
- **PARK-LOC-03 (rule 4)**: «VEHICLE,» → «VEHICLE»
  - fields: `WHEN within 5 metres of an INTERSECTION, the DRIVER MUST NOT PARK the VEHICLE, UNLESS in a designated PARKING SPACE.`
  - statement: `WHEN within 5 metres of an INTERSECTION, the DRIVER MUST NOT PARK the VEHICLE UNLESS in a designated PARKING SPACE.`
- **PARK-LOC-04 (rule 5)**: «VEHICLE,» → «VEHICLE»
  - fields: `WHEN within 6 metres of a PEDESTRIAN CROSSOVER, the DRIVER MUST NOT PARK the VEHICLE, UNLESS in a designated PARKING SPACE.`
  - statement: `WHEN within 6 metres of a PEDESTRIAN CROSSOVER, the DRIVER MUST NOT PARK the VEHICLE UNLESS in a designated PARKING SPACE.`
- **PARK-LOC-06 (rule 7)**: «VEHICLE,» → «VEHICLE»
  - fields: `WHEN within 9 metres of a BUS STOP sign, the DRIVER MUST NOT PARK the VEHICLE, UNLESS in a designated PARKING SPACE.`
  - statement: `WHEN within 9 metres of a BUS STOP sign, the DRIVER MUST NOT PARK the VEHICLE UNLESS in a designated PARKING SPACE.`
- **PARK-MARK-02 (rule 9)**: «VEHICLE,» → «VEHICLE»
  - fields: `WHEN there is a white CURB MARKING, the DRIVER MAY ONLY PARK the VEHICLE, UNLESS prohibited by a sign.`
  - statement: `WHEN there is a white CURB MARKING, the DRIVER MAY ONLY PARK the VEHICLE UNLESS prohibited by a sign.`

## 5. Force/modal: the force allows the modal (1)

- **PARK-LEAVE-03 (rule 17)**: force INSTRUCTION does not allow modal SHOULD (allowed: MUST, MUST NOT)
