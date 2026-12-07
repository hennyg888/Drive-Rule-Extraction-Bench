# Field agreement: ca_parking_full-corpus_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_parking_full-corpus_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · parking · full-corpus |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 59 of 64 (49 covered, 10 partial), 59 gold–extracted pairs |
| Checked | 2026-12-07T14:51:53 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 86.4% |
| | same polarity (positive vs NOT) | 94.9% |
| | same strength (MUST > SHOULD > MAY) | 89.8% |
| | stronger · weaker · not a valid modal | 2 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 4 |
| force | exact | 83.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 93.8% · 83.0% · 80.3% |
| | section precision · recall · Jaccard | 96.3% · 100.0% · 96.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 50.0% · 70.6% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 6 of 6 (100.0%) |
| | extracted terms with no gold equivalent | 1 of 7 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (8)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-03 | partial (strength) | C3 (PARK-GEN-03) | MUST | SHOULD | weaker |
| PARK-PAR-07 | partial (strength) | C13 (PARK-PARK-05) | SHOULD | MUST | stronger |
| PARK-HILL-06 | partial (strength) | C18 (PARK-HILL-04) | SHOULD | MUST | stronger |
| PARK-CURB-01 | covered | C20 (PARK-CURB-01) | MUST | MUST NOT | same |
| PARK-CURB-02 | covered | C21 (PARK-CURB-02) | MUST | MUST NOT | same |
| PARK-CURB-03 | covered | C22 (PARK-CURB-03) | MUST | MAY ONLY | weaker |
| PARK-CURB-06 | covered | C25 (PARK-CURB-06) | MUST NOT | MAY ONLY | weaker |
| PARK-EMER-13 | partial (strength) | C53 (PARK-EMER-11) | MUST | SHOULD | weaker |

## Force differences (10)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-03 | C3 (PARK-GEN-03) | INSTRUCTION | ADVICE |
| PARK-PAR-07 | C13 (PARK-PARK-05) | ADVICE | INSTRUCTION |
| PARK-HILL-06 | C18 (PARK-HILL-04) | ADVICE | INSTRUCTION |
| PARK-CURB-01 | C20 (PARK-CURB-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-02 | C21 (PARK-CURB-02) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-03 | C22 (PARK-CURB-03) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-05 | C24 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C25 (PARK-CURB-06) | INSTRUCTION | PERMISSION |
| PARK-CURB-07 | C24 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-EMER-13 | C53 (PARK-EMER-11) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (12)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-06 | C6 (PARK-GEN-06) | look carefully | when safe |
| PARK-PAR-05 | C13 (PARK-PARK-05) | if needed | (none) |
| PARK-CURB-01 | C20 (PARK-CURB-01) | only long enough to pick up or drop off passengers | (none) |
| PARK-CURB-02 | C21 (PARK-CURB-02) | a limited time | (none) |
| PARK-CURB-04 | C23 (PARK-CURB-04) | usually | (none) |
| PARK-NOSTP-01 | C39 (PARK-NOSTP-01) | not enough space | (none) |
| PARK-NOSTP-02 | C40 (PARK-NOSTP-02) | enough room | (none) |
| PARK-EMER-03 | C45 (PARK-EMER-03) | where people can see the DRIVER and the vehicle from behind | (none) |
| PARK-EMER-05 | C47 (PARK-EMER-05) | safely | (none) |
| PARK-EMER-07 | C49 (PARK-EMER-07) | emergency | not enough space; safely stay away |
| PARK-EMER-13 | C53 (PARK-EMER-11) | wait for conditions to improve | too thick to drive safely |
| PARK-EMER-15 | C50 (PARK-EMER-08) | not enough space; safely stay away | as soon as possible |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARK | (no gold equivalent) |
| PARALLEL PARK | PARALLEL PARK |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| INTERSECTION | INTERSECTION |
| ROUNDABOUT | ROUNDABOUT |
