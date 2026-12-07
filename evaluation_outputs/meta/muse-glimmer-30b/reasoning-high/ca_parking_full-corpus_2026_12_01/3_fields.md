# Field agreement: ca_parking_full-corpus_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | ca · parking · full-corpus |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 32 of 64 (27 covered, 5 partial), 34 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 82.3% |
| | same polarity (positive vs NOT) | 94.1% |
| | same strength (MUST > SHOULD > MAY) | 85.3% |
| | stronger · weaker · not a valid modal | 1 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 4 |
| force | exact | 76.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 98.4% · 49.4% · 49.1% |
| | section precision · recall · Jaccard | 100.0% · 96.9% · 96.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 42.9% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 6 (16.7%) |
| | extracted terms with no gold equivalent | 0 of 1 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-HILL-06 | covered | C24 (PARK-HILL-04) | SHOULD | MUST | stronger |
| PARK-CURB-01 | covered | C2 (PARK-CURB-02) | MUST | MAY ONLY | weaker |
| PARK-CURB-02 | partial (strength) | C3 (PARK-CURB-03) | MUST | MAY | weaker |
| PARK-CURB-03 | partial (strength) | C4 (PARK-CURB-04) | MUST | MAY | weaker |
| PARK-CURB-03 | partial (strength) | C5 (PARK-CURB-05) | MUST | MUST NOT | same |
| PARK-CURB-06 | partial (condition) | C7 (PARK-CURB-07) | MUST NOT | MAY ONLY | weaker |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-HILL-06 | C24 (PARK-HILL-04) | ADVICE | INSTRUCTION |
| PARK-CURB-01 | C2 (PARK-CURB-02) | INSTRUCTION | PERMISSION |
| PARK-CURB-02 | C3 (PARK-CURB-03) | INSTRUCTION | PERMISSION |
| PARK-CURB-03 | C4 (PARK-CURB-04) | INSTRUCTION | PERMISSION |
| PARK-CURB-03 | C5 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-05 | C6 (PARK-CURB-06) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C7 (PARK-CURB-07) | INSTRUCTION | PERMISSION |
| PARK-CURB-07 | C6 (PARK-CURB-06) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-HILL-04 | C24 (PARK-HILL-04) | a few inches | (none) |
| PARK-PROH-13 | C20 (PARK-PROHIB-13) | emergency; specifically permitted | (none) |
| PARK-EMER-03 | C30 (PARK-TROUBLE-03) | where people can see the DRIVER and the vehicle from behind | (none) |
| PARK-EMER-04 | C31 (PARK-TROUBLE-04) | just over a hill or just around a curve | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
