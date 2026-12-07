# Field agreement: ca_turning_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/ca_turning_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | ca · turning · no-images |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 78 of 85 (73 covered, 5 partial), 85 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 92.9% |
| | same polarity (positive vs NOT) | 97.7% |
| | same strength (MUST > SHOULD > MAY) | 94.1% |
| | stronger · weaker · not a valid modal | 0 · 5 · 0 |
| | differing pairs that stage 2 judged covered · partial | 6 · 0 |
| force | exact | 90.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 84.4% · 85.0% · 73.7% |
| | section precision · recall · Jaccard | 94.0% · 97.0% · 92.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 76.9% · 63.5% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 13 of 19 (68.4%) |
| | extracted terms with no gold equivalent | 1 of 14 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-02 | covered | C8 (TURN-SIG-05) | MUST | SHOULD | weaker |
| TURN-RT-01 | covered | C67 (TURN-INT-03) | MUST | MAY | weaker |
| TURN-LT-01 | covered | C67 (TURN-INT-03) | MUST | MAY | weaker |
| TURN-CTL-01 | covered | C34 (TURN-LEFT-02) | MUST NOT | MAY ONLY | weaker |
| TURN-CTL-02 | covered | C34 (TURN-LEFT-02) | MUST | MAY ONLY | weaker |
| TURN-SIGNL-02 | covered | C60 (TURN-LIGHT-02) | MUST NOT | MUST | same |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-02 | C8 (TURN-SIG-05) | INSTRUCTION | ADVICE |
| TURN-RT-01 | C67 (TURN-INT-03) | INSTRUCTION | PERMISSION |
| TURN-RT-05 | C25 (TURN-RIGHT-04) | REQUIREMENT | INSTRUCTION |
| TURN-LT-01 | C67 (TURN-INT-03) | INSTRUCTION | PERMISSION |
| TURN-LT-04 | C39 (TURN-LEFT-07) | REQUIREMENT | INSTRUCTION |
| TURN-CTL-01 | C34 (TURN-LEFT-02) | INSTRUCTION | PERMISSION |
| TURN-CTL-02 | C34 (TURN-LEFT-02) | INSTRUCTION | PERMISSION |
| TURN-YLD-03 | C71 (TURN-INT-07) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-LT-06 | C41 (TURN-LEFT-09), C42 (TURN-LEFT-10) | too soon | safe to start |
| TURN-LT-11 | C45 (TURN-LEFT-13) | any lane that is open | (none) |
| TURN-GEN-05 | C86 (TURN-SURF-02) | another slippery surface | fast turns |
| TURN-UT-03 | C49 (TURN-UT-02) | residential district | (none) |
| TURN-USER-01 | C82 (TURN-SHARE-02) | approaching | (none) |
| TURN-USER-03 | C81 (TURN-SHARE-01) | near | directly in front |
| TURN-BIKE-03 | C17 (TURN-BIKE-02) | in the path toward the turn | safe |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | LIMIT LINE |
| YIELD | (no gold equivalent) |
| BLIND SPOT | BLIND SPOT |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| U-TURN | U-TURN |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| ROUNDABOUT | ROUNDABOUT |
| BICYCLE LANE | BIKE LANE |
