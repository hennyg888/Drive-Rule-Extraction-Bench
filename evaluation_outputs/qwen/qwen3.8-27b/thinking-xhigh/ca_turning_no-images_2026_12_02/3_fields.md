# Field agreement: ca_turning_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_turning_no-images_2026_12_02.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · turning · no-images |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 69 of 85 (60 covered, 9 partial), 89 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 76.4% |
| | same polarity (positive vs NOT) | 96.6% |
| | same strength (MUST > SHOULD > MAY) | 78.6% |
| | stronger · weaker · not a valid modal | 0 · 19 · 0 |
| | differing pairs that stage 2 judged covered · partial | 14 · 7 |
| force | exact | 71.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 95.2% · 63.3% · 62.1% |
| | section precision · recall · Jaccard | 95.2% · 92.4% · 89.1% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 70.5% · 86.1% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 8 of 19 (42.1%) |
| | extracted terms with no gold equivalent | 4 of 12 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (21)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-02 | partial (strength) | C2 (TURN-GEN-02) | MUST | SHOULD | weaker |
| TURN-SIG-04 | partial (strength) | C4 (TURN-GEN-04) | MUST | SHOULD | weaker |
| TURN-RT-01 | covered | C17 (TURN-GEN-17) | MUST | MAY | weaker |
| TURN-RT-01 | covered | C24 (TURN-GEN-24) | MUST | MAY | weaker |
| TURN-RT-05 | covered | C38 (TURN-RT-07) | MUST | MAY | weaker |
| TURN-RT-08 | covered | C17 (TURN-GEN-17) | MUST | MAY | weaker |
| TURN-LT-01 | covered | C17 (TURN-GEN-17) | MUST | MAY | weaker |
| TURN-LT-01 | covered | C24 (TURN-GEN-24) | MUST | MAY | weaker |
| TURN-LT-06 | covered | C49 (TURN-LT-08) | MUST | MUST NOT | same |
| TURN-LT-06 | covered | C59 (TURN-LT-18) | MUST | MAY | weaker |
| TURN-LT-06 | covered | C17 (TURN-GEN-17) | MUST | MAY | weaker |
| TURN-LT-09 | partial (strength) | C54 (TURN-LT-13) | MUST | SHOULD | weaker |
| TURN-LT-09 | partial (strength) | C17 (TURN-GEN-17) | MUST | MAY | weaker |
| TURN-LT-10 | covered | C17 (TURN-GEN-17) | MUST | MAY | weaker |
| TURN-LT-12 | partial (strength) | C57 (TURN-LT-16) | MUST | SHOULD | weaker |
| TURN-LT-12 | partial (strength) | C17 (TURN-GEN-17) | MUST | MAY | weaker |
| TURN-LT-12 | partial (strength) | C24 (TURN-GEN-24) | MUST | MAY | weaker |
| TURN-LT-13 | covered | C17 (TURN-GEN-17) | MUST | MAY | weaker |
| TURN-CTL-02 | covered | C8 (TURN-GEN-08) | MUST | MAY ONLY | weaker |
| TURN-SIGNL-02 | covered | C75 (TURN-SIG-02) | MUST NOT | MUST | same |
| TURN-BIKE-01 | covered | C12 (TURN-GEN-12) | MUST NOT | MAY ONLY | weaker |

## Force differences (25)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-02 | C2 (TURN-GEN-02) | INSTRUCTION | ADVICE |
| TURN-SIG-04 | C4 (TURN-GEN-04) | INSTRUCTION | ADVICE |
| TURN-RT-01 | C17 (TURN-GEN-17) | INSTRUCTION | PERMISSION |
| TURN-RT-01 | C24 (TURN-GEN-24) | INSTRUCTION | PERMISSION |
| TURN-RT-05 | C15 (TURN-GEN-15) | REQUIREMENT | INSTRUCTION |
| TURN-RT-05 | C38 (TURN-RT-07) | REQUIREMENT | PERMISSION |
| TURN-RT-08 | C17 (TURN-GEN-17) | INSTRUCTION | PERMISSION |
| TURN-LT-01 | C17 (TURN-GEN-17) | INSTRUCTION | PERMISSION |
| TURN-LT-01 | C24 (TURN-GEN-24) | INSTRUCTION | PERMISSION |
| TURN-LT-04 | C15 (TURN-GEN-15) | REQUIREMENT | INSTRUCTION |
| TURN-LT-06 | C59 (TURN-LT-18) | INSTRUCTION | PERMISSION |
| TURN-LT-06 | C17 (TURN-GEN-17) | INSTRUCTION | PERMISSION |
| TURN-LT-09 | C54 (TURN-LT-13) | INSTRUCTION | ADVICE |
| TURN-LT-09 | C17 (TURN-GEN-17) | INSTRUCTION | PERMISSION |
| TURN-LT-10 | C17 (TURN-GEN-17) | INSTRUCTION | PERMISSION |
| TURN-LT-12 | C57 (TURN-LT-16) | INSTRUCTION | ADVICE |
| TURN-LT-12 | C17 (TURN-GEN-17) | INSTRUCTION | PERMISSION |
| TURN-LT-12 | C24 (TURN-GEN-24) | INSTRUCTION | PERMISSION |
| TURN-LT-13 | C17 (TURN-GEN-17) | INSTRUCTION | PERMISSION |
| TURN-CTL-02 | C8 (TURN-GEN-08) | INSTRUCTION | PERMISSION |
| TURN-CTL-06 | C46 (TURN-LT-05) | INSTRUCTION | REQUIREMENT |
| TURN-SIGNL-02 | C74 (TURN-SIG-01) | REQUIREMENT | INSTRUCTION |
| TURN-UT-06 | C67 (TURN-UT-06) | REQUIREMENT | INSTRUCTION |
| TURN-USER-02 | C28 (TURN-GEN-28) | INSTRUCTION | REQUIREMENT |
| TURN-BIKE-01 | C12 (TURN-GEN-12) | REQUIREMENT | PERMISSION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C2 (TURN-GEN-02) | about 100 feet | (none) |
| TURN-SIG-03 | C3 (TURN-GEN-03) | almost through | shortly |
| TURN-RT-01 | C32 (TURN-RT-01), C17 (TURN-GEN-17), C24 (TURN-GEN-24) | close to | (none) |
| TURN-LT-01 | C42 (TURN-LT-01), C17 (TURN-GEN-17), C24 (TURN-GEN-24) | close to | (none) |
| TURN-CTL-05 | C11 (TURN-GEN-11) | when it is safe | (none) |
| TURN-UT-03 | C64 (TURN-UT-03) | residential district | (none) |
| TURN-BIKE-02 | C13 (TURN-GEN-13) | when it is safe | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| LIMIT LINE | LIMIT LINE |
| CROSSWALK | CROSSWALK |
| NO TURN ON RED SIGN | (no gold equivalent) |
| NO U-TURN SIGN | (no gold equivalent) |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| ROUNDABOUT | ROUNDABOUT |
