# Field agreement: mto_turning_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/mto_turning_no-images_2026_12_04.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | mto · turning · no-images |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 18 of 98 (10 covered, 8 partial), 19 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 89.5% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 89.5% |
| | stronger · weaker · not a valid modal | 1 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 2 |
| force | exact | 73.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 94.7% |
| evidence | block precision · recall · Jaccard | 94.4% · 69.9% · 69.9% |
| | section precision · recall · Jaccard | 94.4% · 74.1% · 74.1% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 35.4% · 100.0% |
| penalty | gold penalties kept | 0 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 15 (13.3%) |
| | extracted terms with no gold equivalent | 2 of 4 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-LT-05 | partial (strength) | C13 (TURN-LEFT-03) | MUST NOT | SHOULD NOT | weaker |
| TURN-LT-06 | partial (strength) | C14 (TURN-LEFT-04) | SHOULD | MUST | stronger |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | REQUIREMENT | INSTRUCTION |
| TURN-RT-01 | C6 (TURN-RIGHT-01) | REQUIREMENT | INSTRUCTION |
| TURN-LT-01 | C11 (TURN-LEFT-01) | REQUIREMENT | INSTRUCTION |
| TURN-LT-05 | C13 (TURN-LEFT-03) | INSTRUCTION | ADVICE |
| TURN-LT-06 | C14 (TURN-LEFT-04) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-GEN-01 | C3 (TURN-GEN-03) | 9.1 | 9.3 | 0.0% |

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-01 | C3 (TURN-GEN-03) | enough space; safely | the way is clear |
| TURN-GEN-02 | C1 (TURN-GEN-01) | the correct signal | well before |
| TURN-RT-02 | C2 (TURN-GEN-02) | the way is clear; as far to the right of the road as possible | (none) |
| TURN-RT-09 | C10 (TURN-RIGHT-05) | the way is clear | (none) |
| TURN-LT-02 | C2 (TURN-GEN-02), C12 (TURN-LEFT-02) | the way is clear | (none) |
| TURN-LT-15 | C16 (TURN-LEFT-06) | the way is clear | (none) |

## Gold penalties not kept (3)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | Two demerit points for failing to signal. |
| TURN-RT-01 | C6 (TURN-RIGHT-01) | Two demerit points for an improper right turn. |
| TURN-LT-01 | C11 (TURN-LEFT-01) | Two demerit points for an improper left turn. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| LEFT TURN | (no gold equivalent) |
| RIGHT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
