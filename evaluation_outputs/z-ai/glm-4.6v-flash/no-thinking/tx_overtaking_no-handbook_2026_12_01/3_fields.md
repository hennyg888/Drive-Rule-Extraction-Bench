# Field agreement: tx_overtaking_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/tx_overtaking_no-handbook_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | tx · overtaking · no-handbook |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 4 of 58 (0 covered, 4 partial), 4 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 25.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 25.0% |
| | stronger · weaker · not a valid modal | 0 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 3 |
| force | exact | 25.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 75.0% |
| | whole actor | 50.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 16 (12.5%) |
| | extracted terms with no gold equivalent | 0 of 2 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (3)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-03 | partial (strength) | C7 (OVERTAKE-PROC-05) | MUST | SHOULD | weaker |
| PASS-PROC-03 | partial (strength) | C7 (OVERTAKE-PROC-05) | MUST | SHOULD | weaker |
| PASS-BEING-04 | partial (strength) | C14 (OVERTAKE-BEING-01) | MUST | SHOULD | weaker |

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-03 | C7 (OVERTAKE-PROC-05) | INSTRUCTION | ADVICE |
| PASS-PROC-03 | C7 (OVERTAKE-PROC-05) | INSTRUCTION | ADVICE |
| PASS-BEING-04 | C14 (OVERTAKE-BEING-01) | INSTRUCTION | ADVICE |

## Actor differences (head term) (1)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-USER-02 | C9 (OVERTAKE-PROC-07) | DRIVER | OVERTAKER | yes (DRIVER) |

## Gold vague terms not found (2)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C7 (OVERTAKE-PROC-05) | the proper signal | (none) |
| PASS-BEING-04 | C14 (OVERTAKE-BEING-01) | as safe and easy as possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| OVERTAKE | PASS |
| OVERTAKER | PASSER |
