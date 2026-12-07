# Field agreement: ca_parking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/ca_parking_no-images_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 33 of 64 (25 covered, 8 partial), 33 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 81.8% |
| | same polarity (positive vs NOT) | 97.0% |
| | same strength (MUST > SHOULD > MAY) | 81.8% |
| | stronger · weaker · not a valid modal | 2 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 3 |
| force | exact | 75.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 92.4% · 51.2% · 49.6% |
| | section precision · recall · Jaccard | 97.0% · 95.5% · 95.5% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 0 of 6 (0.0%) |
| | extracted terms with no gold equivalent | 5 of 5 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-PAR-07 | partial (strength) | C5 (PARK-PARALLEL-05) | SHOULD | MUST | stronger |
| PARK-HILL-06 | partial (strength) | C8 (PARK-HILL-03) | SHOULD | MUST | stronger |
| PARK-CURB-01 | covered | C10 (PARK-CURB-01) | MUST | MAY ONLY | weaker |
| PARK-CURB-02 | covered | C11 (PARK-CURB-02) | MUST | MAY ONLY | weaker |
| PARK-CURB-03 | covered | C12 (PARK-CURB-03) | MUST | MAY ONLY | weaker |
| PARK-CURB-06 | partial (condition) | C14 (PARK-CURB-05) | MUST NOT | MAY ONLY | weaker |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-PAR-07 | C5 (PARK-PARALLEL-05) | ADVICE | INSTRUCTION |
| PARK-HILL-06 | C8 (PARK-HILL-03) | ADVICE | INSTRUCTION |
| PARK-CURB-01 | C10 (PARK-CURB-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-02 | C11 (PARK-CURB-02) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-03 | C12 (PARK-CURB-03) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-05 | C13 (PARK-CURB-04) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C14 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C13 (PARK-CURB-04) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PARK-GEN-04 | C3 (PARK-PARALLEL-03) | 15.25, 15.30, 15.31, 15.32 | 11.7 | 0.0% |

## Gold vague terms not found (5)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-PAR-05 | C5 (PARK-PARALLEL-05) | if needed | (none) |
| PARK-HILL-04 | C8 (PARK-HILL-03) | a few inches | (none) |
| PARK-CURB-01 | C10 (PARK-CURB-01) | only long enough to pick up or drop off passengers | (none) |
| PARK-CURB-02 | C11 (PARK-CURB-02) | a limited time | (none) |
| PARK-PROH-13 | C27 (PARK-ILLEGAL-13) | emergency; specifically permitted | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| WHITE CURB | (no gold equivalent) |
| GREEN CURB | (no gold equivalent) |
| YELLOW CURB | (no gold equivalent) |
| RED CURB | (no gold equivalent) |
| BLUE CURB | (no gold equivalent) |
