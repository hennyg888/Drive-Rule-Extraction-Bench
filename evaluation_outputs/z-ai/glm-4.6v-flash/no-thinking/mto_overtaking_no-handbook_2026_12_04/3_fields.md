# Field agreement: mto_overtaking_no-handbook_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/mto_overtaking_no-handbook_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | mto · overtaking · no-handbook |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 8 of 77 (2 covered, 6 partial), 9 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 44.4% |
| | same polarity (positive vs NOT) | 77.8% |
| | same strength (MUST > SHOULD > MAY) | 55.6% |
| | stronger · weaker · not a valid modal | 0 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 5 |
| force | exact | 55.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 55.6% |
| | whole actor | 44.4% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 20.0% · 50.0% |
| penalty | gold penalties kept | 1 of 2 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 22 (9.1%) |
| | extracted terms with no gold equivalent | 0 of 2 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-01 | partial (strength) | C8 (PASS-PROC-04) | MUST | SHOULD | weaker |
| PASS-PROC-01 | partial (strength) | C9 (PASS-PROC-05) | MUST | SHOULD | weaker |
| PASS-PROC-03 | partial (strength) | C9 (PASS-PROC-05) | MUST NOT | SHOULD | weaker |
| PASS-USER-08 | partial (strength) | C12 (PASS-USER-02) | MUST | SHOULD | weaker |
| PASS-USER-25 | partial (condition) | C11 (PASS-USER-01) | MUST | MUST NOT | same |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-PROC-01 | C8 (PASS-PROC-04) | INSTRUCTION | ADVICE |
| PASS-LOC-03 | C2 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-05 | C5 (PASS-PROC-01) | ADVICE | INSTRUCTION |
| PASS-USER-08 | C12 (PASS-USER-02) | INSTRUCTION | ADVICE |

## Actor differences (head term) (4)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-01 | C1 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C2 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-05 | C5 (PASS-PROC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-25 | C11 (PASS-USER-01) | DRIVER | PASSER | yes (DRIVER) |

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-PROC-01 | C8 (PASS-PROC-04), C9 (PASS-PROC-05) | the way is clear | (none) |
| PASS-LOC-03 | C2 (PASS-LOC-02) | not enough clear distance ahead; to pass in safety; approaching the crest of a hill | (none) |
| PASS-USER-08 | C12 (PASS-USER-02) | more room | (none) |
| PASS-USER-25 | C11 (PASS-USER-01) | a safe distance | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-USER-25 | C11 (PASS-USER-01) | A heavy fine and six demerit points for a first offence. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
