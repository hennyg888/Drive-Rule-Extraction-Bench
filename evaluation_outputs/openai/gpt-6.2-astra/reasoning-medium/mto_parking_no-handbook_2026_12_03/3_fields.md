# Field agreement: mto_parking_no-handbook_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/mto_parking_no-handbook_2026_12_03.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | mto · parking · no-handbook |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 30 of 90 (20 covered, 10 partial), 34 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 88.2% |
| | same polarity (positive vs NOT) | 88.2% |
| | same strength (MUST > SHOULD > MAY) | 97.1% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 2 |
| force | exact | 91.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 94.1% |
| | whole actor | 94.1% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 29.2% · 42.9% |
| penalty | gold penalties kept | 0 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 11 (45.5%) |
| | extracted terms with no gold equivalent | 3 of 8 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-SIGN-01 | partial (strength) | C4 (PARK-SIGN-04) | MAY | MUST NOT | stronger |
| PARK-DOOR-03 | covered | C37 (PARK-LEAVE-05) | MUST | MUST NOT | same |
| PARK-PAR-02 | covered | C24 (PARK-POS-04) | MUST | MUST NOT | same |
| PARK-PAR-07 | partial (action) | C27 (PARK-MAN-02) | MUST NOT | MUST | same |

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-SIGN-01 | C4 (PARK-SIGN-04) | PERMISSION | REQUIREMENT |
| PARK-DOOR-03 | C37 (PARK-LEAVE-05) | INSTRUCTION | REQUIREMENT |
| PARK-OUT-01 | C29 (PARK-MAN-04) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (2)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PARK-DOOR-01 | C36 (PARK-LEAVE-04) | DRIVER | OCCUPANT | yes (DRIVER) |
| PARK-DOOR-03 | C37 (PARK-LEAVE-05) | DRIVER | OCCUPANT | yes (DRIVER) |

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-03 | C19 (PARK-LOC-11) | on a curve; on a hill | restricted view |
| PARK-DOOR-01 | C36 (PARK-LEAVE-04) | endanger any other person or vehicle; interfere with traffic | due precautions |
| PARK-DOOR-03 | C37 (PARK-LEAVE-05) | next to traffic | longer than necessary |
| PARK-PAR-07 | C27 (PARK-MAN-02) | the way is clear | slowly |
| PARK-SEC-01 | C33 (PARK-LEAVE-01), C34 (PARK-LEAVE-02) | properly | (none) |
| PARK-OUT-01 | C29 (PARK-MAN-04) | when it is safe | safely; may affect another vehicle |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PARK-DOOR-01 | C36 (PARK-LEAVE-04) | Three demerit points (improper opening of a vehicle door). |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| OCCUPANT | (no gold equivalent) |
| PARK | PARK |
| STAND | STAND |
| STOP | (no gold equivalent) |
| ROADWAY | TRAVELLED PART OF THE ROAD |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
