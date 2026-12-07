# Field agreement: tx_overtaking_full-corpus_2026_11_28

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/tx_overtaking_full-corpus_2026_11_28.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 32 of 58 (23 covered, 9 partial), 33 gold–extracted pairs |
| Checked | 2026-12-05T21:42:33 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 69.7% |
| | same polarity (positive vs NOT) | 87.9% |
| | same strength (MUST > SHOULD > MAY) | 90.9% |
| | stronger · weaker · not a valid modal | 0 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 7 |
| force | exact | 24.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 81.8% |
| | whole actor | 81.8% |
| evidence | block precision · recall · Jaccard | 97.9% · 72.3% · 72.2% |
| | section precision · recall · Jaccard | 98.4% · 87.0% · 86.7% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 42.7% · 80.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 3 of 16 (18.8%) |
| | extracted terms with no gold equivalent | 3 of 6 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (10)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-04 | partial (strength) | C11 (PASS-PROC-03) | MUST | MAY | weaker |
| PASS-GEN-06 | covered | C17 (PASS-PROC-09) | MUST | MUST NOT | same |
| PASS-GEN-08 | partial (condition) | C3 (PASS-GEN-03) | MUST NOT | MUST | same |
| PASS-SIDE-01 | partial (strength) | C18 (PASS-SIDE-01) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C19 (PASS-SIDE-02) | MAY ONLY | MAY | same |
| PASS-SIDE-02 | partial (strength) | C20 (PASS-SIDE-03) | MAY ONLY | MAY | same |
| PASS-USER-04 | covered | C26 (PASS-USER-01) | MUST NOT | MUST | same |
| PASS-USER-07 | covered | C28 (PASS-USER-03) | MUST NOT | MUST | same |
| PASS-BEING-04 | partial (strength) | C25 (PASS-BEING-04) | MUST | SHOULD | weaker |
| PASS-BEING-05 | partial (strength) | C29 (PASS-BEING-05) | MUST | SHOULD | weaker |

## Force differences (25)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-02 | C9 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-03 | C10 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-04 | C11 (PASS-PROC-03) | INSTRUCTION | PERMISSION |
| PASS-GEN-06 | C17 (PASS-PROC-09) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-07 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-02 | C13 (PASS-PROC-05) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-03 | C13 (PASS-PROC-05) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-04 | C14 (PASS-PROC-06) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-05 | C14 (PASS-PROC-06) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C15 (PASS-PROC-07) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-07 | C16 (PASS-PROC-08) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C5 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C6 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C7 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C8 (PASS-LOC-05) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-03 | C21 (PASS-SIDE-04) | INSTRUCTION | REQUIREMENT |
| PASS-USER-04 | C26 (PASS-USER-01) | INSTRUCTION | REQUIREMENT |
| PASS-USER-05 | C26 (PASS-USER-01) | INSTRUCTION | REQUIREMENT |
| PASS-USER-06 | C27 (PASS-USER-02) | INSTRUCTION | REQUIREMENT |
| PASS-USER-07 | C28 (PASS-USER-03) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C22 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-02 | C23 (PASS-BEING-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-03 | C24 (PASS-BEING-03) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-04 | C25 (PASS-BEING-04) | INSTRUCTION | ADVICE |
| PASS-BEING-05 | C29 (PASS-BEING-05) | INSTRUCTION | ADVICE |

## Actor differences (head term) (6)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-BEING-01 | C22 (PASS-BEING-01) | DRIVER | BEING PASSED | yes (DRIVER) |
| PASS-BEING-02 | C23 (PASS-BEING-02) | DRIVER | BEING PASSED | yes (DRIVER) |
| PASS-BEING-03 | C24 (PASS-BEING-03) | DRIVER | BEING PASSED | yes (DRIVER) |
| PASS-BEING-04 | C25 (PASS-BEING-04) | DRIVER | BEING PASSED | yes (DRIVER) |
| PASS-BEING-05 | C29 (PASS-BEING-05) | DRIVER | BEING PASSED | yes (DRIVER) |
| PASS-BEING-06 | C29 (PASS-BEING-05) | DRIVER | BEING PASSED | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C10 (PASS-PROC-02) | the proper signal | (none) |
| PASS-GEN-06 | C17 (PASS-PROC-09) | linger | (none) |
| PASS-PROC-02 | C13 (PASS-PROC-05) | the roadway is clear | (none) |
| PASS-PROC-04 | C14 (PASS-PROC-06) | well ahead | (none) |
| PASS-LOC-03 | C7 (PASS-LOC-04) | hill; curve | vision is limited |
| PASS-SIDE-01 | C18 (PASS-SIDE-01), C19 (PASS-SIDE-02) | conditions permit doing so safely | (none) |
| PASS-SIDE-02 | C20 (PASS-SIDE-03) | conditions permit doing so safely | (none) |
| PASS-USER-04 | C26 (PASS-USER-01) | the lane is clear | (none) |
| PASS-BEING-03 | C24 (PASS-BEING-03) | safely | as far to the right as possible |
| PASS-BEING-06 | C29 (PASS-BEING-05) | slightly | far side of the lane |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| BEING PASSED | (no gold equivalent) |
| TWO-LANE ROAD | (no gold equivalent) |
| ONE-WAY ROAD | (no gold equivalent) |
| CYCLIST | CYCLIST |
