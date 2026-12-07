# Field agreement: tx_parking_no-handbook_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/tx_parking_no-handbook_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | tx · parking · no-handbook |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 32 of 59 (7 covered, 25 partial), 34 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 91.2% |
| | same polarity (positive vs NOT) | 94.1% |
| | same strength (MUST > SHOULD > MAY) | 97.1% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 2 |
| force | exact | 38.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 5.6% · 6.2% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 27 |
| vocabulary | gold terms mapped | 7 of 9 (77.8%) |
| | extracted terms with no gold equivalent | 10 of 17 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (3)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-02 | partial (exception) | C32 (PARK-LEAVE-01) | MUST NOT | MUST | same |
| PARK-GEN-03 | covered | C32 (PARK-LEAVE-01) | MUST NOT | MUST | same |
| PARK-BRK-01 | partial (strength) | C23 (PARK-HWY-03) | MUST | SHOULD | weaker |

## Force differences (21)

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
| PARK-NPS-01 | C10 (PARK-STAND-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C11 (PARK-STAND-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C12 (PARK-STAND-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C13 (PARK-STAND-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C14 (PARK-STAND-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C15 (PARK-STAND-06) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C17 (PARK-NOPK-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-01 | C21 (PARK-HWY-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-02 | C22 (PARK-HWY-02) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-03 | C22 (PARK-HWY-02) | INSTRUCTION | REQUIREMENT |
| PARK-DIS-05 | C39 (PARK-DIS-02) | INSTRUCTION | REQUIREMENT |
| PARK-LEAVE-03 | C36 (PARK-EXIT-01) | INSTRUCTION | REQUIREMENT |
| PARK-BRK-01 | C23 (PARK-HWY-03) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C32 (PARK-LEAVE-01) | similar device | effectively |
| PARK-NPSS-01 | C1 (PARK-STOP-01) | or the like | (none) |
| PARK-NPSS-02 | C2 (PARK-STOP-02), C4 (PARK-STOP-04) | or the like | (none) |
| PARK-NPSS-03 | C3 (PARK-STOP-03) | or the like | (none) |
| PARK-NPSS-04 | C5 (PARK-STOP-05) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C6 (PARK-STOP-06) | or the like | would obstruct traffic |
| PARK-NPSS-06 | C7 (PARK-STOP-07) | or the like | (none) |
| PARK-NPSS-08 | C9 (PARK-STOP-09) | or the like | (none) |
| PARK-HWY-02 | C22 (PARK-HWY-02) | plenty of room | a clear width |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| STOP | STOP |
| STAND | STAND |
| PARK | PARK |
| ROADWAY | (no gold equivalent) |
| HIGHWAY | HIGHWAY |
| SIDEWALK | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | (no gold equivalent) |
| OFFICIAL TRAFFIC-CONTROL DEVICE | (no gold equivalent) |
| BUSINESS OR RESIDENCE DISTRICT | (no gold equivalent) |
| UNATTENDED | (no gold equivalent) |
| DISABLED PARKING SPACE | DISABLED PARKING SPACE |
| ACCESS AISLE | (no gold equivalent) |
| DISABLED PARKING IDENTIFICATION | (no gold equivalent) |
| AUTHORIZED EMERGENCY VEHICLE | (no gold equivalent) |
