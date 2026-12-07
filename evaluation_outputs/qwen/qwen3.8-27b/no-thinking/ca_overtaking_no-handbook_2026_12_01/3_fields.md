# Field agreement: ca_overtaking_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/ca_overtaking_no-handbook_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 10 of 52 (6 covered, 4 partial), 11 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 72.7% |
| | same polarity (positive vs NOT) | 72.7% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 1 |
| force | exact | 18.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 63.6% |
| | whole actor | 54.5% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 8 |
| vocabulary | gold terms mapped | 2 of 16 (12.5%) |
| | extracted terms with no gold equivalent | 3 of 5 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (3)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-04 | covered | C10 (OVR-PROC-01) | MUST NOT | MUST | same |
| PASS-MARK-02 | partial (condition) | C9 (OVR-MARK-03) | MUST | MUST NOT | same |
| PASS-BEING-01 | covered | C15 (OVR-BEING-02) | MUST | MUST NOT | same |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-04 | C10 (OVR-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-01 | C7 (OVR-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C9 (OVR-MARK-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C3 (OVR-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C4 (OVR-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C6 (OVR-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-USER-02 | C2 (OVR-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-USER-19 | C12 (OVR-USER-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C15 (OVR-BEING-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (4)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-MARK-01 | C7 (OVR-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C9 (OVR-MARK-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-08 | C12 (OVR-USER-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-19 | C12 (OVR-USER-01) | PASSER | DRIVER | yes (DRIVER) |

## Gold vague terms not found (5)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-04 | C10 (OVR-PROC-01) | enough space | (none) |
| PASS-MARK-03 | C8 (OVR-MARK-02) | it is safe | the way ahead is clear |
| PASS-LOC-01 | C3 (OVR-LOC-01) | approaching a hill or curve | cannot see approaching vehicles |
| PASS-LOC-02 | C4 (OVR-LOC-02), C6 (OVR-LOC-04) | other hazardous area | too narrow to permit safe passing |
| PASS-USER-19 | C12 (OVR-USER-01) | leave space | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASSER | PASSER |
| SLOWED VEHICLE | (no gold equivalent) |
| BICYCLE LANE | (no gold equivalent) |
| CROSSING AREA | (no gold equivalent) |
| PEDESTRIAN CROSSING | CROSSWALK |
