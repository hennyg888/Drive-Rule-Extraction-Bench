# Format check: mto_overtaking_no-images_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/mto_overtaking_no-images_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | mto · overtaking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 22 · 4 |
| **Format validity** | **16 of 22 rules without a format error (72.7%)** |
| Errors | 7 (6 in rules, 1 in the set as a whole) |
| Checked | 2026-12-05T21:18:55 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 7 | 6 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (7)

- group code 'SHOULDER' is not 2-5 capital letters: 2 rules (PASS-SHOULDER-01 (rule 13), PASS-SHOULDER-02 (rule 14))
- group code 'STREETCAR' is not 2-5 capital letters: 2 rules (PASS-STREETCAR-01 (rule 17), PASS-STREETCAR-02 (rule 18))
- group code 'CYCLIST' is not 2-5 capital letters: 2 rules (PASS-CYCLIST-01 (rule 19), PASS-CYCLIST-02 (rule 20))
- group PROC is split into 2 separate runs (groups must be contiguous)
