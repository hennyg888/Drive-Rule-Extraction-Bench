# Field agreement: tx_parking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/tx_parking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | tx · parking · no-handbook |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 34 of 59 (27 covered, 7 partial), 39 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 87.2% |
| | same polarity (positive vs NOT) | 87.2% |
| | same strength (MUST > SHOULD > MAY) | 97.4% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 5 · 0 |
| force | exact | 41.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 97.4% |
| | same head term (after vocabulary mapping) | 97.4% |
| | whole actor | 89.7% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 15.0% · 20.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 6 of 9 (66.7%) |
| | extracted terms with no gold equivalent | 8 of 14 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-02 | covered | C33 (PARK-EXIT-01) | MUST NOT | MUST | same |
| PARK-GEN-03 | covered | C33 (PARK-EXIT-01) | MUST NOT | MUST | same |
| PARK-HWY-02 | covered | C21 (PARK-ROAD-01) | MUST | MUST NOT | same |
| PARK-HWY-03 | covered | C21 (PARK-ROAD-01) | MUST | MUST NOT | same |
| PARK-BIKE-01 | covered | C2 (PARK-STOP-02) | MAY | MUST NOT | stronger |

## Force differences (23)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-01 | C1 (PARK-STOP-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C2 (PARK-STOP-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C4 (PARK-STOP-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C3 (PARK-STOP-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-04 | C5 (PARK-STOP-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-05 | C6 (PARK-STOP-06) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C7 (PARK-STOP-07) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-07 | C8 (PARK-STOP-08) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-01 | C10 (PARK-STND-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C11 (PARK-STND-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C12 (PARK-STND-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C13 (PARK-STND-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C14 (PARK-STND-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C15 (PARK-STND-06) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C17 (PARK-LOC-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-01 | C21 (PARK-ROAD-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-02 | C21 (PARK-ROAD-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-03 | C21 (PARK-ROAD-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-04 | C22 (PARK-ROAD-02) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-05 | C22 (PARK-ROAD-02) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-05 | C23 (PARK-ROAD-03) | INSTRUCTION | REQUIREMENT |
| PARK-DIS-05 | C31 (PARK-ACC-02) | INSTRUCTION | REQUIREMENT |
| PARK-BIKE-01 | C2 (PARK-STOP-02) | PERMISSION | REQUIREMENT |

## Actor differences (head term) (1)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PARK-BIKE-01 | C2 (PARK-STOP-02) | CYCLIST | DRIVER | no (CYCLIST vs DRIVER) |

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C33 (PARK-EXIT-01) | similar device | effectively |
| PARK-NPSS-01 | C1 (PARK-STOP-01) | or the like | (none) |
| PARK-NPSS-02 | C2 (PARK-STOP-02), C4 (PARK-STOP-04) | or the like | normal and reasonable movement |
| PARK-NPSS-03 | C3 (PARK-STOP-03) | or the like | (none) |
| PARK-NPSS-04 | C5 (PARK-STOP-05) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C6 (PARK-STOP-06) | or the like | would obstruct traffic |
| PARK-NPSS-06 | C7 (PARK-STOP-07) | or the like | (none) |
| PARK-NPSS-08 | C9 (PARK-STOP-09) | or the like | (none) |
| PARK-HWY-02 | C21 (PARK-ROAD-01) | plenty of room | not practicable; unobstructed width beside it for other vehicles to pass |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| STOP | STOP |
| STAND | STAND |
| PARK | PARK |
| TRAFFIC EXCEPTION | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| HIGHWAY | HIGHWAY |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | (no gold equivalent) |
| BUSINESS DISTRICT | (no gold equivalent) |
| RESIDENCE DISTRICT | (no gold equivalent) |
| ACCESSIBLE PARKING CREDENTIAL | (no gold equivalent) |
| SECURE REMOTE STARTER | (no gold equivalent) |
