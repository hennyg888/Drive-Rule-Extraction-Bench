# Format check: tx_overtaking_no-handbook_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/tx_overtaking_no-handbook_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | tx · overtaking · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 32 · 13 |
| **Format validity** | **25 of 32 rules without a format error (78.1%)** |
| Errors | 7 (7 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:59 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 7 | 7 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (7)

- **PASS-GEN-01 (rule 1)**: «vehicle,» → «vehicle»
  - fields: `WHEN the DRIVER intends to pass another vehicle in the same direction, the DRIVER MUST NOT pass the vehicle, UNLESS the speed of the vehicle being passed is less than the speed of the DRIVER's vehicle AND the pass can be completed safely without interfering with other traffic.`
  - statement: `WHEN the DRIVER intends to pass another vehicle in the same direction, the DRIVER MUST NOT pass the vehicle UNLESS the speed of the vehicle being passed is less than the speed of the DRIVER's vehicle AND the pass can be completed safely without interfering with other traffic.`
- **PASS-GEN-03 (rule 3)**: «vehicle,» → «vehicle»
  - fields: `WHEN a vehicle is approaching from the opposite direction AND the DRIVER intends to pass another vehicle in the same direction, the DRIVER MUST NOT pass the vehicle, UNLESS the pass can be completed before reaching the approaching vehicle.`
  - statement: `WHEN a vehicle is approaching from the opposite direction AND the DRIVER intends to pass another vehicle in the same direction, the DRIVER MUST NOT pass the vehicle UNLESS the pass can be completed before reaching the approaching vehicle.`
- **PASS-SIDE-02 (rule 7)**: «right,» → «right»
  - fields: `WHEN the DRIVER intends to pass another vehicle in the same direction on the right, the DRIVER MUST NOT pass the vehicle on the right, UNLESS the DRIVER is in a lane or portion of the highway to the right of the vehicle being passed AND the lane or portion is reserved for traffic moving in the same direction as the DRIVER AND the pass can be completed safely.`
  - statement: `WHEN the DRIVER intends to pass another vehicle in the same direction on the right, the DRIVER MUST NOT pass the vehicle on the right UNLESS the DRIVER is in a lane or portion of the highway to the right of the vehicle being passed AND the lane or portion is reserved for traffic moving in the same direction as the DRIVER AND the pass can be completed safely.`
- **PASS-PROC-02 (rule 9)**: «lane,» → «lane»
  - fields: `WHEN the DRIVER is passing another vehicle, the DRIVER MUST NOT stop the vehicle in the passing lane, UNLESS an emergency requires stopping.`
  - statement: `WHEN the DRIVER is passing another vehicle, the DRIVER MUST NOT stop the vehicle in the passing lane UNLESS an emergency requires stopping.`
- **PASS-USER-02 (rule 23)**: «BUS,» → «BUS»
  - fields: `WHEN a SCHOOL BUS is stopped with flashing red lights and an extended stop-sign arm AND the DRIVER is approaching from behind the SCHOOL BUS, the DRIVER MUST NOT pass the SCHOOL BUS, UNLESS the red lights have stopped flashing AND the stop-sign arm has been withdrawn.`
  - statement: `WHEN a SCHOOL BUS is stopped with flashing red lights and an extended stop-sign arm AND the DRIVER is approaching from behind the SCHOOL BUS, the DRIVER MUST NOT pass the SCHOOL BUS UNLESS the red lights have stopped flashing AND the stop-sign arm has been withdrawn.`
- **PASS-USER-04 (rule 25)**: «BUS,» → «BUS»
  - fields: `WHEN a SCHOOL BUS is stopped with flashing red lights and an extended stop-sign arm AND the DRIVER is approaching from the front of the SCHOOL BUS on a highway that is not a DIVIDED HIGHWAY, the DRIVER MUST NOT pass the SCHOOL BUS, UNLESS the red lights have stopped flashing AND the stop-sign arm has been withdrawn.`
  - statement: `WHEN a SCHOOL BUS is stopped with flashing red lights and an extended stop-sign arm AND the DRIVER is approaching from the front of the SCHOOL BUS on a highway that is not a DIVIDED HIGHWAY, the DRIVER MUST NOT pass the SCHOOL BUS UNLESS the red lights have stopped flashing AND the stop-sign arm has been withdrawn.`
- **PASS-BEING-03 (rule 32)**: «lane,» → «lane»
  - fields: `WHEN the highway has more than one lane for traffic moving in the same direction as the DRIVER, the DRIVER MUST keep to the rightmost lane, UNLESS the DRIVER is passing another vehicle OR the DRIVER is preparing to turn left OR the rightmost lane is closed.`
  - statement: `WHEN the highway has more than one lane for traffic moving in the same direction as the DRIVER, the DRIVER MUST keep to the rightmost lane UNLESS the DRIVER is passing another vehicle OR the DRIVER is preparing to turn left OR the rightmost lane is closed.`
