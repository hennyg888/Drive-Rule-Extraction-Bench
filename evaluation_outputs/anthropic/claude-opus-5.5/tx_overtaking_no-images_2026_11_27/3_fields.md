# Field agreement: tx_overtaking_no-images_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/tx_overtaking_no-images_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 52 of 58 (46 covered, 6 partial), 56 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 85.7% |
| | same polarity (positive vs NOT) | 89.3% |
| | same strength (MUST > SHOULD > MAY) | 96.4% |
| | stronger · weaker · not a valid modal | 0 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 5 · 3 |
| force | exact | 94.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 87.5% |
| | whole actor | 87.5% |
| evidence | block precision · recall · Jaccard | 99.4% · 92.6% · 92.1% |
| | section precision · recall · Jaccard | 99.4% · 94.2% · 93.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 56.4% · 100.0% |
| penalty | gold penalties kept | 3 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 8 of 16 (50.0%) |
| | extracted terms with no gold equivalent | 0 of 8 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (8)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-01 | partial (strength) | C2 (PASS-GEN-02) | MUST | SHOULD | weaker |
| PASS-GEN-06 | covered | C7 (PASS-GEN-07) | MUST | MUST NOT | same |
| PASS-PROC-06 | partial (exception) | C29 (PASS-PROC-07) | MUST | MUST NOT | same |
| PASS-LOC-05 | partial (strength) | C22 (PASS-MARK-08) | MUST NOT | SHOULD NOT | weaker |
| PASS-SIGN-02 | covered | C21 (PASS-MARK-07) | MUST NOT | MUST | same |
| PASS-USER-04 | covered | C44 (PASS-USER-01) | MUST NOT | MUST | same |
| PASS-USER-09 | covered | C51 (PASS-USER-08) | MUST | MUST NOT | same |
| PASS-USER-17 | covered | C50 (PASS-USER-07) | MUST NOT | MUST | same |

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | INSTRUCTION | ADVICE |
| PASS-LOC-05 | C22 (PASS-MARK-08) | REQUIREMENT | ADVICE |
| PASS-SIGN-01 | C10 (PASS-LOC-01) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (7)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-09 | C8 (PASS-GEN-08) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-01 | C15 (PASS-MARK-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-01 | C18 (PASS-MARK-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-03 | C17 (PASS-MARK-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-01 | C31 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-02 | C32 (PASS-SIDE-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-03 | C33 (PASS-SIDE-03) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (13)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | not safe | the time is right |
| PASS-GEN-03 | C4 (PASS-GEN-04) | the proper signal | (none) |
| PASS-GEN-06 | C7 (PASS-GEN-07) | linger | (none) |
| PASS-PROC-01 | C23 (PASS-PROC-01) | see ahead clearly | enough distance |
| PASS-PROC-02 | C24 (PASS-PROC-02) | the roadway is clear | (none) |
| PASS-LOC-03 | C13 (PASS-LOC-04) | hill; curve | vision is limited |
| PASS-SIGN-02 | C21 (PASS-MARK-07) | the curve or winding section ahead | (none) |
| PASS-SIDE-02 | C32 (PASS-SIDE-02) | conditions permit doing so safely | (none) |
| PASS-USER-03 | C53 (PASS-USER-10) | with caution; safely | if possible |
| PASS-USER-04 | C44 (PASS-USER-01) | the lane is clear | (none) |
| PASS-USER-08 | C48 (PASS-USER-05) | having passed a TRUCK | (none) |
| PASS-USER-09 | C51 (PASS-USER-08) | the open space in front of it | (none) |
| PASS-BEING-03 | C36 (PASS-BEING-03) | safely; as far to the right as possible | (none) |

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
| SHARED LEFT-TURN LANE | CENTER LEFT-TURN LANE |
| CYCLIST | CYCLIST |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
