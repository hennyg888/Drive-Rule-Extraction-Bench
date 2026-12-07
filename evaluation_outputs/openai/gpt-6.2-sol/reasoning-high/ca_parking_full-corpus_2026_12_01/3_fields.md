# Field agreement: ca_parking_full-corpus_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | ca · parking · full-corpus |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 61 of 64 (55 covered, 6 partial), 67 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 91.0% |
| | same polarity (positive vs NOT) | 95.5% |
| | same strength (MUST > SHOULD > MAY) | 95.5% |
| | stronger · weaker · not a valid modal | 1 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 2 |
| force | exact | 86.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 84.1% · 90.6% · 77.8% |
| | section precision · recall · Jaccard | 90.6% · 100.0% · 90.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 49.3% · 55.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 6 (66.7%) |
| | extracted terms with no gold equivalent | 5 of 9 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-03 | partial (strength) | C7 (PARK-MAN-07) | MUST | SHOULD | weaker |
| PARK-PAR-05 | covered | C18 (PARK-MAN-18) | MUST | SHOULD | weaker |
| PARK-HILL-06 | partial (strength) | C27 (PARK-HILL-04) | SHOULD | MUST | stronger |
| PARK-CURB-01 | covered | C29 (PARK-CURB-01) | MUST | MUST NOT | same |
| PARK-CURB-02 | covered | C30 (PARK-CURB-02) | MUST | MUST NOT | same |
| PARK-CURB-03 | covered | C31 (PARK-CURB-03) | MUST | MUST NOT | same |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-03 | C7 (PARK-MAN-07) | INSTRUCTION | ADVICE |
| PARK-PAR-05 | C18 (PARK-MAN-18) | INSTRUCTION | ADVICE |
| PARK-HILL-06 | C27 (PARK-HILL-04) | ADVICE | INSTRUCTION |
| PARK-CURB-01 | C29 (PARK-CURB-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-02 | C30 (PARK-CURB-02) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-03 | C31 (PARK-CURB-03) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-05 | C33 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C34 (PARK-CURB-06) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C33 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (13)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-01 | C35 (PARK-LOC-01) | where permitted | (none) |
| PARK-GEN-06 | C20 (PARK-MAN-20) | look carefully | when safe |
| PARK-PAR-05 | C17 (PARK-MAN-17), C18 (PARK-MAN-18) | if needed | (none) |
| PARK-CURB-01 | C29 (PARK-CURB-01) | only long enough to pick up or drop off passengers | longer than needed |
| PARK-CURB-02 | C30 (PARK-CURB-02) | a limited time | (none) |
| PARK-CURB-04 | C32 (PARK-CURB-04) | usually | an exception to the usual stay-with-vehicle requirement applies |
| PARK-PROH-13 | C50 (PARK-LOC-16), C51 (PARK-LOC-17) | emergency; specifically permitted | wrong side of the street |
| PARK-PROH-14 | C52 (PARK-LOC-18) | emergency | (none) |
| PARK-NOSTP-01 | C80 (PARK-CTRL-06) | not enough space | (none) |
| PARK-NOSTP-02 | C108 (PARK-RAIL-07), C109 (PARK-RAIL-08) | enough room | (none) |
| PARK-EMER-07 | C58 (PARK-ROAD-06), C71 (PARK-ROAD-19) | emergency; not enough space; safely stay away | staying outside is safer; staying out of the vehicle is safer |
| PARK-EMER-14 | C65 (PARK-ROAD-13) | when it is safer to do so | high winds |
| PARK-EMER-15 | C70 (PARK-ROAD-18) | not enough space; safely stay away | as soon as possible; staying outside in a safe refuge is safer |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BLIND SPOT | (no gold equivalent) |
| PARALLEL PARK | PARALLEL PARK |
| LIMIT LINE | (no gold equivalent) |
| YIELD LINE | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| DOUBLE PARK | (no gold equivalent) |
| BIKE LANE | (no gold equivalent) |
