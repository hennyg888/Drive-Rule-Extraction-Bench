# Format check: mto_overtaking_no-handbook_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/mto_overtaking_no-handbook_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | mto · overtaking · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 15 · 2 |
| **Format validity** | **9 of 15 rules without a format error (60.0%)** |
| Errors | 6 (6 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 1 | 1 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 5 | 5 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (1)

- **PASS-USER-01 (rule 11)**: «stop and wait» → «proceed»
  - fields: `WHEN passing a bus stopped at a bus stop OR a school bus displaying flashing red lights, the PASSER MUST NOT stop and wait until it resumes moving.`
  - statement: `WHEN passing a bus stopped at a bus stop OR a school bus displaying flashing red lights, the PASSER MUST NOT proceed until it resumes moving.`

## 5. Force/modal: the force allows the modal (5)

- force INSTRUCTION does not allow modal SHOULD (allowed: MUST, MUST NOT): 5 rules (PASS-PROC-01 (rule 5), PASS-PROC-02 (rule 6), PASS-PROC-03 (rule 7), PASS-PROC-05 (rule 9), PASS-BEING-01 (rule 14))
