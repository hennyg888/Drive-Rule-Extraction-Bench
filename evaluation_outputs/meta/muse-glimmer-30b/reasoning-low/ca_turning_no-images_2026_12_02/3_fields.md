# Field agreement: ca_turning_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/ca_turning_no-images_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | ca · turning · no-images |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 18 of 85 (11 covered, 7 partial), 23 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 91.3% |
| | same polarity (positive vs NOT) | 91.3% |
| | same strength (MUST > SHOULD > MAY) | 95.7% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 2 |
| force | exact | 78.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 88.9% · 36.0% · 35.0% |
| | section precision · recall · Jaccard | 97.2% · 72.2% · 69.4% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 19 (10.5%) |
| | extracted terms with no gold equivalent | 3 of 5 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-07 | partial (exception) | C5 (TURN-RIGHT-05) | MUST | MUST NOT | same |
| TURN-BIKE-01 | partial (condition) | C8 (TURN-RIGHT-08) | MUST NOT | MAY | weaker |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-LT-04 | C12 (TURN-LEFT-03) | REQUIREMENT | INSTRUCTION |
| TURN-UT-07 | C21 (TURN-UTURN-06) | INSTRUCTION | REQUIREMENT |
| TURN-UT-09 | C19 (TURN-UTURN-04) | INSTRUCTION | REQUIREMENT |
| TURN-UT-10 | C18 (TURN-UTURN-03) | INSTRUCTION | REQUIREMENT |
| TURN-BIKE-01 | C8 (TURN-RIGHT-08) | REQUIREMENT | PERMISSION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-SIG-01 | C22 (TURN-GEN-01) | 9.28, 9.33, 9.38 | 9.34 | 100.0% |

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C2 (TURN-RIGHT-02), C11 (TURN-LEFT-02), C22 (TURN-GEN-01) | about 100 feet | (none) |
| TURN-RT-01 | C1 (TURN-RIGHT-01) | close to | (none) |
| TURN-LT-01 | C10 (TURN-LEFT-01) | close to | (none) |
| TURN-LT-07 | C15 (TURN-LEFT-06) | safe to start the turn | (none) |
| TURN-SIGNL-01 | C6 (TURN-RIGHT-06) | it is safe | (none) |
| TURN-SIGNL-03 | C14 (TURN-LEFT-05) | it is safe | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| LIMIT LINE | LIMIT LINE |
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| NO TURN ON RED SIGN | (no gold equivalent) |
