# Field agreement: tx_turning_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/tx_turning_no-handbook_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | tx · turning · no-handbook |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 6 of 60 (3 covered, 3 partial), 6 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 33.3% |
| | same polarity (positive vs NOT) | 50.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 1 |
| force | exact | 66.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | n/a · 0.0% |
| penalty | gold penalties kept | 3 of 3 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 0 of 10 (0.0%) |
| | extracted terms with no gold equivalent | 1 of 1 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-01 | partial (strength) | C7 (RIGHT-TURN-ON-RED-01) | MAY | MAY ONLY | same |
| TURN-SIG-05 | covered | C2 (TURN-INTERSECTIONS-02) | MUST | MUST NOT | same |
| TURN-SIG-06 | covered | C2 (TURN-INTERSECTIONS-02) | MUST | MUST NOT | same |
| TURN-LT-04 | covered | C2 (TURN-INTERSECTIONS-02) | MUST | MUST NOT | same |

## Force differences (2)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-IND-01 | C5 (TURN-SIGNALING-01) | INSTRUCTION | REQUIREMENT |
| TURN-IND-03 | C6 (TURN-SIGNALING-02) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (0)

None.

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| TURN LANE | (no gold equivalent) |
