# Field agreement: tx_overtaking_full-corpus_2026_11_28

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/tx_overtaking_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 55 of 58 (49 covered, 6 partial), 62 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 83.9% |
| | same polarity (positive vs NOT) | 90.3% |
| | same strength (MUST > SHOULD > MAY) | 96.8% |
| | stronger · weaker · not a valid modal | 2 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 7 · 3 |
| force | exact | 95.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 79.0% |
| | whole actor | 75.8% |
| evidence | block precision · recall · Jaccard | 69.1% · 96.5% · 67.3% |
| | section precision · recall · Jaccard | 80.2% · 96.4% · 78.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 69.2% · 62.6% |
| penalty | gold penalties kept | 3 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 7 of 16 (43.8%) |
| | extracted terms with no gold equivalent | 2 of 9 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (10)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-06 | covered | C29 (PASS-PROC-10) | MUST | MUST NOT | same |
| PASS-PROC-07 | covered | C29 (PASS-PROC-10) | MUST | MUST NOT | same |
| PASS-SIDE-01 | partial (strength) | C32 (PASS-SIDE-01) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C33 (PASS-SIDE-02) | MAY ONLY | MAY | same |
| PASS-USER-04 | covered | C52 (PASS-TRUCK-01) | MUST NOT | MUST | same |
| PASS-USER-09 | covered | C63 (PASS-TRUCK-12) | MUST | MUST NOT | same |
| PASS-USER-11 | covered | C62 (PASS-TRUCK-11) | MUST | MUST NOT | same |
| PASS-USER-13 | covered | C65 (PASS-USER-02) | MUST | MUST NOT | same |
| PASS-USER-14 | covered | C70 (PASS-CYCLE-02) | MAY | MUST | stronger |
| PASS-BEING-10 | partial (strength) | C60 (PASS-TRUCK-09) | SHOULD | MUST | stronger |

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-SIGN-02 | C8 (PASS-WARN-01) | REQUIREMENT | INSTRUCTION |
| PASS-USER-14 | C70 (PASS-CYCLE-02) | PERMISSION | REQUIREMENT |
| PASS-BEING-10 | C60 (PASS-TRUCK-09) | ADVICE | INSTRUCTION |

## Actor differences (head term) (13)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-01 | C4 (PASS-LOC-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C5 (PASS-LOC-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C6 (PASS-LOC-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-04 | C7 (PASS-LOC-07) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C9 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C10 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-03 | C10 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-03 | C51 (PASS-STOP-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-09 | C63 (PASS-TRUCK-12) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-10 | C61 (PASS-TRUCK-10) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-11 | C62 (PASS-TRUCK-11) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C65 (PASS-USER-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-17 | C62 (PASS-TRUCK-11) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C20 (PASS-PROC-01) | the proper signal | (none) |
| PASS-GEN-06 | C31 (PASS-PROC-12) | linger | (none) |
| PASS-LOC-03 | C6 (PASS-LOC-06) | hill; curve | where vision is limited |
| PASS-SIGN-02 | C8 (PASS-WARN-01) | the curve or winding section ahead | (none) |
| PASS-SIDE-01 | C32 (PASS-SIDE-01), C33 (PASS-SIDE-02) | conditions permit doing so safely | passing on the right is safe; passing on the right is safe |
| PASS-SIDE-02 | C34 (PASS-SIDE-03) | conditions permit doing so safely | passing on the right is safe |
| PASS-USER-03 | C51 (PASS-STOP-05) | safely | with caution; if possible |
| PASS-USER-08 | C57 (PASS-TRUCK-06) | having passed a TRUCK | just after |
| PASS-USER-13 | C65 (PASS-USER-02) | near a MOTORCYCLE | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| BLIND SPOT | BLIND SPOT |
| NO-PASSING ZONE | NO-PASSING ZONE |
| YIELD | (no gold equivalent) |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| CYCLIST | CYCLIST |
| MOTORCYCLIST | (no gold equivalent) |
