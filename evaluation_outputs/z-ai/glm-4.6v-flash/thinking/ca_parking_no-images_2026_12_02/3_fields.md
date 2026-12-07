# Field agreement: ca_parking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/ca_parking_no-images_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 21 of 64 (13 covered, 8 partial), 21 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 81.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 81.0% |
| | stronger · weaker · not a valid modal | 0 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 4 |
| force | exact | 66.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 95.2% |
| evidence | block precision · recall · Jaccard | 100.0% · 50.2% · 50.2% |
| | section precision · recall · Jaccard | 100.0% · 97.6% · 97.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 6 (33.3%) |
| | extracted terms with no gold equivalent | 6 of 8 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-CURB-01 | partial (strength) | C14 (PARK-CURB-01) | MUST | MAY | weaker |
| PARK-CURB-02 | partial (strength) | C15 (PARK-CURB-02) | MUST | MAY | weaker |
| PARK-CURB-03 | partial (strength) | C16 (PARK-CURB-03) | MUST | MAY | weaker |
| PARK-CURB-04 | partial (strength) | C16 (PARK-CURB-03) | MUST | MAY | weaker |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-CURB-01 | C14 (PARK-CURB-01) | INSTRUCTION | PERMISSION |
| PARK-CURB-02 | C15 (PARK-CURB-02) | INSTRUCTION | PERMISSION |
| PARK-CURB-03 | C16 (PARK-CURB-03) | INSTRUCTION | PERMISSION |
| PARK-CURB-04 | C16 (PARK-CURB-03) | REQUIREMENT | PERMISSION |
| PARK-CURB-05 | C17 (PARK-CURB-04) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C18 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C17 (PARK-CURB-04) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-CURB-01 | C14 (PARK-CURB-01) | only long enough to pick up or drop off passengers | (none) |
| PARK-CURB-02 | C15 (PARK-CURB-02) | a limited time | (none) |
| PARK-CURB-04 | C16 (PARK-CURB-03) | usually | (none) |
| PARK-PROH-13 | C13 (PARK-ILLEGAL-13) | emergency; specifically permitted | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| NO PARKING SIGN | (no gold equivalent) |
| WHITE CURB | (no gold equivalent) |
| GREEN CURB | (no gold equivalent) |
| YELLOW CURB | (no gold equivalent) |
| RED CURB | (no gold equivalent) |
| BLUE CURB | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
