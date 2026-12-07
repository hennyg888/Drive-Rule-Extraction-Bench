# Format check: mto_parking_no-images_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/mto_parking_no-images_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | mto · parking · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 10 · 3 |
| **Format validity** | **0 of 10 rules without a format error (0.0%)** |
| Errors | 28 (28 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 4 | 4 | **fail** |
| 4. Ids | ids and numbering | 20 | 10 | **fail** |
| 5. Force/modal | the force allows the modal | 0 | 0 | pass |
| 6. Evidence | every rule cites existing corpus ids | 4 | 4 | **fail** |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (4)

- **PARK-DIS-01 (rule 6)**: «not» → «MUST NOT»
  - fields: `WHEN parking in a designated disabled area, the DRIVER with a passenger with a disability MUST display an Accessible Parking Permit and not misuse it.`
  - statement: `WHEN parking in a designated disabled area, the DRIVER with a passenger with a disability MUST display an Accessible Parking Permit and MUST NOT misuse it.`
- **PARK-HILL-01 (rule 8)**: added «the DRIVER MUST turn front wheels towards the curb or right shoulder. WHEN parking on a hill facing»; «curb, or uphill without» → «a»; dropped «towards curb/right shoulder (downhill);»; … (4 more)
  - fields: `WHEN parking on a hill facing downhill, uphill with curb, or uphill without curb, the DRIVER MUST turn wheels towards curb/right shoulder (downhill); left towards road (uphill with curb); sharply right (uphill no curb), then set parking brake/gear.`
  - statement: `WHEN parking on a hill facing downhill, the DRIVER MUST turn front wheels towards the curb or right shoulder. WHEN parking on a hill facing uphill with a curb, the DRIVER MUST turn wheels left towards the road. WHEN parking on a hill facing uphill without a curb, the DRIVER MUST turn wheels sharply right. THEN set the parking brake and move the gear selector into park or reverse.`
- **PARK-STOP-01 (rule 9)**: «mirrors/blind» → «mirrors and blind»; added «the»; added «the»; … (3 more)
  - fields: `WHEN needing to stop by the side of the road for a short time, the DRIVER MUST check mirrors/blind spot, signal, stop parallel to curb, turn off signal, turn on hazard lights, set parking brake/gear.`
  - statement: `WHEN needing to stop by the side of the road for a short time, the DRIVER MUST check mirrors and blind spot, signal, stop parallel to the curb, turn off the signal, turn on hazard lights, and set the parking brake and move the gear selector into park or reverse.`
- **PARK-PULLOUT-01 (rule 10)**: «after» → «pulling out from»; added «the»; «mirrors/blind» → «mirrors and blind»; … (2 more)
  - fields: `WHEN after a roadside stop, the DRIVER MUST release parking brake, signal left, check mirrors/blind spot, accelerate smoothly, turn off signal.`
  - statement: `WHEN pulling out from a roadside stop, the DRIVER MUST release the parking brake, signal left, check mirrors and blind spot, accelerate smoothly to blend with traffic, and turn off the signal.`

## 4. Ids: ids and numbering (20)

- **PARK-GEN-01 (rule 1)**: id is not topic-group-number (parking-gen-01)
- group code 'gen' is not 2-5 capital letters: 5 rules (PARK-GEN-01 (rule 1), PARK-GEN-02 (rule 2), PARK-GEN-03 (rule 3), PARK-GEN-04 (rule 4), PARK-GEN-05 (rule 5))
- **PARK-GEN-02 (rule 2)**: id is not topic-group-number (parking-gen-02)
- **PARK-GEN-03 (rule 3)**: id is not topic-group-number (parking-gen-03)
- **PARK-GEN-04 (rule 4)**: id is not topic-group-number (parking-gen-04)
- **PARK-GEN-05 (rule 5)**: id is not topic-group-number (parking-gen-05)
- **PARK-DIS-01 (rule 6)**: id is not topic-group-number (parking-dis-01)
- **PARK-DIS-01 (rule 6)**: group code 'dis' is not 2-5 capital letters
- **PARK-PARALLEL-01 (rule 7)**: id is not topic-group-number (parking-parallel-01)
- **PARK-PARALLEL-01 (rule 7)**: group code 'parallel' is not 2-5 capital letters
- **PARK-HILL-01 (rule 8)**: id is not topic-group-number (parking-hill-01)
- **PARK-HILL-01 (rule 8)**: group code 'hill' is not 2-5 capital letters
- **PARK-STOP-01 (rule 9)**: id is not topic-group-number (parking-stop-01)
- **PARK-STOP-01 (rule 9)**: group code 'stop' is not 2-5 capital letters
- **PARK-PULLOUT-01 (rule 10)**: id is not topic-group-number (parking-pullout-01)
- **PARK-PULLOUT-01 (rule 10)**: group code 'pullout' is not 2-5 capital letters

## 6. Evidence: every rule cites existing corpus ids (4)

- **PARK-PARALLEL-01 (rule 7)**: cited id(s) not in the corpus: 11.30-11.36
- **PARK-HILL-01 (rule 8)**: cited id(s) not in the corpus: 11.38-11.41
- **PARK-STOP-01 (rule 9)**: cited id(s) not in the corpus: 11.44-11.48
- **PARK-PULLOUT-01 (rule 10)**: cited id(s) not in the corpus: 11.51-11.56
