# Field agreement: ca_turning_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/ca_turning_full-corpus_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 30 of 85 (21 covered, 9 partial), 37 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 48.6% |
| | same polarity (positive vs NOT) | 97.3% |
| | same strength (MUST > SHOULD > MAY) | 67.6% |
| | stronger · weaker · not a valid modal | 5 · 7 · 0 |
| | differing pairs that stage 2 judged covered · partial | 15 · 4 |
| force | exact | 54.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 97.3% |
| | same head term (after vocabulary mapping) | 97.3% |
| | whole actor | 97.3% |
| evidence | block precision · recall · Jaccard | 21.6% · 39.7% · 15.4% |
| | section precision · recall · Jaccard | 96.7% · 76.7% · 76.7% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 7 of 19 (36.8%) |
| | extracted terms with no gold equivalent | 2 of 9 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (19)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-01 | covered | C7 (UTURN-01) | MUST | MAY ONLY | weaker |
| TURN-RT-07 | partial (exception) | C9 (TURN-EXAMPLE-02) | MUST | SHOULD | weaker |
| TURN-RT-09 | covered | C13 (TURN-EXAMPLE-06) | MAY | SHOULD | stronger |
| TURN-RT-11 | covered | C4 (TURN-RIGHT-04) | MAY | MAY ONLY | same |
| TURN-RT-12 | covered | C4 (TURN-RIGHT-04) | MUST | MAY ONLY | weaker |
| TURN-LT-06 | partial (action) | C10 (TURN-EXAMPLE-03) | MUST | SHOULD | weaker |
| TURN-LT-06 | partial (action) | C12 (TURN-EXAMPLE-05) | MUST | SHOULD | weaker |
| TURN-LT-11 | covered | C10 (TURN-EXAMPLE-03) | MAY | SHOULD | stronger |
| TURN-LT-11 | covered | C12 (TURN-EXAMPLE-05) | MAY | SHOULD | stronger |
| TURN-LT-14 | covered | C14 (TURN-EXAMPLE-07) | MAY | SHOULD | stronger |
| TURN-SIGNL-01 | partial (condition) | C2 (TURN-RIGHT-02) | MAY | MAY ONLY | same |
| TURN-SIGNL-03 | covered | C6 (TURN-LEFT-02) | MAY | MAY ONLY | same |
| TURN-UT-01 | covered | C7 (UTURN-01) | MUST | MAY ONLY | weaker |
| TURN-UT-02 | covered | C7 (UTURN-01) | MAY | MAY ONLY | same |
| TURN-UT-03 | covered | C7 (UTURN-01) | MAY | MAY ONLY | same |
| TURN-UT-04 | covered | C7 (UTURN-01) | MAY | MAY ONLY | same |
| TURN-UT-05 | covered | C7 (UTURN-01) | MAY | MAY ONLY | same |
| TURN-UT-06 | covered | C7 (UTURN-01) | MUST NOT | MAY ONLY | weaker |
| TURN-BIKE-05 | covered | C12 (TURN-EXAMPLE-05) | MAY | SHOULD | stronger |

## Force differences (17)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-05 | C1 (TURN-RIGHT-01) | REQUIREMENT | INSTRUCTION |
| TURN-RT-07 | C9 (TURN-EXAMPLE-02) | INSTRUCTION | ADVICE |
| TURN-RT-09 | C13 (TURN-EXAMPLE-06) | PERMISSION | ADVICE |
| TURN-RT-11 | C4 (TURN-RIGHT-04) | PERMISSION | REQUIREMENT |
| TURN-LT-04 | C5 (TURN-LEFT-01) | REQUIREMENT | INSTRUCTION |
| TURN-LT-06 | C10 (TURN-EXAMPLE-03) | INSTRUCTION | ADVICE |
| TURN-LT-06 | C12 (TURN-EXAMPLE-05) | INSTRUCTION | ADVICE |
| TURN-LT-11 | C10 (TURN-EXAMPLE-03) | PERMISSION | ADVICE |
| TURN-LT-11 | C12 (TURN-EXAMPLE-05) | PERMISSION | ADVICE |
| TURN-LT-14 | C14 (TURN-EXAMPLE-07) | PERMISSION | ADVICE |
| TURN-SIGNL-01 | C2 (TURN-RIGHT-02) | PERMISSION | INSTRUCTION |
| TURN-UT-02 | C7 (UTURN-01) | PERMISSION | INSTRUCTION |
| TURN-UT-03 | C7 (UTURN-01) | PERMISSION | INSTRUCTION |
| TURN-UT-04 | C7 (UTURN-01) | PERMISSION | INSTRUCTION |
| TURN-UT-05 | C7 (UTURN-01) | PERMISSION | INSTRUCTION |
| TURN-UT-06 | C7 (UTURN-01) | REQUIREMENT | INSTRUCTION |
| TURN-BIKE-05 | C12 (TURN-EXAMPLE-05) | PERMISSION | ADVICE |

