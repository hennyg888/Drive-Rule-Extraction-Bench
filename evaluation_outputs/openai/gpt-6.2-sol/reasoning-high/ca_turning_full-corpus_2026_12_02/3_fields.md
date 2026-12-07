# Field agreement: ca_turning_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/ca_turning_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 83 of 85 (76 covered, 7 partial), 91 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 89.0% |
| | same polarity (positive vs NOT) | 95.6% |
| | same strength (MUST > SHOULD > MAY) | 95.6% |
| | stronger · weaker · not a valid modal | 2 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 8 · 2 |
| force | exact | 92.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 67.2% · 94.8% · 64.9% |
| | section precision · recall · Jaccard | 81.9% · 99.0% · 80.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 78.8% · 50.8% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 15 of 19 (79.0%) |
| | extracted terms with no gold equivalent | 1 of 16 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (10)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-05 | partial (condition) | C37 (TURN-RGHT-07) | MUST | MAY | weaker |
| TURN-CTL-01 | covered | C23 (TURN-MARK-03) | MUST NOT | MUST | same |
| TURN-CTL-02 | covered | C24 (TURN-MARK-04) | MUST | MAY ONLY | weaker |
| TURN-MARK-01 | covered | C21 (TURN-MARK-01) | MAY | MUST NOT | stronger |
| TURN-SIGNL-02 | covered | C63 (TURN-TCTL-01) | MUST NOT | MUST | same |
| TURN-SIGNL-03 | covered | C47 (TURN-LEFT-08) | MAY | MAY ONLY | same |
| TURN-SIGNL-05 | covered | C65 (TURN-TCTL-03) | MAY | MAY ONLY | same |
| TURN-UT-02 | covered | C21 (TURN-MARK-01) | MAY | MUST NOT | stronger |
| TURN-UT-03 | partial (strength) | C53 (TURN-UTRN-03) | MAY | MAY ONLY | same |
| TURN-UT-05 | covered | C55 (TURN-UTRN-05) | MAY | MAY ONLY | same |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-05 | C8 (TURN-CTRL-08) | REQUIREMENT | INSTRUCTION |
| TURN-RT-05 | C37 (TURN-RGHT-07) | REQUIREMENT | PERMISSION |
| TURN-LT-04 | C8 (TURN-CTRL-08) | REQUIREMENT | INSTRUCTION |
| TURN-CTL-02 | C24 (TURN-MARK-04) | INSTRUCTION | PERMISSION |
| TURN-MARK-01 | C21 (TURN-MARK-01) | PERMISSION | INSTRUCTION |
| TURN-UT-02 | C21 (TURN-MARK-01) | PERMISSION | INSTRUCTION |
| TURN-YLD-03 | C74 (TURN-YLD-02) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C33 (TURN-RGHT-03), C42 (TURN-LEFT-03) | about 100 feet | (none) |
| TURN-RT-09 | C39 (TURN-RGHT-09) | it is safe | can be entered safely |
| TURN-UT-03 | C53 (TURN-UTRN-03) | residential district | (none) |
| TURN-USER-01 | C87 (TURN-SHAR-02) | approaching | (none) |
| TURN-USER-03 | C86 (TURN-SHAR-01) | near | directly in front |
| TURN-BIKE-03 | C30 (TURN-MARK-10) | in the path toward the turn | safely |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| INTERSECTION | INTERSECTION |
| T INTERSECTION | T INTERSECTION |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | LIMIT LINE |
| BLIND SPOTS | BLIND SPOT |
| YIELD | (no gold equivalent) |
| U-TURN | U-TURN |
| DOUBLE YELLOW BARRIER | BARRIER |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| BICYCLE LANE | BIKE LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| ROUNDABOUT | ROUNDABOUT |
