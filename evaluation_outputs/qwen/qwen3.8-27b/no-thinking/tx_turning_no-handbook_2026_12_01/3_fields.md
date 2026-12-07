# Field agreement: tx_turning_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/tx_turning_no-handbook_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | tx · turning · no-handbook |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 7 of 60 (6 covered, 1 partial), 7 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 85.7% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 85.7% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 1 |
| force | exact | 85.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 50.0% · 33.3% |
| penalty | gold penalties kept | 3 of 3 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 1 of 10 (10.0%) |
| | extracted terms with no gold equivalent | 7 of 8 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-03 | partial (condition) | C2 (TURN-GEN-02) | MUST | MAY | weaker |

## Force differences (1)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-03 | C2 (TURN-GEN-02) | REQUIREMENT | PERMISSION |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (1)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-RT-03 | C4 (TURN-PROC-01) | swinging wide | as close as practicable |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| INTERSECTION | (no gold equivalent) |
| TRAFFIC CONTROL SIGNAL | (no gold equivalent) |
| STOP SIGN | (no gold equivalent) |
| YIELD SIGN | (no gold equivalent) |
| LANE | (no gold equivalent) |
| PEDESTRIAN CROSSING | (no gold equivalent) |
| MEDIAN | (no gold equivalent) |
