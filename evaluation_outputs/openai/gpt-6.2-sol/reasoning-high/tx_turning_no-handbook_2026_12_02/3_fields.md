# Field agreement: tx_turning_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/tx_turning_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | tx · turning · no-handbook |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 30 of 60 (17 covered, 13 partial), 33 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 72.7% |
| | same polarity (positive vs NOT) | 90.9% |
| | same strength (MUST > SHOULD > MAY) | 84.9% |
| | stronger · weaker · not a valid modal | 2 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 6 · 3 |
| force | exact | 63.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 97.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 4.5% · 5.3% |
| penalty | gold penalties kept | 4 of 4 |
| | penalties added (none in gold) | 11 |
| vocabulary | gold terms mapped | 5 of 10 (50.0%) |
| | extracted terms with no gold equivalent | 5 of 10 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-02 | partial (strength) | C28 (TURN-LITE-07) | MAY | MAY ONLY | same |
| TURN-SIG-03 | covered | C27 (TURN-LITE-06) | MUST | MAY | weaker |
| TURN-SIG-03 | covered | C28 (TURN-LITE-07) | MUST | MAY ONLY | weaker |
| TURN-SIG-06 | covered | C24 (TURN-LITE-03) | MUST | MAY | weaker |
| TURN-SIG-07 | partial (strength) | C23 (TURN-LITE-02) | MAY | MAY ONLY | same |
| TURN-SIGN-13 | covered | C20 (TURN-MARK-05) | MAY | MUST NOT | stronger |
| TURN-PROC-05 | covered | C9 (TURN-POS-05) | MUST | MUST NOT | same |
| TURN-LT-05 | partial (action) | C6 (TURN-POS-02) | SHOULD | MUST | stronger |
| TURN-USER-05 | covered | C46 (TURN-USER-04) | MUST NOT | MUST | same |

## Force differences (12)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-03 | C27 (TURN-LITE-06) | REQUIREMENT | PERMISSION |
| TURN-SIG-03 | C28 (TURN-LITE-07) | REQUIREMENT | PERMISSION |
| TURN-SIG-06 | C24 (TURN-LITE-03) | REQUIREMENT | PERMISSION |
| TURN-SIGN-13 | C20 (TURN-MARK-05) | PERMISSION | REQUIREMENT |
| TURN-PROC-06 | C5 (TURN-POS-01) | INSTRUCTION | REQUIREMENT |
| TURN-PROC-06 | C6 (TURN-POS-02) | INSTRUCTION | REQUIREMENT |
| TURN-PROC-07 | C3 (TURN-GEN-03) | INSTRUCTION | REQUIREMENT |
| TURN-IND-01 | C11 (TURN-IND-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C5 (TURN-POS-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-03 | C5 (TURN-POS-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-01 | C6 (TURN-POS-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-05 | C6 (TURN-POS-02) | ADVICE | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (11)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-04 | C22 (TURN-LITE-01) | it is safe to do so | the intended right or left turn can be made safely |
| TURN-SIG-07 | C23 (TURN-LITE-02) | carefully | cautiously |
| TURN-PROC-03 | C8 (TURN-POS-04) | proper lane | as soon as it is safe to do so |
| TURN-PROC-05 | C9 (TURN-POS-05) | proper lane | one-half block |
| TURN-PROC-06 | C5 (TURN-POS-01), C6 (TURN-POS-02) | well in advance | as closely as practicable |
| TURN-PROC-07 | C3 (TURN-GEN-03) | reasonable turning speed | appropriate reduced speed |
| TURN-RT-01 | C5 (TURN-POS-01) | well ahead; when it is safe | as closely as practicable |
| TURN-RT-03 | C5 (TURN-POS-01) | as close as possible; swinging wide | as closely as practicable |
| TURN-LT-01 | C6 (TURN-POS-02) | well ahead; when it is safe; center lane | (none) |
| TURN-LT-05 | C6 (TURN-POS-02) | interfere the least | (none) |
| TURN-USER-07 | C47 (TURN-USER-05) | a possibility | large truck |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| ROADWAY | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | (no gold equivalent) |
| OFFICIAL DEVICE | (no gold equivalent) |
| PEDESTRIAN | PEDESTRIAN |
| CYCLIST | CYCLIST |
| U-TURN | U-TURN |
| IMPROVED SHOULDER | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | SHARED LEFT-TURN LANE |
