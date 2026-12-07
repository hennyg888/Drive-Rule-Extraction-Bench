# Field agreement: ca_turning_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/ca_turning_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 80 of 85 (75 covered, 5 partial), 95 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 87.4% |
| | same polarity (positive vs NOT) | 99.0% |
| | same strength (MUST > SHOULD > MAY) | 88.4% |
| | stronger · weaker · not a valid modal | 5 · 6 · 0 |
| | differing pairs that stage 2 judged covered · partial | 11 · 1 |
| force | exact | 83.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 72.6% · 91.0% · 67.6% |
| | section precision · recall · Jaccard | 87.5% · 96.4% · 84.5% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 81.2% · 48.2% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 14 of 19 (73.7%) |
| | extracted terms with no gold equivalent | 1 of 15 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (12)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-01 | covered | C44 (TURN-JCT-02) | MUST | MAY | weaker |
| TURN-RT-05 | partial (condition) | C53 (TURN-LGHT-03) | MUST | MAY | weaker |
| TURN-RT-07 | covered | C44 (TURN-JCT-02) | MUST | MAY | weaker |
| TURN-LT-01 | covered | C44 (TURN-JCT-02) | MUST | MAY | weaker |
| TURN-CTL-02 | covered | C20 (TURN-LANE-05) | MUST | MAY ONLY | weaker |
| TURN-SIGNL-09 | covered | C27 (TURN-RGHT-01) | MAY | MUST | stronger |
| TURN-SIGNL-09 | covered | C31 (TURN-RGHT-05) | MAY | MUST | stronger |
| TURN-SIGNL-09 | covered | C33 (TURN-LEFT-01) | MAY | MUST | stronger |
| TURN-SIGNL-09 | covered | C37 (TURN-LEFT-05) | MAY | MUST | stronger |
| TURN-SIGNL-09 | covered | C41 (TURN-LEFT-09) | MAY | MUST | stronger |
| TURN-UT-05 | covered | C64 (TURN-UTRN-03) | MAY | MAY ONLY | same |
| TURN-UT-08 | covered | C64 (TURN-UTRN-03) | MUST NOT | MAY ONLY | weaker |

## Force differences (16)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-01 | C44 (TURN-JCT-02) | INSTRUCTION | PERMISSION |
| TURN-RT-05 | C43 (TURN-JCT-01) | REQUIREMENT | INSTRUCTION |
| TURN-RT-05 | C53 (TURN-LGHT-03) | REQUIREMENT | PERMISSION |
| TURN-RT-07 | C44 (TURN-JCT-02) | INSTRUCTION | PERMISSION |
| TURN-LT-01 | C44 (TURN-JCT-02) | INSTRUCTION | PERMISSION |
| TURN-LT-04 | C43 (TURN-JCT-01) | REQUIREMENT | INSTRUCTION |
| TURN-CTL-02 | C20 (TURN-LANE-05) | INSTRUCTION | PERMISSION |
| TURN-SIGNL-09 | C27 (TURN-RGHT-01) | PERMISSION | INSTRUCTION |
| TURN-SIGNL-09 | C31 (TURN-RGHT-05) | PERMISSION | INSTRUCTION |
| TURN-SIGNL-09 | C33 (TURN-LEFT-01) | PERMISSION | INSTRUCTION |
| TURN-SIGNL-09 | C37 (TURN-LEFT-05) | PERMISSION | INSTRUCTION |
| TURN-SIGNL-09 | C41 (TURN-LEFT-09) | PERMISSION | INSTRUCTION |
| TURN-UT-08 | C64 (TURN-UTRN-03) | INSTRUCTION | PERMISSION |
| TURN-YLD-01 | C49 (TURN-JCT-07) | REQUIREMENT | INSTRUCTION |
| TURN-YLD-03 | C47 (TURN-JCT-05) | REQUIREMENT | INSTRUCTION |
| TURN-YLD-04 | C50 (TURN-JCT-08) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (5)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-04 | C5 (TURN-SIG-05) | no longer needed | (none) |
| TURN-SIGNL-05 | C57 (TURN-LGHT-07) | with caution | cautiously |
| TURN-UT-03 | C62 (TURN-UTRN-01) | residential district | (none) |
| TURN-USER-03 | C74 (TURN-SHARE-01) | near | directly in front |
| TURN-BIKE-03 | C26 (TURN-LANE-11) | in the path toward the turn | when it is safe; safely behind |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| YIELD | (no gold equivalent) |
| BLIND SPOT | BLIND SPOT |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | LIMIT LINE |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| BIKE LANE | BIKE LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| DOUBLE YELLOW BARRIER | BARRIER |
| U-TURN | U-TURN |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| ROUNDABOUT | ROUNDABOUT |
