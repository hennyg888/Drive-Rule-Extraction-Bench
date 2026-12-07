# Format check: ca_overtaking_full-corpus_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/ca_overtaking_full-corpus_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 24 · 6 |
| **Format validity** | **23 of 24 rules without a format error (95.8%)** |
| Errors | 2 (1 in rules, 1 in the set as a whole) |
| Checked | 2026-12-05T21:18:55 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 1 | 0 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 1 | 1 | **fail** |

## 4. Ids: ids and numbering (1)

- group GEN is split into 3 separate runs (groups must be contiguous)

## 7. Vague terms: vague terms appear in the statement (1)

- **PASS-MARK-01 (rule 1)**: vague term 'Only pass when it is safe' is not in the statement
