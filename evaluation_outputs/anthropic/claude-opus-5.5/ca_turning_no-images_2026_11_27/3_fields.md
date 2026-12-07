# Field agreement: ca_turning_no-images_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_turning_no-images_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · turning · no-images |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 79 of 85 (62 covered, 17 partial), 89 gold–extracted pairs |
| Checked | 2026-12-07T14:51:53 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 88.8% |
| | same polarity (positive vs NOT) | 97.8% |
| | same strength (MUST > SHOULD > MAY) | 91.0% |
| | stronger · weaker · not a valid modal | 2 · 6 · 0 |
| | differing pairs that stage 2 judged covered · partial | 5 · 5 |
| force | exact | 84.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 98.7% · 74.9% · 74.4% |
| | section precision · recall · Jaccard | 100.0% · 94.4% · 94.4% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 75.0% · 93.2% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 15 of 19 (79.0%) |
| | extracted terms with no gold equivalent | 1 of 16 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (10)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-04 | partial (strength) | C5 (TURN-GEN-05) | MUST | SHOULD | weaker |
| TURN-RT-05 | partial (condition) | C25 (TURN-RT-10) | MUST | MAY | weaker |
| TURN-RT-08 | partial (exception) | C74 (TURN-LANE-07) | MUST | MAY | weaker |
| TURN-RT-11 | covered | C26 (TURN-RT-11) | MAY | MUST | stronger |
| TURN-LT-06 | partial (action) | C73 (TURN-LANE-06) | MUST | MAY | weaker |
| TURN-LT-06 | partial (action) | C77 (TURN-LANE-10) | MUST | MAY | weaker |
| TURN-LT-15 | covered | C36 (TURN-LT-10) | MUST | MUST NOT | same |
| TURN-CTL-02 | covered | C42 (TURN-CTL-02) | MUST | MAY ONLY | weaker |
| TURN-SIGNL-02 | covered | C50 (TURN-SIG-02) | MUST NOT | MUST | same |
| TURN-SIGNL-03 | covered | C30 (TURN-LT-04) | MAY | MUST | stronger |

## Force differences (14)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-04 | C5 (TURN-GEN-05) | INSTRUCTION | ADVICE |
| TURN-RT-05 | C20 (TURN-RT-05) | REQUIREMENT | INSTRUCTION |
| TURN-RT-05 | C25 (TURN-RT-10) | REQUIREMENT | PERMISSION |
| TURN-RT-08 | C74 (TURN-LANE-07) | INSTRUCTION | PERMISSION |
| TURN-RT-11 | C26 (TURN-RT-11) | PERMISSION | REQUIREMENT |
| TURN-LT-04 | C30 (TURN-LT-04) | REQUIREMENT | INSTRUCTION |
| TURN-LT-06 | C73 (TURN-LANE-06) | INSTRUCTION | PERMISSION |
| TURN-LT-06 | C77 (TURN-LANE-10) | INSTRUCTION | PERMISSION |
| TURN-CTL-02 | C42 (TURN-CTL-02) | INSTRUCTION | PERMISSION |
| TURN-SIGNL-02 | C50 (TURN-SIG-02) | REQUIREMENT | INSTRUCTION |
| TURN-SIGNL-03 | C30 (TURN-LT-04) | PERMISSION | INSTRUCTION |
| TURN-UT-06 | C60 (TURN-UT-06) | REQUIREMENT | INSTRUCTION |
| TURN-YLD-01 | C15 (TURN-GEN-15) | REQUIREMENT | INSTRUCTION |
| TURN-YLD-03 | C76 (TURN-LANE-09) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C2 (TURN-GEN-02) | about 100 feet | (none) |
| TURN-SIG-04 | C5 (TURN-GEN-05) | no longer needed | (none) |
| TURN-LT-06 | C32 (TURN-LT-06), C73 (TURN-LANE-06), C77 (TURN-LANE-10) | too soon | (none) |
| TURN-LT-11 | C73 (TURN-LANE-06) | any lane that is open | (none) |
| TURN-GEN-05 | C13 (TURN-GEN-13) | another slippery surface | fast turns |
| TURN-SIGNL-04 | C51 (TURN-SIG-03), C52 (TURN-SIG-04) | cautiously | cannot stop safely |
| TURN-USER-01 | C82 (TURN-USER-03) | approaching | (none) |
| TURN-BIKE-03 | C80 (TURN-USER-01) | in the path toward the turn | safely |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| INTERSECTION | INTERSECTION |
| LIMIT LINE | LIMIT LINE |
| CROSSWALK | CROSSWALK |
| U-TURN | U-TURN |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| BIKE LANE | BIKE LANE |
| YIELD | (no gold equivalent) |
| RIGHT-OF-WAY | RIGHT-OF-WAY |
| BLIND SPOT | BLIND SPOT |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| ROUNDABOUT | ROUNDABOUT |
| BARRIER | BARRIER |
