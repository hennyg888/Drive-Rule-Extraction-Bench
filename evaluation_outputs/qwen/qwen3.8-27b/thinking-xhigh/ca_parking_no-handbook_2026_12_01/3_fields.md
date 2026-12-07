# Field agreement: ca_parking_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_parking_no-handbook_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · parking · no-handbook |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 12 of 64 (6 covered, 6 partial), 14 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 71.4% |
| | same polarity (positive vs NOT) | 78.6% |
| | same strength (MUST > SHOULD > MAY) | 78.6% |
| | stronger · weaker · not a valid modal | 0 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 2 |
| force | exact | 35.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | n/a · 0.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 6 (50.0%) |
| | extracted terms with no gold equivalent | 12 of 15 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-CURB-03 | covered | C17 (PARK-MARK-02) | MUST | MAY ONLY | weaker |
| PARK-CURB-03 | covered | C23 (PARK-MARK-08) | MUST | MUST NOT | same |
| PARK-CURB-06 | partial (exception) | C19 (PARK-MARK-04) | MUST NOT | MAY ONLY | weaker |
| PARK-CURB-06 | partial (exception) | C24 (PARK-MARK-09) | MUST NOT | MAY ONLY | weaker |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-HILL-01 | C30 (PARK-HILL-01) | INSTRUCTION | REQUIREMENT |
| PARK-HILL-03 | C31 (PARK-HILL-02) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-03 | C17 (PARK-MARK-02) | INSTRUCTION | PERMISSION |
| PARK-CURB-03 | C23 (PARK-MARK-08) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-05 | C16 (PARK-MARK-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C19 (PARK-MARK-04) | INSTRUCTION | PERMISSION |
| PARK-CURB-06 | C24 (PARK-MARK-09) | INSTRUCTION | PERMISSION |
| PARK-CURB-07 | C16 (PARK-MARK-01) | INSTRUCTION | REQUIREMENT |
| PARK-NOSTP-03 | C9 (PARK-DIST-05) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (0)

None.

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| VEHICLE | (no gold equivalent) |
| HIGHWAY | (no gold equivalent) |
| PARKED VEHICLE | (no gold equivalent) |
| STOP | (no gold equivalent) |
| STAND | (no gold equivalent) |
| LAWFUL PARKING PLACE | (no gold equivalent) |
| BUSINESS DISTRICT | (no gold equivalent) |
| SIDEWALK | (no gold equivalent) |
| CURB | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| FIRE HYDRANT | (no gold equivalent) |
| RAILROAD CROSSING | (no gold equivalent) |
| ALLEY | (no gold equivalent) |
