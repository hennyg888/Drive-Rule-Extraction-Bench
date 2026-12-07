# Field agreement: ca_parking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/ca_parking_no-handbook_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | ca · parking · no-handbook |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 16 of 64 (5 covered, 11 partial), 19 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 84.2% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 84.2% |
| | stronger · weaker · not a valid modal | 0 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 3 |
| force | exact | 63.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 12 |
| vocabulary | gold terms mapped | 1 of 6 (16.7%) |
| | extracted terms with no gold equivalent | 6 of 7 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (3)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-CURB-01 | partial (condition) | C12 (PARK-CURB-02) | MUST | MAY ONLY | weaker |
| PARK-CURB-02 | partial (strength) | C14 (PARK-CURB-04) | MUST | MAY | weaker |
| PARK-CURB-03 | partial (condition) | C13 (PARK-CURB-03) | MUST | MAY ONLY | weaker |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-CURB-01 | C12 (PARK-CURB-02) | INSTRUCTION | PERMISSION |
| PARK-CURB-02 | C14 (PARK-CURB-04) | INSTRUCTION | PERMISSION |
| PARK-CURB-03 | C13 (PARK-CURB-03) | INSTRUCTION | PERMISSION |
| PARK-CURB-05 | C11 (PARK-CURB-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C15 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C11 (PARK-CURB-01) | INSTRUCTION | REQUIREMENT |
| PARK-NOSTP-02 | C9 (PARK-LOC-07) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-HILL-04 | C17 (PARK-HILL-02) | a few inches | (none) |
| PARK-CURB-01 | C12 (PARK-CURB-02) | only long enough to pick up or drop off passengers | (none) |
| PARK-CURB-02 | C14 (PARK-CURB-04) | a limited time | (none) |
| PARK-NOSTP-02 | C9 (PARK-LOC-07) | enough room | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| STOP | (no gold equivalent) |
| STAND | (no gold equivalent) |
| PARK | (no gold equivalent) |
| FIRE HYDRANT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SIDEWALK | (no gold equivalent) |
| CURB | (no gold equivalent) |
