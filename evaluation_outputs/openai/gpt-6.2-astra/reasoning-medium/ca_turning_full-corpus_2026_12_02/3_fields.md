# Field agreement: ca_turning_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/ca_turning_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 82 of 85 (77 covered, 5 partial), 89 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 95.5% |
| | same polarity (positive vs NOT) | 98.9% |
| | same strength (MUST > SHOULD > MAY) | 96.6% |
| | stronger · weaker · not a valid modal | 1 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 1 |
| force | exact | 93.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 70.9% · 87.5% · 65.6% |
| | section precision · recall · Jaccard | 86.5% · 97.7% · 84.8% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 69.2% · 59.4% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 12 of 19 (63.2%) |
| | extracted terms with no gold equivalent | 1 of 13 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-CTL-01 | covered | C45 (TURN-CTR-01) | MUST NOT | MUST | same |
| TURN-CTL-02 | covered | C46 (TURN-CTR-02) | MUST | MAY ONLY | weaker |
| TURN-MARK-01 | covered | C31 (TURN-LEFT-01) | MAY | MUST | stronger |
| TURN-YLD-03 | partial (condition) | C18 (TURN-GEN-11) | MUST | MAY | weaker |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-05 | C13 (TURN-GEN-06) | REQUIREMENT | INSTRUCTION |
| TURN-LT-04 | C13 (TURN-GEN-06) | REQUIREMENT | INSTRUCTION |
| TURN-CTL-02 | C46 (TURN-CTR-02) | INSTRUCTION | PERMISSION |
| TURN-MARK-01 | C31 (TURN-LEFT-01) | PERMISSION | INSTRUCTION |
| TURN-YLD-01 | C15 (TURN-GEN-08) | REQUIREMENT | INSTRUCTION |
| TURN-YLD-03 | C18 (TURN-GEN-11) | REQUIREMENT | PERMISSION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-04 | C7 (TURN-SIG-07) | no longer needed | (none) |
| TURN-LT-06 | C37 (TURN-LEFT-07), C38 (TURN-LEFT-08) | too soon | safe to turn |
| TURN-LT-11 | C41 (TURN-LEFT-11) | any lane that is open | (none) |
| TURN-GEN-05 | C21 (TURN-GEN-14) | another slippery surface | fast turns |
| TURN-SIGNL-05 | C65 (TURN-CTRL-05) | with caution | cautiously |
| TURN-UT-03 | C51 (TURN-UT-03) | residential district | (none) |
| TURN-USER-01 | C89 (TURN-USER-06) | approaching | (none) |
| TURN-USER-03 | C88 (TURN-USER-05) | near | directly in front |
| TURN-BIKE-03 | C83 (TURN-BIKE-08) | in the path toward the turn | safely |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| INTERSECTION | INTERSECTION |
| U-TURN | U-TURN |
| CENTER TURN LANE | CENTER LEFT TURN LANE |
| BIKE LANE | BIKE LANE |
| BLIND SPOT | BLIND SPOT |
| LIMIT LINE | LIMIT LINE |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN | PEDESTRIAN |
| YIELD | (no gold equivalent) |
| ROUNDABOUT | ROUNDABOUT |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
