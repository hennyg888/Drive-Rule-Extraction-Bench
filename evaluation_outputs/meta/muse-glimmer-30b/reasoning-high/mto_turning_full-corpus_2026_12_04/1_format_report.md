# Format check: mto_turning_full-corpus_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/mto_turning_full-corpus_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | mto · turning · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 16 · 1 |
| **Format validity** | **12 of 16 rules without a format error (75.0%)** |
| Errors | 8 (8 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:54 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 0 | 0 | pass |
| 4. Ids | ids and numbering | 8 | 4 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 4. Ids: ids and numbering (8)

- **TURN-U-01 (rule 13)**: id is not topic-group-number (TURN-U_TURN-01)
- group code 'U_TURN' is not 2-5 capital letters: 4 rules (TURN-U-01 (rule 13), TURN-U-02 (rule 14), TURN-U-03 (rule 15), TURN-U-04 (rule 16))
- **TURN-U-02 (rule 14)**: id is not topic-group-number (TURN-U_TURN-02)
- **TURN-U-03 (rule 15)**: id is not topic-group-number (TURN-U_TURN-03)
- **TURN-U-04 (rule 16)**: id is not topic-group-number (TURN-U_TURN-04)
