# Format check: ca_parking_no-images_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_parking_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · parking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 54 · 1 |
| **Format validity** | **49 of 54 rules without a format error (90.7%)** |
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
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (5)

- **PARK-CURB-06 (rule 31)**: «park,» → «park»
  - fields: `WHEN at a red curb OR red zone, the DRIVER MUST NOT stop, stand, or park, UNLESS the DRIVER is in a bus AND the red zone is marked for buses only.`
  - statement: `WHEN at a red curb OR red zone, the DRIVER MUST NOT stop, stand, or park UNLESS the DRIVER is in a bus AND the red zone is marked for buses only.`
- **PARK-ILL-07 (rule 39)**: «vehicle,» → «vehicle»
  - fields: `WHEN in a space designated for parking OR fueling zero-emission vehicles, the DRIVER MUST NOT park or leave the vehicle, UNLESS the DRIVER is driving a zero-emission vehicle.`
  - statement: `WHEN in a space designated for parking OR fueling zero-emission vehicles, the DRIVER MUST NOT park or leave the vehicle UNLESS the DRIVER is driving a zero-emission vehicle.`
- **PARK-ILL-08 (rule 40)**: «vehicle,» → «vehicle»
  - fields: `WHEN in a tunnel OR on a bridge, the DRIVER MUST NOT park or leave the vehicle, UNLESS signs permit it.`
  - statement: `WHEN in a tunnel OR on a bridge, the DRIVER MUST NOT park or leave the vehicle UNLESS signs permit it.`
- **PARK-ILL-13 (rule 45)**: «vehicle,» → «vehicle»
  - fields: `WHEN on the wrong side of the street OR on a freeway, the DRIVER MUST NOT park or leave the vehicle, UNLESS there is an emergency OR a law enforcement officer requires a stop OR a stop is specifically permitted.`
  - statement: `WHEN on the wrong side of the street OR on a freeway, the DRIVER MUST NOT park or leave the vehicle UNLESS there is an emergency OR a law enforcement officer requires a stop OR a stop is specifically permitted.`
- **PARK-FRE-06 (rule 51)**: «arrives,» → «arrives»
  - fields: `WHEN the vehicle stops working on a freeway, the DRIVER MUST stay inside the vehicle with the seat belt on until help arrives, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.`
  - statement: `WHEN the vehicle stops working on a freeway, the DRIVER MUST stay inside the vehicle with the seat belt on until help arrives UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.`
