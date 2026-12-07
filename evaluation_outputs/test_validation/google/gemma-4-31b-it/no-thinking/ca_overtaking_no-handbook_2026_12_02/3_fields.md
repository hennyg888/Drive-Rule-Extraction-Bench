# Field agreement: ca_overtaking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/ca_overtaking_no-handbook_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 8 of 52 (1 covered, 7 partial), 8 gold–extracted pairs |
| Checked | 2026-12-05T21:42:33 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 75.0% |
| | same polarity (positive vs NOT) | 87.5% |
| | same strength (MUST > SHOULD > MAY) | 87.5% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 2 |
| force | exact | 12.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 75.0% |
| | whole actor | 50.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 16 (12.5%) |
| | extracted terms with no gold equivalent | 2 of 4 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-SIDE-01 | partial (condition) | C2 (PASS-GEN-02) | MAY ONLY | MAY | same |
| PASS-BEING-01 | partial (strength) | C9 (PASS-BEING-02) | MUST | SHOULD NOT | weaker |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-LOC-02 | C3 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C3 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C4 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-01 | C5 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-04 | C5 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-04 | C8 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C9 (PASS-BEING-02) | INSTRUCTION | ADVICE |

## Actor differences (head term) (2)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-MARK-01 | C5 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-04 | C5 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |

## Gold vague terms not found (5)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-SIDE-01 | C2 (PASS-GEN-02) | safely; open highway | (none) |
| PASS-LOC-02 | C3 (PASS-LOC-01) | other hazardous area | (none) |
| PASS-LOC-03 | C3 (PASS-LOC-01) | at crossroads or driveways | (none) |
| PASS-LOC-01 | C4 (PASS-LOC-02) | approaching a hill or curve | visibility is obstructed |
| PASS-BEING-04 | C8 (PASS-BEING-01) | close behind; wishes to drive faster; move to the right | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| SOLID LINE | (no gold equivalent) |
| BROKEN LINE | (no gold equivalent) |
