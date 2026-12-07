# Format check: ca_overtaking_full-corpus_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/ca_overtaking_full-corpus_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 4 · 2 |
| **Format validity** | **2 of 4 rules without a format error (50.0%)** |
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

- **PASS-PROC-01 (rule 1)**: added «the»; «pass,» → «pass the vehicle,»; added «the»
  - fields: `WHEN going to pass on an open highway, the PASSER MUST signal, check blind spots, drive into passing lane, speed up to pass, signal and return to original lane.`
  - statement: `WHEN going to pass on an open highway, the PASSER MUST signal, check blind spots, drive into the passing lane, speed up to pass the vehicle, signal and return to the original lane.`
- **PASS-PROC-02 (rule 2)**: added «an»
  - fields: `WHEN open highway has two or more lanes going in your direction AND the driver ahead is turning left AND you can safely pass on the right OR you are on a one-way street, the PASSER MAY ONLY pass on the right.`
  - statement: `WHEN an open highway has two or more lanes going in your direction AND the driver ahead is turning left AND you can safely pass on the right OR you are on a one-way street, the PASSER MAY ONLY pass on the right.`