## Actor differences (head term) (1)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| TURN-BIKE-05 | C12 (TURN-EXAMPLE-05) | BICYCLIST | DRIVER | no (BICYCLIST vs DRIVER) |

## Evidence with no cited block in common (5)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-SIG-01 | C1 (TURN-RIGHT-01), C5 (TURN-LEFT-01), C7 (UTURN-01) | 9.28, 9.33, 9.38 | 10.110, 10.112, 10.115, 10.116, 10.117, 10.118, 10.119, 10.120, 10.122, 10.127, 10.128, 10.129, 10.130, 10.133, 10.134, 10.135, 10.136, 10.137, 10.138, 10.139, 10.140, 10.87, 10.89, 10.92, 10.93, 10.94, 10.95, 10.96, 10.97 | 0.0% |
| TURN-RT-12 | C4 (TURN-RIGHT-04) | 10.105 | 10.104, 10.106 | 100.0% |
| TURN-LT-07 | C5 (TURN-LEFT-01) | 10.111, 10.121 | 10.110, 10.112, 10.115, 10.116, 10.117, 10.118, 10.119, 10.120, 10.122 | 100.0% |
| TURN-SIGNL-02 | C3 (TURN-RIGHT-03) | 10.101, 12.10, 12.11 | 10.100 | 50.0% |
| TURN-SIGNL-03 | C6 (TURN-LEFT-02) | 10.125, 12.6 | 10.124 | 50.0% |

## Gold vague terms not found (13)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C1 (TURN-RIGHT-01), C5 (TURN-LEFT-01) | about 100 feet | (none) |
| TURN-RT-01 | C1 (TURN-RIGHT-01) | close to | (none) |
| TURN-RT-06 | C1 (TURN-RIGHT-01) | when it is safe | (none) |
| TURN-RT-09 | C13 (TURN-EXAMPLE-06) | it is safe | (none) |
| TURN-LT-01 | C5 (TURN-LEFT-01) | close to | (none) |
| TURN-LT-05 | C5 (TURN-LEFT-01) | when it is safe | (none) |
| TURN-LT-06 | C5 (TURN-LEFT-01), C10 (TURN-EXAMPLE-03), C12 (TURN-EXAMPLE-05) | too soon | (none) |
| TURN-LT-07 | C5 (TURN-LEFT-01) | safe to start the turn | (none) |
| TURN-LT-08 | C5 (TURN-LEFT-01) | smoothly | (none) |
| TURN-LT-11 | C10 (TURN-EXAMPLE-03), C12 (TURN-EXAMPLE-05) | any lane that is open | (none) |
| TURN-SIGNL-01 | C2 (TURN-RIGHT-02) | it is safe | (none) |
| TURN-SIGNL-03 | C6 (TURN-LEFT-02) | it is safe | (none) |
| TURN-UT-03 | C7 (UTURN-01) | residential district | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| INTERSECTION | INTERSECTION |
| LIMIT LINE | LIMIT LINE |
| CROSSWALK | CROSSWALK |
| NO TURN ON RED SIGN | (no gold equivalent) |
| RED ARROW LIGHT | (no gold equivalent) |
| BUS LANE | PUBLIC TRANSIT BUS LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| ROUNDABOUT | ROUNDABOUT |
