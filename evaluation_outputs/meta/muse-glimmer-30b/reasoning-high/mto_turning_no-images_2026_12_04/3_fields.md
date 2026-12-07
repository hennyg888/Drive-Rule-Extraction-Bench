# Field agreement: mto_turning_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/mto_turning_no-images_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | mto · turning · no-images |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 19 of 98 (15 covered, 4 partial), 23 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 82.6% |
| | same polarity (positive vs NOT) | 95.7% |
| | same strength (MUST > SHOULD > MAY) | 87.0% |
| | stronger · weaker · not a valid modal | 1 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 1 |
| force | exact | 60.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 93.0% · 66.7% · 64.9% |
| | section precision · recall · Jaccard | 93.0% · 70.2% · 68.4% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 40.9% · 90.0% |
| penalty | gold penalties kept | 0 of 6 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 15 (26.7%) |
| | extracted terms with no gold equivalent | 4 of 8 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-GEN-06 | partial (strength) | C22 (TURN-GEN-02) | MUST | SHOULD | weaker |
| TURN-RT-09 | covered | C6 (TURN-RIGHT-06) | MAY | MUST | stronger |
| TURN-LT-16 | covered | C13 (TURN-LEFT-05) | MUST | MAY | weaker |
| TURN-UT-04 | covered | C18 (TURN-UTURN-02) | MUST NOT | MUST | same |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-06 | C22 (TURN-GEN-02) | INSTRUCTION | ADVICE |
| TURN-RT-05 | C4 (TURN-RIGHT-04) | INSTRUCTION | REQUIREMENT |
| TURN-RT-07 | C3 (TURN-RIGHT-03) | INSTRUCTION | REQUIREMENT |
| TURN-RT-09 | C6 (TURN-RIGHT-06) | PERMISSION | REQUIREMENT |
| TURN-RT-10 | C6 (TURN-RIGHT-06) | INSTRUCTION | REQUIREMENT |
| TURN-RT-10 | C7 (TURN-RIGHT-07) | INSTRUCTION | REQUIREMENT |
| TURN-RT-10 | C2 (TURN-RIGHT-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-16 | C13 (TURN-LEFT-05) | REQUIREMENT | PERMISSION |
| TURN-LTL-01 | C15 (TURN-LEFT-07) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-UT-03 | C17 (TURN-UTURN-01) | 22.136, 22.96 | 9.80 | 0.0% |

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C21 (TURN-GEN-01) | the correct signal | well before |
| TURN-RT-01 | C1 (TURN-RIGHT-01) | close to | (none) |
| TURN-RT-06 | C8 (TURN-RIGHT-08) | approaching | (none) |
| TURN-RT-07 | C3 (TURN-RIGHT-03) | it is safe; cannot be used for other reasons | (none) |
| TURN-LT-03 | C11 (TURN-LEFT-03) | approaching | (none) |
| TURN-UT-05 | C19 (TURN-UTURN-03) | near | (none) |
| TURN-UT-08 | C20 (TURN-UTURN-04) | near | (none) |

## Gold penalties not kept (6)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-02 | C21 (TURN-GEN-01) | Two demerit points for failing to signal. |
| TURN-RT-01 | C1 (TURN-RIGHT-01) | Two demerit points for an improper right turn. |
| TURN-RT-06 | C8 (TURN-RIGHT-08) | Three demerit points for failing to yield the right-of-way. |
| TURN-LT-01 | C9 (TURN-LEFT-01) | Two demerit points for an improper left turn. |
| TURN-LT-03 | C11 (TURN-LEFT-03) | Three demerit points for failing to yield the right-of-way. |
| TURN-UT-03 | C17 (TURN-UTURN-01) | Two demerit points for prohibited turns. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| INTERSECTION | (no gold equivalent) |
| ONE-WAY ROAD | (no gold equivalent) |
| PEDESTRIAN | PEDESTRIAN |
| CYCLIST | CYCLIST |
