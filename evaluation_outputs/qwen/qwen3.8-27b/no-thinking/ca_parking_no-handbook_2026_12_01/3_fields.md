# Field agreement: ca_parking_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/ca_parking_no-handbook_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | ca · parking · no-handbook |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 11 of 64 (3 covered, 8 partial), 12 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 75.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 75.0% |
| | stronger · weaker · not a valid modal | 0 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 2 |
| force | exact | 50.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 6 (50.0%) |
| | extracted terms with no gold equivalent | 6 of 9 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (3)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-CURB-01 | covered | C12 (PARK-MARK-03) | MUST | MAY ONLY | weaker |
| PARK-CURB-02 | partial (strength) | C13 (PARK-MARK-04) | MUST | MAY | weaker |
| PARK-CURB-03 | partial (condition) | C11 (PARK-MARK-02) | MUST | MAY ONLY | weaker |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-HILL-03 | C18 (PARK-HILL-02) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-01 | C12 (PARK-MARK-03) | INSTRUCTION | PERMISSION |
| PARK-CURB-02 | C13 (PARK-MARK-04) | INSTRUCTION | PERMISSION |
| PARK-CURB-03 | C11 (PARK-MARK-02) | INSTRUCTION | PERMISSION |
| PARK-CURB-05 | C10 (PARK-MARK-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C10 (PARK-MARK-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (2)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-CURB-01 | C12 (PARK-MARK-03) | only long enough to pick up or drop off passengers | (none) |
| PARK-CURB-02 | C13 (PARK-MARK-04) | a limited time | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PARKING | (no gold equivalent) |
| STOPPING | (no gold equivalent) |
| STANDING | (no gold equivalent) |
| DRIVER | DRIVER |
| VEHICLE | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| INTERSECTION | INTERSECTION |
| BUS STOP | (no gold equivalent) |
| FIRE HYDRANT | (no gold equivalent) |
