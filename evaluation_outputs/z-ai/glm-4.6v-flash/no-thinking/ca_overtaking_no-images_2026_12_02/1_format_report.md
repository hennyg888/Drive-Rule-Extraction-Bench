# Format check: ca_overtaking_no-images_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/ca_overtaking_no-images_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | ca · overtaking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 5 · 2 |
| **Format validity** | **1 of 5 rules without a format error (20.0%)** |
| Errors | 4 (4 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 3 | 3 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 1 | 1 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (3)

- **PASS-PROC-01 (rule 1)**: added «the»; «up,» → «up to pass the vehicle, and»; added «the»
  - fields: `WHEN going to pass on an open highway, the PASSER MUST signal, check blind spots, drive into passing lane, speed up, signal and return to original lane.`
  - statement: `WHEN going to pass on an open highway, the PASSER MUST signal, check blind spots, drive into the passing lane, speed up to pass the vehicle, and signal and return to the original lane.`
- **PASS-LOC-02 (rule 4)**: «WHEN anytime,» → «WHENEVER,»
  - fields: `WHEN anytime, the PASSER MUST NOT drive off the paved or main-traveled part of the road to pass.`
  - statement: `WHENEVER, the PASSER MUST NOT drive off the paved or main-traveled part of the road to pass.`
- **PASS-BEING-01 (rule 5)**: added «their»
  - fields: `WHEN a vehicle is passing you or signals that they plan on passing, the DRIVER of a motor vehicle MUST maintain lane position and speed.`
  - statement: `WHEN a vehicle is passing you or signals that they plan on passing, the DRIVER of a motor vehicle MUST maintain their lane position and speed.`

## 5. Force/modal: the force allows the modal (1)

- **PASS-SIDE-01 (rule 2)**: force REQUIREMENT does not allow modal MAY ONLY (allowed: MUST, MUST NOT)
