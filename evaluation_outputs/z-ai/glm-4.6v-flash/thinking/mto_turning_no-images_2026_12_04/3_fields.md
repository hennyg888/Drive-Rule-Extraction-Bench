# Field agreement: mto_turning_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/mto_turning_no-images_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | mto · turning · no-images |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 17 of 98 (9 covered, 8 partial), 18 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 88.9% |
| | same polarity (positive vs NOT) | 94.4% |
| | same strength (MUST > SHOULD > MAY) | 94.4% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 1 |
| force | exact | 72.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 38.2% · 31.4% · 22.6% |
| | section precision · recall · Jaccard | 85.3% · 79.4% · 72.5% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 15 (6.7%) |
| | extracted terms with no gold equivalent | 2 of 3 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-LT-16 | partial (strength) | C4 (TURN-PROC-04) | MUST | MAY | weaker |
| TURN-LTL-04 | covered | C6 (TURN-PROC-06) | MUST NOT | MUST | same |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-PROC-01) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-02 | C3 (TURN-PROC-03) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-03 | C3 (TURN-PROC-03) | REQUIREMENT | INSTRUCTION |
| TURN-LT-15 | C4 (TURN-PROC-04) | PERMISSION | INSTRUCTION |
| TURN-LT-16 | C4 (TURN-PROC-04) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (6)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-GEN-03 | C3 (TURN-PROC-03) | 5.11, 5.9, 7.25 | 9.14, 9.15 | 0.0% |
| TURN-RT-03 | C1 (TURN-PROC-01) | 9.10 | 9.3, 9.9 | 100.0% |
| TURN-RT-05 | C1 (TURN-PROC-01) | 9.10 | 9.3, 9.9 | 100.0% |
| TURN-LTL-03 | C6 (TURN-PROC-06) | 9.32, 9.34 | 9.33, 9.35 | 100.0% |
| TURN-UT-06 | C7 (TURN-PROC-07) | 9.82 | 9.80, 9.81 | 100.0% |
| TURN-UT-07 | C7 (TURN-PROC-07) | 9.82 | 9.80, 9.81 | 100.0% |

## Gold vague terms not found (13)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-PROC-01), C3 (TURN-PROC-03) | well before; the correct signal | (none) |
| TURN-GEN-03 | C3 (TURN-PROC-03) | the way is clear | (none) |
| TURN-RT-02 | C1 (TURN-PROC-01) | the way is clear; as far to the right of the road as possible | (none) |
| TURN-RT-07 | C1 (TURN-PROC-01) | it is safe; cannot be used for other reasons | (none) |
| TURN-RT-10 | C2 (TURN-PROC-02) | the way is clear | (none) |
| TURN-LT-02 | C3 (TURN-PROC-03) | the way is clear | (none) |
| TURN-LT-15 | C4 (TURN-PROC-04) | the way is clear | (none) |
| TURN-LT-16 | C4 (TURN-PROC-04) | the way is clear | (none) |
| TURN-LTL-02 | C6 (TURN-PROC-06) | shortly before | (none) |
| TURN-LTL-03 | C6 (TURN-PROC-06) | carefully | (none) |
| TURN-LTL-04 | C6 (TURN-PROC-06) | sure the way is clear | (none) |
| TURN-UT-07 | C7 (TURN-PROC-07) | traffic is clear; quickly and sharply | (none) |
| TURN-UT-10 | C8 (TURN-PROC-08) | the way is clear; slowly; smoothly; sharply | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-02 | C1 (TURN-PROC-01), C3 (TURN-PROC-03) | Two demerit points for failing to signal. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
