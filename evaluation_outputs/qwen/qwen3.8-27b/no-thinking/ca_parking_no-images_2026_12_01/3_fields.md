# Field agreement: ca_parking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/ca_parking_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 27 of 64 (22 covered, 5 partial), 28 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 85.7% |
| | same polarity (positive vs NOT) | 92.9% |
| | same strength (MUST > SHOULD > MAY) | 92.9% |
| | stronger · weaker · not a valid modal | 1 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 2 |
| force | exact | 78.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 96.4% |
| evidence | block precision · recall · Jaccard | 100.0% · 56.0% · 56.0% |
| | section precision · recall · Jaccard | 100.0% · 98.2% · 98.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 20.0% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 6 (16.7%) |
| | extracted terms with no gold equivalent | 5 of 6 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-HILL-06 | partial (strength) | C23 (PKNG-HILL-04) | SHOULD | MUST | stronger |
| PARK-CURB-01 | covered | C1 (PKNG-CURB-01) | MUST | MUST NOT | same |
| PARK-CURB-02 | partial (strength) | C2 (PKNG-CURB-02) | MUST | MAY | weaker |
| PARK-CURB-04 | covered | C3 (PKNG-CURB-03) | MUST | MUST NOT | same |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-HILL-06 | C23 (PKNG-HILL-04) | ADVICE | INSTRUCTION |
| PARK-CURB-01 | C1 (PKNG-CURB-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-02 | C2 (PKNG-CURB-02) | INSTRUCTION | PERMISSION |
| PARK-CURB-05 | C4 (PKNG-CURB-04) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C5 (PKNG-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C4 (PKNG-CURB-04) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-HILL-04 | C23 (PKNG-HILL-04) | a few inches | (none) |
| PARK-CURB-01 | C1 (PKNG-CURB-01) | only long enough to pick up or drop off passengers | (none) |
| PARK-CURB-04 | C3 (PKNG-CURB-03) | usually | (none) |
| PARK-PROH-13 | C18 (PKNG-LOC-13) | emergency; specifically permitted | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PARK | (no gold equivalent) |
| STOP | (no gold equivalent) |
| STAND | (no gold equivalent) |
| CURB | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| ZERO-EMISSION VEHICLE | (no gold equivalent) |
