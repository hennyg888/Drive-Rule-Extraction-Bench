# Field agreement: tx_overtaking_full-corpus_2026_11_28

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/tx_overtaking_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 56 of 58 (47 covered, 9 partial), 68 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 76.5% |
| | same polarity (positive vs NOT) | 83.8% |
| | same strength (MUST > SHOULD > MAY) | 97.1% |
| | stronger · weaker · not a valid modal | 2 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 10 · 6 |
| force | exact | 86.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 89.7% |
| | whole actor | 89.7% |
| evidence | block precision · recall · Jaccard | 63.1% · 94.2% · 61.2% |
| | section precision · recall · Jaccard | 85.0% · 93.2% · 80.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 67.9% · 57.2% |
| penalty | gold penalties kept | 2 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 8 of 16 (50.0%) |
| | extracted terms with no gold equivalent | 1 of 9 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (16)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-05 | partial (strength) | C31 (PASS-PROC-04) | SHOULD NOT | MUST NOT | stronger |
| PASS-SIGN-02 | covered | C7 (PASS-LOC-01) | MUST NOT | MUST | same |
| PASS-SIGN-02 | covered | C8 (PASS-LOC-02) | MUST NOT | MUST | same |
| PASS-SIGN-02 | covered | C9 (PASS-LOC-03) | MUST NOT | MUST | same |
| PASS-SIGN-02 | covered | C10 (PASS-LOC-04) | MUST NOT | MUST | same |
| PASS-SIGN-02 | covered | C11 (PASS-LOC-05) | MUST NOT | MUST | same |
| PASS-SIGN-02 | covered | C12 (PASS-LOC-06) | MUST NOT | MUST | same |
| PASS-SIDE-01 | partial (condition) | C37 (PASS-SIDE-02) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (condition) | C38 (PASS-SIDE-03) | MAY ONLY | MAY | same |
| PASS-SIDE-02 | partial (strength) | C39 (PASS-SIDE-04) | MAY ONLY | MAY | same |
| PASS-USER-04 | covered | C49 (PASS-TRUCK-01) | MUST NOT | MUST | same |
| PASS-USER-09 | partial (condition) | C61 (PASS-TRUCK-13) | MUST | MUST NOT | same |
| PASS-USER-13 | covered | C62 (PASS-USER-01) | MUST | MUST NOT | same |
| PASS-USER-17 | covered | C60 (PASS-TRUCK-12) | MUST NOT | MUST | same |
| PASS-BEING-01 | covered | C42 (PASS-BEING-02) | MUST NOT | MUST | same |
| PASS-BEING-10 | partial (strength) | C58 (PASS-TRUCK-10) | SHOULD | MUST | stronger |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-05 | C31 (PASS-PROC-04) | ADVICE | INSTRUCTION |
| PASS-MARK-02 | C17 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-SIGN-02 | C7 (PASS-LOC-01) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C8 (PASS-LOC-02) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C9 (PASS-LOC-03) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C10 (PASS-LOC-04) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C11 (PASS-LOC-05) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C12 (PASS-LOC-06) | REQUIREMENT | INSTRUCTION |
| PASS-BEING-10 | C58 (PASS-TRUCK-10) | ADVICE | INSTRUCTION |

## Actor differences (head term) (7)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C28 (PASS-PROC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-GEN-09 | C27 (PASS-LANE-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-03 | C6 (PASS-STOP-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-10 | C59 (PASS-TRUCK-11) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-11 | C60 (PASS-TRUCK-12) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C62 (PASS-USER-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-17 | C60 (PASS-TRUCK-12) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C28 (PASS-PROC-01) | not safe; the time is right | the way is clear |
| PASS-GEN-03 | C29 (PASS-PROC-02) | the proper signal | in plenty of time; easily see it |
| PASS-GEN-05 | C31 (PASS-PROC-04) | too quickly | safe to change lanes |
| PASS-LOC-03 | C15 (PASS-LOC-09) | hill; curve | vision is limited |
| PASS-MARK-02 | C17 (PASS-MARK-01) | not safe | (none) |
| PASS-SIGN-02 | C7 (PASS-LOC-01), C8 (PASS-LOC-02), C9 (PASS-LOC-03), C10 (PASS-LOC-04), C11 (PASS-LOC-05), C12 (PASS-LOC-06) | the curve or winding section ahead | slow down; slow down; slowly and carefully; slow down; slow down; slow down |
| PASS-USER-08 | C55 (PASS-TRUCK-07) | having passed a TRUCK | (none) |
| PASS-USER-09 | C61 (PASS-TRUCK-13) | the open space in front of it | the truck's stopping space |
| PASS-USER-13 | C62 (PASS-USER-01) | near a MOTORCYCLE | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-SIGN-02 | C7 (PASS-LOC-01), C8 (PASS-LOC-02), C9 (PASS-LOC-03), C10 (PASS-LOC-04), C11 (PASS-LOC-05), C12 (PASS-LOC-06) | A fine of $1 to $200, doubled in a work zone with workers present. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| CYCLIST | CYCLIST |
| BLIND SPOT | BLIND SPOT |
| NO-PASSING ZONE | NO-PASSING ZONE |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| LARGE TRUCK | TRUCK |
| YIELD | (no gold equivalent) |
