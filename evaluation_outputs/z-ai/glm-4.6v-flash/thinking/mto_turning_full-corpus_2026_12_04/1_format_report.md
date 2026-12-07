# Format check: mto_turning_full-corpus_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/mto_turning_full-corpus_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | mto · turning · full-corpus |
| Prompt (schema) | formal-rules (`prompts/formal-rules/schema.json`) |
| Rules · vocabulary terms | 6 · 3 |
| **Format validity** | **3 of 6 rules without a format error (50.0%)** |
| Errors | 11 (7 in rules, 4 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 3 | 3 | **fail** |
| 4. Ids | ids and numbering | 6 | 2 | **fail** |
| 5. Force/modal | the force allows the modal | 2 | 2 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (3)

- **TURN-PROC-02 (rule 2)**: «come» → «make a right turn after coming»; «stop, wait» → «stop and waiting»; «signal the turn,» → «and»; … (1 more)
  - fields: `WHEN facing a red traffic light at an intersection (unless prohibited by a sign), the DRIVER MAY ONLY come to a complete stop, wait until the way is clear, signal the turn, yield to pedestrians, then proceed.`
  - statement: `WHEN facing a red traffic light at an intersection (unless prohibited by a sign), the DRIVER MAY ONLY make a right turn after coming to a complete stop and waiting until the way is clear, and yield to pedestrians.`
- **TURN-PROC-04 (rule 4)**: «come» → «make a left turn after coming»; «stop, wait» → «stop and waiting»; added «and»; … (1 more)
  - fields: `WHEN moving from a one-way road to another one-way road at a red light (unless prohibited), the DRIVER MAY ONLY come to a complete stop, wait until the way is clear, yield to pedestrians and traffic, then proceed.`
  - statement: `WHEN moving from a one-way road to another one-way road at a red light (unless prohibited), the DRIVER MAY ONLY make a left turn after coming to a complete stop and waiting until the way is clear, and yield to pedestrians and traffic.`
- **TURN-PROC-06 (rule 6)**: added «make a U-turn if prohibited by a sign, on a curve, near a railway crossing or hilltop, or near a bridge or tunnel blocking view; otherwise, the DRIVER MUST»; added «and»; «clear, UNLESS not prohibited by a sign, not on a curve, not near a railway crossing/hilltop/bridge/tunnel blocking view.» → «traffic is clear.»
  - fields: `WHEN intending to make a U-turn, the DRIVER MUST NOT check for no prohibitory sign, ensure visibility (at least 150 metres in both directions), signal right turn, pull over to the right, stop, signal left turn, proceed when clear, UNLESS not prohibited by a sign, not on a curve, not near a railway crossing/hilltop/bridge/tunnel blocking view.`
  - statement: `WHEN intending to make a U-turn, the DRIVER MUST NOT make a U-turn if prohibited by a sign, on a curve, near a railway crossing or hilltop, or near a bridge or tunnel blocking view; otherwise, the DRIVER MUST check for no prohibitory sign, ensure visibility (at least 150 metres in both directions), signal right turn, pull over to the right, stop, signal left turn, and proceed when traffic is clear.`

## 4. Ids: ids and numbering (6)

- **TURN-PROC-02 (rule 2)**: id is not topic-group-number (TURN-SPEC-02)
- **TURN-PROC-04 (rule 4)**: id is not topic-group-number (TURN-SPEC-04)
- group PROC is split into 3 separate runs (groups must be contiguous)
- group SPEC is split into 2 separate runs (groups must be contiguous)
- group PROC: numbers 01, 03, 05, 06 (expected 01, 02, 03, 04)
- group SPEC: numbers 02, 04 (expected 01, 02)

## 5. Force/modal: the force allows the modal (2)

- force INSTRUCTION does not allow modal MAY ONLY (allowed: MUST, MUST NOT): 2 rules (TURN-PROC-02 (rule 2), TURN-PROC-04 (rule 4))
