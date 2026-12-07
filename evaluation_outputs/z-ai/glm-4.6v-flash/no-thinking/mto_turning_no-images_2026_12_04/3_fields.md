# Field agreement: mto_turning_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/mto_turning_no-images_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | mto · turning · no-images |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 34 of 98 (19 covered, 15 partial), 35 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 62.9% |
| | same polarity (positive vs NOT) | 74.3% |
| | same strength (MUST > SHOULD > MAY) | 91.4% |
| | stronger · weaker · not a valid modal | 0 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 8 · 5 |
| force | exact | 60.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 51.5% · 29.4% · 29.3% |
| | section precision · recall · Jaccard | 91.2% · 67.2% · 67.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 45.8% · 21.2% |
| penalty | gold penalties kept | 0 of 6 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 15 (6.7%) |
| | extracted terms with no gold equivalent | 6 of 7 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (13)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-09 | covered | C2 (TURN-RIGHT-02) | MAY | MAY ONLY | same |
| TURN-RT-10 | partial (action) | C2 (TURN-RIGHT-02) | MUST | MAY ONLY | weaker |
| TURN-LT-05 | covered | C3 (TURN-LEFT-01) | MUST NOT | MUST | same |
| TURN-LT-07 | partial (condition) | C3 (TURN-LEFT-01) | MUST NOT | MUST | same |
| TURN-LT-15 | covered | C4 (TURN-LEFT-02) | MAY | MAY ONLY | same |
| TURN-LT-16 | partial (action) | C4 (TURN-LEFT-02) | MUST | MAY ONLY | weaker |
| TURN-LTL-04 | covered | C6 (TURN-LEFT-04) | MUST NOT | MUST | same |
| TURN-LTL-05 | partial (action) | C6 (TURN-LEFT-04) | MUST NOT | MUST | same |
| TURN-SIGN-03 | covered | C2 (TURN-RIGHT-02) | MUST NOT | MAY ONLY | weaker |
| TURN-RBT-01 | covered | C7 (TURN-ROUNDABOUT-01) | MUST NOT | MUST | same |
| TURN-UT-03 | partial (action) | C13 (U-TURN-01) | MUST NOT | MUST | same |
| TURN-UT-04 | covered | C13 (U-TURN-01) | MUST NOT | MUST | same |
| TURN-UT-05 | covered | C13 (U-TURN-01) | MUST NOT | MUST | same |

