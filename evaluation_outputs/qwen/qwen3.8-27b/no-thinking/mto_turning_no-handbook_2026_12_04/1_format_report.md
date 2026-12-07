# Format check: mto_turning_no-handbook_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/mto_turning_no-handbook_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | mto · turning · no-handbook |
| Prompt (schema) | no-handbook-rules (`prompts/no-handbook-rules/schema.json`) |
| Rules · vocabulary terms | 17 · 8 |
| **Format validity** | **10 of 17 rules without a format error (58.8%)** |
| Errors | 9 (9 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:18:59 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 7 | 7 | **fail** |
| 4. Ids | ids and numbering | 2 | 2 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | – | – | n/a |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (7)

- **TURN-LEFT-01 (rule 3)**: «travel,» → «travel»
  - fields: `WHEN making a left turn at an INTERSECTION without a TURN LANE, the DRIVER MUST approach the INTERSECTION in the leftmost lane available for traffic moving in the direction of travel, UNLESS traffic conditions prevent safe positioning.`
  - statement: `WHEN making a left turn at an INTERSECTION without a TURN LANE, the DRIVER MUST approach the INTERSECTION in the leftmost lane available for traffic moving in the direction of travel UNLESS traffic conditions prevent safe positioning.`
- **TURN-LEFT-03 (rule 5)**: «stop,» → «stop»
  - fields: `WHEN at an INTERSECTION with a solid red TRAFFIC SIGNAL AND no sign prohibiting the turn, the DRIVER MAY ONLY make a left turn into a one-way street after coming to a complete stop, UNLESS a sign prohibits the turn.`
  - statement: `WHEN at an INTERSECTION with a solid red TRAFFIC SIGNAL AND no sign prohibiting the turn, the DRIVER MAY ONLY make a left turn into a one-way street after coming to a complete stop UNLESS a sign prohibits the turn.`
- **TURN-RIGHT-01 (rule 6)**: «travel,» → «travel»
  - fields: `WHEN making a right turn at an INTERSECTION without a TURN LANE, the DRIVER MUST approach the INTERSECTION in the rightmost lane available for traffic moving in the direction of travel, UNLESS traffic conditions prevent safe positioning.`
  - statement: `WHEN making a right turn at an INTERSECTION without a TURN LANE, the DRIVER MUST approach the INTERSECTION in the rightmost lane available for traffic moving in the direction of travel UNLESS traffic conditions prevent safe positioning.`
- **TURN-RIGHT-03 (rule 8)**: «traffic,» → «traffic»
  - fields: `WHEN at an INTERSECTION with a solid red TRAFFIC SIGNAL AND no sign prohibiting the turn, the DRIVER MAY ONLY make a right turn after coming to a complete stop and yielding to all pedestrians and other traffic, UNLESS a sign prohibits the turn.`
  - statement: `WHEN at an INTERSECTION with a solid red TRAFFIC SIGNAL AND no sign prohibiting the turn, the DRIVER MAY ONLY make a right turn after coming to a complete stop and yielding to all pedestrians and other traffic UNLESS a sign prohibits the turn.`
- **TURN-SIG-02 (rule 10)**: «turn,» → «turn»
  - fields: `WHEN the TRAFFIC SIGNAL displays a yellow arrow AND the vehicle has not yet entered the INTERSECTION, the DRIVER SHOULD NOT enter the INTERSECTION to make the turn, UNLESS it is unsafe to stop.`
  - statement: `WHEN the TRAFFIC SIGNAL displays a yellow arrow AND the vehicle has not yet entered the INTERSECTION, the DRIVER SHOULD NOT enter the INTERSECTION to make the turn UNLESS it is unsafe to stop.`
- **TURN-U-01 (rule 14)**: «U-turn,» → «U-turn»
  - fields: `WHEN on a public road AND no sign prohibits the maneuver AND the way is clear, the DRIVER MAY make a U-turn, UNLESS a sign prohibits the maneuver OR the maneuver would interfere with other traffic.`
  - statement: `WHEN on a public road AND no sign prohibits the maneuver AND the way is clear, the DRIVER MAY make a U-turn UNLESS a sign prohibits the maneuver OR the maneuver would interfere with other traffic.`
- **TURN-U-02 (rule 15)**: «U-turn,» → «U-turn»
  - fields: `WHEN within 50 metres of an INTERSECTION OR a PEDESTRIAN CROSSING, the DRIVER MUST NOT make a U-turn, UNLESS a sign explicitly permits it.`
  - statement: `WHEN within 50 metres of an INTERSECTION OR a PEDESTRIAN CROSSING, the DRIVER MUST NOT make a U-turn UNLESS a sign explicitly permits it.`

## 4. Ids: ids and numbering (2)

- group code 'U' is not 2-5 capital letters: 2 rules (TURN-U-01 (rule 14), TURN-U-02 (rule 15))
