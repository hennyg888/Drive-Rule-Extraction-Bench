# Field agreement: tx_overtaking_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/tx_overtaking_full-corpus_2026_11_29.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 24 of 58 (13 covered, 11 partial), 28 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 64.3% |
| | same polarity (positive vs NOT) | 92.9% |
| | same strength (MUST > SHOULD > MAY) | 75.0% |
| | stronger · weaker · not a valid modal | 1 · 6 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 10 |
| force | exact | 14.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 85.7% |
| | whole actor | 85.7% |
| evidence | block precision · recall · Jaccard | 94.8% · 64.4% · 63.7% |
| | section precision · recall · Jaccard | 97.9% · 84.7% · 82.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 32.2% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 16 (31.2%) |
| | extracted terms with no gold equivalent | 0 of 5 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (10)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-04 | partial (strength) | C11 (PASS-PROC-06) | MUST | SHOULD | weaker |
| PASS-GEN-05 | partial (strength) | C12 (PASS-PROC-07) | SHOULD NOT | MUST | stronger |
| PASS-GEN-06 | partial (strength) | C30 (PASS-BLIND-01) | MUST | SHOULD NOT | weaker |
| PASS-GEN-07 | partial (condition) | C6 (PASS-PROC-01) | MUST | MAY | weaker |
| PASS-GEN-07 | partial (condition) | C7 (PASS-PROC-02) | MUST | MAY | weaker |
| PASS-GEN-07 | partial (condition) | C8 (PASS-PROC-03) | MUST | MAY | weaker |
| PASS-SIDE-01 | partial (strength) | C22 (PASS-SIDE-01) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C23 (PASS-SIDE-02) | MAY ONLY | MAY | same |
| PASS-SIDE-02 | partial (strength) | C24 (PASS-SIDE-03) | MAY ONLY | MAY | same |
| PASS-BEING-03 | partial (strength) | C28 (PASS-BEING-03) | MUST | SHOULD | weaker |

## Force differences (24)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-02 | C9 (PASS-PROC-04) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-03 | C10 (PASS-PROC-05) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-04 | C11 (PASS-PROC-06) | INSTRUCTION | ADVICE |
| PASS-GEN-05 | C12 (PASS-PROC-07) | ADVICE | REQUIREMENT |
| PASS-GEN-06 | C30 (PASS-BLIND-01) | INSTRUCTION | ADVICE |
| PASS-GEN-07 | C17 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-07 | C6 (PASS-PROC-01) | INSTRUCTION | PERMISSION |
| PASS-GEN-07 | C7 (PASS-PROC-02) | INSTRUCTION | PERMISSION |
| PASS-GEN-07 | C8 (PASS-PROC-03) | INSTRUCTION | PERMISSION |
| PASS-PROC-02 | C13 (PASS-PROC-08) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-04 | C14 (PASS-PROC-09) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C15 (PASS-PROC-10) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-07 | C16 (PASS-PROC-11) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C2 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C3 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C4 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C5 (PASS-LOC-05) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C19 (PASS-MARK-03) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-03 | C21 (PASS-MARK-05) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-03 | C25 (PASS-SIDE-04) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C26 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-02 | C27 (PASS-BEING-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-03 | C28 (PASS-BEING-03) | INSTRUCTION | ADVICE |
| PASS-BEING-04 | C29 (PASS-BEING-04) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (4)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-SIDE-01 | C22 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C23 (PASS-SIDE-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-02 | C24 (PASS-SIDE-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-03 | C25 (PASS-SIDE-04) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PASS-MARK-03 | C21 (PASS-MARK-05) | 6.197, 6.198 | 6.196 | 100.0% |

## Gold vague terms not found (11)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C10 (PASS-PROC-05) | the proper signal | (none) |
| PASS-GEN-05 | C12 (PASS-PROC-07) | too quickly | (none) |
| PASS-GEN-06 | C30 (PASS-BLIND-01) | linger | (none) |
| PASS-PROC-02 | C13 (PASS-PROC-08) | the roadway is clear | (none) |
| PASS-PROC-04 | C14 (PASS-PROC-09) | well ahead | (none) |
| PASS-PROC-06 | C15 (PASS-PROC-10) | safely cleared | (none) |
| PASS-LOC-03 | C4 (PASS-LOC-04) | hill; curve | any place where vision is limited |
| PASS-MARK-02 | C19 (PASS-MARK-03) | not safe | (none) |
| PASS-SIDE-01 | C22 (PASS-SIDE-01), C23 (PASS-SIDE-02) | conditions permit doing so safely | (none) |
| PASS-SIDE-02 | C24 (PASS-SIDE-03) | conditions permit doing so safely | (none) |
| PASS-BEING-03 | C28 (PASS-BEING-03) | safely | as far to the right as possible |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| DRIVER | DRIVER |
| BROKEN LINE | BROKEN LINE |
| SOLID YELLOW LINE | SOLID YELLOW LINE |
