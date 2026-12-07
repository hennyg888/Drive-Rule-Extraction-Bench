# Field agreement: ca_parking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/ca_parking_no-images_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 28 of 64 (20 covered, 8 partial), 28 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 82.1% |
| | same polarity (positive vs NOT) | 96.4% |
| | same strength (MUST > SHOULD > MAY) | 82.1% |
| | stronger · weaker · not a valid modal | 1 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 4 |
| force | exact | 71.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 100.0% · 54.0% · 54.0% |
| | section precision · recall · Jaccard | 100.0% · 98.2% · 98.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 75.0% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 6 (16.7%) |
| | extracted terms with no gold equivalent | 3 of 4 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-PAR-07 | partial (strength) | C2 (PARK-PROC-02) | SHOULD | MUST | stronger |
| PARK-CURB-01 | covered | C9 (PARK-CURB-01) | MUST | MAY ONLY | weaker |
| PARK-CURB-02 | partial (strength) | C10 (PARK-CURB-02) | MUST | MAY | weaker |
| PARK-CURB-03 | partial (action) | C11 (PARK-CURB-03) | MUST | MAY ONLY | weaker |
| PARK-CURB-06 | partial (strength) | C13 (PARK-CURB-05) | MUST NOT | MAY | weaker |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-PAR-07 | C2 (PARK-PROC-02) | ADVICE | INSTRUCTION |
| PARK-HILL-01 | C4 (PARK-HILL-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-01 | C9 (PARK-CURB-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-02 | C10 (PARK-CURB-02) | INSTRUCTION | PERMISSION |
| PARK-CURB-03 | C11 (PARK-CURB-03) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-05 | C12 (PARK-CURB-04) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C13 (PARK-CURB-05) | INSTRUCTION | PERMISSION |
| PARK-CURB-07 | C12 (PARK-CURB-04) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (1)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-PROH-13 | C26 (PARK-ILLEG-13) | emergency; specifically permitted | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARK | (no gold equivalent) |
| STOP | (no gold equivalent) |
| STAND | (no gold equivalent) |
