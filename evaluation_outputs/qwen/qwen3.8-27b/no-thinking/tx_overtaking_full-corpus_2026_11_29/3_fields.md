# Field agreement: tx_overtaking_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/tx_overtaking_full-corpus_2026_11_29.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 20 of 58 (9 covered, 11 partial), 20 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 75.0% |
| | same polarity (positive vs NOT) | 90.0% |
| | same strength (MUST > SHOULD > MAY) | 85.0% |
| | stronger · weaker · not a valid modal | 0 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 4 |
| force | exact | 55.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 90.0% |
| | whole actor | 90.0% |
| evidence | block precision · recall · Jaccard | 57.7% · 68.7% · 45.1% |
| | section precision · recall · Jaccard | 90.0% · 85.8% · 75.8% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 30.0% · 60.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 16 (25.0%) |
| | extracted terms with no gold equivalent | 1 of 5 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-06 | partial (strength) | C9 (OVRT-SPOT-01) | MUST | SHOULD NOT | weaker |
| PASS-SIDE-01 | partial (condition) | C5 (OVRT-SIDE-01) | MAY ONLY | MAY | same |
| PASS-USER-06 | partial (strength) | C10 (OVRT-TRUCK-01) | MUST | SHOULD | weaker |
| PASS-USER-07 | covered | C11 (OVRT-TRUCK-02) | MUST NOT | MUST | same |
| PASS-BEING-03 | partial (strength) | C8 (OVRT-BEING-02) | MUST | SHOULD | weaker |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-06 | C9 (OVRT-SPOT-01) | INSTRUCTION | ADVICE |
| PASS-LOC-01 | C2 (OVRT-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C2 (OVRT-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C2 (OVRT-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C2 (OVRT-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C2 (OVRT-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-03 | C6 (OVRT-SIDE-02) | INSTRUCTION | REQUIREMENT |
| PASS-USER-06 | C10 (OVRT-TRUCK-01) | INSTRUCTION | ADVICE |
| PASS-BEING-03 | C8 (OVRT-BEING-02) | INSTRUCTION | ADVICE |

## Actor differences (head term) (2)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-SIDE-01 | C5 (OVRT-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-03 | C6 (OVRT-SIDE-02) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C3 (OVRT-PROC-01) | the proper signal | the way is clear |
| PASS-GEN-06 | C9 (OVRT-SPOT-01) | linger | (none) |
| PASS-PROC-06 | C4 (OVRT-PROC-02) | safely cleared | (none) |
| PASS-LOC-03 | C2 (OVRT-LOC-01) | hill; curve; vision is limited | (none) |
| PASS-MARK-02 | C2 (OVRT-LOC-01) | not safe | (none) |
| PASS-USER-06 | C10 (OVRT-TRUCK-01) | as quickly as possible | (none) |
| PASS-BEING-03 | C8 (OVRT-BEING-02) | safely; as far to the right as possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| PASSED VEHICLE | (no gold equivalent) |
| NO PASSING ZONE | NO-PASSING ZONE |
| BLIND SPOT | BLIND SPOT |
