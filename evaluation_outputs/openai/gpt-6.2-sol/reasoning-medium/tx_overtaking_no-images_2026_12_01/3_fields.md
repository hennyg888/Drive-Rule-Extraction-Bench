# Field agreement: tx_overtaking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 56 of 58 (45 covered, 11 partial), 65 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 80.0% |
| | same polarity (positive vs NOT) | 87.7% |
| | same strength (MUST > SHOULD > MAY) | 96.9% |
| | stronger · weaker · not a valid modal | 2 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 8 · 5 |
| force | exact | 90.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 56.9% |
| | whole actor | 52.3% |
| evidence | block precision · recall · Jaccard | 76.6% · 96.0% · 75.0% |
| | section precision · recall · Jaccard | 87.2% · 96.4% · 85.5% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 80.9% · 55.4% |
| penalty | gold penalties kept | 2 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 6 of 16 (37.5%) |
| | extracted terms with no gold equivalent | 1 of 7 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (13)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-06 | covered | C26 (PASS-PROC-10) | MUST | MUST NOT | same |
| PASS-PROC-06 | covered | C24 (PASS-PROC-08) | MUST | MUST NOT | same |
| PASS-MARK-02 | covered | C17 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-SIDE-01 | partial (strength) | C30 (PASS-SIDE-02) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C31 (PASS-SIDE-03) | MAY ONLY | MAY | same |
| PASS-SIDE-02 | partial (strength) | C32 (PASS-SIDE-04) | MAY ONLY | MAY | same |
| PASS-USER-02 | covered | C41 (PASS-STOP-01) | MUST NOT | MUST | same |
| PASS-USER-04 | covered | C47 (PASS-TRUCK-01) | MUST NOT | MUST | same |
| PASS-USER-09 | covered | C57 (PASS-TRUCK-11) | MUST | MUST NOT | same |
| PASS-USER-11 | covered | C56 (PASS-TRUCK-10) | MUST | MUST NOT | same |
| PASS-USER-13 | partial (condition) | C60 (PASS-USER-01) | MUST | MUST NOT | same |
| PASS-USER-14 | covered | C62 (PASS-USER-03) | MAY | MUST | stronger |
| PASS-BEING-10 | partial (strength) | C54 (PASS-TRUCK-08) | SHOULD | MUST | stronger |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-MARK-02 | C5 (PASS-MARK-05) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-03 | C5 (PASS-MARK-05) | INSTRUCTION | REQUIREMENT |
| PASS-SIGN-02 | C10 (PASS-LOC-01) | REQUIREMENT | INSTRUCTION |
| PASS-USER-13 | C60 (PASS-USER-01) | INSTRUCTION | REQUIREMENT |
| PASS-USER-14 | C62 (PASS-USER-03) | PERMISSION | REQUIREMENT |
| PASS-BEING-10 | C54 (PASS-TRUCK-08) | ADVICE | INSTRUCTION |

## Actor differences (head term) (28)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-02 | C17 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-03 | C18 (PASS-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-04 | C19 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-05 | C20 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-06 | C26 (PASS-PROC-10) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-06 | C27 (PASS-PROC-11) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-09 | C28 (PASS-PROC-12) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C21 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C21 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-03 | C21 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-04 | C22 (PASS-PROC-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-05 | C22 (PASS-PROC-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-06 | C23 (PASS-PROC-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-06 | C24 (PASS-PROC-08) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-07 | C25 (PASS-PROC-09) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-01 | C4 (PASS-MARK-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-01 | C6 (PASS-MARK-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C29 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C30 (PASS-SIDE-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C31 (PASS-SIDE-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-02 | C32 (PASS-SIDE-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-03 | C33 (PASS-SIDE-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-04 | C47 (PASS-TRUCK-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-05 | C48 (PASS-TRUCK-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-06 | C49 (PASS-TRUCK-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C50 (PASS-TRUCK-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C51 (PASS-TRUCK-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-12 | C65 (PASS-USER-06) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C17 (PASS-PROC-01) | the time is right | safe to pass; the way is clear |
| PASS-GEN-03 | C18 (PASS-PROC-02) | the proper signal | (none) |
| PASS-LOC-03 | C14 (PASS-LOC-05) | hill; curve | vision is limited |
| PASS-SIDE-02 | C32 (PASS-SIDE-04) | conditions permit doing so safely | passing on the right is safe |
| PASS-USER-08 | C51 (PASS-TRUCK-05) | having passed a TRUCK | (none) |
| PASS-USER-13 | C60 (PASS-USER-01) | near a MOTORCYCLE | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-SIGN-02 | C10 (PASS-LOC-01) | A fine of $1 to $200, doubled in a work zone with workers present. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| OVERTAKE | PASS |
| BLIND SPOT | BLIND SPOT |
| YIELD | (no gold equivalent) |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| NO-PASSING ZONE | NO-PASSING ZONE |
