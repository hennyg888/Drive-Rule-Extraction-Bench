# Field agreement: tx_overtaking_no-handbook_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/tx_overtaking_no-handbook_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | tx · overtaking · no-handbook |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 29 of 58 (18 covered, 11 partial), 34 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 76.5% |
| | same polarity (positive vs NOT) | 85.3% |
| | same strength (MUST > SHOULD > MAY) | 88.2% |
| | stronger · weaker · not a valid modal | 0 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 7 |
| force | exact | 32.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 82.3% |
| | whole actor | 76.5% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 18.2% · 12.5% |
| penalty | gold penalties kept | 2 of 2 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 9 of 16 (56.2%) |
| | extracted terms with no gold equivalent | 9 of 18 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (8)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-02 | partial (condition) | C4 (PASS-GEN-04) | MUST | MUST NOT | same |
| PASS-PROC-04 | partial (action) | C7 (PASS-PROC-01) | MUST | MUST NOT | same |
| PASS-PROC-06 | partial (strength) | C2 (PASS-GEN-02) | MUST | MUST NOT | same |
| PASS-PROC-06 | partial (strength) | C10 (PASS-PROC-04) | MUST | SHOULD | weaker |
| PASS-USER-02 | covered | C27 (PASS-USER-01) | MUST NOT | MUST | same |
| PASS-USER-06 | partial (strength) | C31 (PASS-USER-05) | MUST | SHOULD NOT | weaker |
| PASS-USER-07 | partial (strength) | C31 (PASS-USER-05) | MUST NOT | SHOULD NOT | weaker |
| PASS-BEING-02 | partial (strength) | C37 (PASS-BEING-05) | MUST | SHOULD | weaker |

## Force differences (23)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-02 | C4 (PASS-GEN-04) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-03 | C3 (PASS-GEN-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-03 | C3 (PASS-GEN-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-04 | C7 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-05 | C8 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C10 (PASS-PROC-04) | INSTRUCTION | ADVICE |
| PASS-PROC-07 | C3 (PASS-GEN-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C11 (PASS-PROC-05) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C13 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C14 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C12 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C15 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-05 | C17 (PASS-LOC-06) | REQUIREMENT | INSTRUCTION |
| PASS-MARK-02 | C18 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C7 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-03 | C19 (PASS-MARK-02) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-03 | C25 (PASS-SIDE-02) | INSTRUCTION | REQUIREMENT |
| PASS-USER-06 | C31 (PASS-USER-05) | INSTRUCTION | ADVICE |
| PASS-USER-07 | C31 (PASS-USER-05) | INSTRUCTION | ADVICE |
| PASS-BEING-01 | C34 (PASS-BEING-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-02 | C37 (PASS-BEING-05) | INSTRUCTION | ADVICE |

## Actor differences (head term) (6)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-02 | C4 (PASS-GEN-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-05 | C17 (PASS-LOC-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C18 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C7 (PASS-PROC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-03 | C19 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIGN-01 | C21 (PASS-MARK-04) | DRIVER | PASSER | yes (DRIVER) |

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-02 | C4 (PASS-GEN-04) | the way is clear | can be made safely |
| PASS-GEN-03 | C3 (PASS-GEN-03) | the proper signal | (none) |
| PASS-PROC-02 | C9 (PASS-PROC-03) | the roadway is clear | (none) |
| PASS-PROC-04 | C7 (PASS-PROC-01) | well ahead | a distance sufficient |
| PASS-LOC-03 | C12 (PASS-LOC-01) | hill; curve; vision is limited | a distance that creates a hazard |
| PASS-MARK-01 | C20 (PASS-MARK-03) | it is safe | a distance sufficient |
| PASS-MARK-02 | C18 (PASS-MARK-01), C7 (PASS-PROC-01) | not safe | a distance sufficient |
| PASS-SIDE-02 | C26 (PASS-SIDE-03) | conditions permit doing so safely | necessary; can be done safely |
| PASS-USER-06 | C31 (PASS-USER-05) | as quickly as possible | linger |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| OVERTAKEN VEHICLE | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| MAIN TRAVELED PORTION | (no gold equivalent) |
| IMPROVED SHOULDER | (no gold equivalent) |
| NO-PASSING ZONE | NO-PASSING ZONE |
| INTERSECTION | (no gold equivalent) |
| MUNICIPALITY | (no gold equivalent) |
| CROSSWALK | (no gold equivalent) |
| SCHOOL BUS | (no gold equivalent) |
| AUTHORIZED EMERGENCY VEHICLE | (no gold equivalent) |
| MOVE-OVER VEHICLE | SERVICE VEHICLE |
| BICYCLIST | CYCLIST |
| BROKEN YELLOW LINE | BROKEN LINE |
| SOLID YELLOW LINE | SOLID YELLOW LINE |
| NO-ZONE | BLIND SPOT |
