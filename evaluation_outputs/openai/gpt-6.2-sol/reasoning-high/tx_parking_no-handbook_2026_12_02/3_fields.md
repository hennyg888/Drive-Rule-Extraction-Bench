# Field agreement: tx_parking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/tx_parking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | tx · parking · no-handbook |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 44 of 59 (18 covered, 26 partial), 51 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 88.2% |
| | same polarity (positive vs NOT) | 88.2% |
| | same strength (MUST > SHOULD > MAY) | 98.0% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 5 · 1 |
| force | exact | 43.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 98.0% |
| | same head term (after vocabulary mapping) | 98.0% |
| | whole actor | 92.2% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 35.7% · 10.1% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 4 |
| vocabulary | gold terms mapped | 8 of 9 (88.9%) |
| | extracted terms with no gold equivalent | 11 of 19 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-02 | covered | C38 (PRK-SEC-02) | MUST NOT | MUST | same |
| PARK-GEN-03 | covered | C37 (PRK-SEC-01) | MUST NOT | MUST | same |
| PARK-HWY-02 | covered | C22 (PRK-ROAD-01) | MUST | MUST NOT | same |
| PARK-HWY-03 | covered | C22 (PRK-ROAD-01) | MUST | MUST NOT | same |
| PARK-PAR-03 | partial (action) | C48 (PRK-MAN-03) | MUST | MUST NOT | same |
| PARK-BIKE-01 | covered | C2 (PRK-STOP-02) | MAY | MUST NOT | stronger |

## Force differences (29)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-01 | C1 (PRK-STOP-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C2 (PRK-STOP-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C4 (PRK-STOP-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C3 (PRK-STOP-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-04 | C5 (PRK-STOP-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-04 | C6 (PRK-STOP-06) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-05 | C7 (PRK-STOP-07) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C8 (PRK-STOP-08) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-07 | C9 (PRK-STOP-09) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-01 | C11 (PRK-STND-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C12 (PRK-STND-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C13 (PRK-STND-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C14 (PRK-STND-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C15 (PRK-STND-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C16 (PRK-STND-06) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C18 (PRK-PARK-01) | INSTRUCTION | REQUIREMENT |
| PARK-NP-03 | C27 (PRK-ROAD-06) | INSTRUCTION | REQUIREMENT |
| PARK-NP-04 | C28 (PRK-ROAD-07) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-01 | C22 (PRK-ROAD-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-02 | C22 (PRK-ROAD-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-03 | C22 (PRK-ROAD-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-04 | C44 (PRK-LITE-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-04 | C45 (PRK-LITE-02) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-05 | C44 (PRK-LITE-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-05 | C45 (PRK-LITE-02) | INSTRUCTION | REQUIREMENT |
| PARK-DIS-05 | C35 (PRK-ACC-03) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-03 | C48 (PRK-MAN-03) | INSTRUCTION | REQUIREMENT |
| PARK-LEAVE-03 | C52 (PRK-MAN-07) | INSTRUCTION | REQUIREMENT |
| PARK-BIKE-01 | C2 (PRK-STOP-02) | PERMISSION | REQUIREMENT |

## Actor differences (head term) (1)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PARK-BIKE-01 | C2 (PRK-STOP-02) | CYCLIST | DRIVER | no (CYCLIST vs DRIVER) |

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C37 (PRK-SEC-01) | similar device | (none) |
| PARK-NPSS-01 | C1 (PRK-STOP-01) | or the like | necessary to avoid conflict with other traffic |
| PARK-NPSS-02 | C2 (PRK-STOP-02), C4 (PRK-STOP-04) | or the like | necessary to avoid conflict with other traffic; normal and reasonable movement of sidewalk traffic; necessary to avoid conflict with other traffic |
| PARK-NPSS-03 | C3 (PRK-STOP-03) | or the like | necessary to avoid conflict with other traffic |
| PARK-NPSS-04 | C5 (PRK-STOP-05), C6 (PRK-STOP-06) | safety zone; or the like | necessary to avoid conflict with other traffic; necessary to avoid conflict with other traffic |
| PARK-NPSS-05 | C7 (PRK-STOP-07) | or the like | would obstruct traffic; necessary to avoid conflict with other traffic |
| PARK-NPSS-06 | C8 (PRK-STOP-08) | or the like | necessary to avoid conflict with other traffic |
| PARK-NPSS-08 | C10 (PRK-STOP-10) | or the like | necessary to avoid conflict with other traffic |
| PARK-HWY-02 | C22 (PRK-ROAD-01) | plenty of room | not practicable; a width of HIGHWAY beside the vehicle is unobstructed and open for other vehicles to pass; temporarily |
| PARK-PAR-03 | C47 (PRK-MAN-02), C48 (PRK-MAN-03) | will not interfere with oncoming traffic | large enough for the vehicle; slowly; near the centre of the space; safely and without interfering with other traffic |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PERSON | (no gold equivalent) |
| CYCLIST | CYCLIST |
| STOP | STOP |
| STAND | STAND |
| PARK | PARK |
| HIGHWAY | HIGHWAY |
| ROADWAY | (no gold equivalent) |
| IMPROVED SHOULDER | (no gold equivalent) |
| BUSINESS DISTRICT | (no gold equivalent) |
| RESIDENCE DISTRICT | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | (no gold equivalent) |
| OFFICIAL TRAFFIC-CONTROL DEVICE | (no gold equivalent) |
| ACCESSIBLE SPACE | DISABLED PARKING SPACE |
| ACCESS AISLE | (no gold equivalent) |
| DISABILITY PARKING CREDENTIAL | (no gold equivalent) |
| NIGHTTIME | (no gold equivalent) |
