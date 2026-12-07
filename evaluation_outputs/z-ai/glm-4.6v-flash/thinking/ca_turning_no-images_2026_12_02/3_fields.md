# Field agreement: ca_turning_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/ca_turning_no-images_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | ca · turning · no-images |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 22 of 85 (15 covered, 7 partial), 23 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 95.7% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 95.7% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 0 |
| force | exact | 65.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 14.2% · 25.4% · 10.0% |
| | section precision · recall · Jaccard | 97.7% · 81.1% · 80.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 19 (10.5%) |
| | extracted terms with no gold equivalent | 1 of 3 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-12 | covered | C4 (TURN-RIGHT-DEDICATED-LANE-04) | MUST | MAY | weaker |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-05 | C1 (TURN-RIGHT-GEN-01) | REQUIREMENT | INSTRUCTION |
| TURN-RT-12 | C4 (TURN-RIGHT-DEDICATED-LANE-04) | REQUIREMENT | PERMISSION |
| TURN-LT-04 | C5 (TURN-LEFT-GEN-05) | REQUIREMENT | INSTRUCTION |
| TURN-UT-07 | C8 (TURN-U-TURN-PROHIBITIONS-08) | INSTRUCTION | REQUIREMENT |
| TURN-UT-08 | C8 (TURN-U-TURN-PROHIBITIONS-08) | INSTRUCTION | REQUIREMENT |
| TURN-UT-09 | C8 (TURN-U-TURN-PROHIBITIONS-08) | INSTRUCTION | REQUIREMENT |
| TURN-UT-10 | C8 (TURN-U-TURN-PROHIBITIONS-08) | INSTRUCTION | REQUIREMENT |
| TURN-UT-11 | C8 (TURN-U-TURN-PROHIBITIONS-08) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (8)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-RT-07 | C1 (TURN-RIGHT-GEN-01) | 10.142, 10.145, 10.152, 10.154, 10.88, 10.97 | 10.85, 10.93, 10.94, 10.95, 10.96 | 50.0% |
| TURN-RT-11 | C4 (TURN-RIGHT-DEDICATED-LANE-04) | 10.105, 10.107 | 10.104 | 100.0% |
| TURN-RT-12 | C4 (TURN-RIGHT-DEDICATED-LANE-04) | 10.105 | 10.104 | 100.0% |
| TURN-LT-07 | C5 (TURN-LEFT-GEN-05) | 10.111, 10.121 | 10.115, 10.117, 10.118, 10.122 | 100.0% |
| TURN-SIGNL-01 | C2 (TURN-RIGHT-RED-LIGHT-02) | 10.99, 12.6, 12.7, 12.8 | 12.4, 12.99 | 50.0% |
| TURN-SIGNL-02 | C3 (TURN-RIGHT-RED-ARROW-03) | 10.101, 12.11 | 10.100, 12.9 | 100.0% |
| TURN-SIGNL-03 | C6 (TURN-LEFT-RED-LIGHT-06) | 10.125, 12.6 | 10.124 | 50.0% |
| TURN-UT-05 | C7 (TURN-U-TURN-PERMISSIONS-07) | 10.127, 10.131 | 10.128, 10.129, 10.130 | 100.0% |

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C1 (TURN-RIGHT-GEN-01), C5 (TURN-LEFT-GEN-05) | about 100 feet | (none) |
| TURN-RT-06 | C1 (TURN-RIGHT-GEN-01) | when it is safe | (none) |
| TURN-LT-07 | C5 (TURN-LEFT-GEN-05) | safe to start the turn | (none) |
| TURN-LT-08 | C5 (TURN-LEFT-GEN-05) | smoothly | (none) |
| TURN-SIGNL-01 | C2 (TURN-RIGHT-RED-LIGHT-02) | it is safe | (none) |
| TURN-SIGNL-03 | C6 (TURN-LEFT-RED-LIGHT-06) | it is safe | (none) |
| TURN-UT-03 | C7 (TURN-U-TURN-PERMISSIONS-07) | residential district | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| LIMIT LINE | LIMIT LINE |
| CROSSWALK | CROSSWALK |
| NO U-TURN SIGN | (no gold equivalent) |
