# Field agreement: mto_turning_full-corpus_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/mto_turning_full-corpus_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | mto · turning · full-corpus |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 30 of 98 (22 covered, 8 partial), 33 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 84.9% |
| | same polarity (positive vs NOT) | 90.9% |
| | same strength (MUST > SHOULD > MAY) | 93.9% |
| | stronger · weaker · not a valid modal | 0 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 2 |
| force | exact | 72.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 86.7% · 57.1% · 54.5% |
| | section precision · recall · Jaccard | 91.7% · 66.7% · 65.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 7 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 15 (20.0%) |
| | extracted terms with no gold equivalent | 3 of 6 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-10 | partial (action) | C4 (TURN-RIGHT-04) | MUST | MAY | weaker |
| TURN-LT-16 | covered | C11 (TURN-LEFT-06) | MUST | MAY | weaker |
| TURN-LTL-04 | covered | C13 (TURN-LEFT-08) | MUST NOT | MUST | same |
| TURN-LTL-05 | partial (action) | C13 (TURN-LEFT-08) | MUST NOT | MUST | same |
| TURN-UT-04 | covered | C16 (TURN-UTURN-02) | MUST NOT | MUST | same |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-02 | C2 (TURN-RIGHT-02) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-02 | C7 (TURN-LEFT-02) | REQUIREMENT | INSTRUCTION |
| TURN-RT-10 | C4 (TURN-RIGHT-04) | INSTRUCTION | PERMISSION |
| TURN-LT-05 | C9 (TURN-LEFT-04) | INSTRUCTION | REQUIREMENT |
| TURN-LT-07 | C14 (TURN-LEFT-09) | INSTRUCTION | REQUIREMENT |
| TURN-LT-08 | C14 (TURN-LEFT-09) | INSTRUCTION | REQUIREMENT |
| TURN-LT-16 | C11 (TURN-LEFT-06) | REQUIREMENT | PERMISSION |
| TURN-LTL-01 | C12 (TURN-LEFT-07) | INSTRUCTION | REQUIREMENT |
| TURN-LTL-05 | C13 (TURN-LEFT-08) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (2)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-SIG-02 | C5 (TURN-RIGHT-05), C10 (TURN-LEFT-05) | 19.3, 22.116, 22.96 | 7.20 | 0.0% |
| TURN-UT-03 | C15 (TURN-UTURN-01) | 18.20, 18.20-c, 22.136, 22.96 | 9.80 | 0.0% |

## Gold vague terms not found (16)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C2 (TURN-RIGHT-02), C7 (TURN-LEFT-02) | well before; the correct signal | (none) |
| TURN-RT-01 | C1 (TURN-RIGHT-01) | close to | (none) |
| TURN-RT-02 | C2 (TURN-RIGHT-02) | the way is clear; as far to the right of the road as possible | (none) |
| TURN-RT-04 | C3 (TURN-RIGHT-03) | other smaller vehicles | (none) |
| TURN-RT-06 | C5 (TURN-RIGHT-05) | approaching | (none) |
| TURN-RT-09 | C4 (TURN-RIGHT-04) | the way is clear | (none) |
| TURN-RT-10 | C4 (TURN-RIGHT-04) | the way is clear | (none) |
| TURN-LT-02 | C7 (TURN-LEFT-02), C8 (TURN-LEFT-03) | the way is clear | (none) |
| TURN-LT-03 | C10 (TURN-LEFT-05) | approaching | (none) |
| TURN-LT-15 | C11 (TURN-LEFT-06) | the way is clear | (none) |
| TURN-LT-16 | C11 (TURN-LEFT-06) | the way is clear | (none) |
| TURN-LTL-02 | C13 (TURN-LEFT-08) | shortly before | (none) |
| TURN-LTL-03 | C13 (TURN-LEFT-08) | carefully | (none) |
| TURN-LTL-04 | C13 (TURN-LEFT-08) | sure the way is clear | (none) |
| TURN-UT-05 | C17 (TURN-UTURN-03) | near | (none) |
| TURN-UT-07 | C18 (TURN-UTURN-04) | traffic is clear; quickly and sharply | (none) |

## Gold penalties not kept (7)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-02 | C2 (TURN-RIGHT-02), C7 (TURN-LEFT-02) | Two demerit points for failing to signal. |
| TURN-RT-01 | C1 (TURN-RIGHT-01) | Two demerit points for an improper right turn. |
| TURN-RT-06 | C5 (TURN-RIGHT-05) | Three demerit points for failing to yield the right-of-way. |
| TURN-LT-01 | C6 (TURN-LEFT-01) | Two demerit points for an improper left turn. |
| TURN-LT-03 | C10 (TURN-LEFT-05) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIG-02 | C5 (TURN-RIGHT-05), C10 (TURN-LEFT-05) | Three demerit points for failing to yield the right-of-way. |
| TURN-UT-03 | C15 (TURN-UTURN-01) | Two demerit points for prohibited turns. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| LEFT-TURN LANE | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| DRIVER | DRIVER |
