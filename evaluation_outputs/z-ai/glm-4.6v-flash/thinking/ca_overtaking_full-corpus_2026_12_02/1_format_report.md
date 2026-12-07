# Format check: ca_overtaking_full-corpus_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/ca_overtaking_full-corpus_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 5 · 3 |
| **Format validity** | **3 of 5 rules without a format error (60.0%)** |
| Errors | 2 (2 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 2 | 2 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (2)

- **PASS-RIGHT-01 (rule 3)**: added «passing on the right, the DRIVER MAY ONLY do so IF»; «street, the DRIVER MAY ONLY pass on the right.» → «street.»
  - fields: `WHEN the highway has two or more lanes in the driver's direction AND the vehicle ahead is turning left (without signaling a left turn) OR the driver is on a one-way street, the DRIVER MAY ONLY pass on the right.`
  - statement: `WHEN passing on the right, the DRIVER MAY ONLY do so IF the highway has two or more lanes in the driver's direction AND the vehicle ahead is turning left (without signaling a left turn) OR the driver is on a one-way street.`
- **PASS-BEING-01 (rule 5)**: added «vehicle»
  - fields: `WHEN a vehicle is passing, the DRIVEN SHOULD maintain its lane position and speed.`
  - statement: `WHEN a vehicle is passing, the DRIVEN vehicle SHOULD maintain its lane position and speed.`
