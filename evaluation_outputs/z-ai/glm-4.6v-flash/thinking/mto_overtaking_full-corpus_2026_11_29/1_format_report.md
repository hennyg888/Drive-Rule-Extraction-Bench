# Format check: mto_overtaking_full-corpus_2026_11_29

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/mto_overtaking_full-corpus_2026_11_29.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 7 · 2 |
| **Format validity** | **3 of 7 rules without a format error (42.9%)** |
| Errors | 7 (4 in rules, 3 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 4 | 4 | **fail** |
| 4. Ids | ids and numbering | 3 | 0 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (4)

- **PASS-PROC-01 (rule 1)**: «vehicle,» → «vehicle»
  - fields: `WHEN the driver intends to overtake another vehicle, the PASSER MUST NOT pass the vehicle, UNLESS they are sure it can be done safely without danger to themselves or others.`
  - statement: `WHEN the driver intends to overtake another vehicle, the PASSER MUST NOT pass the vehicle UNLESS they are sure it can be done safely without danger to themselves or others.`
- **PASS-BEING-01 (rule 5)**: «passing.» → «the passing vehicle to do so safely.»
  - fields: `WHEN faster traffic wants to pass, the DRIVER SHOULD move to the right to allow passing.`
  - statement: `WHEN faster traffic wants to pass, the DRIVER SHOULD move to the right to allow the passing vehicle to do so safely.`
- **PASS-SIDE-02 (rule 6)**: added «they»
  - fields: `WHEN passing a vehicle turning left AND the right shoulder is paved, the PASSER MAY drive on the right shoulder to pass, UNLESS cannot pass on the left shoulder.`
  - statement: `WHEN passing a vehicle turning left AND the right shoulder is paved, the PASSER MAY drive on the right shoulder to pass, UNLESS they cannot pass on the left shoulder.`
- **PASS-USER-03 (rule 7)**: «right, UNLESS on a one-way road.» → «right.»
  - fields: `WHEN passing a STREETCAR AND not on a one-way road, the PASSER MUST pass on the right, UNLESS on a one-way road.`
  - statement: `WHEN passing a STREETCAR AND not on a one-way road, the PASSER MUST pass on the right.`

## 4. Ids: ids and numbering (3)

- group USER is split into 2 separate runs (groups must be contiguous)
- group SIDE is split into 2 separate runs (groups must be contiguous)
- group USER: numbers 01, 03 (expected 01, 02)
