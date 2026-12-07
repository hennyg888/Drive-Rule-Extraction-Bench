# Field agreement: ca_turning_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_turning_no-handbook_2026_12_02.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · turning · no-handbook |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 22 of 85 (11 covered, 11 partial), 25 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 88.0% |
| | same polarity (positive vs NOT) | 92.0% |
| | same strength (MUST > SHOULD > MAY) | 88.0% |
| | stronger · weaker · not a valid modal | 2 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 1 |
| force | exact | 56.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 14.3% · 11.1% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 6 of 19 (31.6%) |
| | extracted terms with no gold equivalent | 11 of 17 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (3)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-MARK-01 | covered | C40 (TURN-MARK-02) | MAY | MUST NOT | stronger |
| TURN-GEN-03 | partial (strength) | C5 (TURN-GEN-05) | MUST | SHOULD | weaker |
| TURN-SIGNL-03 | covered | C14 (TURN-SIG-03) | MAY | MUST NOT | stronger |

## Force differences (11)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-02 | C2 (TURN-GEN-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C11 (TURN-LANE-06) | INSTRUCTION | REQUIREMENT |
| TURN-RT-07 | C7 (TURN-LANE-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-07 | C11 (TURN-LANE-06) | INSTRUCTION | REQUIREMENT |
| TURN-RT-08 | C11 (TURN-LANE-06) | INSTRUCTION | REQUIREMENT |
| TURN-MARK-01 | C40 (TURN-MARK-02) | PERMISSION | REQUIREMENT |
| TURN-GEN-03 | C5 (TURN-GEN-05) | INSTRUCTION | ADVICE |
| TURN-SIGNL-03 | C14 (TURN-SIG-03) | PERMISSION | REQUIREMENT |
| TURN-UT-09 | C37 (TURN-UTR-07) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C24 (TURN-YLD-01) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C26 (TURN-YLD-03) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C2 (TURN-GEN-02) | about 100 feet | (none) |
| TURN-LT-01 | C9 (TURN-LANE-04) | close to | (none) |
| TURN-SIGNL-01 | C13 (TURN-SIG-02) | it is safe | vehicles having the right-of-way |
| TURN-SIGNL-03 | C14 (TURN-SIG-03) | it is safe | (none) |
| TURN-YLD-02 | C24 (TURN-YLD-01), C26 (TURN-YLD-03) | close enough to be dangerous | lawfully; lawfully; approaching closely enough to be a hazard |
| TURN-YLD-05 | C28 (TURN-YLD-05) | with caution | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| RIGHT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| RED SIGNAL | (no gold equivalent) |
| GREEN SIGNAL | (no gold equivalent) |
| GREEN ARROW | (no gold equivalent) |
| YELLOW SIGNAL | (no gold equivalent) |
| STOP SIGN | (no gold equivalent) |
| PEDESTRIAN | PEDESTRIAN |
| CYCLIST | BICYCLIST |
| ONCOMING VEHICLE | (no gold equivalent) |
| TURN LANE | (no gold equivalent) |
| DOUBLE YELLOW LINE | (no gold equivalent) |
