# Field agreement: ca_overtaking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/ca_overtaking_no-handbook_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 7 of 52 (3 covered, 4 partial), 8 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 87.5% |
| | same polarity (positive vs NOT) | 87.5% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 1 |
| force | exact | 37.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 50.0% |
| | whole actor | 50.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 16 (12.5%) |
| | extracted terms with no gold equivalent | 0 of 2 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-USER-20 | partial (exception) | C11 (PASS-USER-02) | MUST | MUST NOT | same |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-MARK-01 | C1 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C5 (PASS-LOC-05) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C2 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C4 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-USER-19 | C10 (PASS-USER-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (4)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-MARK-01 | C1 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-08 | C10 (PASS-USER-01) | PASSER | DRIVER of a motor vehicle | yes (DRIVER) |
| PASS-USER-19 | C10 (PASS-USER-01) | PASSER | DRIVER of a motor vehicle | yes (DRIVER) |
| PASS-USER-20 | C11 (PASS-USER-02) | DRIVER | PASSER | yes (DRIVER) |

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-LOC-01 | C5 (PASS-LOC-05) | approaching a hill or curve | (none) |
| PASS-LOC-02 | C2 (PASS-LOC-02), C4 (PASS-LOC-04) | other hazardous area | (none) |
| PASS-USER-19 | C10 (PASS-USER-01) | leave space | where practical |
| PASS-USER-20 | C11 (PASS-USER-02) | safely across | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-USER-20 | C11 (PASS-USER-02) | Fine up to $1,000 and possible one-year suspension. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
