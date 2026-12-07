# Format check: ca_overtaking_no-handbook_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_overtaking_no-handbook_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 20 · 1 |
| **Format validity** | **13 of 20 rules without a format error (65.0%)** |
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

- **PASS-SIDE-01 (rule 3)**: «left,» → «left»
  - fields: `WHEN the road has fewer than two lanes in the same direction AND the DRIVER is passing a vehicle proceeding in the same direction AND no sign or pavement marking indicates a no-passing zone, the DRIVER MUST pass on the left, UNLESS the vehicle being passed is giving a signal indicating an intention to turn right AND the pass is made with due caution and at a speed no greater than is reasonable and prudent.`
  - statement: `WHEN the road has fewer than two lanes in the same direction AND the DRIVER is passing a vehicle proceeding in the same direction AND no sign or pavement marking indicates a no-passing zone, the DRIVER MUST pass on the left UNLESS the vehicle being passed is giving a signal indicating an intention to turn right AND the pass is made with due caution and at a speed no greater than is reasonable and prudent.`
- **PASS-SIDE-02 (rule 4)**: «right,» → «right»
  - fields: `WHEN the road has two or more lanes in the same direction AND no sign or pavement marking indicates a no-passing zone, the DRIVER MUST NOT pass on the right, UNLESS the pass is made with due caution and at a speed no greater than is reasonable and prudent.`
  - statement: `WHEN the road has two or more lanes in the same direction AND no sign or pavement marking indicates a no-passing zone, the DRIVER MUST NOT pass on the right UNLESS the pass is made with due caution and at a speed no greater than is reasonable and prudent.`
- **PASS-LOC-03 (rule 7)**: «vehicle,» → «vehicle»
  - fields: `WHEN the DRIVER is on or approaching a railroad grade crossing AND visibility is less than 200 feet, the DRIVER MUST NOT pass another vehicle, UNLESS the road is a divided highway.`
  - statement: `WHEN the DRIVER is on or approaching a railroad grade crossing AND visibility is less than 200 feet, the DRIVER MUST NOT pass another vehicle UNLESS the road is a divided highway.`
- **PASS-LOC-04 (rule 8)**: «vehicle,» → «vehicle»
  - fields: `WHEN the DRIVER is at an intersection, the DRIVER MUST NOT pass another vehicle, UNLESS the intersection is in the same general direction AND the pass can be made without interference with traffic lawfully using the intersection.`
  - statement: `WHEN the DRIVER is at an intersection, the DRIVER MUST NOT pass another vehicle UNLESS the intersection is in the same general direction AND the pass can be made without interference with traffic lawfully using the intersection.`
- **PASS-LOC-05 (rule 9)**: «vehicle,» → «vehicle»
  - fields: `WHEN the DRIVER is on the crest of a hill OR within 100 feet of the crest of a hill OR on a curve OR on the approach to a curve, the DRIVER MUST NOT pass another vehicle, UNLESS the DRIVER has a clear view of the highway ahead for 200 feet AND the pass can be made without interference with oncoming traffic.`
  - statement: `WHEN the DRIVER is on the crest of a hill OR within 100 feet of the crest of a hill OR on a curve OR on the approach to a curve, the DRIVER MUST NOT pass another vehicle UNLESS the DRIVER has a clear view of the highway ahead for 200 feet AND the pass can be made without interference with oncoming traffic.`
- **PASS-USER-01 (rule 13)**: «bicycle,» → «bicycle»
  - fields: `WHEN the DRIVER is passing a bicycle proceeding in the same direction, the DRIVER of a vehicle MUST keep a safe distance of at least 3 feet between the vehicle and the bicycle, UNLESS the bicycle is in a designated bicycle lane AND the DRIVER is in a lane other than the bicycle lane.`
  - statement: `WHEN the DRIVER is passing a bicycle proceeding in the same direction, the DRIVER of a vehicle MUST keep a safe distance of at least 3 feet between the vehicle and the bicycle UNLESS the bicycle is in a designated bicycle lane AND the DRIVER is in a lane other than the bicycle lane.`
- **PASS-LANE-01 (rule 16)**: «lane,» → «lane»
  - fields: `WHEN the DRIVER is on a highway with two or more lanes in the same direction AND the leftmost lane is not being used by all traffic, the DRIVER of a vehicle MUST NOT drive in the leftmost lane, UNLESS the DRIVER is passing, entering the highway, or preparing to turn left.`
  - statement: `WHEN the DRIVER is on a highway with two or more lanes in the same direction AND the leftmost lane is not being used by all traffic, the DRIVER of a vehicle MUST NOT drive in the leftmost lane UNLESS the DRIVER is passing, entering the highway, or preparing to turn left.`
