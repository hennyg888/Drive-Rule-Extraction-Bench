# Field agreement: tx_overtaking_full-corpus_2026_11_28

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/tx_overtaking_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 56 of 58 (49 covered, 7 partial), 66 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 84.9% |
| | same polarity (positive vs NOT) | 87.9% |
| | same strength (MUST > SHOULD > MAY) | 95.5% |
| | stronger · weaker · not a valid modal | 2 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 6 · 4 |
| force | exact | 84.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 62.1% |
| | whole actor | 60.6% |
| evidence | block precision · recall · Jaccard | 64.1% · 95.2% · 62.7% |
| | section precision · recall · Jaccard | 80.9% · 94.6% · 78.5% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 61.1% · 44.3% |
| penalty | gold penalties kept | 2 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 7 of 16 (43.8%) |
| | extracted terms with no gold equivalent | 1 of 8 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (10)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-05 | partial (strength) | C22 (PASS-PROC-04) | SHOULD NOT | MUST NOT | stronger |
| PASS-GEN-06 | covered | C28 (PASS-PROC-10) | MUST | MUST NOT | same |
| PASS-MARK-02 | covered | C19 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-USER-02 | covered | C44 (PASS-STOP-02) | MUST NOT | MUST | same |
| PASS-USER-04 | covered | C48 (PASS-TRK-01) | MUST NOT | MUST | same |
| PASS-USER-09 | partial (condition) | C58 (PASS-TRK-11) | MUST | MUST NOT | same |
| PASS-USER-09 | partial (condition) | C59 (PASS-TRK-12) | MUST | SHOULD NOT | weaker |
| PASS-USER-11 | covered | C57 (PASS-TRK-10) | MUST | MUST NOT | same |
| PASS-USER-13 | covered | C63 (PASS-USER-04) | MUST | MUST NOT | same |
| PASS-BEING-10 | partial (strength) | C20 (PASS-PROC-02) | SHOULD | MUST | stronger |

## Force differences (10)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-05 | C22 (PASS-PROC-04) | ADVICE | INSTRUCTION |
| PASS-MARK-02 | C10 (PASS-MARK-10) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-03 | C10 (PASS-MARK-10) | INSTRUCTION | REQUIREMENT |
| PASS-SIGN-02 | C1 (PASS-MARK-01) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C2 (PASS-MARK-02) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C3 (PASS-MARK-03) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C4 (PASS-MARK-04) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C5 (PASS-MARK-05) | REQUIREMENT | INSTRUCTION |
| PASS-USER-09 | C59 (PASS-TRK-12) | INSTRUCTION | ADVICE |
| PASS-BEING-10 | C20 (PASS-PROC-02) | ADVICE | INSTRUCTION |

## Actor differences (head term) (25)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-02 | C19 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-03 | C20 (PASS-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-04 | C21 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-05 | C22 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-06 | C28 (PASS-PROC-10) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-09 | C38 (PASS-HWY-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C23 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C23 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-03 | C20 (PASS-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-04 | C23 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-05 | C24 (PASS-PROC-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-06 | C25 (PASS-PROC-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-06 | C26 (PASS-PROC-08) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-07 | C26 (PASS-PROC-08) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-07 | C27 (PASS-PROC-09) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-01 | C9 (PASS-MARK-09) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C29 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-02 | C29 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-03 | C30 (PASS-SIDE-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-04 | C48 (PASS-TRK-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-05 | C49 (PASS-TRK-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-06 | C51 (PASS-TRK-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C52 (PASS-TRK-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C53 (PASS-TRK-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-12 | C67 (PASS-USER-08) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PASS-BEING-10 | C20 (PASS-PROC-02) | 10.115 | 10.158, 15.78, 7.11, 7.3, 7.31, 7.35, 7.39, 7.4 | 0.0% |

## Gold vague terms not found (12)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C19 (PASS-PROC-01) | the time is right | the pass is safe; the way is clear |
| PASS-GEN-03 | C20 (PASS-PROC-02) | the proper signal | in plenty of time; easily see it |
| PASS-GEN-05 | C22 (PASS-PROC-04) | too quickly | cut into the other driver's lane of traffic |
| PASS-GEN-06 | C28 (PASS-PROC-10) | linger | (none) |
| PASS-LOC-03 | C16 (PASS-LOC-03) | hill; curve | where vision is limited |
| PASS-SIGN-02 | C1 (PASS-MARK-01), C2 (PASS-MARK-02), C3 (PASS-MARK-03), C4 (PASS-MARK-04), C5 (PASS-MARK-05) | the curve or winding section ahead | (none) |
| PASS-SIDE-01 | C29 (PASS-SIDE-01) | conditions permit doing so safely | the pass can be made safely |
| PASS-SIDE-02 | C29 (PASS-SIDE-01) | conditions permit doing so safely | the pass can be made safely |
| PASS-USER-03 | C47 (PASS-STOP-05) | safely | with caution; if possible |
| PASS-USER-08 | C53 (PASS-TRK-06) | having passed a TRUCK | has just been completed |
| PASS-USER-09 | C58 (PASS-TRK-11), C59 (PASS-TRK-12) | the open space in front of it | cut in front of the truck |
| PASS-USER-13 | C63 (PASS-USER-04) | near a MOTORCYCLE | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-SIGN-02 | C1 (PASS-MARK-01), C2 (PASS-MARK-02), C3 (PASS-MARK-03), C4 (PASS-MARK-04), C5 (PASS-MARK-05) | A fine of $1 to $200, doubled in a work zone with workers present. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| BLIND SPOT | BLIND SPOT |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| NO-PASSING ZONE | NO-PASSING ZONE |
| SHARED LEFT-TURN LANE | CENTER LEFT-TURN LANE |
| TRUCK | TRUCK |
| YIELD | (no gold equivalent) |
