# Field agreement: ca_parking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/ca_parking_no-images_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 25 of 64 (20 covered, 5 partial), 27 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 85.2% |
| | same polarity (positive vs NOT) | 96.3% |
| | same strength (MUST > SHOULD > MAY) | 85.2% |
| | stronger · weaker · not a valid modal | 0 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 3 |
| force | exact | 77.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 98.0% · 54.5% · 53.9% |
| | section precision · recall · Jaccard | 100.0% · 98.0% · 98.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 25.0% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 6 (50.0%) |
| | extracted terms with no gold equivalent | 7 of 10 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-CURB-01 | covered | C1 (PARK-CURB-01) | MUST | MAY ONLY | weaker |
| PARK-CURB-02 | partial (action) | C2 (PARK-CURB-02) | MUST | MAY ONLY | weaker |
| PARK-CURB-03 | partial (action) | C3 (PARK-CURB-03) | MUST | MAY ONLY | weaker |
| PARK-CURB-06 | partial (condition) | C5 (PARK-CURB-05) | MUST NOT | MAY ONLY | weaker |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-CURB-01 | C1 (PARK-CURB-01) | INSTRUCTION | PERMISSION |
| PARK-CURB-02 | C2 (PARK-CURB-02) | INSTRUCTION | PERMISSION |
| PARK-CURB-03 | C3 (PARK-CURB-03) | INSTRUCTION | PERMISSION |
| PARK-CURB-05 | C4 (PARK-CURB-04) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C5 (PARK-CURB-05) | INSTRUCTION | PERMISSION |
| PARK-CURB-07 | C4 (PARK-CURB-04) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (3)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-HILL-04 | C23 (PARK-HILL-04) | a few inches | (none) |
| PARK-CURB-01 | C1 (PARK-CURB-01) | only long enough to pick up or drop off passengers | (none) |
| PARK-PROH-13 | C19 (PARK-ILLEGAL-14) | emergency; specifically permitted | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| WHITE CURB | (no gold equivalent) |
| GREEN CURB | (no gold equivalent) |
| YELLOW CURB | (no gold equivalent) |
| RED CURB | (no gold equivalent) |
| BLUE CURB | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| FREEWAY | (no gold equivalent) |
| HILL | (no gold equivalent) |
