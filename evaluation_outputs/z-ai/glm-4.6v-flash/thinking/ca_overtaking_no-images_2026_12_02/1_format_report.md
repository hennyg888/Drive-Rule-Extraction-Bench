# Format check: ca_overtaking_no-images_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/ca_overtaking_no-images_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | ca · overtaking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 6 · 2 |
| **Format validity** | **4 of 6 rules without a format error (66.7%)** |
| Errors | 4 (2 in rules, 2 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 2 | 2 | **fail** |
| 4. Ids | ids and numbering | 2 | 0 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (2)

- **PASS-PROC-02 (rule 2)**: «sufficient» → «having enough»; added «the»
  - fields: `WHEN attempting to pass, the PASSER MUST NOT pass without sufficient space to return to original lane.`
  - statement: `WHEN attempting to pass, the PASSER MUST NOT pass without having enough space to return to the original lane.`
- **PASS-PROC-01 (rule 5)**: added «the»; added «and»; added «the»
  - fields: `WHEN going to pass on an open highway, the PASSER MUST signal, check blind spots, drive into passing lane, speed up, signal return to original lane.`
  - statement: `WHEN going to pass on an open highway, the PASSER MUST signal, check blind spots, drive into the passing lane, speed up, and signal return to the original lane.`

## 4. Ids: ids and numbering (2)

- group PROC is split into 2 separate runs (groups must be contiguous)
- group PROC: numbers 02, 03, 01 (expected 01, 02, 03)
