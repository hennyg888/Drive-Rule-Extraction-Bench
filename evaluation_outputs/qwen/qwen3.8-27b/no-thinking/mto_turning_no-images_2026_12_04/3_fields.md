# Field agreement: mto_turning_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/mto_turning_no-images_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | mto · turning · no-images |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 24 of 98 (15 covered, 9 partial), 26 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 69.2% |
| | same polarity (positive vs NOT) | 80.8% |
| | same strength (MUST > SHOULD > MAY) | 84.6% |
| | stronger · weaker · not a valid modal | 0 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 4 |
| force | exact | 73.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 67.0% · 59.7% · 56.0% |
| | section precision · recall · Jaccard | 67.0% · 59.7% · 56.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 58.3% · 66.7% |
| penalty | gold penalties kept | 0 of 10 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 15 (20.0%) |
| | extracted terms with no gold equivalent | 2 of 5 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (8)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-GEN-06 | partial (strength) | C4 (TURN-GEN-04) | MUST | SHOULD | weaker |
| TURN-RT-10 | partial (action) | C7 (TURN-RIGHT-03) | MUST | MAY | weaker |
| TURN-LT-05 | partial (strength) | C10 (TURN-LEFT-03) | MUST NOT | SHOULD | weaker |
| TURN-LT-16 | partial (action) | C11 (TURN-LEFT-04) | MUST | MAY | weaker |
| TURN-SIGN-01 | covered | C15 (TURN-SIGN-01) | MUST NOT | MUST | same |
| TURN-SIGN-03 | covered | C15 (TURN-SIGN-01) | MUST NOT | MUST | same |
| TURN-UT-03 | covered | C15 (TURN-SIGN-01) | MUST NOT | MUST | same |
| TURN-UT-04 | covered | C13 (TURN-UTURN-02) | MUST NOT | MUST | same |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-03 | C2 (TURN-GEN-02) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-06 | C4 (TURN-GEN-04) | INSTRUCTION | ADVICE |
| TURN-RT-05 | C6 (TURN-RIGHT-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-10 | C7 (TURN-RIGHT-03) | INSTRUCTION | PERMISSION |
| TURN-LT-05 | C10 (TURN-LEFT-03) | INSTRUCTION | ADVICE |
| TURN-LT-16 | C11 (TURN-LEFT-04) | REQUIREMENT | PERMISSION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (5)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-GEN-01 | C2 (TURN-GEN-02) | 9.1 | 9.10, 9.15, 9.3 | 0.0% |
| TURN-GEN-03 | C2 (TURN-GEN-02) | 5.11, 5.9, 7.25 | 9.10, 9.15, 9.3 | 0.0% |
| TURN-SIG-02 | C6 (TURN-RIGHT-02), C9 (TURN-LEFT-02) | 19.3, 22.116, 22.96 | 7.20, 9.10, 9.15 | 0.0% |
| TURN-SIGN-01 | C15 (TURN-SIGN-01) | 18.9, 22.136, 22.96 | 9.12, 9.14, 9.80, 9.9 | 0.0% |
| TURN-UT-03 | C15 (TURN-SIGN-01) | 22.136, 22.96 | 9.12, 9.14, 9.80, 9.9 | 0.0% |

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-01 | C2 (TURN-GEN-02) | enough space; the way is clear; safely | (none) |
| TURN-GEN-02 | C1 (TURN-GEN-01) | the correct signal | well before |
| TURN-GEN-03 | C2 (TURN-GEN-02) | the way is clear | (none) |
| TURN-RT-06 | C6 (TURN-RIGHT-02) | approaching | (none) |
| TURN-LT-03 | C9 (TURN-LEFT-02) | approaching | the way is clear |
| TURN-UT-07 | C14 (TURN-UTURN-03) | quickly and sharply | traffic is clear |

## Gold penalties not kept (10)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | Two demerit points for failing to signal. |
| TURN-GEN-04 | C6 (TURN-RIGHT-02), C9 (TURN-LEFT-02) | Three demerit points for failing to yield the right-of-way. |
| TURN-RT-01 | C5 (TURN-RIGHT-01) | Two demerit points for an improper right turn. |
| TURN-RT-06 | C6 (TURN-RIGHT-02) | Three demerit points for failing to yield the right-of-way. |
| TURN-LT-01 | C8 (TURN-LEFT-01) | Two demerit points for an improper left turn. |
| TURN-LT-03 | C9 (TURN-LEFT-02) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIG-02 | C6 (TURN-RIGHT-02), C9 (TURN-LEFT-02) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIGN-01 | C15 (TURN-SIGN-01) | Two demerit points for prohibited turns. |
| TURN-SIGN-03 | C15 (TURN-SIGN-01) | Two demerit points for prohibited turns. |
| TURN-UT-03 | C15 (TURN-SIGN-01) | Two demerit points for prohibited turns. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| RED LIGHT | (no gold equivalent) |
| ONE-WAY ROAD | (no gold equivalent) |
