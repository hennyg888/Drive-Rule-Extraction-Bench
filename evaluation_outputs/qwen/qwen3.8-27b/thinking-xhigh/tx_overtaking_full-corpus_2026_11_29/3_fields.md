# Field agreement: tx_overtaking_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/tx_overtaking_full-corpus_2026_11_29.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 48 of 58 (41 covered, 7 partial), 53 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 83.0% |
| | same polarity (positive vs NOT) | 88.7% |
| | same strength (MUST > SHOULD > MAY) | 92.5% |
| | stronger · weaker · not a valid modal | 0 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 5 · 4 |
| force | exact | 88.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 56.6% |
| | whole actor | 50.9% |
| evidence | block precision · recall · Jaccard | 95.5% · 85.3% · 81.8% |
| | section precision · recall · Jaccard | 100.0% · 87.5% · 87.5% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 44.9% · 73.3% |
| penalty | gold penalties kept | 2 of 2 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 16 (31.2%) |
| | extracted terms with no gold equivalent | 2 of 7 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-08 | partial (strength) | C28 (PASS-BEING-02) | MUST NOT | SHOULD | weaker |
| PASS-SIDE-02 | partial (strength) | C25 (PASS-SIDE-02) | MAY ONLY | MAY | same |
| PASS-USER-01 | covered | C55 (PASS-USER-03) | MUST | MAY | weaker |
| PASS-USER-04 | covered | C36 (PASS-TRUCK-01) | MUST NOT | MUST | same |
| PASS-USER-06 | covered | C39 (PASS-TRUCK-04) | MUST | MUST NOT | same |
| PASS-USER-07 | partial (condition) | C41 (PASS-TRUCK-06) | MUST NOT | MAY | weaker |
| PASS-USER-09 | covered | C51 (PASS-TRUCK-16) | MUST | MUST NOT | same |
| PASS-USER-13 | covered | C57 (PASS-USER-05) | MUST | MUST NOT | same |
| PASS-BEING-05 | partial (strength) | C44 (PASS-TRUCK-09) | MUST | SHOULD | weaker |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-08 | C28 (PASS-BEING-02) | REQUIREMENT | ADVICE |
| PASS-MARK-02 | C12 (PASS-MARK-06) | INSTRUCTION | REQUIREMENT |
| PASS-USER-01 | C55 (PASS-USER-03) | REQUIREMENT | PERMISSION |
| PASS-USER-07 | C41 (PASS-TRUCK-06) | INSTRUCTION | PERMISSION |
| PASS-USER-14 | C58 (PASS-USER-06) | PERMISSION | REQUIREMENT |
| PASS-BEING-05 | C44 (PASS-TRUCK-09) | INSTRUCTION | ADVICE |

## Actor differences (head term) (23)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-02 | C14 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-03 | C15 (PASS-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-04 | C16 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-05 | C17 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-06 | C22 (PASS-PROC-09) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-09 | C34 (PASS-BEING-08) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C18 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C18 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-03 | C18 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-04 | C19 (PASS-PROC-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-05 | C19 (PASS-PROC-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-06 | C20 (PASS-PROC-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-07 | C21 (PASS-PROC-08) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-01 | C10 (PASS-MARK-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C24 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-02 | C25 (PASS-SIDE-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-03 | C26 (PASS-SIDE-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-04 | C36 (PASS-TRUCK-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-05 | C37 (PASS-TRUCK-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-06 | C39 (PASS-TRUCK-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-06 | C40 (PASS-TRUCK-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C41 (PASS-TRUCK-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C42 (PASS-TRUCK-07) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (14)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C15 (PASS-PROC-02) | the proper signal | (none) |
| PASS-GEN-06 | C22 (PASS-PROC-09) | linger | (none) |
| PASS-PROC-01 | C18 (PASS-PROC-05) | see ahead clearly | enough distance |
| PASS-PROC-02 | C18 (PASS-PROC-05) | the roadway is clear | enough distance |
| PASS-PROC-06 | C20 (PASS-PROC-07) | safely cleared | (none) |
| PASS-LOC-03 | C5 (PASS-LOC-04) | hill; curve | vision is limited |
| PASS-MARK-02 | C12 (PASS-MARK-06) | not safe | (none) |
| PASS-SIDE-02 | C25 (PASS-SIDE-02) | conditions permit doing so safely | (none) |
| PASS-USER-08 | C42 (PASS-TRUCK-07) | having passed a TRUCK | (none) |
| PASS-USER-09 | C51 (PASS-TRUCK-16), C52 (PASS-TRUCK-17) | the open space in front of it | (none) |
| PASS-USER-10 | C48 (PASS-TRUCK-13) | a possibility | (none) |
| PASS-USER-13 | C56 (PASS-USER-04), C57 (PASS-USER-05) | near a MOTORCYCLE | (none) |
| PASS-BEING-03 | C31 (PASS-BEING-05) | safely | as far to the right as possible; keeping the move safe |
| PASS-BEING-06 | C44 (PASS-TRUCK-09) | slightly | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| OVERTAKEN VEHICLE | (no gold equivalent) |
| NO PASSING ZONE | NO-PASSING ZONE |
| BLIND SPOT | BLIND SPOT |
| LEGAL PASSING ZONE | (no gold equivalent) |
| LARGE TRUCK | TRUCK |
| CYCLIST | CYCLIST |
