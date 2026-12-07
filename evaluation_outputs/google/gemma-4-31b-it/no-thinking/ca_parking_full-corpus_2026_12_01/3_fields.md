# Field agreement: ca_parking_full-corpus_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | ca · parking · full-corpus |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 28 of 64 (20 covered, 8 partial), 28 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 82.1% |
| | same polarity (positive vs NOT) | 96.4% |
| | same strength (MUST > SHOULD > MAY) | 82.1% |
| | stronger · weaker · not a valid modal | 2 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 4 |
| force | exact | 71.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 96.4% |
| evidence | block precision · recall · Jaccard | 100.0% · 46.9% · 46.9% |
| | section precision · recall · Jaccard | 100.0% · 98.2% · 98.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 0 of 6 (0.0%) |
| | extracted terms with no gold equivalent | 3 of 3 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-PAR-07 | partial (strength) | C2 (PARK-PROC-02) | SHOULD | MUST | stronger |
| PARK-HILL-06 | partial (strength) | C6 (PARK-HILL-03) | SHOULD | MUST | stronger |
| PARK-CURB-01 | covered | C8 (PARK-CURB-01) | MUST | MAY ONLY | weaker |
| PARK-CURB-02 | partial (strength) | C9 (PARK-CURB-02) | MUST | MAY | weaker |
| PARK-CURB-06 | partial (condition) | C12 (PARK-CURB-05) | MUST NOT | MAY ONLY | weaker |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-PAR-07 | C2 (PARK-PROC-02) | ADVICE | INSTRUCTION |
| PARK-HILL-06 | C6 (PARK-HILL-03) | ADVICE | INSTRUCTION |
| PARK-CURB-01 | C8 (PARK-CURB-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-02 | C9 (PARK-CURB-02) | INSTRUCTION | PERMISSION |
| PARK-CURB-03 | C10 (PARK-CURB-03) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-05 | C11 (PARK-CURB-04) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C12 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C11 (PARK-CURB-04) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (5)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-HILL-04 | C6 (PARK-HILL-03) | a few inches | (none) |
| PARK-CURB-01 | C8 (PARK-CURB-01) | only long enough to pick up or drop off passengers | (none) |
| PARK-CURB-02 | C9 (PARK-CURB-02) | a limited time | (none) |
| PARK-CURB-04 | C10 (PARK-CURB-03) | usually | (none) |
| PARK-PROH-13 | C25 (PARK-ILLG-13) | emergency; specifically permitted | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PARK | (no gold equivalent) |
| STOP | (no gold equivalent) |
| STANDING | (no gold equivalent) |
