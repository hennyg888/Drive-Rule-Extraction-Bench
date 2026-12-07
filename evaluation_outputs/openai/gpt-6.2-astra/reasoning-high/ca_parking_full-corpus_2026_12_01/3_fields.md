# Field agreement: ca_parking_full-corpus_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | ca · parking · full-corpus |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 60 of 64 (57 covered, 3 partial), 61 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 96.7% |
| | same polarity (positive vs NOT) | 98.4% |
| | same strength (MUST > SHOULD > MAY) | 98.4% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 0 |
| force | exact | 93.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 98.4% |
| evidence | block precision · recall · Jaccard | 78.8% · 91.7% · 73.0% |
| | section precision · recall · Jaccard | 91.2% · 100.0% · 91.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 56.8% · 60.9% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 6 of 6 (100.0%) |
| | extracted terms with no gold equivalent | 5 of 11 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-HILL-06 | covered | C19 (PARK-HILL-04) | SHOULD | MUST | stronger |
| PARK-CURB-01 | covered | C21 (PARK-CURB-01) | MUST | MUST NOT | same |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-HILL-06 | C19 (PARK-HILL-04) | ADVICE | INSTRUCTION |
| PARK-CURB-05 | C25 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C26 (PARK-CURB-06) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C25 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (12)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-06 | C13 (PARK-MAN-13) | look carefully | when safe |
| PARK-PAR-05 | C10 (PARK-MAN-10) | if needed | (none) |
| PARK-CURB-01 | C21 (PARK-CURB-01) | only long enough to pick up or drop off passengers | (none) |
| PARK-CURB-02 | C22 (PARK-CURB-02) | a limited time | (none) |
| PARK-CURB-04 | C24 (PARK-CURB-04) | usually | where the usual attendance requirement applies |
| PARK-PROH-13 | C41 (PARK-LOC-15) | specifically permitted | an emergency |
| PARK-NOSTP-01 | C52 (PARK-STOP-10) | not enough space | (none) |
| PARK-NOSTP-02 | C81 (PARK-RAIL-06) | enough room | (none) |
| PARK-EMER-03 | C84 (PARK-ROAD-03) | where people can see the DRIVER and the vehicle from behind | (none) |
| PARK-EMER-07 | C88 (PARK-ROAD-07) | emergency; not enough space | necessary to get out; safer to stay away |
| PARK-EMER-14 | C90 (PARK-ROAD-09) | when it is safer to do so | high winds |
| PARK-EMER-15 | C94 (PARK-ROAD-13) | not enough space | as soon as possible; safer to stay away |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARALLEL PARKING | PARALLEL PARK |
| BLIND SPOT | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | (no gold equivalent) |
| PEDESTRIAN | (no gold equivalent) |
| BICYCLE LANE | (no gold equivalent) |
| SAFETY ZONE | SAFETY ZONE |
| DOUBLE PARK | (no gold equivalent) |
| ROUNDABOUT | ROUNDABOUT |
