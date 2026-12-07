# Field agreement: mto_turning_no-handbook_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/mto_turning_no-handbook_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | mto · turning · no-handbook |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 5 of 98 (1 covered, 4 partial), 7 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 0.0% |
| | same polarity (positive vs NOT) | 14.3% |
| | same strength (MUST > SHOULD > MAY) | 85.7% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 5 |
| force | exact | 100.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 4 of 4 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 0 of 15 (0.0%) |
| | extracted terms with no gold equivalent | 2 of 2 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (7)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-GEN-04 | partial (condition) | C4 (TURN-YIELD-04) | MUST | MUST NOT | same |
| TURN-GEN-04 | partial (condition) | C5 (TURN-YIELD-05) | MUST | MUST NOT | same |
| TURN-RT-02 | partial (strength) | C1 (TURN-LANE-POS-01) | MUST | SHOULD | weaker |
| TURN-RT-06 | partial (condition) | C4 (TURN-YIELD-04) | MUST | MUST NOT | same |
| TURN-LT-03 | partial (condition) | C5 (TURN-YIELD-05) | MUST | MUST NOT | same |
| TURN-SIG-02 | covered | C4 (TURN-YIELD-04) | MUST | MUST NOT | same |
| TURN-SIG-02 | covered | C5 (TURN-YIELD-05) | MUST | MUST NOT | same |

## Force differences (0)

None.

## Actor differences (head term) (0)

None.

## Gold vague terms not found (3)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-RT-02 | C1 (TURN-LANE-POS-01) | the way is clear; as far to the right of the road as possible | (none) |
| TURN-RT-06 | C4 (TURN-YIELD-04) | approaching | (none) |
| TURN-LT-03 | C5 (TURN-YIELD-05) | approaching | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| INTERSECTION | (no gold equivalent) |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
