# Field agreement: ca_turning_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/ca_turning_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | ca · turning · no-images |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 82 of 85 (74 covered, 8 partial), 93 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 93.5% |
| | same polarity (positive vs NOT) | 97.9% |
| | same strength (MUST > SHOULD > MAY) | 95.7% |
| | stronger · weaker · not a valid modal | 3 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 5 · 1 |
| force | exact | 89.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 81.5% · 87.3% · 71.2% |
| | section precision · recall · Jaccard | 92.3% · 95.9% · 88.8% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 83.9% · 61.4% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 13 of 19 (68.4%) |
| | extracted terms with no gold equivalent | 0 of 13 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-09 | covered | C33 (TURN-RGHT-08) | MAY | MUST | stronger |
| TURN-RT-10 | covered | C21 (TURN-MARK-08) | MAY | MUST NOT | stronger |
| TURN-CTL-02 | covered | C17 (TURN-MARK-04) | MUST | MAY ONLY | weaker |
| TURN-MARK-01 | covered | C14 (TURN-MARK-01) | MAY | MUST | stronger |
| TURN-SIGNL-01 | partial (strength) | C34 (TURN-RGHT-09) | MAY | MAY ONLY | same |
| TURN-BIKE-02 | covered | C23 (TURN-MARK-10) | MUST | MUST NOT | same |

## Force differences (10)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-05 | C31 (TURN-RGHT-06) | REQUIREMENT | INSTRUCTION |
| TURN-RT-09 | C33 (TURN-RGHT-08) | PERMISSION | INSTRUCTION |
| TURN-RT-10 | C21 (TURN-MARK-08) | PERMISSION | REQUIREMENT |
| TURN-LT-04 | C42 (TURN-LEFT-06) | REQUIREMENT | INSTRUCTION |
| TURN-CTL-02 | C17 (TURN-MARK-04) | INSTRUCTION | PERMISSION |
| TURN-MARK-01 | C14 (TURN-MARK-01) | PERMISSION | INSTRUCTION |
| TURN-YLD-01 | C77 (TURN-YLD-01) | REQUIREMENT | INSTRUCTION |
| TURN-YLD-03 | C88 (TURN-YLD-12) | REQUIREMENT | INSTRUCTION |
| TURN-YLD-04 | C94 (TURN-YLD-18) | REQUIREMENT | INSTRUCTION |
| TURN-BIKE-01 | C25 (TURN-MARK-12) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (5)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-04 | C8 (TURN-PREP-08) | no longer needed | (none) |
| TURN-LT-06 | C44 (TURN-LEFT-08), C45 (TURN-LEFT-09) | too soon | open; safe to start the turn |
| TURN-UT-03 | C55 (TURN-UTRN-03) | residential district | (none) |
| TURN-YLD-05 | C91 (TURN-YLD-15) | with caution | cautiously |
| TURN-BIKE-03 | C24 (TURN-MARK-11) | in the path toward the turn | safely |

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
| BLIND SPOT | BLIND SPOT |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| DOUBLE YELLOW BARRIER | BARRIER |
| U-TURN | U-TURN |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| ROUNDABOUT | ROUNDABOUT |
