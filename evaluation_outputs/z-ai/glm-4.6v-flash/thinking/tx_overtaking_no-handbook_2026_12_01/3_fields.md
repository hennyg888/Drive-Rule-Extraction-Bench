# Field agreement: tx_overtaking_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/tx_overtaking_no-handbook_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | tx · overtaking · no-handbook |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 7 of 58 (1 covered, 6 partial), 7 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 85.7% |
| | same polarity (positive vs NOT) | 85.7% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 0 |
| force | exact | 28.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 85.7% |
| | same head term (after vocabulary mapping) | 14.3% |
| | whole actor | 14.3% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 16 (6.2%) |
| | extracted terms with no gold equivalent | 1 of 2 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-BEING-04 | covered | C8 (PASS-BEING-01) | MUST | MUST NOT | same |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-LOC-02 | C2 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C3 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C9 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-03 | C10 (PASS-MARK-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-04 | C8 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (6)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-02 | C2 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C3 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C9 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-03 | C10 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-02 | C7 (PASS-USER-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-BEING-04 | C8 (PASS-BEING-01) | DRIVER | DRIVERS | no (DRIVER vs DRIVERS) |

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-LOC-03 | C3 (PASS-LOC-03) | hill; curve; vision is limited | (none) |
| PASS-MARK-01 | C4 (PASS-PROC-01) | it is safe | the way is clear; enough broken line remains ahead |
| PASS-MARK-02 | C9 (PASS-MARK-01) | not safe | (none) |
| PASS-BEING-04 | C8 (PASS-BEING-01) | as safe and easy as possible | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-USER-02 | C7 (PASS-USER-02) | 1st conviction $500-$1,250; 2nd and later convictions within 5 years $1,000-$2,000 and possible suspension up to six months; causing serious bodily injury is a Class A misdemeanor, or a state jail felony after a previous conviction for the same; subsequent conviction causes automatic suspension. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASSER | PASSER |
| OVERTAKING ZONE | (no gold equivalent) |