## Force differences (14)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-RIGHT-01) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-02 | C3 (TURN-LEFT-01) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-03 | C3 (TURN-LEFT-01) | REQUIREMENT | INSTRUCTION |
| TURN-RT-01 | C1 (TURN-RIGHT-01) | REQUIREMENT | INSTRUCTION |
| TURN-RT-09 | C2 (TURN-RIGHT-02) | PERMISSION | INSTRUCTION |
| TURN-LT-01 | C3 (TURN-LEFT-01) | REQUIREMENT | INSTRUCTION |
| TURN-LT-03 | C3 (TURN-LEFT-01) | REQUIREMENT | INSTRUCTION |
| TURN-LT-15 | C4 (TURN-LEFT-02) | PERMISSION | INSTRUCTION |
| TURN-LT-16 | C4 (TURN-LEFT-02) | REQUIREMENT | INSTRUCTION |
| TURN-LTL-05 | C6 (TURN-LEFT-04) | REQUIREMENT | INSTRUCTION |
| TURN-SIGN-03 | C2 (TURN-RIGHT-02) | REQUIREMENT | INSTRUCTION |
| TURN-UT-03 | C13 (U-TURN-01) | REQUIREMENT | INSTRUCTION |
| TURN-UT-04 | C13 (U-TURN-01) | REQUIREMENT | INSTRUCTION |
| TURN-UT-05 | C13 (U-TURN-01) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (16)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-GEN-03 | C3 (TURN-LEFT-01) | 5.11, 5.9, 7.25 | 9.15 | 0.0% |
| TURN-RT-03 | C1 (TURN-RIGHT-01) | 9.10 | 9.9 | 100.0% |
| TURN-RT-04 | C1 (TURN-RIGHT-01) | 6.34, 6.35, 7.20, 9.10 | 9.9 | 33.3% |
| TURN-RT-05 | C1 (TURN-RIGHT-01) | 9.10 | 9.9 | 100.0% |
| TURN-LT-01 | C3 (TURN-LEFT-01) | 22.141, 22.96, 9.14 | 9.15 | 33.3% |
| TURN-LT-03 | C3 (TURN-LEFT-01) | 19.3, 22.116, 22.96, 7.20 | 9.15 | 0.0% |
| TURN-LT-05 | C3 (TURN-LEFT-01) | 29.40, 9.16 | 9.15 | 50.0% |
| TURN-LT-07 | C3 (TURN-LEFT-01) | 9.18 | 9.15 | 100.0% |
| TURN-LTL-03 | C6 (TURN-LEFT-04) | 9.32, 9.34 | 9.33 | 100.0% |
| TURN-LTL-04 | C6 (TURN-LEFT-04) | 9.32, 9.35, 9.36 | 9.33 | 100.0% |
| TURN-LTL-05 | C6 (TURN-LEFT-04) | 9.36 | 9.33 | 100.0% |
| TURN-RBT-04 | C8 (TURN-ROUNDABOUT-02) | 9.55, 9.58 | 9.54 | 100.0% |
| TURN-UT-02 | C13 (U-TURN-01) | 9.80 | 9.81 | 100.0% |
| TURN-UT-03 | C13 (U-TURN-01) | 22.136, 22.96 | 9.81 | 0.0% |
| TURN-UT-06 | C13 (U-TURN-01) | 9.82 | 9.81 | 100.0% |
| TURN-UT-07 | C13 (U-TURN-01) | 9.82 | 9.81 | 100.0% |

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-RIGHT-01), C3 (TURN-LEFT-01) | well before; the correct signal | close to the right side of the road; when the way is clear; far left lane; when the way is clear |
| TURN-RT-04 | C1 (TURN-RIGHT-01) | other smaller vehicles | close to the right side of the road; when the way is clear |
| TURN-RT-07 | C1 (TURN-RIGHT-01) | it is safe; cannot be used for other reasons | close to the right side of the road; when the way is clear |
| TURN-LT-03 | C3 (TURN-LEFT-01) | approaching | far left lane; when the way is clear |
| TURN-LTL-02 | C6 (TURN-LEFT-04) | shortly before | spot opposite the road or driveway |
| TURN-LTL-03 | C6 (TURN-LEFT-04) | carefully | spot opposite the road or driveway |
| TURN-LTL-04 | C6 (TURN-LEFT-04) | sure the way is clear | spot opposite the road or driveway |
| TURN-UT-05 | C13 (U-TURN-01) | near | good visibility; at least 150 metres |
| TURN-UT-07 | C13 (U-TURN-01) | traffic is clear; quickly and sharply | good visibility; at least 150 metres |
| TURN-UT-10 | C14 (THREE-POINT-TURN-01) | slowly; smoothly; sharply | way clear; sharp left/right |

## Gold penalties not kept (6)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-02 | C1 (TURN-RIGHT-01), C3 (TURN-LEFT-01) | Two demerit points for failing to signal. |
| TURN-RT-01 | C1 (TURN-RIGHT-01) | Two demerit points for an improper right turn. |
| TURN-LT-01 | C3 (TURN-LEFT-01) | Two demerit points for an improper left turn. |
| TURN-LT-03 | C3 (TURN-LEFT-01) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIGN-03 | C2 (TURN-RIGHT-02) | Two demerit points for prohibited turns. |
| TURN-UT-03 | C13 (U-TURN-01) | Two demerit points for prohibited turns. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| INTERSECTION | (no gold equivalent) |
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| RIGHT TURN ON RED LIGHT | (no gold equivalent) |
| LEFT TURN ON RED LIGHT | (no gold equivalent) |
| ROUNDABOUT | (no gold equivalent) |
