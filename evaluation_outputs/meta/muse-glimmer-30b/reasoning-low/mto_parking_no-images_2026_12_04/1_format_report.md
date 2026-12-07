# Format check: mto_parking_no-images_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/mto_parking_no-images_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | mto · parking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 20 · 2 |
| **Format validity** | **16 of 20 rules without a format error (80.0%)** |
| Errors | 4 (4 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:55 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 4 | 4 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (4)

- **PARK-ROADSIDE-01 (rule 17)**: id is not topic-group-number (PARK-ROAD-01)
- **PARK-ROADSIDE-02 (rule 18)**: id is not topic-group-number (PARK-ROAD-02)
- **PARK-ROADSIDE-03 (rule 19)**: id is not topic-group-number (PARK-ROAD-03)
- **PARK-ROADSIDE-04 (rule 20)**: id is not topic-group-number (PARK-ROAD-04)
