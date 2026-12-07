# Field agreement: ca_parking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/ca_parking_no-images_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 38 of 64 (28 covered, 10 partial), 40 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 82.5% |
| | same polarity (positive vs NOT) | 95.0% |
| | same strength (MUST > SHOULD > MAY) | 85.0% |
| | stronger · weaker · not a valid modal | 2 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 6 |
| force | exact | 70.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 100.0% · 52.7% · 52.7% |
| | section precision · recall · Jaccard | 100.0% · 97.4% · 97.4% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 12.5% · 25.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 6 (16.7%) |
| | extracted terms with no gold equivalent | 4 of 5 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (7)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-PAR-07 | partial (strength) | C7 (PARK-PROC-07) | SHOULD | MUST | stronger |
| PARK-HILL-06 | partial (strength) | C17 (PARK-HILL-04) | SHOULD | MUST | stronger |
| PARK-CURB-01 | covered | C19 (PARK-CURB-01) | MUST | MAY ONLY | weaker |
| PARK-CURB-02 | partial (strength) | C20 (PARK-CURB-02) | MUST | MAY | weaker |
| PARK-CURB-03 | partial (strength) | C21 (PARK-CURB-03) | MUST | MAY | weaker |
| PARK-CURB-03 | partial (strength) | C22 (PARK-CURB-04) | MUST | MUST NOT | same |
| PARK-CURB-06 | partial (condition) | C25 (PARK-CURB-07) | MUST NOT | MAY ONLY | weaker |

## Force differences (12)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-PAR-07 | C7 (PARK-PROC-07) | ADVICE | INSTRUCTION |
| PARK-HILL-06 | C17 (PARK-HILL-04) | ADVICE | INSTRUCTION |
| PARK-CURB-01 | C19 (PARK-CURB-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-02 | C20 (PARK-CURB-02) | INSTRUCTION | PERMISSION |
| PARK-CURB-03 | C21 (PARK-CURB-03) | INSTRUCTION | PERMISSION |
| PARK-CURB-03 | C22 (PARK-CURB-04) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-05 | C24 (PARK-CURB-06) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C25 (PARK-CURB-07) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C24 (PARK-CURB-06) | INSTRUCTION | REQUIREMENT |
| PARK-NOSTP-03 | C43 (PARK-GEN-05) | INSTRUCTION | REQUIREMENT |
| PARK-EMER-05 | C40 (PARK-GEN-02) | INSTRUCTION | REQUIREMENT |
| PARK-EMER-06 | C39 (PARK-GEN-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-PAR-05 | C6 (PARK-PROC-06) | if needed | (none) |
| PARK-CURB-01 | C19 (PARK-CURB-01) | only long enough to pick up or drop off passengers | (none) |
| PARK-CURB-02 | C20 (PARK-CURB-02) | a limited time | (none) |
| PARK-CURB-04 | C23 (PARK-CURB-05) | usually | (none) |
| PARK-PROH-13 | C38 (PARK-ILLEGAL-13) | emergency; specifically permitted | (none) |
| PARK-NOSTP-01 | C41 (PARK-GEN-03) | not enough space | (none) |
| PARK-EMER-05 | C40 (PARK-GEN-02) | safely | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| STOP | (no gold equivalent) |
| STAND | (no gold equivalent) |
| PARK | (no gold equivalent) |
| ZERO-EMISSION VEHICLE | (no gold equivalent) |
