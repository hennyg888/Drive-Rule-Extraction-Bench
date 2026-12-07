# Field agreement: ca_parking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/ca_parking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 61 of 64 (57 covered, 4 partial), 67 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 94.0% |
| | same polarity (positive vs NOT) | 95.5% |
| | same strength (MUST > SHOULD > MAY) | 94.0% |
| | stronger · weaker · not a valid modal | 1 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 2 |
| force | exact | 91.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 98.5% |
| evidence | block precision · recall · Jaccard | 86.1% · 97.0% · 84.7% |
| | section precision · recall · Jaccard | 92.5% · 99.2% · 91.7% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 62.1% · 53.8% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 3 |
| vocabulary | gold terms mapped | 6 of 6 (100.0%) |
| | extracted terms with no gold equivalent | 8 of 14 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-01 | partial (exception) | C31 (PARK-ZONE-01) | MUST NOT | MAY ONLY | weaker |
| PARK-GEN-07 | covered | C126 (PARK-LEAVE-02) | MUST NOT | MAY | weaker |
| PARK-HILL-06 | covered | C29 (PARK-HILL-04) | SHOULD | MUST | stronger |
| PARK-CURB-06 | partial (condition) | C39 (PARK-ZONE-09) | MUST NOT | MAY ONLY | weaker |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-01 | C31 (PARK-ZONE-01) | REQUIREMENT | PERMISSION |
| PARK-GEN-07 | C126 (PARK-LEAVE-02) | REQUIREMENT | PERMISSION |
| PARK-HILL-06 | C29 (PARK-HILL-04) | ADVICE | INSTRUCTION |
| PARK-CURB-05 | C38 (PARK-ZONE-08) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C39 (PARK-ZONE-09) | INSTRUCTION | PERMISSION |
| PARK-CURB-07 | C38 (PARK-ZONE-08) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-01 | C31 (PARK-ZONE-01) | where permitted | (none) |
| PARK-PAR-05 | C19 (PARK-PAR-05) | if needed | (none) |
| PARK-CURB-01 | C34 (PARK-ZONE-04) | only long enough to pick up or drop off passengers | (none) |
| PARK-CURB-04 | C37 (PARK-ZONE-07) | usually | where the usual attendance requirement applies |
| PARK-PROH-13 | C52 (PARK-LOC-13), C53 (PARK-LOC-14) | specifically permitted | an emergency; an emergency |
| PARK-NOSTP-01 | C61 (PARK-CTRL-08) | not enough space | (none) |
| PARK-NOSTP-02 | C94 (PARK-RAIL-06) | enough room | (none) |
| PARK-EMER-07 | C101 (PARK-EMER-07), C105 (PARK-EMER-11) | emergency; not enough space; safely stay away | safer to get out; insufficient shoulder space; safer |
| PARK-EMER-14 | C119 (PARK-COND-06) | when it is safer to do so | high winds |
| PARK-EMER-15 | C104 (PARK-EMER-10) | not enough space | as soon as possible; safer to stay away |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | (no gold equivalent) |
| PARALLEL PARKING | PARALLEL PARK |
| BLIND SPOT | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | (no gold equivalent) |
| YIELD LINE | (no gold equivalent) |
| PEDESTRIAN | (no gold equivalent) |
| BICYCLE LANE | (no gold equivalent) |
| SAFETY ZONE | SAFETY ZONE |
| DEDICATED RIGHT TURN LANE | (no gold equivalent) |
| ROUNDABOUT | ROUNDABOUT |
| TRAFFIC BREAK | (no gold equivalent) |
