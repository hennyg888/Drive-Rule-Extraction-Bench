# Field agreement: mto_turning_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/mto_turning_no-images_2026_12_04.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | mto · turning · no-images |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 45 of 98 (36 covered, 9 partial), 52 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 88.5% |
| | same polarity (positive vs NOT) | 94.2% |
| | same strength (MUST > SHOULD > MAY) | 94.2% |
| | stronger · weaker · not a valid modal | 1 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 5 · 1 |
| force | exact | 76.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 98.1% |
| evidence | block precision · recall · Jaccard | 91.1% · 71.3% · 70.6% |
| | section precision · recall · Jaccard | 95.6% · 83.3% · 83.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 45.4% · 66.7% |
| penalty | gold penalties kept | 0 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 15 (26.7%) |
| | extracted terms with no gold equivalent | 3 of 7 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-10 | covered | C14 (TURN-RIGHT-04) | MUST | MAY | weaker |
| TURN-LT-06 | partial (strength) | C19 (TURN-LEFT-04) | SHOULD | MUST | stronger |
| TURN-LT-16 | covered | C24 (TURN-LEFT-09) | MUST | MAY | weaker |
| TURN-LTL-04 | covered | C22 (TURN-LEFT-07) | MUST NOT | MUST | same |
| TURN-RBT-01 | covered | C26 (TURN-ROUND-01) | MUST NOT | MUST | same |
| TURN-UT-04 | covered | C43 (TURN-U-02) | MUST NOT | MUST | same |

## Force differences (12)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-03 | C3 (TURN-GEN-03) | REQUIREMENT | INSTRUCTION |
| TURN-RT-01 | C11 (TURN-RIGHT-01) | REQUIREMENT | INSTRUCTION |
| TURN-RT-10 | C14 (TURN-RIGHT-04) | INSTRUCTION | PERMISSION |
| TURN-LT-01 | C16 (TURN-LEFT-01) | REQUIREMENT | INSTRUCTION |
| TURN-LT-04 | C56 (TURN-USER-02) | REQUIREMENT | INSTRUCTION |
| TURN-LT-06 | C19 (TURN-LEFT-04) | ADVICE | INSTRUCTION |
| TURN-LT-16 | C24 (TURN-LEFT-09) | REQUIREMENT | PERMISSION |
| TURN-LT-16 | C25 (TURN-LEFT-10) | REQUIREMENT | INSTRUCTION |
| TURN-SIG-05 | C52 (TURN-LIGHT-05) | INSTRUCTION | REQUIREMENT |
| TURN-RBT-01 | C27 (TURN-ROUND-02) | INSTRUCTION | REQUIREMENT |
| TURN-UT-08 | C46 (TURN-U-05) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (3)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-GEN-01 | C3 (TURN-GEN-03) | 9.1 | 9.3 | 0.0% |
| TURN-GEN-03 | C3 (TURN-GEN-03) | 5.11, 5.9, 7.25 | 9.3 | 0.0% |
| TURN-UT-09 | C47 (TURN-U-06) | 29.272, 9.84 | 9.85 | 50.0% |

## Gold vague terms not found (13)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-01 | C3 (TURN-GEN-03) | enough space; safely | the way is clear |
| TURN-GEN-02 | C1 (TURN-GEN-01) | well before; the correct signal | (none) |
| TURN-RT-01 | C11 (TURN-RIGHT-01) | close to | (none) |
| TURN-RT-02 | C2 (TURN-GEN-02), C12 (TURN-RIGHT-02) | as far to the right of the road as possible | the way is clear; the way is clear |
| TURN-RT-04 | C55 (TURN-USER-01), C12 (TURN-RIGHT-02) | other smaller vehicles | the way is clear |
| TURN-RT-08 | C57 (TURN-USER-03) | extra care | safely |
| TURN-LTL-02 | C22 (TURN-LEFT-07) | shortly before | the way is clear |
| TURN-LTL-03 | C22 (TURN-LEFT-07) | carefully | the way is clear |
| TURN-UT-05 | C44 (TURN-U-03) | near | (none) |
| TURN-UT-07 | C45 (TURN-U-04) | quickly and sharply | traffic is clear in both directions |
| TURN-UT-08 | C46 (TURN-U-05) | near | (none) |
| TURN-UT-09 | C47 (TURN-U-06) | as far as possible off the travelled part of the road | the way is clear |
| TURN-UT-10 | C47 (TURN-U-06) | slowly; smoothly; sharply | the way is clear |

## Gold penalties not kept (3)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | Two demerit points for failing to signal. |
| TURN-RT-01 | C11 (TURN-RIGHT-01) | Two demerit points for an improper right turn. |
| TURN-LT-01 | C16 (TURN-LEFT-01) | Two demerit points for an improper left turn. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CORRESPONDING LANE | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
| U-TURN | U-TURN |
| THREE-POINT TURN | THREE-POINT TURN |
| SLOWING DOWN | (no gold equivalent) |
