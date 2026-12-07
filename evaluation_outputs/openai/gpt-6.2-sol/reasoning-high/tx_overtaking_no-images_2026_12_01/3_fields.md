# Field agreement: tx_overtaking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 55 of 58 (45 covered, 10 partial), 67 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 83.6% |
| | same polarity (positive vs NOT) | 88.1% |
| | same strength (MUST > SHOULD > MAY) | 92.5% |
| | stronger · weaker · not a valid modal | 4 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 7 · 4 |
| force | exact | 80.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 64.2% |
| | whole actor | 61.2% |
| evidence | block precision · recall · Jaccard | 78.6% · 96.7% · 76.9% |
| | section precision · recall · Jaccard | 90.4% · 97.3% · 88.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 66.7% · 53.2% |
| penalty | gold penalties kept | 3 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 7 of 16 (43.8%) |
| | extracted terms with no gold equivalent | 2 of 9 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (11)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-06 | covered | C36 (PASS-PROC-11) | MUST | MUST NOT | same |
| PASS-MARK-01 | covered | C15 (PASS-MARK-03) | MAY | MUST NOT | stronger |
| PASS-USER-02 | covered | C46 (PASS-BUS-02) | MUST NOT | MUST | same |
| PASS-USER-04 | covered | C52 (PASS-TRUCK-01) | MUST NOT | MUST | same |
| PASS-USER-09 | partial (condition) | C64 (PASS-TRUCK-13) | MUST | SHOULD NOT | weaker |
| PASS-USER-09 | partial (condition) | C63 (PASS-TRUCK-12) | MUST | MUST NOT | same |
| PASS-USER-12 | partial (strength) | C72 (PASS-DIST-01) | SHOULD | MUST | stronger |
| PASS-USER-13 | covered | C68 (PASS-MOTO-03) | MUST | MUST NOT | same |
| PASS-USER-14 | covered | C70 (PASS-BIKE-02) | MAY | MUST | stronger |
| PASS-USER-17 | covered | C62 (PASS-TRUCK-11) | MUST NOT | MUST | same |
| PASS-BEING-10 | partial (strength) | C60 (PASS-TRUCK-09) | SHOULD | MUST | stronger |

## Force differences (13)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-MARK-01 | C15 (PASS-MARK-03) | PERMISSION | REQUIREMENT |
| PASS-MARK-02 | C15 (PASS-MARK-03) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-03 | C16 (PASS-MARK-04) | INSTRUCTION | REQUIREMENT |
| PASS-SIGN-02 | C1 (PASS-SIGN-01) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C2 (PASS-SIGN-02) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C3 (PASS-SIGN-03) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C4 (PASS-SIGN-04) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C5 (PASS-SIGN-05) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C6 (PASS-SIGN-06) | REQUIREMENT | INSTRUCTION |
| PASS-USER-09 | C64 (PASS-TRUCK-13) | INSTRUCTION | ADVICE |
| PASS-USER-12 | C72 (PASS-DIST-01) | ADVICE | INSTRUCTION |
| PASS-USER-14 | C70 (PASS-BIKE-02) | PERMISSION | REQUIREMENT |
| PASS-BEING-10 | C60 (PASS-TRUCK-09) | ADVICE | INSTRUCTION |

## Actor differences (head term) (24)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-02 | C29 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-03 | C26 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-04 | C30 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-05 | C31 (PASS-PROC-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-06 | C36 (PASS-PROC-11) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-09 | C11 (PASS-LANE-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C32 (PASS-PROC-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C32 (PASS-PROC-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-03 | C32 (PASS-PROC-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-04 | C33 (PASS-PROC-08) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-05 | C33 (PASS-PROC-08) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-06 | C34 (PASS-PROC-09) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-07 | C35 (PASS-PROC-10) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-01 | C14 (PASS-MARK-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-01 | C15 (PASS-MARK-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C38 (PASS-RIGHT-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-02 | C38 (PASS-RIGHT-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-03 | C39 (PASS-RIGHT-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-04 | C52 (PASS-TRUCK-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-05 | C53 (PASS-TRUCK-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-06 | C55 (PASS-TRUCK-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C56 (PASS-TRUCK-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C57 (PASS-TRUCK-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-12 | C72 (PASS-DIST-01) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C26 (PASS-PROC-01) | the proper signal | in plenty of time; easily see it |
| PASS-LOC-03 | C23 (PASS-LEFT-04) | hill; curve | vision is limited |
| PASS-MARK-02 | C15 (PASS-MARK-03) | not safe | (none) |
| PASS-SIGN-02 | C1 (PASS-SIGN-01), C2 (PASS-SIGN-02), C3 (PASS-SIGN-03), C4 (PASS-SIGN-04), C5 (PASS-SIGN-05), C6 (PASS-SIGN-06) | the curve or winding section ahead | (none) |
| PASS-SIDE-01 | C38 (PASS-RIGHT-01) | conditions permit doing so safely | conditions permit a safe right-side pass |
| PASS-SIDE-02 | C38 (PASS-RIGHT-01) | conditions permit doing so safely | conditions permit a safe right-side pass |
| PASS-USER-08 | C57 (PASS-TRUCK-06) | having passed a TRUCK | just after completing a pass |
| PASS-USER-09 | C65 (PASS-TRUCK-14), C64 (PASS-TRUCK-13), C63 (PASS-TRUCK-12) | the open space in front of it | cutting in front of a large truck; cut in front of the truck |
| PASS-USER-13 | C68 (PASS-MOTO-03) | near a MOTORCYCLE | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| OVERTAKE | PASS |
| BLIND SPOT | BLIND SPOT |
| HIGHWAY | HIGHWAY |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| NO-PASSING ZONE | NO-PASSING ZONE |
| RACE | (no gold equivalent) |
| YIELD | (no gold equivalent) |
