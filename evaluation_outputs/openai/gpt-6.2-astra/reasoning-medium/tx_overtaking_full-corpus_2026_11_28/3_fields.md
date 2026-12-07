# Field agreement: tx_overtaking_full-corpus_2026_11_28

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/tx_overtaking_full-corpus_2026_11_28.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 55 of 58 (46 covered, 9 partial), 58 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 84.5% |
| | same polarity (positive vs NOT) | 87.9% |
| | same strength (MUST > SHOULD > MAY) | 98.3% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 6 · 3 |
| force | exact | 94.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 75.9% |
| | whole actor | 72.4% |
| evidence | block precision · recall · Jaccard | 71.9% · 95.3% · 69.3% |
| | section precision · recall · Jaccard | 91.0% · 94.5% · 86.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 68.6% · 74.0% |
| penalty | gold penalties kept | 2 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 7 of 16 (43.8%) |
| | extracted terms with no gold equivalent | 0 of 7 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-SIDE-02 | covered | C22 (PASS-SIDE-02) | MAY ONLY | MAY | same |
| PASS-USER-04 | covered | C34 (PASS-TRUCK-01) | MUST NOT | MUST | same |
| PASS-USER-07 | covered | C38 (PASS-TRUCK-05) | MUST NOT | MUST | same |
| PASS-USER-09 | partial (condition) | C44 (PASS-TRUCK-11) | MUST | MUST NOT | same |
| PASS-USER-13 | partial (condition) | C45 (PASS-USER-01) | MUST | MUST NOT | same |
| PASS-USER-17 | covered | C43 (PASS-TRUCK-10) | MUST NOT | MUST | same |
| PASS-BEING-01 | covered | C25 (PASS-BEING-02) | MUST NOT | MUST | same |
| PASS-BEING-01 | covered | C39 (PASS-TRUCK-06) | MUST NOT | MUST | same |
| PASS-BEING-10 | partial (strength) | C41 (PASS-TRUCK-08) | SHOULD | MUST | stronger |

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-MARK-02 | C1 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-SIGN-02 | C2 (PASS-LOC-02) | REQUIREMENT | INSTRUCTION |
| PASS-BEING-10 | C41 (PASS-TRUCK-08) | ADVICE | INSTRUCTION |

## Actor differences (head term) (14)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-01 | C7 (PASS-LOC-07) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C8 (PASS-LOC-08) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C9 (PASS-LOC-09) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-04 | C10 (PASS-LOC-10) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-05 | C4 (PASS-LOC-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C1 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-03 | C6 (PASS-LOC-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIGN-01 | C1 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-03 | C33 (PASS-ROAD-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-09 | C44 (PASS-TRUCK-11) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-10 | C42 (PASS-TRUCK-09) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-11 | C43 (PASS-TRUCK-10) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C45 (PASS-USER-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-17 | C43 (PASS-TRUCK-10) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C13 (PASS-PROC-02) | the proper signal | (none) |
| PASS-GEN-06 | C19 (PASS-PROC-08) | linger | (none) |
| PASS-PROC-02 | C16 (PASS-PROC-05) | the roadway is clear | far enough behind to see ahead clearly |
| PASS-LOC-03 | C9 (PASS-LOC-09) | hill; curve | vision is limited |
| PASS-MARK-02 | C1 (PASS-LOC-01) | not safe | (none) |
| PASS-SIGN-02 | C2 (PASS-LOC-02) | the curve or winding section ahead | (none) |
| PASS-USER-08 | C38 (PASS-TRUCK-05) | having passed a TRUCK | (none) |
| PASS-USER-13 | C45 (PASS-USER-01) | near a MOTORCYCLE | (none) |
| PASS-BEING-03 | C26 (PASS-BEING-03) | safely | as far to the right as is safe |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-SIGN-02 | C2 (PASS-LOC-02) | A fine of $1 to $200, doubled in a work zone with workers present. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| BLIND SPOT | BLIND SPOT |
| CYCLIST | CYCLIST |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| PROTECTED ROADSIDE VEHICLE | SERVICE VEHICLE |
