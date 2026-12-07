# Field agreement: ca_turning_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/ca_turning_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | ca · turning · no-images |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 81 of 85 (77 covered, 4 partial), 104 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 92.3% |
| | same polarity (positive vs NOT) | 97.1% |
| | same strength (MUST > SHOULD > MAY) | 95.2% |
| | stronger · weaker · not a valid modal | 0 · 5 · 0 |
| | differing pairs that stage 2 judged covered · partial | 8 · 0 |
| force | exact | 89.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 82.6% · 93.0% · 77.0% |
| | section precision · recall · Jaccard | 92.4% · 97.5% · 89.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 87.0% · 61.8% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 14 of 19 (73.7%) |
| | extracted terms with no gold equivalent | 3 of 17 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (8)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-01 | covered | C59 (TURN-PATH-07) | MUST | MAY | weaker |
| TURN-RT-07 | covered | C59 (TURN-PATH-07) | MUST | MAY | weaker |
| TURN-RT-08 | covered | C58 (TURN-PATH-06) | MUST | MAY | weaker |
| TURN-LT-01 | covered | C53 (TURN-PATH-01) | MUST | MAY | weaker |
| TURN-CTL-02 | covered | C24 (TURN-LANE-05) | MUST | MAY ONLY | weaker |
| TURN-SIGNL-02 | covered | C74 (TURN-CTRL-04) | MUST NOT | MUST | same |
| TURN-SIGNL-07 | covered | C89 (TURN-CTRL-19) | MUST NOT | MUST | same |
| TURN-BIKE-02 | covered | C118 (TURN-SHAR-09) | MUST | MUST NOT | same |

## Force differences (11)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-01 | C59 (TURN-PATH-07) | INSTRUCTION | PERMISSION |
| TURN-RT-05 | C34 (TURN-RIGH-06) | REQUIREMENT | INSTRUCTION |
| TURN-RT-07 | C59 (TURN-PATH-07) | INSTRUCTION | PERMISSION |
| TURN-RT-08 | C58 (TURN-PATH-06) | INSTRUCTION | PERMISSION |
| TURN-LT-01 | C53 (TURN-PATH-01) | INSTRUCTION | PERMISSION |
| TURN-LT-04 | C46 (TURN-LEFT-06) | REQUIREMENT | INSTRUCTION |
| TURN-CTL-02 | C24 (TURN-LANE-05) | INSTRUCTION | PERMISSION |
| TURN-YLD-01 | C100 (TURN-ROW-10) | REQUIREMENT | INSTRUCTION |
| TURN-YLD-03 | C91 (TURN-ROW-01) | REQUIREMENT | INSTRUCTION |
| TURN-YLD-04 | C102 (TURN-ROW-12) | REQUIREMENT | INSTRUCTION |
| TURN-BIKE-01 | C28 (TURN-LANE-09) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-LT-06 | C48 (TURN-LEFT-08), C49 (TURN-LEFT-09) | too soon | safe to start |
| TURN-UT-03 | C61 (TURN-UTRN-02) | residential district | (none) |
| TURN-USER-01 | C111 (TURN-SHAR-02) | approaching | would be in conflict |
| TURN-BIKE-03 | C119 (TURN-SHAR-10) | in the path toward the turn | safely |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| INTERSECTION | INTERSECTION |
| LIMIT LINE | LIMIT LINE |
| CROSSWALK | CROSSWALK |
| YIELD LINE | (no gold equivalent) |
| YIELD | (no gold equivalent) |
| BLIND SPOT | BLIND SPOT |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| YELLOW LINE BARRIER | BARRIER |
| BICYCLE LANE | BIKE LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| ROUNDABOUT | ROUNDABOUT |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
