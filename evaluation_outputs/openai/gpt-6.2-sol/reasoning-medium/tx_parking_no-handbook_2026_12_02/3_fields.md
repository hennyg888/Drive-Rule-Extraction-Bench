# Field agreement: tx_parking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/tx_parking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | tx · parking · no-handbook |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 30 of 59 (16 covered, 14 partial), 32 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 84.4% |
| | same polarity (positive vs NOT) | 84.4% |
| | same strength (MUST > SHOULD > MAY) | 96.9% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 2 |
| force | exact | 37.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 96.9% |
| | same head term (after vocabulary mapping) | 96.9% |
| | whole actor | 87.5% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 15.0% · 4.3% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 3 |
| vocabulary | gold terms mapped | 7 of 9 (77.8%) |
| | extracted terms with no gold equivalent | 10 of 17 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-02 | covered | C32 (PARK-LEAV-01) | MUST NOT | MUST | same |
| PARK-GEN-03 | covered | C32 (PARK-LEAV-01) | MUST NOT | MUST | same |
| PARK-HWY-02 | partial (exception) | C23 (PARK-ROAD-01) | MUST | MUST NOT | same |
| PARK-HWY-03 | partial (exception) | C23 (PARK-ROAD-01) | MUST | MUST NOT | same |
| PARK-BIKE-01 | covered | C2 (PARK-STOP-02) | MAY | MUST NOT | stronger |

## Force differences (20)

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
| PARK-NP-01 | C17 (PARK-BAN-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-01 | C23 (PARK-ROAD-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-02 | C23 (PARK-ROAD-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-03 | C23 (PARK-ROAD-01) | INSTRUCTION | REQUIREMENT |
| PARK-DIS-05 | C28 (PARK-ACCS-02) | INSTRUCTION | REQUIREMENT |
| PARK-BIKE-01 | C2 (PARK-STOP-02) | PERMISSION | REQUIREMENT |

## Actor differences (head term) (1)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PARK-BIKE-01 | C2 (PARK-STOP-02) | CYCLIST | DRIVER | no (CYCLIST vs DRIVER) |

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C32 (PARK-LEAV-01) | similar device | set the parking brake effectively |
| PARK-NPSS-01 | C1 (PARK-STOP-01) | or the like | necessary to avoid conflict with other traffic |
| PARK-NPSS-02 | C2 (PARK-STOP-02), C4 (PARK-STOP-04) | or the like | necessary to avoid conflict with other traffic; normal and reasonable movement; necessary to avoid conflict with other traffic |
| PARK-NPSS-03 | C3 (PARK-STOP-03) | or the like | necessary to avoid conflict with other traffic |
| PARK-NPSS-04 | C5 (PARK-STOP-05) | safety zone; or the like | necessary to avoid conflict with other traffic |
| PARK-NPSS-05 | C6 (PARK-STOP-06) | or the like | would obstruct traffic; necessary to avoid conflict with other traffic |
| PARK-NPSS-06 | C7 (PARK-STOP-07) | or the like | necessary to avoid conflict with other traffic |
| PARK-NPSS-08 | C9 (PARK-STOP-09) | or the like | necessary to avoid conflict with other traffic |
| PARK-HWY-02 | C23 (PARK-ROAD-01) | plenty of room | not practicable; an unobstructed width beside the vehicle remains open for other vehicles to pass; temporarily |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PERSON | (no gold equivalent) |
| STOP | STOP |
| STAND | STAND |
| PARK | PARK |
| ROADWAY | (no gold equivalent) |
| HIGHWAY | HIGHWAY |
| BUSINESS DISTRICT | (no gold equivalent) |
| RESIDENCE DISTRICT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | (no gold equivalent) |
| OFFICIAL TRAFFIC CONTROL DEVICE | (no gold equivalent) |
| OFFICIAL SIGN | (no gold equivalent) |
| ACCESSIBLE SPACE | DISABLED PARKING SPACE |
| ACCESS AISLE | (no gold equivalent) |
| ACCESSIBLE CREDENTIAL | (no gold equivalent) |
| AUTHORIZED EMERGENCY VEHICLE | (no gold equivalent) |
