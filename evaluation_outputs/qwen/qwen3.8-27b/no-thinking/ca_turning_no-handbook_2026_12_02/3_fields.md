# Field agreement: ca_turning_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/ca_turning_no-handbook_2026_12_02.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | ca · turning · no-handbook |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 15 of 85 (7 covered, 8 partial), 16 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 93.8% |
| | same polarity (positive vs NOT) | 93.8% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 1 |
| force | exact | 37.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 40.0% · 33.3% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 13 |
| vocabulary | gold terms mapped | 6 of 19 (31.6%) |
| | extracted terms with no gold equivalent | 2 of 8 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-LT-02 | partial (condition) | C18 (TURN-MARK-02) | MUST | MUST NOT | same |

## Force differences (10)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-01 | C5 (TURN-SIG-01) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-02 | C7 (TURN-SIG-03) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C2 (TURN-GEN-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-01 | C1 (TURN-GEN-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-02 | C18 (TURN-MARK-02) | INSTRUCTION | REQUIREMENT |
| TURN-UT-01 | C1 (TURN-GEN-01) | INSTRUCTION | REQUIREMENT |
| TURN-UT-07 | C15 (TURN-U-01) | INSTRUCTION | REQUIREMENT |
| TURN-UT-09 | C15 (TURN-U-01) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C3 (TURN-GEN-03) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C14 (TURN-LEFT-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (3)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C7 (TURN-SIG-03) | about 100 feet | (none) |
| TURN-SIGNL-01 | C11 (TURN-RIGHT-01) | it is safe | (none) |
| TURN-YLD-02 | C3 (TURN-GEN-03), C14 (TURN-LEFT-02) | close enough to be dangerous | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| INTERSECTION | INTERSECTION |
| TRAFFIC SIGNAL | (no gold equivalent) |
| PEDESTRIAN | PEDESTRIAN |
| CYCLIST | BICYCLIST |
| CROSSWALK | CROSSWALK |
| U-TURN | U-TURN |
| BUS STOP | (no gold equivalent) |
