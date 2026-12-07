# Field agreement: tx_overtaking_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/tx_overtaking_no-handbook_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | tx · overtaking · no-handbook |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 8 of 58 (3 covered, 5 partial), 9 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 77.8% |
| | same polarity (positive vs NOT) | 77.8% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 0 |
| force | exact | 11.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 44.4% |
| | whole actor | 33.3% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 12.5% · 33.3% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 16 (12.5%) |
| | extracted terms with no gold equivalent | 4 of 6 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-01 | covered | C5 (OVRT-PROC-03) | MUST | MUST NOT | same |
| PASS-USER-07 | covered | C4 (OVRT-PROC-02) | MUST NOT | MUST | same |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C5 (OVRT-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C4 (OVRT-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C6 (OVRT-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C8 (OVRT-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C7 (OVRT-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-03 | C9 (OVRT-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-USER-07 | C4 (OVRT-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C11 (OVRT-BEING-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (5)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C5 (OVRT-PROC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C6 (OVRT-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C8 (OVRT-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C7 (OVRT-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-03 | C9 (OVRT-MARK-01) | DRIVER | PASSER | yes (DRIVER) |

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C5 (OVRT-PROC-03) | the time is right | not safe |
| PASS-PROC-06 | C4 (OVRT-PROC-02) | safely cleared | (none) |
| PASS-LOC-03 | C7 (OVRT-LOC-02) | hill; curve; vision is limited | (none) |
| PASS-MARK-01 | C10 (OVRT-MARK-02) | it is safe | the way is clear |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASSER | PASSER |
| PASSED VEHICLE | (no gold equivalent) |
| SOLID LINE | (no gold equivalent) |
| BROKEN LINE | BROKEN LINE |
| CURVE | (no gold equivalent) |
| HILL CREST | (no gold equivalent) |
