# Format check: ca_parking_no-handbook_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/ca_parking_no-handbook_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | ca · parking · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 9 · 5 |
| **Format validity** | **0 of 9 rules without a format error (0.0%)** |
| Errors | 24 (16 in rules, 8 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 24 | 9 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (24)

- **PARK-RESTRICTED-ZONE-01 (rule 1)**: id is not topic-group-number (PARK-RESTRICTED ZONE-01)
- **PARK-RESTRICTED-ZONE-01 (rule 1)**: group code 'RESTRICTED ZONE' is not 2-5 capital letters
- **PARK-FIRE-HYDRANT-02 (rule 2)**: id is not topic-group-number (PARK-FIRE HYDRANT-02)
- **PARK-FIRE-HYDRANT-02 (rule 2)**: group code 'FIRE HYDRANT' is not 2-5 capital letters
- **PARK-DRIVEWAY-03 (rule 3)**: id is not topic-group-number (PARK-DRIVeway-03)
- **PARK-DRIVEWAY-03 (rule 3)**: group code 'DRIVeway' is not 2-5 capital letters
- **PARK-INTERSECTION-04 (rule 4)**: group code 'INTERSECTION' is not 2-5 capital letters
- **PARK-BUSINESS-HOURS-05 (rule 5)**: id is not topic-group-number (PARK-TIME RESTRICTION-05)
- **PARK-BUSINESS-HOURS-05 (rule 5)**: group code 'TIME RESTRICTION' is not 2-5 capital letters
- **PARK-HILL-PARKING-06 (rule 6)**: id is not topic-group-number (PARK-HILL PARKING-06)
- **PARK-HILL-PARKING-06 (rule 6)**: group code 'HILL PARKING' is not 2-5 capital letters
- **PARK-CROSSWALK-07 (rule 7)**: group code 'CROSSWALK' is not 2-5 capital letters
- **PARK-BUS-STOP-08 (rule 8)**: id is not topic-group-number (PARK-BUS STOP-08)
- **PARK-BUS-STOP-08 (rule 8)**: group code 'BUS STOP' is not 2-5 capital letters
- **PARK-LOADING-ZONE-09 (rule 9)**: id is not topic-group-number (PARK-LOADING ZONE-09)
- **PARK-LOADING-ZONE-09 (rule 9)**: group code 'LOADING ZONE' is not 2-5 capital letters
- group FIRE HYDRANT: numbers 02 (expected 01)
- group DRIVeway: numbers 03 (expected 01)
- group INTERSECTION: numbers 04 (expected 01)
- group TIME RESTRICTION: numbers 05 (expected 01)
- group HILL PARKING: numbers 06 (expected 01)
- group CROSSWALK: numbers 07 (expected 01)
- group BUS STOP: numbers 08 (expected 01)
- group LOADING ZONE: numbers 09 (expected 01)
