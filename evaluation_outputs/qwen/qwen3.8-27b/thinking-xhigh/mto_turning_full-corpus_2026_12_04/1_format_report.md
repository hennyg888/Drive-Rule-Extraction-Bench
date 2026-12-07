# Format check: mto_turning_full-corpus_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/mto_turning_full-corpus_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | mto · turning · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 70 · 22 |
| **Format validity** | **66 of 70 rules without a format error (94.3%)** |
| Errors | 4 (4 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:59 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 2 | 2 | **fail** |
| 5. Force/modal | the force allows the modal | 1 | 1 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 1 | 1 | **fail** |

## 4. Ids: ids and numbering (2)

- group code 'AROUND' is not 2-5 capital letters: 2 rules (TURN-AROUND-01 (rule 61), TURN-AROUND-02 (rule 62))

## 5. Force/modal: the force allows the modal (1)

- **TURN-SIGN-06 (rule 68)**: force REQUIREMENT does not allow modal MAY ONLY (allowed: MUST, MUST NOT)

## 7. Vague terms: vague terms appear in the statement (1)

- **TURN-RIGHT-02 (rule 15)**: vague term 'as far to the right as possible' is not in the statement
