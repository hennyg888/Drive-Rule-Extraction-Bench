# Field agreement: mto_turning_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/mto_turning_no-images_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | mto · turning · no-images |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 21 of 98 (16 covered, 5 partial), 23 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 100.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 0 |
| force | exact | 87.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 90.5% · 48.0% · 48.0% |
| | section precision · recall · Jaccard | 90.5% · 52.4% · 52.4% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 8 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 15 (6.7%) |
| | extracted terms with no gold equivalent | 2 of 3 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (0)

None.

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-02 | C6 (TURN-RIGHT-02) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-02 | C9 (TURN-LEFT-02) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (2)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-SIG-02 | C12 (TURN-LEFT-05) | 19.3, 22.116, 22.96 | 7.20 | 0.0% |
| TURN-UT-03 | C13 (TURN-U-01) | 22.136, 22.96 | 9.80 | 0.0% |

## Gold vague terms not found (11)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01), C6 (TURN-RIGHT-02), C9 (TURN-LEFT-02) | well before; the correct signal | (none) |
| TURN-RT-01 | C5 (TURN-RIGHT-01) | close to | (none) |
| TURN-RT-02 | C6 (TURN-RIGHT-02) | the way is clear; as far to the right of the road as possible | (none) |
| TURN-RT-04 | C6 (TURN-RIGHT-02) | other smaller vehicles | (none) |
| TURN-RT-06 | C12 (TURN-LEFT-05) | approaching | (none) |
| TURN-RT-07 | C6 (TURN-RIGHT-02) | it is safe; cannot be used for other reasons | (none) |
| TURN-RT-09 | C7 (TURN-RIGHT-03) | the way is clear | (none) |
| TURN-LT-02 | C9 (TURN-LEFT-02) | the way is clear | (none) |
| TURN-LT-03 | C12 (TURN-LEFT-05) | approaching | (none) |
| TURN-LT-15 | C11 (TURN-LEFT-04) | the way is clear | (none) |
| TURN-UT-05 | C14 (TURN-U-02) | near | (none) |

## Gold penalties not kept (8)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01), C6 (TURN-RIGHT-02), C9 (TURN-LEFT-02) | Two demerit points for failing to signal. |
| TURN-GEN-04 | C12 (TURN-LEFT-05) | Three demerit points for failing to yield the right-of-way. |
| TURN-RT-01 | C5 (TURN-RIGHT-01) | Two demerit points for an improper right turn. |
| TURN-RT-06 | C12 (TURN-LEFT-05) | Three demerit points for failing to yield the right-of-way. |
| TURN-LT-01 | C8 (TURN-LEFT-01) | Two demerit points for an improper left turn. |
| TURN-LT-03 | C12 (TURN-LEFT-05) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIG-02 | C12 (TURN-LEFT-05) | Three demerit points for failing to yield the right-of-way. |
| TURN-UT-03 | C13 (TURN-U-01) | Two demerit points for prohibited turns. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
