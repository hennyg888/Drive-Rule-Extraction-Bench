# Field agreement: mto_parking_no-handbook_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/mto_parking_no-handbook_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | mto · parking · no-handbook |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 35 of 90 (25 covered, 10 partial), 37 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 86.5% |
| | same polarity (positive vs NOT) | 86.5% |
| | same strength (MUST > SHOULD > MAY) | 97.3% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 3 |
| force | exact | 89.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 94.6% |
| | same head term (after vocabulary mapping) | 94.6% |
| | whole actor | 94.6% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 16.7% · 15.6% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 6 of 11 (54.5%) |
| | extracted terms with no gold equivalent | 6 of 12 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-04 | partial (condition) | C40 (PARK-EXIT-02) | MUST | MUST NOT | same |
| PARK-LOC-13 | partial (condition) | C6 (PARK-ROAD-06) | MUST NOT | MUST | same |
| PARK-SIGN-01 | covered | C23 (PARK-SIGN-07) | MAY | MUST NOT | stronger |
| PARK-DOOR-03 | covered | C43 (PARK-EXIT-05) | MUST | MUST NOT | same |
| PARK-PAR-07 | partial (action) | C35 (PARK-MOVE-02) | MUST NOT | MUST | same |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-LOC-01 | C1 (PARK-ROAD-01) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-11 | C3 (PARK-ROAD-03) | INSTRUCTION | REQUIREMENT |
| PARK-SIGN-01 | C23 (PARK-SIGN-07) | PERMISSION | REQUIREMENT |
| PARK-DOOR-03 | C43 (PARK-EXIT-05) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (2)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PARK-DOOR-01 | C42 (PARK-EXIT-04) | DRIVER | PERSON OPENING A DOOR | no (DRIVER vs PERSON OPENING) |
| PARK-DOOR-03 | C43 (PARK-EXIT-05) | DRIVER | PERSON OPENING A DOOR | no (DRIVER vs PERSON OPENING) |

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-02 | C4 (PARK-ROAD-04) | for some reason | a usable shoulder |
| PARK-LOC-03 | C7 (PARK-LOC-01) | on a curve; on a hill | a clear view |
| PARK-LOC-11 | C3 (PARK-ROAD-03) | get in the way of | would interfere with the movement of traffic; would interfere with the clearing of snow |
| PARK-LOC-13 | C6 (PARK-ROAD-06) | has trouble | an emergency; as far as possible |
| PARK-DOOR-01 | C42 (PARK-EXIT-04) | endanger any other person or vehicle; interfere with traffic | due precautions |
| PARK-DOOR-03 | C43 (PARK-EXIT-05) | next to traffic | longer than necessary |
| PARK-PAR-07 | C35 (PARK-MOVE-02) | the way is clear | slowly |
| PARK-SEC-01 | C39 (PARK-EXIT-01) | properly | (none) |
| PARK-RS-01 | C34 (PARK-MOVE-01) | the way is clear | (none) |
| PARK-COND-03 | C6 (PARK-ROAD-06) | first sign of vehicle trouble | an emergency; as far as possible |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | TRAVELLED PART OF THE ROAD |
| PARK | PARK |
| STAND | STAND |
| STOP | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| FREEWAY | (no gold equivalent) |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| PERSON OPENING A DOOR | (no gold equivalent) |
