# Field agreement: tx_overtaking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/tx_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | tx · overtaking · no-handbook |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 44 of 58 (33 covered, 11 partial), 56 gold–extracted pairs |
| Checked | 2026-12-05T21:42:33 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 71.4% |
| | same polarity (positive vs NOT) | 85.7% |
| | same strength (MUST > SHOULD > MAY) | 87.5% |
| | stronger · weaker · not a valid modal | 3 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 12 · 4 |
| force | exact | 55.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 78.6% |
| | whole actor | 76.8% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 30.4% · 24.5% |
| penalty | gold penalties kept | 2 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 7 of 16 (43.8%) |
| | extracted terms with no gold equivalent | 6 of 13 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (16)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-05 | covered | C30 (PASS-PROC-08) | SHOULD NOT | MUST NOT | stronger |
| PASS-GEN-05 | covered | C31 (PASS-PROC-09) | SHOULD NOT | MUST | stronger |
| PASS-PROC-01 | partial (strength) | C23 (PASS-PROC-01) | MUST | SHOULD | weaker |
| PASS-PROC-04 | partial (action) | C2 (PASS-SIDE-02) | MUST | MAY ONLY | weaker |
| PASS-PROC-06 | covered | C30 (PASS-PROC-08) | MUST | MUST NOT | same |
| PASS-MARK-02 | covered | C2 (PASS-SIDE-02) | MUST NOT | MAY ONLY | weaker |
| PASS-SIDE-01 | covered | C6 (PASS-SIDE-06) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | covered | C7 (PASS-SIDE-07) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | covered | C1 (PASS-SIDE-01) | MAY ONLY | MUST | stronger |
| PASS-SIDE-02 | covered | C9 (PASS-SIDE-09) | MAY ONLY | MAY | same |
| PASS-USER-02 | covered | C43 (PASS-USER-02) | MUST NOT | MUST | same |
| PASS-USER-04 | partial (condition) | C24 (PASS-PROC-02) | MUST NOT | MUST | same |
| PASS-USER-07 | covered | C31 (PASS-PROC-09) | MUST NOT | MUST | same |
| PASS-USER-13 | covered | C45 (PASS-USER-04) | MUST | MUST NOT | same |
| PASS-BEING-01 | covered | C36 (PASS-YIELD-03) | MUST NOT | MUST | same |
| PASS-BEING-05 | partial (strength) | C53 (PASS-USER-12) | MUST | SHOULD | weaker |

## Force differences (25)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-03 | C25 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-05 | C30 (PASS-PROC-08) | ADVICE | REQUIREMENT |
| PASS-GEN-05 | C31 (PASS-PROC-09) | ADVICE | INSTRUCTION |
| PASS-GEN-07 | C39 (PASS-YIELD-06) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C23 (PASS-PROC-01) | INSTRUCTION | ADVICE |
| PASS-PROC-03 | C25 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-04 | C2 (PASS-SIDE-02) | INSTRUCTION | PERMISSION |
| PASS-PROC-05 | C32 (PASS-PROC-10) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C1 (PASS-SIDE-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C30 (PASS-PROC-08) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-07 | C25 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C3 (PASS-SIDE-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C13 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C14 (PASS-LOC-05) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C16 (PASS-LOC-07) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C10 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C2 (PASS-SIDE-02) | INSTRUCTION | PERMISSION |
| PASS-MARK-03 | C3 (PASS-SIDE-03) | INSTRUCTION | REQUIREMENT |
| PASS-SIGN-02 | C12 (PASS-LOC-03) | REQUIREMENT | INSTRUCTION |
| PASS-SIDE-01 | C1 (PASS-SIDE-01) | PERMISSION | REQUIREMENT |
| PASS-SIDE-03 | C8 (PASS-SIDE-08) | INSTRUCTION | REQUIREMENT |
| PASS-USER-13 | C45 (PASS-USER-04) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C35 (PASS-YIELD-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-04 | C34 (PASS-YIELD-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-05 | C53 (PASS-USER-12) | INSTRUCTION | ADVICE |

## Actor differences (head term) (12)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-01 | C3 (PASS-SIDE-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C15 (PASS-LOC-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C13 (PASS-LOC-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C14 (PASS-LOC-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C12 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-04 | C16 (PASS-LOC-07) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-05 | C18 (PASS-LOC-09) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C10 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C2 (PASS-SIDE-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-03 | C3 (PASS-SIDE-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIGN-01 | C10 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIGN-02 | C12 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |

## Gold vague terms not found (16)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-02 | C24 (PASS-PROC-02) | the way is clear | (none) |
| PASS-GEN-03 | C25 (PASS-PROC-03) | the proper signal | (none) |
| PASS-GEN-05 | C30 (PASS-PROC-08), C31 (PASS-PROC-09) | too quickly | safely clear |
| PASS-GEN-06 | C51 (PASS-USER-10) | linger | promptly |
| PASS-PROC-02 | C24 (PASS-PROC-02) | the roadway is clear | (none) |
| PASS-PROC-04 | C24 (PASS-PROC-02), C2 (PASS-SIDE-02) | well ahead | clearly visible; far enough to complete the PASS without interfering |
| PASS-LOC-03 | C12 (PASS-LOC-03) | hill; curve; vision is limited | limits the view of approaching traffic needed for a PASS |
| PASS-MARK-02 | C10 (PASS-LOC-01), C2 (PASS-SIDE-02) | not safe | clearly visible; far enough to complete the PASS without interfering |
| PASS-SIGN-02 | C12 (PASS-LOC-03) | the curve or winding section ahead | limits the view of approaching traffic needed for a PASS |
| PASS-SIDE-02 | C9 (PASS-SIDE-09) | conditions permit doing so safely | necessary; can be done safely |
| PASS-USER-04 | C24 (PASS-PROC-02) | the lane is clear | (none) |
| PASS-USER-06 | C51 (PASS-USER-10) | as quickly as possible | promptly |
| PASS-USER-08 | C52 (PASS-USER-11) | having passed a TRUCK | abruptly |
| PASS-USER-10 | C54 (PASS-USER-13) | a possibility | (none) |
| PASS-USER-13 | C45 (PASS-USER-04) | near a MOTORCYCLE | (none) |
| PASS-BEING-04 | C34 (PASS-YIELD-01) | as safe and easy as possible | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-SIGN-02 | C12 (PASS-LOC-03) | A fine of $1 to $200, doubled in a work zone with workers present. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| ROADWAY | (no gold equivalent) |
| IMPROVED SHOULDER | (no gold equivalent) |
| NO-PASSING ZONE | NO-PASSING ZONE |
| SEPARATE ROADWAYS | (no gold equivalent) |
| CONTROLLED-ACCESS HIGHWAY | CONTROLLED-ACCESS HIGHWAY |
| CROSSWALK | (no gold equivalent) |
| CYCLIST | CYCLIST |
| BUSINESS DISTRICT | (no gold equivalent) |
| RESIDENCE DISTRICT | (no gold equivalent) |
| PROTECTED ROADSIDE VEHICLE | SERVICE VEHICLE |
