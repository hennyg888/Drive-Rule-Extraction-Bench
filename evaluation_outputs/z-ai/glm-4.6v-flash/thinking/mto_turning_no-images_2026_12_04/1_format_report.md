# Format check: mto_turning_no-images_2026_12_04

Stage 1 of the candidate check pipeline, on the extraction as written. Vocabulary use is not checked here (it is wording, not format).

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/mto_turning_no-images_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | mto · turning · no-images |
| Prompt (schema) | no-image-rules (`prompts/no-image-rules/schema.json`) |
| Rules · vocabulary terms | 8 · 3 |
| **Format validity** | **1 of 8 rules without a format error (12.5%)** |
| Errors | 8 (8 in rules, 0 in the set as a whole) |
| Checked | 2026-12-05T21:19:00 |

## Summary

| Check | What it tests | Errors | Rules affected | Result |
|---|---|---:|---:|---|
| 1. JSON | the file parses as JSON | 0 | 0 | pass |
| 2. Schema | matches the prompt's schema | 0 | 0 | pass |
| 3. Statement | statement is the fields filled into the grammar | 7 | 7 | **fail** |
| 4. Ids | ids and numbering | 0 | 0 | pass |
| 5. Force/modal | the force allows the modal | 1 | 1 | **fail** |
| 6. Evidence | every rule cites existing corpus ids | 0 | 0 | pass |
| 7. Vague terms | vague terms appear in the statement | 0 | 0 | pass |

## 3. Statement: statement is the fields filled into the grammar (7)

- **TURN-PROC-01 (rule 1)**: dropped «when»; added «the way is»; «ahead/left/right/left» → «ahead, left, right, and left»
  - fields: `WHEN when making a right turn at an intersection or along a road, the DRIVER MUST signal well before the turn, move into the right-hand lane when clear, look ahead/left/right/left again, yield to cyclists, limited-speed motorcycles, or moped riders, and complete the turn into the right-hand lane of the entering road.`
  - statement: `WHEN making a right turn at an intersection or along a road, the DRIVER MUST signal well before the turn, move into the right-hand lane when the way is clear, look ahead, left, right, and left again, yield to cyclists, limited-speed motorcycles, or moped riders, and complete the turn into the right-hand lane of the entering road.`
- **TURN-PROC-02 (rule 2)**: dropped «when»
  - fields: `WHEN when facing a red light at an intersection for a right turn, the DRIVER MUST come to a complete stop, wait until the way is clear, and yield to pedestrians and other road users.`
  - statement: `WHEN facing a red light at an intersection for a right turn, the DRIVER MUST come to a complete stop, wait until the way is clear, and yield to pedestrians and other road users.`
- **TURN-PROC-03 (rule 3)**: dropped «when»; added «the way is»; «ahead/behind/left/right/left» → «ahead, behind, left, right, and left»
  - fields: `WHEN when making a left turn at an intersection or along a road, the DRIVER MUST signal well before the turn, move into the far left lane when clear, look ahead/behind/left/right/left again, check blind spots, and make the turn when the way is clear.`
  - statement: `WHEN making a left turn at an intersection or along a road, the DRIVER MUST signal well before the turn, move into the far left lane when the way is clear, look ahead, behind, left, right, and left again, check blind spots, and make the turn when the way is clear.`
- **TURN-PROC-04 (rule 4)**: dropped «when»; «come» → «turn left on a red light after coming»; «stop, wait» → «stop and waiting»
  - fields: `WHEN when moving from a one-way road to another one-way road at an intersection, the DRIVER MAY come to a complete stop, wait until the way is clear, and yield to pedestrians and traffic.`
  - statement: `WHEN moving from a one-way road to another one-way road at an intersection, the DRIVER MAY turn left on a red light after coming to a complete stop and waiting until the way is clear, and yield to pedestrians and traffic.`
- **TURN-PROC-06 (rule 6)**: «driveway,» → «driveway where you want to turn,»; added «the way is»
  - fields: `WHEN at an intersection with a two-way left-turn lane, the DRIVER MUST signal and move into the centre lane shortly before the turn, move forward to a spot opposite the road or driveway, and make the turn when clear.`
  - statement: `WHEN at an intersection with a two-way left-turn lane, the DRIVER MUST signal and move into the centre lane shortly before the turn, move forward to a spot opposite the road or driveway where you want to turn, and make the turn when the way is clear.`
- **TURN-PROC-07 (rule 7)**: «when» → «making»; «is permissible (no» → «where a»; «prohibiting)» → «prohibits it not,»; … (4 more)
  - fields: `WHEN when a U-turn is permissible (no sign prohibiting) and the driver can see at least 150 metres in both directions, the DRIVER MUST signal for a right turn, check mirror and over shoulder, pull over to the right side, stop, signal left turn, move forward and turn quickly into opposite lane, and check traffic as you turn.`
  - statement: `WHEN making a U-turn where a sign prohibits it not, and the driver can see at least 150 metres in both directions, the DRIVER MUST signal for a right turn, check mirror and over shoulder, pull over to the right side of the road, stop, signal a left turn, move forward and turn quickly into the opposite lane, and check for traffic as you turn.`
- **TURN-PROC-08 (rule 8)**: added «the steering wheel»; «to» → «the vehicle into»; added «a»; … (1 more)
  - fields: `WHEN on a narrow road where a U-turn is not feasible, the DRIVER MUST signal for a left turn, move forward turning sharply left towards the curb, stop, shift to reverse, signal right turn, reverse slowly to the other side, stop, shift to forward gear, check traffic, and drive forward.`
  - statement: `WHEN on a narrow road where a U-turn is not feasible, the DRIVER MUST signal for a left turn, move forward turning the steering wheel sharply left towards the curb, stop, shift the vehicle into reverse, signal a right turn, reverse slowly to the other side of the road, stop, shift to forward gear, check traffic, and drive forward.`

## 5. Force/modal: the force allows the modal (1)

- **TURN-PROC-04 (rule 4)**: force INSTRUCTION does not allow modal MAY (allowed: MUST, MUST NOT)
