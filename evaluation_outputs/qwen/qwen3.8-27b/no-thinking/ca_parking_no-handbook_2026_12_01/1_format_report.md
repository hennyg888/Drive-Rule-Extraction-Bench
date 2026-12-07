# Format check: ca_parking_no-handbook_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/ca_parking_no-handbook_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | ca · parking · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 19 · 9 |
| **Format validity** | **14 of 19 rules without a format error (73.7%)** |
| Errors | 5 (5 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:59 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 5 | 5 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (5)

- **PARK-GEN-01 (rule 1)**: «VEHICLE,» → «VEHICLE»
  - fields: `WHEN the VEHICLE is on a sidewalk, the DRIVER MUST NOT PARK the VEHICLE, UNLESS the VEHICLE is parallel to and entirely within the limits of a curbless sidewalk AND the width of the sidewalk is 12 feet or more AND the VEHICLE is parked at least 3 feet from the edge of the adjacent roadway.`
  - statement: `WHEN the VEHICLE is on a sidewalk, the DRIVER MUST NOT PARK the VEHICLE UNLESS the VEHICLE is parallel to and entirely within the limits of a curbless sidewalk AND the width of the sidewalk is 12 feet or more AND the VEHICLE is parked at least 3 feet from the edge of the adjacent roadway.`
- **PARK-GEN-02 (rule 2)**: «VEHICLE,» → «VEHICLE»
  - fields: `WHEN the location is private property, the DRIVER MUST NOT PARK the VEHICLE, UNLESS the DRIVER has the express permission of the owner or occupant.`
  - statement: `WHEN the location is private property, the DRIVER MUST NOT PARK the VEHICLE UNLESS the DRIVER has the express permission of the owner or occupant.`
- **PARK-LOC-04 (rule 6)**: «VEHICLE,» → «VEHICLE»
  - fields: `WHEN on a bridge or elevated structure, the DRIVER MUST NOT PARK the VEHICLE, UNLESS the area is specifically designated for parking by signs or markings.`
  - statement: `WHEN on a bridge or elevated structure, the DRIVER MUST NOT PARK the VEHICLE UNLESS the area is specifically designated for parking by signs or markings.`
- **PARK-LOC-07 (rule 9)**: «VEHICLE,» → «VEHICLE»
  - fields: `WHEN in a marked bicycle lane, the DRIVER MUST NOT PARK the VEHICLE, UNLESS the bicycle lane is also marked for parking or loading/unloading.`
  - statement: `WHEN in a marked bicycle lane, the DRIVER MUST NOT PARK the VEHICLE UNLESS the bicycle lane is also marked for parking or loading/unloading.`
- **PARK-BUS-01 (rule 19)**: «VEHICLE,» → «VEHICLE»
  - fields: `WHEN within 50 feet of a BUS STOP, the DRIVER MUST NOT PARK the VEHICLE, UNLESS the DRIVER is picking up or dropping off passengers at the BUS STOP.`
  - statement: `WHEN within 50 feet of a BUS STOP, the DRIVER MUST NOT PARK the VEHICLE UNLESS the DRIVER is picking up or dropping off passengers at the BUS STOP.`
