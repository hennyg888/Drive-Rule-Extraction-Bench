# Field agreement: ca_overtaking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/ca_overtaking_no-handbook_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 7 of 52 (3 covered, 4 partial), 10 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 50.0% |
| | same polarity (positive vs NOT) | 90.0% |
| | same strength (MUST > SHOULD > MAY) | 80.0% |
| | stronger · weaker · not a valid modal | 1 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 5 |
| force | exact | 40.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 90.0% |
| | whole actor | 90.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 16 (18.8%) |
| | extracted terms with no gold equivalent | 2 of 5 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-SIDE-01 | partial (condition) | C1 (PASS-GEN-01) | MAY ONLY | MUST | stronger |
| PASS-SIDE-01 | partial (condition) | C3 (PASS-RIGHT-01) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (condition) | C4 (PASS-RIGHT-02) | MAY ONLY | MAY | same |
| PASS-BEING-01 | partial (strength) | C12 (PASS-BEING-01) | MUST | MUST NOT | same |
| PASS-BEING-01 | partial (strength) | C13 (PASS-BEING-02) | MUST | SHOULD | weaker |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-MARK-01 | C5 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C7 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-01 | C1 (PASS-GEN-01) | PERMISSION | REQUIREMENT |
| PASS-USER-08 | C11 (PASS-USER-01) | REQUIREMENT | INSTRUCTION |
| PASS-BEING-01 | C12 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C13 (PASS-BEING-02) | INSTRUCTION | ADVICE |

## Actor differences (head term) (1)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-MARK-01 | C5 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |

## Gold vague terms not found (3)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-LOC-01 | C7 (PASS-LOC-03) | approaching a hill or curve | visibility is obstructed |
| PASS-SIDE-01 | C1 (PASS-GEN-01), C3 (PASS-RIGHT-01), C4 (PASS-RIGHT-02) | safely; open highway | sufficient paved lane |
| PASS-USER-19 | C11 (PASS-USER-01) | leave space | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| SOLID YELLOW LINE | (no gold equivalent) |
| DOUBLE SOLID YELLOW LINES | (no gold equivalent) |
| CYCLIST | BICYCLIST |
