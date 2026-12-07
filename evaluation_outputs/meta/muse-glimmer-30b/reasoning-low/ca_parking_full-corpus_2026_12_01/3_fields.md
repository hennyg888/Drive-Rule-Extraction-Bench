# Field agreement: ca_parking_full-corpus_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | ca · parking · full-corpus |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 24 of 64 (17 covered, 7 partial), 25 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 80.0% |
| | same polarity (positive vs NOT) | 96.0% |
| | same strength (MUST > SHOULD > MAY) | 80.0% |
| | stronger · weaker · not a valid modal | 1 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 4 |
| force | exact | 72.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 97.9% · 45.0% · 44.6% |
| | section precision · recall · Jaccard | 100.0% · 95.8% · 95.8% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 50.0% · 66.7% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 0 of 6 (0.0%) |
| | extracted terms with no gold equivalent | 7 of 7 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-HILL-06 | partial (strength) | C20 (PARK-HILL-02) | SHOULD | MUST | stronger |
| PARK-CURB-01 | covered | C1 (PARK-CURB-01) | MUST | MAY ONLY | weaker |
| PARK-CURB-02 | partial (strength) | C2 (PARK-CURB-02) | MUST | MAY | weaker |
| PARK-CURB-03 | partial (action) | C3 (PARK-CURB-03) | MUST | MAY ONLY | weaker |
| PARK-CURB-06 | partial (condition) | C5 (PARK-CURB-05) | MUST NOT | MAY ONLY | weaker |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-HILL-06 | C20 (PARK-HILL-02) | ADVICE | INSTRUCTION |
| PARK-CURB-01 | C1 (PARK-CURB-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-02 | C2 (PARK-CURB-02) | INSTRUCTION | PERMISSION |
| PARK-CURB-03 | C3 (PARK-CURB-03) | INSTRUCTION | PERMISSION |
| PARK-CURB-05 | C4 (PARK-CURB-04) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C5 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C4 (PARK-CURB-04) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (2)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-HILL-04 | C20 (PARK-HILL-02) | a few inches | (none) |
| PARK-PROH-13 | C18 (PARK-ILLEGAL-13) | emergency; specifically permitted | (none) |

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
| CROSSHATCHED AREA | (no gold equivalent) |
| ZERO-EMISSION VEHICLE SPACE | (no gold equivalent) |
