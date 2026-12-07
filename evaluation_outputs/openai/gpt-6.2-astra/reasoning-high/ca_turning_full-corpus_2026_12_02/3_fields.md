# Field agreement: ca_turning_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/ca_turning_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 81 of 85 (73 covered, 8 partial), 91 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 92.3% |
| | same polarity (positive vs NOT) | 98.9% |
| | same strength (MUST > SHOULD > MAY) | 93.4% |
| | stronger · weaker · not a valid modal | 0 · 6 · 0 |
| | differing pairs that stage 2 judged covered · partial | 6 · 1 |
| force | exact | 90.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 69.6% · 89.6% · 65.3% |
| | section precision · recall · Jaccard | 83.5% · 98.8% · 82.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 78.8% · 62.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 14 of 19 (73.7%) |
| | extracted terms with no gold equivalent | 1 of 15 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (7)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-01 | covered | C63 (TURN-INT-02) | MUST | MAY | weaker |
| TURN-RT-07 | covered | C63 (TURN-INT-02) | MUST | MAY | weaker |
| TURN-RT-08 | covered | C40 (TURN-RT-08) | MUST | MAY | weaker |
| TURN-LT-01 | covered | C63 (TURN-INT-02) | MUST | MAY | weaker |
| TURN-CTL-01 | covered | C17 (TURN-MARK-03) | MUST NOT | MAY ONLY | weaker |
| TURN-CTL-02 | covered | C17 (TURN-MARK-03) | MUST | MAY ONLY | weaker |
| TURN-UT-03 | partial (strength) | C53 (TURN-UT-02) | MAY | MAY ONLY | same |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-01 | C63 (TURN-INT-02) | INSTRUCTION | PERMISSION |
| TURN-RT-05 | C25 (TURN-CHECK-02) | REQUIREMENT | INSTRUCTION |
| TURN-RT-07 | C63 (TURN-INT-02) | INSTRUCTION | PERMISSION |
| TURN-RT-08 | C40 (TURN-RT-08) | INSTRUCTION | PERMISSION |
| TURN-LT-01 | C63 (TURN-INT-02) | INSTRUCTION | PERMISSION |
| TURN-LT-04 | C25 (TURN-CHECK-02) | REQUIREMENT | INSTRUCTION |
| TURN-CTL-01 | C17 (TURN-MARK-03) | INSTRUCTION | PERMISSION |
| TURN-CTL-02 | C17 (TURN-MARK-03) | INSTRUCTION | PERMISSION |
| TURN-YLD-03 | C72 (TURN-INT-11) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-LT-06 | C43 (TURN-LT-03), C44 (TURN-LT-04) | too soon | safe to start the turn |
| TURN-LT-11 | C48 (TURN-LT-08) | any lane that is open | (none) |
| TURN-CTL-05 | C18 (TURN-MARK-04) | when it is safe | (none) |
| TURN-UT-03 | C53 (TURN-UT-02) | residential district | (none) |
| TURN-USER-01 | C81 (TURN-SHARE-04) | approaching | (none) |
| TURN-BIKE-03 | C78 (TURN-SHARE-01) | in the path toward the turn | safe |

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
| BLIND SPOTS | BLIND SPOT |
| YIELD | (no gold equivalent) |
| RIGHT-OF-WAY | RIGHT-OF-WAY |
| U-TURN | U-TURN |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| BIKE LANE | BIKE LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| ROUNDABOUT | ROUNDABOUT |
