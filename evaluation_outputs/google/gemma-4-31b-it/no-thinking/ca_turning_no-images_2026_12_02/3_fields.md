# Field agreement: ca_turning_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/ca_turning_no-images_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | ca · turning · no-images |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 26 of 85 (17 covered, 9 partial), 27 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 96.3% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 96.3% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 1 |
| force | exact | 63.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 88.5% · 49.1% · 45.0% |
| | section precision · recall · Jaccard | 100.0% · 84.0% · 84.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 28.6% · 66.7% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 19 (15.8%) |
| | extracted terms with no gold equivalent | 0 of 3 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-CTL-02 | partial (strength) | C11 (TURN-LEFT-02) | MUST | MAY | weaker |

## Force differences (10)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-05 | C4 (TURN-RIGHT-04) | REQUIREMENT | INSTRUCTION |
| TURN-LT-04 | C13 (TURN-LEFT-04) | REQUIREMENT | INSTRUCTION |
| TURN-CTL-02 | C11 (TURN-LEFT-02) | INSTRUCTION | PERMISSION |
| TURN-UT-07 | C22 (TURN-UTURN-05) | INSTRUCTION | REQUIREMENT |
| TURN-UT-08 | C24 (TURN-UTURN-07) | INSTRUCTION | REQUIREMENT |
| TURN-UT-09 | C23 (TURN-UTURN-06) | INSTRUCTION | REQUIREMENT |
| TURN-UT-10 | C22 (TURN-UTURN-05) | INSTRUCTION | REQUIREMENT |
| TURN-UT-11 | C22 (TURN-UTURN-05) | INSTRUCTION | REQUIREMENT |
| TURN-UT-12 | C25 (TURN-UTURN-08) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C17 (TURN-LEFT-08) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (5)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C3 (TURN-RIGHT-03), C12 (TURN-LEFT-03) | about 100 feet | (none) |
| TURN-LT-06 | C14 (TURN-LEFT-05) | too soon | (none) |
| TURN-SIGNL-01 | C6 (TURN-RIGHT-06) | it is safe | (none) |
| TURN-SIGNL-03 | C16 (TURN-LEFT-07) | it is safe | (none) |
| TURN-UT-03 | C19 (TURN-UTURN-02) | residential district | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| LIMIT LINE | LIMIT LINE |
| U-TURN | U-TURN |
