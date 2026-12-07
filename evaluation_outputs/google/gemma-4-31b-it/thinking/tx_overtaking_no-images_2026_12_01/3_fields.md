# Field agreement: tx_overtaking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 33 of 58 (23 covered, 10 partial), 35 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 68.6% |
| | same polarity (positive vs NOT) | 88.6% |
| | same strength (MUST > SHOULD > MAY) | 91.4% |
| | stronger · weaker · not a valid modal | 1 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 7 |
| force | exact | 62.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 91.4% |
| | whole actor | 74.3% |
| evidence | block precision · recall · Jaccard | 95.0% · 76.4% · 76.1% |
| | section precision · recall · Jaccard | 99.0% · 89.4% · 88.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 26.9% · 85.7% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 16 (18.8%) |
| | extracted terms with no gold equivalent | 1 of 4 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (11)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-01 | partial (strength) | C2 (PASS-GEN-02) | MUST | SHOULD | weaker |
| PASS-GEN-06 | covered | C29 (PASS-BLIND-01) | MUST | MUST NOT | same |
| PASS-SIDE-01 | partial (strength) | C18 (PASS-SIDE-01) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C19 (PASS-SIDE-02) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C20 (PASS-SIDE-03) | MAY ONLY | MAY | same |
| PASS-SIDE-02 | partial (strength) | C21 (PASS-SIDE-04) | MAY ONLY | MAY | same |
| PASS-USER-04 | covered | C30 (PASS-TRUK-01) | MUST NOT | MUST | same |
| PASS-USER-07 | covered | C32 (PASS-TRUK-03) | MUST NOT | MUST | same |
| PASS-USER-09 | partial (condition) | C34 (PASS-TRUK-05) | MUST | MUST NOT | same |
| PASS-BEING-04 | partial (strength) | C27 (PASS-BEING-04) | MUST | SHOULD | weaker |
| PASS-BEING-06 | covered | C28 (PASS-BEING-05) | SHOULD | MUST | stronger |

## Force differences (13)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | INSTRUCTION | ADVICE |
| PASS-GEN-07 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C8 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C9 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C10 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C11 (PASS-LOC-05) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C12 (PASS-LOC-06) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-03 | C13 (PASS-LOC-07) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-03 | C22 (PASS-SIDE-05) | INSTRUCTION | REQUIREMENT |
| PASS-USER-09 | C34 (PASS-TRUK-05) | INSTRUCTION | REQUIREMENT |
| PASS-USER-10 | C23 (PASS-SIDE-06) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-04 | C27 (PASS-BEING-04) | INSTRUCTION | ADVICE |
| PASS-BEING-06 | C28 (PASS-BEING-05) | ADVICE | INSTRUCTION |

## Actor differences (head term) (3)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-09 | C34 (PASS-TRUK-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-10 | C23 (PASS-SIDE-06) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PASS-GEN-06 | C29 (PASS-BLIND-01) | 10.48, 7.53 | 7.52 | 50.0% |

## Gold vague terms not found (14)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | not safe | the time is right |
| PASS-GEN-03 | C4 (PASS-GEN-04) | the proper signal | (none) |
| PASS-GEN-04 | C5 (PASS-GEN-05) | it is necessary | (none) |
| PASS-GEN-06 | C29 (PASS-BLIND-01) | linger | (none) |
| PASS-PROC-02 | C14 (PASS-PROC-01) | the roadway is clear | (none) |
| PASS-LOC-03 | C10 (PASS-LOC-04) | hill; curve | vision is limited |
| PASS-MARK-02 | C12 (PASS-LOC-06) | not safe | (none) |
| PASS-SIDE-02 | C21 (PASS-SIDE-04) | conditions permit doing so safely | (none) |
| PASS-USER-04 | C30 (PASS-TRUK-01) | the lane is clear | (none) |
| PASS-USER-09 | C34 (PASS-TRUK-05) | the open space in front of it | (none) |
| PASS-USER-10 | C23 (PASS-SIDE-06) | a possibility | (none) |
| PASS-BEING-03 | C26 (PASS-BEING-03) | safely; as far to the right as possible | (none) |
| PASS-BEING-04 | C27 (PASS-BEING-04) | as safe and easy as possible | (none) |
| PASS-BEING-06 | C28 (PASS-BEING-05) | slightly | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| PASSING VEHICLE | (no gold equivalent) |
| BLIND SPOT | BLIND SPOT |
