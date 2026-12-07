# Field agreement: tx_overtaking_full-corpus_2026_11_21

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/tx_overtaking_full-corpus_2026_11_21.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 52 of 58 (44 covered, 8 partial), 52 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 88.5% |
| | same polarity (positive vs NOT) | 92.3% |
| | same strength (MUST > SHOULD > MAY) | 98.1% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 3 |
| force | exact | 96.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 98.1% · 93.4% · 91.4% |
| | section precision · recall · Jaccard | 100.0% · 94.2% · 94.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 57.4% · 100.0% |
| penalty | gold penalties kept | 2 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 14 of 16 (87.5%) |
| | extracted terms with no gold equivalent | 0 of 14 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-01 | partial (strength) | C1 (PASS-GEN-01) | MUST | SHOULD | weaker |
| PASS-GEN-06 | covered | C6 (PASS-GEN-06) | MUST | MUST NOT | same |
| PASS-SIDE-02 | partial (strength) | C28 (PASS-SIDE-02) | MAY ONLY | MAY | same |
| PASS-USER-09 | covered | C38 (PASS-USER-09) | MUST | MUST NOT | same |
| PASS-USER-13 | covered | C42 (PASS-USER-13) | MUST | MUST NOT | same |
| PASS-USER-17 | partial (condition) | C40 (PASS-USER-11) | MUST NOT | MUST | same |

## Force differences (2)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | INSTRUCTION | ADVICE |
| PASS-SIGN-02 | C26 (PASS-SIGN-02) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (13)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C3 (PASS-GEN-03) | the proper signal | (none) |
| PASS-GEN-06 | C6 (PASS-GEN-06) | linger | (none) |
| PASS-PROC-01 | C10 (PASS-PROC-01) | see ahead clearly | enough distance |
| PASS-PROC-02 | C11 (PASS-PROC-02) | the roadway is clear | (none) |
| PASS-LOC-03 | C19 (PASS-LOC-03) | hill; curve | vision is limited |
| PASS-SIGN-02 | C26 (PASS-SIGN-02) | the curve or winding section ahead | (none) |
| PASS-SIDE-02 | C28 (PASS-SIDE-02) | conditions permit doing so safely | (none) |
| PASS-USER-03 | C32 (PASS-USER-03) | safely | with caution; if possible |
| PASS-USER-04 | C33 (PASS-USER-04) | the lane is clear | (none) |
| PASS-USER-08 | C37 (PASS-USER-08) | having passed a TRUCK | (none) |
| PASS-USER-09 | C38 (PASS-USER-09) | the open space in front of it | (none) |
| PASS-USER-13 | C42 (PASS-USER-13) | near a MOTORCYCLE | (none) |
| PASS-BEING-03 | C46 (PASS-BEING-03) | safely; as far to the right as possible | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-SIGN-02 | C26 (PASS-SIGN-02) | A fine of $1 to $200, doubled in a work zone with workers present. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| DRIVER | DRIVER |
| NO-PASSING ZONE | NO-PASSING ZONE |
| BROKEN LINE | BROKEN LINE |
| SOLID YELLOW LINE | SOLID YELLOW LINE |
| DOUBLE YELLOW LINE | DOUBLE YELLOW LINE |
| BLIND SPOT | BLIND SPOT |
| CENTER LEFT-TURN LANE | CENTER LEFT-TURN LANE |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| HIGHWAY | HIGHWAY |
| CYCLIST | CYCLIST |
| MOTORCYCLE | MOTORCYCLE |
| TRUCK | TRUCK |
