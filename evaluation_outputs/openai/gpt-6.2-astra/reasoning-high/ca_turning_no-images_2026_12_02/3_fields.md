# Field agreement: ca_turning_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/ca_turning_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | ca · turning · no-images |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 80 of 85 (73 covered, 7 partial), 89 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 95.5% |
| | same polarity (positive vs NOT) | 97.8% |
| | same strength (MUST > SHOULD > MAY) | 97.8% |
| | stronger · weaker · not a valid modal | 0 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 2 |
| force | exact | 93.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 81.2% · 89.3% · 72.6% |
| | section precision · recall · Jaccard | 93.3% · 95.5% · 90.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 69.2% · 55.9% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 14 of 19 (73.7%) |
| | extracted terms with no gold equivalent | 1 of 15 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-CTL-01 | covered | C19 (TURN-LANE-04) | MUST NOT | MUST | same |
| TURN-CTL-02 | covered | C20 (TURN-LANE-05) | MUST | MAY ONLY | weaker |
| TURN-YLD-04 | partial (strength) | C31 (TURN-OBS-07) | MUST | SHOULD | weaker |
| TURN-BIKE-01 | partial (condition) | C23 (TURN-LANE-08) | MUST NOT | MUST | same |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-05 | C26 (TURN-OBS-02) | REQUIREMENT | INSTRUCTION |
| TURN-LT-04 | C26 (TURN-OBS-02) | REQUIREMENT | INSTRUCTION |
| TURN-CTL-02 | C20 (TURN-LANE-05) | INSTRUCTION | PERMISSION |
| TURN-YLD-01 | C28 (TURN-OBS-04) | REQUIREMENT | INSTRUCTION |
| TURN-YLD-04 | C31 (TURN-OBS-07) | REQUIREMENT | ADVICE |
| TURN-BIKE-01 | C23 (TURN-LANE-08) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-04 | C7 (TURN-SIG-07) | no longer needed | (none) |
| TURN-LT-06 | C48 (TURN-LFT-06), C49 (TURN-LFT-07) | too soon | safe to start |
| TURN-LT-11 | C53 (TURN-LFT-11) | any lane that is open | (none) |
| TURN-GEN-05 | C14 (TURN-CTRL-07) | another slippery surface | fast turn |
| TURN-SIGNL-05 | C73 (TURN-LIGHT-06) | with caution | cautiously |
| TURN-UT-03 | C58 (TURN-UT-02) | residential district | (none) |
| TURN-USER-01 | C87 (TURN-SHARE-06) | approaching | (none) |
| TURN-USER-03 | C86 (TURN-SHARE-05) | near | large vehicle; directly in front |
| TURN-BIKE-03 | C92 (TURN-SHARE-11) | in the path toward the turn | safely |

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
| BLIND SPOTS | BLIND SPOT |
| U-TURN | U-TURN |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| BICYCLE LANE | BIKE LANE |
| DOUBLE YELLOW BARRIER | BARRIER |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| ROUNDABOUT | ROUNDABOUT |
