# Field agreement: tx_overtaking_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/tx_overtaking_full-corpus_2026_11_29.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 26 of 58 (18 covered, 8 partial), 28 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 67.9% |
| | same polarity (positive vs NOT) | 89.3% |
| | same strength (MUST > SHOULD > MAY) | 89.3% |
| | stronger · weaker · not a valid modal | 0 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 8 |
| force | exact | 67.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 85.7% |
| evidence | block precision · recall · Jaccard | 100.0% · 74.7% · 74.7% |
| | section precision · recall · Jaccard | 100.0% · 87.2% · 87.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 42.2% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 16 (18.8%) |
| | extracted terms with no gold equivalent | 1 of 4 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-04 | partial (strength) | C8 (PASS-PROC-03) | MUST | SHOULD | weaker |
| PASS-GEN-06 | partial (strength) | C23 (PASS-BLIND-01) | MUST | SHOULD NOT | weaker |
| PASS-PROC-06 | partial (action) | C12 (PASS-PROC-07) | MUST | MUST NOT | same |
| PASS-SIDE-01 | partial (strength) | C14 (PASS-SIDE-01) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C15 (PASS-SIDE-02) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C16 (PASS-SIDE-03) | MAY ONLY | MAY | same |
| PASS-SIDE-02 | partial (strength) | C17 (PASS-SIDE-04) | MAY ONLY | MAY | same |
| PASS-USER-04 | covered | C24 (PASS-USER-01) | MUST NOT | MUST | same |
| PASS-USER-05 | partial (strength) | C25 (PASS-USER-02) | MUST | SHOULD | weaker |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-04 | C8 (PASS-PROC-03) | INSTRUCTION | ADVICE |
| PASS-GEN-06 | C23 (PASS-BLIND-01) | INSTRUCTION | ADVICE |
| PASS-LOC-01 | C2 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C3 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C4 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C5 (PASS-LOC-05) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C1 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-03 | C18 (PASS-SIDE-05) | INSTRUCTION | REQUIREMENT |
| PASS-USER-05 | C25 (PASS-USER-02) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C7 (PASS-PROC-02) | the proper signal | (none) |
| PASS-GEN-04 | C8 (PASS-PROC-03) | it is necessary | (none) |
| PASS-GEN-06 | C23 (PASS-BLIND-01) | linger | (none) |
| PASS-LOC-03 | C4 (PASS-LOC-04) | hill; curve | vision is limited |
| PASS-MARK-02 | C1 (PASS-LOC-01) | not safe | (none) |
| PASS-SIDE-02 | C17 (PASS-SIDE-04) | conditions permit doing so safely | (none) |
| PASS-USER-04 | C24 (PASS-USER-01) | the lane is clear | (none) |
| PASS-BEING-03 | C21 (PASS-BEING-03) | safely; as far to the right as possible | (none) |
| PASS-BEING-04 | C22 (PASS-BEING-04) | as safe and easy as possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| NO PASSING ZONE | NO-PASSING ZONE |
| CURB | (no gold equivalent) |
