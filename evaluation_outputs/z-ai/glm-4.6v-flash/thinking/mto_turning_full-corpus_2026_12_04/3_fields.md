# Field agreement: mto_turning_full-corpus_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/mto_turning_full-corpus_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | mto · turning · full-corpus |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 15 of 98 (8 covered, 7 partial), 16 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 56.2% |
| | same polarity (positive vs NOT) | 81.2% |
| | same strength (MUST > SHOULD > MAY) | 87.5% |
| | stronger · weaker · not a valid modal | 0 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 3 |
| force | exact | 50.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 63.3% · 28.9% · 28.7% |
| | section precision · recall · Jaccard | 93.3% · 62.2% · 62.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 2 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 15 (6.7%) |
| | extracted terms with no gold equivalent | 2 of 3 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (7)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-09 | covered | C2 (TURN-PROC-02) | MAY | MAY ONLY | same |
| TURN-RT-10 | partial (action) | C2 (TURN-PROC-02) | MUST | MAY ONLY | weaker |
| TURN-LT-15 | covered | C4 (TURN-PROC-04) | MAY | MAY ONLY | same |
| TURN-LT-16 | covered | C4 (TURN-PROC-04) | MUST | MAY ONLY | weaker |
| TURN-UT-02 | covered | C6 (TURN-PROC-06) | MUST | MUST NOT | same |
| TURN-UT-06 | partial (action) | C6 (TURN-PROC-06) | MUST | MUST NOT | same |
| TURN-UT-07 | partial (action) | C6 (TURN-PROC-06) | MUST | MUST NOT | same |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-PROC-01) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-02 | C3 (TURN-PROC-03) | REQUIREMENT | INSTRUCTION |
| TURN-RT-09 | C2 (TURN-PROC-02) | PERMISSION | INSTRUCTION |
| TURN-LT-15 | C4 (TURN-PROC-04) | PERMISSION | INSTRUCTION |
| TURN-LT-16 | C4 (TURN-PROC-04) | REQUIREMENT | INSTRUCTION |
| TURN-UT-03 | C6 (TURN-PROC-06) | REQUIREMENT | INSTRUCTION |
| TURN-UT-04 | C6 (TURN-PROC-06) | REQUIREMENT | INSTRUCTION |
| TURN-UT-05 | C6 (TURN-PROC-06) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (5)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-UT-03 | C6 (TURN-PROC-06) | 18.20, 18.20-c, 22.136, 22.96 | 9.80 | 0.0% |
| TURN-UT-04 | C6 (TURN-PROC-06) | 9.81 | 9.80 | 100.0% |
| TURN-UT-05 | C6 (TURN-PROC-06) | 9.81 | 9.80 | 100.0% |
| TURN-UT-06 | C6 (TURN-PROC-06) | 9.82 | 9.80 | 100.0% |
| TURN-UT-07 | C6 (TURN-PROC-06) | 9.82 | 9.80 | 100.0% |

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-PROC-01), C3 (TURN-PROC-03) | well before; the correct signal | (none) |
| TURN-RT-02 | C1 (TURN-PROC-01) | the way is clear; as far to the right of the road as possible | (none) |
| TURN-RT-07 | C1 (TURN-PROC-01) | it is safe; cannot be used for other reasons | (none) |
| TURN-RT-09 | C2 (TURN-PROC-02) | the way is clear | (none) |
| TURN-RT-10 | C2 (TURN-PROC-02) | the way is clear | (none) |
| TURN-LT-02 | C3 (TURN-PROC-03) | the way is clear | (none) |
| TURN-LT-15 | C4 (TURN-PROC-04) | the way is clear | (none) |
| TURN-LT-16 | C4 (TURN-PROC-04) | the way is clear | (none) |
| TURN-UT-05 | C6 (TURN-PROC-06) | near | visibility (at least 150 metres in both directions) |
| TURN-UT-07 | C6 (TURN-PROC-06) | traffic is clear; quickly and sharply | visibility (at least 150 metres in both directions) |

## Gold penalties not kept (2)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-02 | C1 (TURN-PROC-01), C3 (TURN-PROC-03) | Two demerit points for failing to signal. |
| TURN-UT-03 | C6 (TURN-PROC-06) | Two demerit points for prohibited turns. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
