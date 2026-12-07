# Field agreement: mto_overtaking_no-handbook_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/mto_overtaking_no-handbook_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | mto · overtaking · no-handbook |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 17 of 77 (6 covered, 11 partial), 20 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 80.0% |
| | same polarity (positive vs NOT) | 90.0% |
| | same strength (MUST > SHOULD > MAY) | 90.0% |
| | stronger · weaker · not a valid modal | 1 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 2 |
| force | exact | 45.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 45.0% |
| | whole actor | 25.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 44.4% · 25.6% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 6 of 22 (27.3%) |
| | extracted terms with no gold equivalent | 7 of 13 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-03 | partial (strength) | C3 (PASS-GEN-03) | MUST | SHOULD | weaker |
| PASS-PROC-03 | covered | C4 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-MARK-01 | partial (exception) | C12 (PASS-MARK-02) | SHOULD NOT | MUST NOT | stronger |
| PASS-BEING-02 | covered | C19 (PASS-BEING-01) | MUST NOT | MUST | same |

## Force differences (11)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-03 | C3 (PASS-GEN-03) | INSTRUCTION | ADVICE |
| PASS-PROC-03 | C4 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-05 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C6 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C9 (PASS-LOC-05) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-08 | C10 (PASS-LOC-06) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-01 | C12 (PASS-MARK-02) | ADVICE | REQUIREMENT |
| PASS-SIGN-03 | C20 (PASS-BEING-02) | REQUIREMENT | INSTRUCTION |
| PASS-USER-12 | C18 (PASS-USER-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-04 | C19 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-05 | C19 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (11)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-01 | C5 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C6 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-04 | C9 (PASS-LOC-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-08 | C10 (PASS-LOC-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-01 | C12 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-01 | C15 (PASS-MARK-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C13 (PASS-MARK-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C14 (PASS-MARK-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C16 (PASS-MARK-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIGN-01 | C11 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-12 | C18 (PASS-USER-02) | PASSER | DRIVER | yes (DRIVER) |

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C3 (PASS-GEN-03) | safely | about to; the way is clear; enough room |
| PASS-LOC-03 | C6 (PASS-LOC-02) | not enough clear distance ahead; to pass in safety; approaching the crest of a hill | view of the highway |
| PASS-LOC-08 | C10 (PASS-LOC-06) | near an intersection | lane where passing is permitted |
| PASS-MARK-02 | C13 (PASS-MARK-03), C14 (PASS-MARK-04), C16 (PASS-MARK-06) | enough BROKEN LINE remains ahead to complete the PASS safely | the way is clear; the way is clear; the way is clear |
| PASS-USER-12 | C18 (PASS-USER-02) | as much distance as possible | where practical |
| PASS-BEING-05 | C19 (PASS-BEING-01) | be prepared to slow down | if necessary; as far to the right side of the lane as is practical |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| DIVIDED HIGHWAY | (no gold equivalent) |
| PEDESTRIAN CROSSING | PEDESTRIAN CROSSOVER |
| NO PASSING ZONE | (no gold equivalent) |
| DOUBLE SOLID YELLOW LINE | (no gold equivalent) |
| DOUBLE DASHED YELLOW LINE | (no gold equivalent) |
| BROKEN YELLOW LINE | BROKEN LINE |
| SOLID YELLOW LINE | SOLID LINE |
| SOLID WHITE LINE | (no gold equivalent) |
| BROKEN WHITE LINE | (no gold equivalent) |
| CYCLIST | CYCLIST |
| TURN SIGNAL | (no gold equivalent) |
