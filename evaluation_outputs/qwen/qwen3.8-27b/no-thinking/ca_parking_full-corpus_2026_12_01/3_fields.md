# Field agreement: ca_parking_full-corpus_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | ca · parking · full-corpus |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 26 of 64 (22 covered, 4 partial), 26 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 84.6% |
| | same polarity (positive vs NOT) | 88.5% |
| | same strength (MUST > SHOULD > MAY) | 92.3% |
| | stronger · weaker · not a valid modal | 1 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 2 |
| force | exact | 69.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 98.1% · 50.1% · 49.5% |
| | section precision · recall · Jaccard | 100.0% · 98.1% · 98.1% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 6 (33.3%) |
| | extracted terms with no gold equivalent | 4 of 6 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-HILL-06 | partial (strength) | C22 (PRK-HILL-03) | SHOULD | MUST | stronger |
| PARK-CURB-01 | covered | C1 (PRK-CURB-01) | MUST | MUST NOT | same |
| PARK-CURB-03 | partial (action) | C3 (PRK-CURB-03) | MUST | MUST NOT | same |
| PARK-CURB-06 | covered | C5 (PRK-CURB-05) | MUST NOT | MAY ONLY | weaker |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-HILL-01 | C20 (PRK-HILL-01) | INSTRUCTION | REQUIREMENT |
| PARK-HILL-06 | C22 (PRK-HILL-03) | ADVICE | INSTRUCTION |
| PARK-CURB-01 | C1 (PRK-CURB-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-02 | C2 (PRK-CURB-02) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-03 | C3 (PRK-CURB-03) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-05 | C4 (PRK-CURB-04) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C5 (PRK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C4 (PRK-CURB-04) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-HILL-04 | C22 (PRK-HILL-03) | a few inches | (none) |
| PARK-CURB-01 | C1 (PRK-CURB-01) | only long enough to pick up or drop off passengers | longer than necessary |
| PARK-CURB-02 | C2 (PRK-CURB-02) | a limited time | (none) |
| PARK-PROH-13 | C18 (PRK-PROHIB-13) | emergency; specifically permitted | (none) |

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
| SAFETY ZONE | SAFETY ZONE |
