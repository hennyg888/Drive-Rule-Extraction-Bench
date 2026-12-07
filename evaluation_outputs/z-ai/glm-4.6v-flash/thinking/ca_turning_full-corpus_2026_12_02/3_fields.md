# Field agreement: ca_turning_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/ca_turning_full-corpus_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 35 of 85 (24 covered, 11 partial), 37 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 94.6% |
| | same polarity (positive vs NOT) | 97.3% |
| | same strength (MUST > SHOULD > MAY) | 94.6% |
| | stronger · weaker · not a valid modal | 1 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 0 |
| force | exact | 27.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 21.2% · 29.7% · 13.1% |
| | section precision · recall · Jaccard | 97.1% · 77.6% · 77.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 6 of 19 (31.6%) |
| | extracted terms with no gold equivalent | 5 of 11 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-10 | covered | C4 (TURN-RT-BUSLANE-04) | MAY | MUST NOT | stronger |
| TURN-RT-12 | covered | C5 (TURN-RT-DEDICATED-05) | MUST | MAY | weaker |

## Force differences (27)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-01 | C1 (TURN-RT-BAS-01) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-01 | C6 (TURN-LT-BAS-06) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-02 | C1 (TURN-RT-BAS-01) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-02 | C6 (TURN-LT-BAS-06) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C1 (TURN-RT-BAS-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-02 | C1 (TURN-RT-BAS-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-03 | C1 (TURN-RT-BAS-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-04 | C1 (TURN-RT-BAS-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-06 | C1 (TURN-RT-BAS-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-07 | C1 (TURN-RT-BAS-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-10 | C4 (TURN-RT-BUSLANE-04) | PERMISSION | REQUIREMENT |
| TURN-RT-12 | C5 (TURN-RT-DEDICATED-05) | REQUIREMENT | PERMISSION |
| TURN-LT-01 | C6 (TURN-LT-BAS-06) | INSTRUCTION | REQUIREMENT |
| TURN-LT-02 | C6 (TURN-LT-BAS-06) | INSTRUCTION | REQUIREMENT |
| TURN-LT-03 | C6 (TURN-LT-BAS-06) | INSTRUCTION | REQUIREMENT |
| TURN-LT-05 | C6 (TURN-LT-BAS-06) | INSTRUCTION | REQUIREMENT |
| TURN-LT-06 | C6 (TURN-LT-BAS-06) | INSTRUCTION | REQUIREMENT |
| TURN-LT-07 | C6 (TURN-LT-BAS-06) | INSTRUCTION | REQUIREMENT |
| TURN-LT-08 | C6 (TURN-LT-BAS-06) | INSTRUCTION | REQUIREMENT |
| TURN-CTL-02 | C6 (TURN-LT-BAS-06) | INSTRUCTION | REQUIREMENT |
| TURN-CTL-06 | C6 (TURN-LT-BAS-06) | INSTRUCTION | REQUIREMENT |
| TURN-UT-07 | C9 (TURN-UT-PROHIB-09) | INSTRUCTION | REQUIREMENT |
| TURN-UT-08 | C9 (TURN-UT-PROHIB-09) | INSTRUCTION | REQUIREMENT |
| TURN-UT-09 | C9 (TURN-UT-PROHIB-09) | INSTRUCTION | REQUIREMENT |
| TURN-UT-10 | C9 (TURN-UT-PROHIB-09) | INSTRUCTION | REQUIREMENT |
| TURN-UT-11 | C9 (TURN-UT-PROHIB-09) | INSTRUCTION | REQUIREMENT |
| TURN-UT-12 | C9 (TURN-UT-PROHIB-09) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (9)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-SIG-01 | C1 (TURN-RT-BAS-01), C6 (TURN-LT-BAS-06) | 9.28, 9.33, 9.38 | 10.108, 10.112, 10.115, 10.116, 10.117, 10.118, 10.119, 10.120, 10.121, 10.122, 10.85, 10.87, 10.92, 10.93, 10.94, 10.95, 10.96, 10.97 | 0.0% |
| TURN-RT-01 | C1 (TURN-RT-BAS-01) | 10.142, 10.145, 10.154, 10.88, 10.89 | 10.85, 10.87, 10.92, 10.93, 10.94, 10.95, 10.96, 10.97 | 50.0% |
| TURN-RT-02 | C1 (TURN-RT-BAS-01) | 10.88, 10.90 | 10.85, 10.87, 10.92, 10.93, 10.94, 10.95, 10.96, 10.97 | 100.0% |
| TURN-RT-11 | C5 (TURN-RT-DEDICATED-05) | 10.105, 10.106, 10.107 | 10.104 | 100.0% |
| TURN-RT-12 | C5 (TURN-RT-DEDICATED-05) | 10.105 | 10.104 | 100.0% |
| TURN-LT-02 | C6 (TURN-LT-BAS-06) | 10.111, 10.113 | 10.108, 10.112, 10.115, 10.116, 10.117, 10.118, 10.119, 10.120, 10.121, 10.122 | 100.0% |
| TURN-CTL-02 | C6 (TURN-LT-BAS-06) | 10.111, 10.114, 10.56 | 10.108, 10.112, 10.115, 10.116, 10.117, 10.118, 10.119, 10.120, 10.121, 10.122 | 50.0% |
| TURN-CTL-06 | C6 (TURN-LT-BAS-06) | 10.111, 10.114 | 10.108, 10.112, 10.115, 10.116, 10.117, 10.118, 10.119, 10.120, 10.121, 10.122 | 100.0% |
| TURN-UT-05 | C8 (TURN-UT-ALLOW-08) | 10.127, 10.131 | 10.128, 10.129, 10.130 | 100.0% |

## Gold vague terms not found (11)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C1 (TURN-RT-BAS-01), C6 (TURN-LT-BAS-06) | about 100 feet | (none) |
| TURN-RT-01 | C1 (TURN-RT-BAS-01) | close to | (none) |
| TURN-RT-06 | C1 (TURN-RT-BAS-01) | when it is safe | (none) |
| TURN-LT-01 | C6 (TURN-LT-BAS-06) | close to | (none) |
| TURN-LT-05 | C6 (TURN-LT-BAS-06) | when it is safe | (none) |
| TURN-LT-06 | C6 (TURN-LT-BAS-06) | too soon | (none) |
| TURN-LT-07 | C6 (TURN-LT-BAS-06) | safe to start the turn | (none) |
| TURN-LT-08 | C6 (TURN-LT-BAS-06) | smoothly | (none) |
| TURN-SIGNL-01 | C2 (TURN-RT-RED-02) | it is safe | (none) |
| TURN-SIGNL-03 | C7 (TURN-LT-RED-07) | it is safe | (none) |
| TURN-UT-03 | C8 (TURN-UT-ALLOW-08) | residential district | no vehicles are approaching within 200 feet |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| INTERSECTION | INTERSECTION |
| LIMIT LINE | LIMIT LINE |
| PEDESTRIAN CROSSING | CROSSWALK |
| DOUBLE YELLOW LINE | (no gold equivalent) |
| SOLID WHITE LINE | (no gold equivalent) |
| CENTER DIVIDER | (no gold equivalent) |
| BUS LANE | PUBLIC TRANSIT BUS LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
