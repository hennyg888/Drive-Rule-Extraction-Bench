# Format check: mto_overtaking_no-images_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/mto_overtaking_no-images_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | mto · overtaking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 12 · 2 |
| **Format validity** | **11 of 12 rules without a format error (91.7%)** |
| Errors | 1 (1 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 1 | 1 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (1)

- **PASS-PROC-01 (rule 1)**: dropped «follow steps:»; «mirrors/blind» → «mirrors and blind»; «signaling,» → «signalling,»
  - fields: `WHEN wanting to pass a slower vehicle, the PASSER MUST follow steps: use left-turn signal, check mirrors/blind spot, change lanes only after signaling, after passing signal right-turn and move back into lane when front of passed vehicle is visible in inside mirror.`
  - statement: `WHEN wanting to pass a slower vehicle, the PASSER MUST use left-turn signal, check mirrors and blind spot, change lanes only after signalling, after passing signal right-turn and move back into lane when front of passed vehicle is visible in inside mirror.`
