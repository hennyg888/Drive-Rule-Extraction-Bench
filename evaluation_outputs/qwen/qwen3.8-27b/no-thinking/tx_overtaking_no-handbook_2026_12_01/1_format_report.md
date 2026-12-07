# Format check: tx_overtaking_no-handbook_2026_12_01

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/tx_overtaking_no-handbook_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | tx · overtaking · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 13 · 6 |
| **Format validity** | **11 of 13 rules without a format error (84.6%)** |
| Errors | 2 (2 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:59 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 2 | 2 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (2)

- **OVRT-GEN-01 (rule 1)**: «side,» → «side»
  - fields: `WHEN on a two-lane highway designated for one-way traffic OR on a multi-lane highway where all lanes are for one-way traffic, the DRIVER MUST NOT pass another vehicle on the right side, UNLESS the PASSED VEHICLE is making a turn to the right AND the DRIVER passes with due care.`
  - statement: `WHEN on a two-lane highway designated for one-way traffic OR on a multi-lane highway where all lanes are for one-way traffic, the DRIVER MUST NOT pass another vehicle on the right side UNLESS the PASSED VEHICLE is making a turn to the right AND the DRIVER passes with due care.`
- **OVRT-MARK-01 (rule 9)**: «lane,» → «lane»
  - fields: `WHEN there is a SOLID LINE (double yellow) separating opposing traffic, the PASSER MUST NOT pass another vehicle by entering the opposing lane, UNLESS passing a vehicle operating at a speed less than half the speed limit AND it is safe to do so.`
  - statement: `WHEN there is a SOLID LINE (double yellow) separating opposing traffic, the PASSER MUST NOT pass another vehicle by entering the opposing lane UNLESS passing a vehicle operating at a speed less than half the speed limit AND it is safe to do so.`
