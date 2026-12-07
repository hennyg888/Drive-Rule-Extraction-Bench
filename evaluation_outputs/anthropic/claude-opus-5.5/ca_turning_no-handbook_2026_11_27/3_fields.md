# Field agreement: ca_turning_no-handbook_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_turning_no-handbook_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · turning · no-handbook |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 48 of 85 (32 covered, 16 partial), 66 gold–extracted pairs |
| Checked | 2026-12-07T14:51:53 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 74.2% |
| | same polarity (positive vs NOT) | 93.9% |
| | same strength (MUST > SHOULD > MAY) | 80.3% |
| | stronger · weaker · not a valid modal | 2 · 11 · 0 |
| | differing pairs that stage 2 judged covered · partial | 9 · 8 |
| force | exact | 54.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 97.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 38.5% · 25.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 11 of 19 (57.9%) |
| | extracted terms with no gold equivalent | 9 of 20 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (17)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-01 | partial (exception) | C27 (TURN-LANE-01) | MUST | MAY | weaker |
| TURN-LT-01 | partial (exception) | C27 (TURN-LANE-01) | MUST | MAY | weaker |
| TURN-LT-06 | partial (exception) | C19 (TURN-LT-02) | MUST | MUST NOT | same |
| TURN-LT-09 | covered | C27 (TURN-LANE-01) | MUST | MAY | weaker |
| TURN-LT-10 | covered | C27 (TURN-LANE-01) | MUST | MAY | weaker |
| TURN-LT-12 | partial (exception) | C27 (TURN-LANE-01) | MUST | MAY | weaker |
| TURN-LT-13 | covered | C27 (TURN-LANE-01) | MUST | MAY | weaker |
| TURN-CTL-02 | covered | C29 (TURN-LANE-03) | MUST | MAY ONLY | weaker |
| TURN-SIGNL-03 | partial (strength) | C24 (TURN-LT-07) | MAY | MAY ONLY | same |
| TURN-SIGNL-04 | partial (strength) | C38 (TURN-SIG-04) | MUST | SHOULD | weaker |
| TURN-SIGNL-05 | covered | C37 (TURN-SIG-03) | MAY | MUST | stronger |
| TURN-SIGNL-09 | covered | C28 (TURN-LANE-02) | MAY | MUST | stronger |
| TURN-SIGNL-10 | partial (condition) | C35 (TURN-SIG-01) | MUST | MAY | weaker |
| TURN-UT-05 | covered | C47 (TURN-UT-09) | MAY | MAY ONLY | same |
| TURN-UT-08 | covered | C47 (TURN-UT-09) | MUST NOT | MAY ONLY | weaker |
| TURN-UT-12 | covered | C41 (TURN-UT-03) | MUST NOT | MAY ONLY | weaker |
| TURN-BIKE-01 | partial (action) | C14 (TURN-RT-03) | MUST NOT | MUST | same |

## Force differences (30)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-01 | C2 (TURN-GEN-02) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-02 | C3 (TURN-GEN-03) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C12 (TURN-RT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C27 (TURN-LANE-01) | INSTRUCTION | PERMISSION |
| TURN-RT-07 | C12 (TURN-RT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-01 | C18 (TURN-LT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-01 | C27 (TURN-LANE-01) | INSTRUCTION | PERMISSION |
| TURN-LT-06 | C19 (TURN-LT-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-09 | C18 (TURN-LT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-09 | C27 (TURN-LANE-01) | INSTRUCTION | PERMISSION |
| TURN-LT-10 | C18 (TURN-LT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-10 | C27 (TURN-LANE-01) | INSTRUCTION | PERMISSION |
| TURN-LT-12 | C18 (TURN-LT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-12 | C27 (TURN-LANE-01) | INSTRUCTION | PERMISSION |
| TURN-LT-13 | C18 (TURN-LT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-13 | C27 (TURN-LANE-01) | INSTRUCTION | PERMISSION |
| TURN-CTL-01 | C30 (TURN-LANE-04) | INSTRUCTION | REQUIREMENT |
| TURN-CTL-02 | C29 (TURN-LANE-03) | INSTRUCTION | REQUIREMENT |
| TURN-MARK-02 | C26 (TURN-LT-09) | INSTRUCTION | REQUIREMENT |
| TURN-SIGNL-04 | C38 (TURN-SIG-04) | INSTRUCTION | ADVICE |
| TURN-SIGNL-05 | C37 (TURN-SIG-03) | PERMISSION | INSTRUCTION |
| TURN-SIGNL-09 | C28 (TURN-LANE-02) | PERMISSION | INSTRUCTION |
| TURN-SIGNL-10 | C35 (TURN-SIG-01) | REQUIREMENT | PERMISSION |
| TURN-UT-05 | C47 (TURN-UT-09) | PERMISSION | REQUIREMENT |
| TURN-UT-08 | C47 (TURN-UT-09) | INSTRUCTION | REQUIREMENT |
| TURN-UT-09 | C44 (TURN-UT-06) | INSTRUCTION | REQUIREMENT |
| TURN-UT-11 | C43 (TURN-UT-05) | INSTRUCTION | REQUIREMENT |
| TURN-UT-12 | C41 (TURN-UT-03) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C22 (TURN-LT-05) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C51 (TURN-USER-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C3 (TURN-GEN-03) | about 100 feet | (none) |
| TURN-LT-06 | C19 (TURN-LT-02), C21 (TURN-LT-04), C28 (TURN-LANE-02) | too soon | (none) |
| TURN-LT-07 | C23 (TURN-LT-06) | safe to start the turn | (none) |
| TURN-SIGNL-01 | C16 (TURN-RT-05) | it is safe | (none) |
| TURN-SIGNL-03 | C24 (TURN-LT-07) | it is safe | (none) |
| TURN-UT-03 | C50 (TURN-UT-12) | residential district | (none) |
| TURN-YLD-05 | C10 (TURN-GEN-10) | with caution | close enough to constitute an immediate hazard; reasonably safe |
| TURN-BIKE-02 | C15 (TURN-RT-04) | when it is safe | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| INTERSECTION | INTERSECTION |
| ROADWAY | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN | PEDESTRIAN |
| CYCLIST | BICYCLIST |
| BICYCLE LANE | BIKE LANE |
| LIMIT LINE | LIMIT LINE |
| U-TURN | U-TURN |
| TWO-WAY LEFT-TURN LANE | CENTER LEFT TURN LANE |
| DIVIDED HIGHWAY | (no gold equivalent) |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| RESIDENCE DISTRICT | (no gold equivalent) |
| OFFICIAL TRAFFIC CONTROL DEVICE | (no gold equivalent) |
| GREEN ARROW | (no gold equivalent) |
| YELLOW ARROW | (no gold equivalent) |
| FLASHING YELLOW ARROW | (no gold equivalent) |
| RED ARROW | (no gold equivalent) |
| ONE-WAY STREET | (no gold equivalent) |
| ROUNDABOUT | ROUNDABOUT |
