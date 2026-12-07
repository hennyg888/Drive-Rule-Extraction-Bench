# Format check: ca_turning_full-corpus_2026_12_02

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/ca_turning_full-corpus_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | ca · turning · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 37 · 16 |
| **Format validity** | **30 of 37 rules without a format error (81.1%)** |
| Errors | 17 (17 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:54 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 3 | 3 | **fail** |
| 4. Ids | ids and numbering | 14 | 7 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (3)

- **TURN-U-03 (rule 31)**: «U-turn,» → «U-turn»
  - fields: `WHEN making U-TURN in RESIDENTIAL DISTRICT, the DRIVER MAY make a U-turn, UNLESS vehicles are approaching within 200 feet.`
  - statement: `WHEN making U-TURN in RESIDENTIAL DISTRICT, the DRIVER MAY make a U-turn UNLESS vehicles are approaching within 200 feet.`
- **TURN-U-04 (rule 32)**: «U-turn,» → «U-turn»
  - fields: `WHEN making U-TURN at an intersection on a green traffic light or green arrow, the DRIVER MAY make a U-turn, UNLESS NO U-TURN sign is posted.`
  - statement: `WHEN making U-TURN at an intersection on a green traffic light or green arrow, the DRIVER MAY make a U-turn UNLESS NO U-TURN sign is posted.`
- **TURN-U-07 (rule 35)**: «U-turn,» → «U-turn»
  - fields: `WHEN making U-TURN in BUSINESS DISTRICT, the DRIVER MUST NOT make a U-turn, UNLESS at an intersection or on DIVIDED HIGHWAY where an opening is provided.`
  - statement: `WHEN making U-TURN in BUSINESS DISTRICT, the DRIVER MUST NOT make a U-turn UNLESS at an intersection or on DIVIDED HIGHWAY where an opening is provided.`

## 4. Ids: ids and numbering (14)

- **TURN-U-01 (rule 29)**: id is not topic-group-number (TURN-U_TURN-01)
- group code 'U_TURN' is not 2-5 capital letters: 7 rules (TURN-U-01 (rule 29), TURN-U-02 (rule 30), TURN-U-03 (rule 31), TURN-U-04 (rule 32), TURN-U-05 (rule 33), TURN-U-06 (rule 34), TURN-U-07 (rule 35))
- **TURN-U-02 (rule 30)**: id is not topic-group-number (TURN-U_TURN-02)
- **TURN-U-03 (rule 31)**: id is not topic-group-number (TURN-U_TURN-03)
- **TURN-U-04 (rule 32)**: id is not topic-group-number (TURN-U_TURN-04)
- **TURN-U-05 (rule 33)**: id is not topic-group-number (TURN-U_TURN-05)
- **TURN-U-06 (rule 34)**: id is not topic-group-number (TURN-U_TURN-06)
- **TURN-U-07 (rule 35)**: id is not topic-group-number (TURN-U_TURN-07)
