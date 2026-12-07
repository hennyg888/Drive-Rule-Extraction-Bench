# Field agreement: tx_overtaking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/tx_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | tx · overtaking · no-handbook |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 25 of 58 (14 covered, 11 partial), 31 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 64.5% |
| | same polarity (positive vs NOT) | 80.7% |
| | same strength (MUST > SHOULD > MAY) | 90.3% |
| | stronger · weaker · not a valid modal | 3 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 5 · 6 |
| force | exact | 45.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 74.2% |
| | whole actor | 74.2% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 36.1% · 30.9% |
| penalty | gold penalties kept | 2 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 16 (18.8%) |
| | extracted terms with no gold equivalent | 3 of 6 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (11)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-02 | partial (condition) | C2 (PASS-LEFT-02) | MUST | MUST NOT | same |
| PASS-GEN-05 | partial (strength) | C5 (PASS-LEFT-05) | SHOULD NOT | MUST NOT | stronger |
| PASS-GEN-08 | partial (exception) | C14 (PASS-MARK-04) | MUST NOT | MUST | same |
| PASS-PROC-06 | covered | C5 (PASS-LEFT-05) | MUST | MUST NOT | same |
| PASS-SIDE-01 | covered | C1 (PASS-LEFT-01) | MAY ONLY | MUST | stronger |
| PASS-SIDE-01 | covered | C24 (PASS-RT-02) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | covered | C25 (PASS-RT-03) | MAY ONLY | MAY | same |
| PASS-SIDE-02 | partial (condition) | C27 (PASS-RT-05) | MAY ONLY | MAY | same |
| PASS-SIDE-02 | partial (condition) | C26 (PASS-RT-04) | MAY ONLY | MUST NOT | stronger |
| PASS-USER-02 | covered | C29 (PASS-USER-02) | MUST NOT | MUST | same |
| PASS-USER-13 | partial (condition) | C30 (PASS-USER-03) | MUST | MUST NOT | same |

## Force differences (17)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-02 | C2 (PASS-LEFT-02) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-03 | C7 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-05 | C5 (PASS-LEFT-05) | ADVICE | REQUIREMENT |
| PASS-PROC-03 | C7 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-05 | C3 (PASS-LEFT-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C1 (PASS-LEFT-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C5 (PASS-LEFT-05) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-07 | C7 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C21 (PASS-LOC-05) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C11 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C2 (PASS-LEFT-02) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-03 | C11 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-SIGN-02 | C17 (PASS-LOC-01) | REQUIREMENT | INSTRUCTION |
| PASS-SIDE-01 | C1 (PASS-LEFT-01) | PERMISSION | REQUIREMENT |
| PASS-SIDE-02 | C26 (PASS-RT-04) | PERMISSION | REQUIREMENT |
| PASS-SIDE-03 | C26 (PASS-RT-04) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C34 (PASS-BEING-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (8)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-08 | C14 (PASS-MARK-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C20 (PASS-LOC-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C17 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-04 | C21 (PASS-LOC-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-05 | C15 (PASS-MARK-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C2 (PASS-LEFT-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIGN-02 | C17 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C30 (PASS-USER-03) | DRIVER | PASSER driving a car | yes (DRIVER) |

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-02 | C2 (PASS-LEFT-02) | the way is clear | clearly visible; a sufficient distance; interfering |
| PASS-GEN-03 | C7 (PASS-PROC-02) | the proper signal | (none) |
| PASS-GEN-05 | C5 (PASS-LEFT-05) | too quickly | safely clear |
| PASS-PROC-02 | C6 (PASS-PROC-01) | the roadway is clear | (none) |
| PASS-LOC-03 | C17 (PASS-LOC-01) | hill; curve | the view ahead is limited |
| PASS-MARK-02 | C11 (PASS-MARK-01), C2 (PASS-LEFT-02) | not safe | clearly visible; a sufficient distance; interfering |
| PASS-SIGN-02 | C17 (PASS-LOC-01) | the curve or winding section ahead | the view ahead is limited |
| PASS-USER-13 | C30 (PASS-USER-03) | near a MOTORCYCLE | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-SIGN-02 | C17 (PASS-LOC-01) | A fine of $1 to $200, doubled in a work zone with workers present. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| ROADWAY | (no gold equivalent) |
| IMPROVED SHOULDER | (no gold equivalent) |
| NO-PASSING ZONE | NO-PASSING ZONE |
| SCHOOL BUS SIGNAL | (no gold equivalent) |
