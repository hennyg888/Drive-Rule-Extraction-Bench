# Field agreement: ca_overtaking_full-corpus_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_overtaking_full-corpus_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 37 of 52 (26 covered, 11 partial), 43 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 79.1% |
| | same polarity (positive vs NOT) | 90.7% |
| | same strength (MUST > SHOULD > MAY) | 90.7% |
| | stronger · weaker · not a valid modal | 0 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 6 |
| force | exact | 83.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 34.9% |
| | whole actor | 34.9% |
| evidence | block precision · recall · Jaccard | 95.0% · 76.2% · 74.0% |
| | section precision · recall · Jaccard | 97.3% · 90.1% · 90.1% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 36.2% · 80.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 16 (31.2%) |
| | extracted terms with no gold equivalent | 3 of 8 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-02 | covered | C3 (PASS-GEN-03) | SHOULD NOT | SHOULD | same |
| PASS-MARK-02 | partial (exception) | C12 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-USER-03 | covered | C27 (PASS-USER-04) | MUST | MUST NOT | same |
| PASS-USER-04 | partial (strength) | C28 (PASS-USER-05) | MAY ONLY | MAY | same |
| PASS-USER-07 | partial (strength) | C32 (PASS-USER-09) | MUST | SHOULD | weaker |
| PASS-USER-08 | covered | C33 (PASS-USER-10) | MUST | MUST NOT | same |
| PASS-USER-11 | partial (strength) | C37 (PASS-USER-14) | MUST | SHOULD | weaker |
| PASS-USER-12 | partial (strength) | C37 (PASS-USER-14) | MUST | SHOULD | weaker |
| PASS-BEING-06 | partial (strength) | C40 (PASS-BEING-03) | MUST | SHOULD | weaker |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-LOC-06 | C15 (PASS-MARK-05) | INSTRUCTION | REQUIREMENT |
| PASS-USER-07 | C32 (PASS-USER-09) | INSTRUCTION | ADVICE |
| PASS-USER-08 | C33 (PASS-USER-10) | REQUIREMENT | INSTRUCTION |
| PASS-USER-11 | C37 (PASS-USER-14) | INSTRUCTION | ADVICE |
| PASS-USER-12 | C37 (PASS-USER-14) | INSTRUCTION | ADVICE |
| PASS-USER-19 | C24 (PASS-USER-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-06 | C40 (PASS-BEING-03) | INSTRUCTION | ADVICE |

## Actor differences (head term) (28)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-02 | C3 (PASS-GEN-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-03 | C4 (PASS-GEN-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-04 | C8 (PASS-GEN-08) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-05 | C1 (PASS-GEN-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-03 | C14 (PASS-MARK-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-01 | C5 (PASS-GEN-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C6 (PASS-GEN-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-03 | C7 (PASS-GEN-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-07 | C16 (PASS-SIGN-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C17 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C18 (PASS-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C19 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C20 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C21 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C9 (PASS-GEN-09) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C22 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-02 | C23 (PASS-SIDE-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-02 | C25 (PASS-USER-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-03 | C26 (PASS-USER-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-03 | C27 (PASS-USER-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-05 | C29 (PASS-USER-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C32 (PASS-USER-09) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C33 (PASS-USER-10) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C24 (PASS-USER-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-09 | C34 (PASS-USER-11) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-12 | C37 (PASS-USER-14) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-19 | C24 (PASS-USER-01) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PASS-USER-19 | C24 (PASS-USER-01) | 13.110, 13.111, 13.112, 13.113, 13.114 | 10.70, 10.71 | 0.0% |

## Gold vague terms not found (18)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | approaching | enough space |
| PASS-GEN-03 | C4 (PASS-GEN-04) | road conditions that may cause other vehicles to move into the PASSER's lane | (none) |
| PASS-LOC-01 | C5 (PASS-GEN-05) | approaching a hill or curve | (none) |
| PASS-LOC-03 | C7 (PASS-GEN-07) | at crossroads or driveways | (none) |
| PASS-PROC-01 | C17 (PASS-PROC-01), C18 (PASS-PROC-02), C19 (PASS-PROC-03), C20 (PASS-PROC-04), C21 (PASS-PROC-05) | open highway | (none) |
| PASS-SIDE-01 | C22 (PASS-SIDE-01) | safely; open highway | it is safe to pass on the right |
| PASS-USER-05 | C29 (PASS-USER-06) | so close to the right side | (none) |
| PASS-USER-07 | C32 (PASS-USER-09) | safely | (none) |
| PASS-USER-10 | C36 (PASS-USER-13) | approaching | be careful |
| PASS-USER-11 | C37 (PASS-USER-14) | slow down; plenty of space | as much of the left lane as is safe |
| PASS-USER-12 | C37 (PASS-USER-14) | steady flow of oncoming vehicles | as much of the left lane as is safe |
| PASS-USER-19 | C24 (PASS-USER-01) | leave space | (none) |
| PASS-COND-01 | C10 (PASS-GEN-10) | heavy | absolutely necessary |
| PASS-BEING-03 | C38 (PASS-BEING-01) | passing is unsafe | driving slowly |
| PASS-BEING-04 | C42 (PASS-BEING-05) | wishes to drive faster; move to the right | close behind |
| PASS-BEING-06 | C40 (PASS-BEING-03) | it is possible | more room |
| PASS-BEING-07 | C41 (PASS-BEING-04) | a position that allows vehicles to pass | it is safe |
| PASS-BEING-10 | C39 (PASS-BEING-02) | it is possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| MOTORCYCLIST | MOTORCYCLIST |
| LARGE VEHICLE | LARGE VEHICLE |
| TAILGATER | (no gold equivalent) |
| SAFETY ZONE | SAFETY ZONE |
| DO NOT PASS SIGN | (no gold equivalent) |
| BIKE LANE | (no gold equivalent) |
