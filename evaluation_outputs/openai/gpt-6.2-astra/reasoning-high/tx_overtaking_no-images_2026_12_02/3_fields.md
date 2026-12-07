# Field agreement: tx_overtaking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/tx_overtaking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 56 of 58 (50 covered, 6 partial), 74 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 85.1% |
| | same polarity (positive vs NOT) | 90.5% |
| | same strength (MUST > SHOULD > MAY) | 97.3% |
| | stronger · weaker · not a valid modal | 2 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 9 · 2 |
| force | exact | 97.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 82.4% |
| | whole actor | 79.7% |
| evidence | block precision · recall · Jaccard | 72.1% · 96.6% · 69.9% |
| | section precision · recall · Jaccard | 88.6% · 97.6% · 86.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 73.5% · 67.8% |
| penalty | gold penalties kept | 3 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 6 of 16 (37.5%) |
| | extracted terms with no gold equivalent | 1 of 7 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (11)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-06 | covered | C45 (PASS-PROC-10) | MUST | MUST NOT | same |
| PASS-MARK-01 | covered | C25 (PASS-MARK-02) | MAY | MUST NOT | stronger |
| PASS-SIDE-01 | covered | C47 (PASS-SIDE-02) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | covered | C48 (PASS-SIDE-03) | MAY ONLY | MAY | same |
| PASS-SIDE-02 | covered | C49 (PASS-SIDE-04) | MAY ONLY | MAY | same |
| PASS-USER-02 | covered | C1 (PASS-BUS-01) | MUST NOT | MUST | same |
| PASS-USER-04 | covered | C57 (PASS-TRUCK-01) | MUST NOT | MUST | same |
| PASS-USER-09 | partial (condition) | C69 (PASS-TRUCK-13) | MUST | MUST NOT | same |
| PASS-USER-11 | covered | C68 (PASS-TRUCK-12) | MUST | MUST NOT | same |
| PASS-USER-13 | covered | C72 (PASS-USER-02) | MUST | MUST NOT | same |
| PASS-BEING-10 | partial (strength) | C66 (PASS-TRUCK-10) | SHOULD | MUST | stronger |

## Force differences (2)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-MARK-01 | C25 (PASS-MARK-02) | PERMISSION | INSTRUCTION |
| PASS-BEING-10 | C66 (PASS-TRUCK-10) | ADVICE | INSTRUCTION |

## Actor differences (head term) (13)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C36 (PASS-PROC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-GEN-09 | C22 (PASS-LANE-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-01 | C31 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C32 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C33 (PASS-LOC-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-04 | C34 (PASS-LOC-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C25 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-03 | C26 (PASS-MARK-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-03 | C7 (PASS-STOP-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-09 | C69 (PASS-TRUCK-13) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-10 | C67 (PASS-TRUCK-11) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-11 | C68 (PASS-TRUCK-12) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-17 | C68 (PASS-TRUCK-12) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C36 (PASS-PROC-01) | not safe | the time is right; the way is clear |
| PASS-GEN-03 | C37 (PASS-PROC-02) | the proper signal | when it is safe |
| PASS-GEN-06 | C45 (PASS-PROC-10) | linger | (none) |
| PASS-LOC-03 | C33 (PASS-LOC-04) | hill; curve | vision is limited |
| PASS-MARK-02 | C25 (PASS-MARK-02) | not safe | (none) |
| PASS-SIGN-02 | C8 (PASS-SIGN-01), C9 (PASS-SIGN-02), C10 (PASS-SIGN-03), C11 (PASS-SIGN-04), C12 (PASS-SIGN-05), C13 (PASS-SIGN-06) | the curve or winding section ahead | (none) |
| PASS-USER-08 | C63 (PASS-TRUCK-07) | having passed a TRUCK | (none) |
| PASS-USER-13 | C72 (PASS-USER-02) | near a MOTORCYCLE | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| BLIND SPOT | BLIND SPOT |
| NO-PASSING ZONE | NO-PASSING ZONE |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| CYCLIST | CYCLIST |
| RACE | (no gold equivalent) |
