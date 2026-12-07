# Field agreement: tx_overtaking_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/tx_overtaking_no-handbook_2026_12_01.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | tx · overtaking · no-handbook |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 9 of 58 (3 covered, 6 partial), 9 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 88.9% |
| | same polarity (positive vs NOT) | 88.9% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 0 |
| force | exact | 22.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 66.7% |
| | whole actor | 44.4% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 3 of 16 (18.8%) |
| | extracted terms with no gold equivalent | 1 of 4 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-BEING-01 | covered | C9 (PASS-BEING-01) | MUST NOT | MUST | same |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-02 | C7 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C8 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C6 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C4 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-03 | C3 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C9 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-02 | C9 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (3)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-03 | C6 (PASS-LOC-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-04 | C4 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-03 | C3 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |

## Gold vague terms not found (5)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-02 | C7 (PASS-PROC-01) | the way is clear | safely; without interfering with the safe operation |
| PASS-PROC-06 | C8 (PASS-PROC-02) | safely cleared | clearly visible |
| PASS-LOC-03 | C6 (PASS-LOC-04) | hill; curve; vision is limited | the view is obstructed |
| PASS-MARK-01 | C10 (PASS-MARK-01) | it is safe | the way is clear |
| PASS-SIDE-01 | C2 (PASS-GEN-02) | conditions permit doing so safely | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| SOLID LINE | (no gold equivalent) |
| BROKEN LINE | BROKEN LINE |
