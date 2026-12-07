# Field agreement: ca_turning_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/ca_turning_no-handbook_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | ca · turning · no-handbook |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 11 of 85 (3 covered, 8 partial), 13 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 100.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 0 |
| force | exact | 30.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 0.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 20.0% · 25.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 19 (21.1%) |
| | extracted terms with no gold equivalent | 11 of 15 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (0)

None.

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-01 | C1 (TURN-SIG-01) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-02 | C1 (TURN-SIG-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C2 (TURN-RGT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-07 | C2 (TURN-RGT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-07 | C3 (TURN-RGT-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-01 | C4 (TURN-LFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-09 | C4 (TURN-LFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-09 | C5 (TURN-LFT-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-10 | C4 (TURN-LFT-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C1 (TURN-SIG-01) | about 100 feet | (none) |
| TURN-LT-01 | C4 (TURN-LFT-01) | close to | (none) |
| TURN-SIGNL-01 | C8 (TURN-RGT-03) | it is safe | the way is clear |
| TURN-SIGNL-03 | C10 (TURN-LFT-03) | it is safe | the way is clear |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| MOTOR VEHICLE | (no gold equivalent) |
| PEDESTRIAN | PEDESTRIAN |
| INTERSECTION | INTERSECTION |
| TURN SIGNAL | (no gold equivalent) |
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| TRAFFIC CONTROL SIGNAL | (no gold equivalent) |
| NO TURN ON RED SIGN | (no gold equivalent) |
| ONE WAY STREET | (no gold equivalent) |
| TWO WAY ROADWAY | (no gold equivalent) |
| U TURN | U-TURN |
| FREEWAY | (no gold equivalent) |
| CURVE | (no gold equivalent) |
| HILL | (no gold equivalent) |
