# Field agreement: ca_parking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/ca_parking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 57 of 64 (54 covered, 3 partial), 60 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 91.7% |
| | same polarity (positive vs NOT) | 98.3% |
| | same strength (MUST > SHOULD > MAY) | 91.7% |
| | stronger · weaker · not a valid modal | 1 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 2 |
| force | exact | 88.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 98.3% |
| evidence | block precision · recall · Jaccard | 85.5% · 86.7% · 75.6% |
| | section precision · recall · Jaccard | 94.2% · 99.1% · 93.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 66.7% · 55.8% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 3 |
| vocabulary | gold terms mapped | 5 of 6 (83.3%) |
| | extracted terms with no gold equivalent | 4 of 9 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-HILL-06 | covered | C21 (PARK-HILL-04) | SHOULD | MUST | stronger |
| PARK-CURB-01 | covered | C23 (PARK-CURB-01) | MUST | MAY ONLY | weaker |
| PARK-CURB-02 | covered | C24 (PARK-CURB-02) | MUST | MAY ONLY | weaker |
| PARK-CURB-06 | partial (condition) | C28 (PARK-CURB-06) | MUST NOT | MAY ONLY | weaker |
| PARK-EMER-13 | partial (strength) | C82 (PARK-EMER-08) | MUST | SHOULD | weaker |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-HILL-06 | C21 (PARK-HILL-04) | ADVICE | INSTRUCTION |
| PARK-CURB-01 | C23 (PARK-CURB-01) | INSTRUCTION | PERMISSION |
| PARK-CURB-02 | C24 (PARK-CURB-02) | INSTRUCTION | PERMISSION |
| PARK-CURB-05 | C27 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C28 (PARK-CURB-06) | INSTRUCTION | PERMISSION |
| PARK-CURB-07 | C27 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-EMER-13 | C82 (PARK-EMER-08) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-06 | C14 (PARK-MAN-14), C16 (PARK-MAN-16) | look carefully | safe |
| PARK-PAR-05 | C11 (PARK-MAN-11) | if needed | (none) |
| PARK-CURB-04 | C26 (PARK-CURB-04) | usually | the usual requirement does not apply |
| PARK-PROH-13 | C43 (PARK-LOC-15) | specifically permitted | an emergency |
| PARK-NOSTP-01 | C47 (PARK-STOP-04) | not enough space | (none) |
| PARK-NOSTP-02 | C73 (PARK-STOP-30) | enough room | (none) |
| PARK-EMER-03 | C76 (PARK-EMER-02) | where people can see the DRIVER and the vehicle from behind | if possible |
| PARK-EMER-07 | C79 (PARK-EMER-05), C85 (PARK-EMER-11) | emergency; not enough space | safer to get out; safely; safer to wait outside |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARALLEL PARK | PARALLEL PARK |
| BLIND SPOT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| SAFETY ZONE | SAFETY ZONE |
| BICYCLE LANE | (no gold equivalent) |
| EMERGENCY VEHICLE | (no gold equivalent) |
