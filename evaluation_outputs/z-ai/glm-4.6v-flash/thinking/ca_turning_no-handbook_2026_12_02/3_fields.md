# Field agreement: ca_turning_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/ca_turning_no-handbook_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | ca · turning · no-handbook |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 7 of 85 (2 covered, 5 partial), 7 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 71.4% |
| | same polarity (positive vs NOT) | 85.7% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 2 |
| force | exact | 28.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 7 |
| vocabulary | gold terms mapped | 3 of 19 (15.8%) |
| | extracted terms with no gold equivalent | 6 of 9 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIGNL-01 | partial (exception) | C7 (TURN-RED-RIGHT-01) | MAY | MAY ONLY | same |
| TURN-YLD-01 | partial (condition) | C6 (TURN-YIELD-PED-01) | MUST | MUST NOT | same |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-01 | C5 (TURN-SIGNAL-01) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-02 | C5 (TURN-SIGNAL-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-02 | C2 (TURN-LANE-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-01 | C4 (TURN-LANE-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-02 | C4 (TURN-LANE-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (3)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C5 (TURN-SIGNAL-01) | about 100 feet | (none) |
| TURN-LT-01 | C4 (TURN-LANE-02) | close to | (none) |
| TURN-SIGNL-01 | C7 (TURN-RED-RIGHT-01) | it is safe | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| RIGHT TURN LANE | (no gold equivalent) |
| LEFT TURN LANE | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| STOP SIGN | (no gold equivalent) |
| TRAFFIC SIGNAL | (no gold equivalent) |
| RED LIGHT | (no gold equivalent) |
| PEDESTRIAN CROSSING | CROSSWALK |
| U-TURN | U-TURN |
| MULTI-LANE HIGHWAY | (no gold equivalent) |
