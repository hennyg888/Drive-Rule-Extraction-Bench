# Field agreement: ca_overtaking_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_overtaking_no-handbook_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 9 of 52 (3 covered, 6 partial), 11 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 72.7% |
| | same polarity (positive vs NOT) | 90.9% |
| | same strength (MUST > SHOULD > MAY) | 81.8% |
| | stronger · weaker · not a valid modal | 0 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 3 |
| force | exact | 27.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 27.3% |
| | whole actor | 9.1% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 16 (6.2%) |
| | extracted terms with no gold equivalent | 0 of 1 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (3)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-01 | partial (strength) | C18 (PASS-PROC-02) | MUST | SHOULD | weaker |
| PASS-PROC-01 | partial (strength) | C20 (PASS-PROC-04) | MUST | SHOULD | weaker |
| PASS-BEING-01 | partial (action) | C15 (PASS-BEING-02) | MUST | MUST NOT | same |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-MARK-01 | C10 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C9 (PASS-LOC-05) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C17 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C18 (PASS-PROC-02) | INSTRUCTION | ADVICE |
| PASS-PROC-01 | C20 (PASS-PROC-04) | INSTRUCTION | ADVICE |
| PASS-USER-19 | C13 (PASS-USER-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C15 (PASS-BEING-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-10 | C14 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (8)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-MARK-03 | C11 (PASS-MARK-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-01 | C9 (PASS-LOC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-07 | C12 (PASS-SIGN-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C17 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C18 (PASS-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C20 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C13 (PASS-USER-01) | PASSER | DRIVER of a vehicle | yes (DRIVER) |
| PASS-USER-19 | C13 (PASS-USER-01) | PASSER | DRIVER of a vehicle | yes (DRIVER) |

## Gold vague terms not found (5)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-MARK-03 | C11 (PASS-MARK-02) | it is safe | the way is clear |
| PASS-LOC-01 | C9 (PASS-LOC-05) | approaching a hill or curve | clear view; without interference with oncoming traffic |
| PASS-PROC-01 | C17 (PASS-PROC-01), C18 (PASS-PROC-02), C20 (PASS-PROC-04) | open highway | a speed greater than the vehicle being passed; as soon as safely possible |
| PASS-USER-19 | C13 (PASS-USER-01) | leave space | safe distance |
| PASS-BEING-10 | C14 (PASS-BEING-01) | it is possible | completely passed |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
