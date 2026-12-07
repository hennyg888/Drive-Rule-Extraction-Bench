# Field agreement: tx_overtaking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 56 of 58 (50 covered, 6 partial), 69 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 79.7% |
| | same polarity (positive vs NOT) | 82.6% |
| | same strength (MUST > SHOULD > MAY) | 97.1% |
| | stronger · weaker · not a valid modal | 2 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 12 · 2 |
| force | exact | 85.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 75.4% |
| | whole actor | 75.4% |
| evidence | block precision · recall · Jaccard | 80.1% · 96.5% · 77.8% |
| | section precision · recall · Jaccard | 92.0% · 96.4% · 89.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 71.6% · 60.0% |
| penalty | gold penalties kept | 2 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 7 of 16 (43.8%) |
| | extracted terms with no gold equivalent | 2 of 9 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (14)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-MARK-01 | covered | C18 (PASS-LANE-08) | MAY | MUST NOT | stronger |
| PASS-SIGN-02 | covered | C3 (PASS-SIGN-01) | MUST NOT | MUST | same |
| PASS-SIGN-02 | covered | C4 (PASS-SIGN-02) | MUST NOT | MUST | same |
| PASS-SIGN-02 | covered | C5 (PASS-SIGN-03) | MUST NOT | MUST | same |
| PASS-SIGN-02 | covered | C6 (PASS-SIGN-04) | MUST NOT | MUST | same |
| PASS-SIGN-02 | covered | C7 (PASS-SIGN-05) | MUST NOT | MUST | same |
| PASS-SIGN-02 | covered | C8 (PASS-SIGN-06) | MUST NOT | MUST | same |
| PASS-SIDE-02 | covered | C39 (PASS-RIGHT-02) | MAY ONLY | MAY | same |
| PASS-USER-04 | covered | C52 (PASS-TRUCK-01) | MUST NOT | MUST | same |
| PASS-USER-07 | covered | C55 (PASS-TRUCK-04) | MUST NOT | MUST | same |
| PASS-USER-09 | partial (condition) | C62 (PASS-TRUCK-11) | MUST | MUST NOT | same |
| PASS-USER-11 | covered | C61 (PASS-TRUCK-10) | MUST | MUST NOT | same |
| PASS-USER-13 | covered | C65 (PASS-USER-02) | MUST | MUST NOT | same |
| PASS-BEING-10 | partial (strength) | C59 (PASS-TRUCK-08) | SHOULD | MUST | stronger |

## Force differences (10)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-MARK-01 | C18 (PASS-LANE-08) | PERMISSION | REQUIREMENT |
| PASS-MARK-02 | C18 (PASS-LANE-08) | INSTRUCTION | REQUIREMENT |
| PASS-SIGN-01 | C23 (PASS-LEFT-01) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C3 (PASS-SIGN-01) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C4 (PASS-SIGN-02) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C5 (PASS-SIGN-03) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C6 (PASS-SIGN-04) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C7 (PASS-SIGN-05) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C8 (PASS-SIGN-06) | REQUIREMENT | INSTRUCTION |
| PASS-BEING-10 | C59 (PASS-TRUCK-08) | ADVICE | INSTRUCTION |

## Actor differences (head term) (17)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C29 (PASS-PROC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-01 | C24 (PASS-LEFT-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C25 (PASS-LEFT-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C26 (PASS-LEFT-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-04 | C27 (PASS-LEFT-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-05 | C13 (PASS-LANE-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C15 (PASS-LANE-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C18 (PASS-LANE-08) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-03 | C16 (PASS-LANE-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIGN-01 | C23 (PASS-LEFT-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-02 | C2 (PASS-BUS-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-03 | C51 (PASS-STOP-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-09 | C62 (PASS-TRUCK-11) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-10 | C60 (PASS-TRUCK-09) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-11 | C61 (PASS-TRUCK-10) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C65 (PASS-USER-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-17 | C61 (PASS-TRUCK-10) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C29 (PASS-PROC-01) | the time is right | safe to PASS; the way is clear |
| PASS-GEN-03 | C30 (PASS-PROC-02) | the proper signal | when safe |
| PASS-GEN-06 | C36 (PASS-PROC-08) | linger | (none) |
| PASS-PROC-01 | C33 (PASS-PROC-05) | see ahead clearly | enough distance; roadway is clear |
| PASS-LOC-03 | C26 (PASS-LEFT-04) | hill; curve | vision is limited |
| PASS-SIGN-02 | C3 (PASS-SIGN-01), C4 (PASS-SIGN-02), C5 (PASS-SIGN-03), C6 (PASS-SIGN-04), C7 (PASS-SIGN-05), C8 (PASS-SIGN-06) | the curve or winding section ahead | slow down; slow down; slowly and carefully; slow down; slow down; slow down |
| PASS-USER-08 | C56 (PASS-TRUCK-05) | having passed a TRUCK | (none) |
| PASS-USER-09 | C62 (PASS-TRUCK-11), C63 (PASS-TRUCK-12) | the open space in front of it | cushion of safety |
| PASS-USER-13 | C65 (PASS-USER-02) | near a MOTORCYCLE | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-SIGN-02 | C3 (PASS-SIGN-01), C4 (PASS-SIGN-02), C5 (PASS-SIGN-03), C6 (PASS-SIGN-04), C7 (PASS-SIGN-05), C8 (PASS-SIGN-06) | A fine of $1 to $200, doubled in a work zone with workers present. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| BLIND SPOT | BLIND SPOT |
| CYCLIST | CYCLIST |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| SCHOOL BUS EXCEPTION | (no gold equivalent) |
| TRUCK | TRUCK |
| FOLLOWING INTERVAL | (no gold equivalent) |
