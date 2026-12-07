# Field agreement: tx_overtaking_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/tx_overtaking_no-handbook_2026_12_01.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | tx · overtaking · no-handbook |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 10 of 58 (4 covered, 6 partial), 12 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 58.3% |
| | same polarity (positive vs NOT) | 83.3% |
| | same strength (MUST > SHOULD > MAY) | 75.0% |
| | stronger · weaker · not a valid modal | 2 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 4 |
| force | exact | 16.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 75.0% |
| | whole actor | 75.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 14.3% · 12.5% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 16 (18.8%) |
| | extracted terms with no gold equivalent | 1 of 4 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-05 | covered | C8 (PASS-PROC-02) | SHOULD NOT | MUST | stronger |
| PASS-SIDE-01 | partial (condition) | C1 (PASS-GEN-01) | MAY ONLY | MUST | stronger |
| PASS-SIDE-01 | partial (condition) | C2 (PASS-GEN-02) | MAY ONLY | MAY | same |
| PASS-SIDE-02 | partial (condition) | C3 (PASS-GEN-03) | MAY ONLY | MAY | same |
| PASS-BEING-01 | partial (strength) | C9 (PASS-BEING-01) | MUST NOT | SHOULD | weaker |

## Force differences (10)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-03 | C7 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-05 | C8 (PASS-PROC-02) | ADVICE | REQUIREMENT |
| PASS-PROC-03 | C7 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C8 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C6 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C5 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C4 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-01 | C1 (PASS-GEN-01) | PERMISSION | REQUIREMENT |
| PASS-BEING-01 | C9 (PASS-BEING-01) | INSTRUCTION | ADVICE |

## Actor differences (head term) (3)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-02 | C6 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C5 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C4 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C7 (PASS-PROC-01) | the proper signal | (none) |
| PASS-GEN-05 | C8 (PASS-PROC-02) | too quickly | far enough behind |
| PASS-PROC-06 | C1 (PASS-GEN-01), C8 (PASS-PROC-02) | safely cleared | far enough behind |
| PASS-LOC-03 | C5 (PASS-LOC-02) | hill; curve; vision is limited | (none) |
| PASS-MARK-02 | C4 (PASS-LOC-01) | not safe | (none) |
| PASS-SIDE-01 | C1 (PASS-GEN-01), C2 (PASS-GEN-02) | conditions permit doing so safely | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| OVERTAKING | PASS |
| PASSER | PASSER |
| SOLID YELLOW LINE | SOLID YELLOW LINE |
| OBSTRUCTED VIEW | (no gold equivalent) |
