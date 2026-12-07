# Format check: mto_overtaking_full-corpus_2026_11_29

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/mto_overtaking_full-corpus_2026_11_29.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 23 · 5 |
| **Format validity** | **16 of 23 rules without a format error (69.6%)** |
| Errors | 7 (7 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:54 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 7 | 7 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (7)

- group code 'CYCLIST' is not 2-5 capital letters: 3 rules (PASS-CYCLIST-01 (rule 10), PASS-CYCLIST-02 (rule 11), PASS-CYCLIST-03 (rule 12))
- group code 'SHOULDER' is not 2-5 capital letters: 2 rules (PASS-SHOULDER-01 (rule 19), PASS-SHOULDER-02 (rule 20))
- group code 'STREETCAR' is not 2-5 capital letters: 2 rules (PASS-STREETCAR-01 (rule 22), PASS-STREETCAR-02 (rule 23))
