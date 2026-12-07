# Field agreement: tx_overtaking_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/tx_overtaking_no-handbook_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | tx · overtaking · no-handbook |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 16 of 58 (8 covered, 8 partial), 22 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 81.8% |
| | same polarity (positive vs NOT) | 81.8% |
| | same strength (MUST > SHOULD > MAY) | 95.5% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 2 |
| force | exact | 40.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 68.2% |
| | whole actor | 68.2% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 2 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 16 (31.2%) |
| | extracted terms with no gold equivalent | 8 of 13 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-01 | covered | C1 (PASS-GEN-01) | MUST | MUST NOT | same |
| PASS-PROC-05 | partial (condition) | C3 (PASS-GEN-03) | MUST | MUST NOT | same |
| PASS-PROC-06 | partial (exception) | C8 (PASS-PROC-01) | MUST | MUST NOT | same |
| PASS-SIDE-01 | covered | C7 (PASS-SIDE-02) | MAY ONLY | MUST NOT | stronger |

## Force differences (13)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-03 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-05 | C3 (PASS-GEN-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C6 (PASS-SIDE-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C16 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C17 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C18 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C10 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-03 | C11 (PASS-MARK-02) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-01 | C7 (PASS-SIDE-02) | PERMISSION | REQUIREMENT |
| PASS-BEING-01 | C31 (PASS-BEING-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-03 | C30 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (7)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-03 | C2 (PASS-GEN-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-05 | C3 (PASS-GEN-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-06 | C6 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-06 | C8 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-01 | C12 (PASS-MARK-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-01 | C14 (PASS-MARK-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C7 (PASS-SIDE-02) | PASSER | DRIVER | yes (DRIVER) |

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | not safe; the time is right | the pass can be completed safely without interfering with other traffic |
| PASS-GEN-03 | C2 (PASS-GEN-02) | the proper signal | (none) |
| PASS-PROC-06 | C6 (PASS-SIDE-01), C8 (PASS-PROC-01) | safely cleared | can be seen in the rearview mirror |
| PASS-LOC-03 | C18 (PASS-LOC-03) | hill; curve; vision is limited | the view is less than 500 feet |
| PASS-MARK-01 | C12 (PASS-MARK-03), C14 (PASS-MARK-05) | it is safe | the opposite lane is clear; the pass can be completed safely; the pass can be completed safely |
| PASS-MARK-02 | C10 (PASS-MARK-01), C1 (PASS-GEN-01) | not safe | the pass can be completed safely without interfering with other traffic |
| PASS-SIDE-01 | C7 (PASS-SIDE-02) | conditions permit doing so safely | the pass can be completed safely |
| PASS-BEING-03 | C30 (PASS-BEING-01) | safely; as far to the right as possible | until the pass is complete |

## Gold penalties not kept (2)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-USER-01 | C22 (PASS-USER-01), C24 (PASS-USER-03) | 1st conviction $500-$1,250; 2nd and later convictions within 5 years $1,000-$2,000 and possible suspension up to six months; causing serious bodily injury is a Class A misdemeanor, or a state jail felony after a previous conviction for the same; subsequent conviction causes automatic suspension. |
| PASS-USER-02 | C23 (PASS-USER-02), C25 (PASS-USER-04) | 1st conviction $500-$1,250; 2nd and later convictions within 5 years $1,000-$2,000 and possible suspension up to six months; causing serious bodily injury is a Class A misdemeanor, or a state jail felony after a previous conviction for the same; subsequent conviction causes automatic suspension. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| SCHOOL BUS | (no gold equivalent) |
| BICYCLIST | CYCLIST |
| BICYCLE LANE | (no gold equivalent) |
| LEFT TURN LANE | (no gold equivalent) |
| NO PASSING ZONE | NO-PASSING ZONE |
| CENTER LINE | (no gold equivalent) |
| SOLID YELLOW LINE | SOLID YELLOW LINE |
| BROKEN YELLOW LINE | (no gold equivalent) |
| DOUBLE SOLID YELLOW LINE | DOUBLE YELLOW LINE |
| SOLID WHITE LINE | (no gold equivalent) |
| BROKEN WHITE LINE | (no gold equivalent) |
| DIVIDED HIGHWAY | (no gold equivalent) |
