# Field agreement: ca_turning_full-corpus_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_turning_full-corpus_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 83 of 85 (68 covered, 15 partial), 85 gold–extracted pairs |
| Checked | 2026-12-07T14:51:53 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 92.9% |
| | same polarity (positive vs NOT) | 97.7% |
| | same strength (MUST > SHOULD > MAY) | 92.9% |
| | stronger · weaker · not a valid modal | 0 · 6 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 3 |
| force | exact | 91.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 97.9% · 79.2% · 77.6% |
| | section precision · recall · Jaccard | 99.4% · 97.2% · 96.5% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 73.1% · 90.9% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 18 of 19 (94.7%) |
| | extracted terms with no gold equivalent | 3 of 21 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-LT-06 | partial (action) | C29 (TURN-LT-11) | MUST | MAY | weaker |
| TURN-LT-06 | partial (action) | C59 (TURN-SIGNL-09) | MUST | MAY | weaker |
| TURN-CTL-01 | covered | C34 (TURN-CTL-01) | MUST NOT | MAY ONLY | weaker |
| TURN-CTL-02 | covered | C35 (TURN-CTL-02) | MUST | MAY ONLY | weaker |
| TURN-YLD-04 | partial (strength) | C77 (TURN-YLD-04) | MUST | SHOULD | weaker |
| TURN-BIKE-01 | covered | C84 (TURN-BIKE-01) | MUST NOT | MAY ONLY | weaker |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-05 | C11 (TURN-RT-05) | REQUIREMENT | INSTRUCTION |
| TURN-LT-04 | C22 (TURN-LT-04) | REQUIREMENT | INSTRUCTION |
| TURN-LT-06 | C29 (TURN-LT-11) | INSTRUCTION | PERMISSION |
| TURN-LT-06 | C59 (TURN-SIGNL-09) | INSTRUCTION | PERMISSION |
| TURN-CTL-02 | C35 (TURN-CTL-02) | INSTRUCTION | PERMISSION |
| TURN-YLD-01 | C74 (TURN-YLD-01) | REQUIREMENT | INSTRUCTION |
| TURN-YLD-04 | C77 (TURN-YLD-04) | REQUIREMENT | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C2 (TURN-SIG-02) | about 100 feet | (none) |
| TURN-SIG-04 | C4 (TURN-SIG-04) | no longer needed | (none) |
| TURN-LT-06 | C24 (TURN-LT-06), C29 (TURN-LT-11), C59 (TURN-SIGNL-09) | too soon | (none) |
| TURN-LT-11 | C29 (TURN-LT-11) | any lane that is open | (none) |
| TURN-GEN-05 | C49 (TURN-GEN-08) | another slippery surface | fast turns |
| TURN-USER-01 | C78 (TURN-USER-01) | approaching | (none) |
| TURN-USER-03 | C81 (TURN-USER-04) | near | large vehicle |
| TURN-BIKE-03 | C86 (TURN-BIKE-03) | in the path toward the turn | safely |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| INTERSECTION | INTERSECTION |
| T INTERSECTION | T INTERSECTION |
| LIMIT LINE | LIMIT LINE |
| CROSSWALK | CROSSWALK |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| U-TURN | U-TURN |
| BIKE LANE | BIKE LANE |
| PUBLIC TRANSIT BUS LANE | PUBLIC TRANSIT BUS LANE |
| BARRIER | BARRIER |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| ROUNDABOUT | ROUNDABOUT |
| LIGHT RAIL VEHICLE | LIGHT RAIL VEHICLE |
| YIELD | (no gold equivalent) |
| RIGHT-OF-WAY | RIGHT-OF-WAY |
| BLIND SPOT | BLIND SPOT |
| HAND-OVER-HAND STEERING | (no gold equivalent) |
| HAND-TO-HAND STEERING | (no gold equivalent) |
