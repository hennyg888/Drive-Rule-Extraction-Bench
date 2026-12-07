# Field agreement: tx_parking_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/tx_parking_no-handbook_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | tx · parking · no-handbook |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 4 of 59 (1 covered, 3 partial), 4 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 100.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 0 |
| force | exact | 25.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 9 (11.1%) |
| | extracted terms with no gold equivalent | 8 of 9 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (0)

None.

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-02 | C2 (PARK-NO_PARKING_ZONES-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C3 (PARK-NO_PARKING_ZONES-03) | INSTRUCTION | REQUIREMENT |
| PARK-HILL-03 | C8 (PARK-PAVEMENT_AND_ROAD_CONDITIONS-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (2)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-NPSS-02 | C2 (PARK-NO_PARKING_ZONES-02) | or the like | (none) |
| PARK-NPSS-03 | C3 (PARK-NO_PARKING_ZONES-03) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| FIRE HYDRANT | (no gold equivalent) |
| PEDESTRIAN CROSSWALK | CROSSWALK |
| INTERSECTION | (no gold equivalent) |
| FIRE STATION ENTRANCE | (no gold equivalent) |
| BUS STOP | (no gold equivalent) |
| SCHOOL BUILDING | (no gold equivalent) |
| EMERGENCY VEHICLE | (no gold equivalent) |
| SLOPE | (no gold equivalent) |
| HIGHWAY SHOULDER | (no gold equivalent) |
