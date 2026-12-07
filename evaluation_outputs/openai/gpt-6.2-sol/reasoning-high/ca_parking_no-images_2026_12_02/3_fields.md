# Field agreement: ca_parking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/ca_parking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 60 of 64 (56 covered, 4 partial), 67 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 92.5% |
| | same polarity (positive vs NOT) | 95.5% |
| | same strength (MUST > SHOULD > MAY) | 97.0% |
| | stronger · weaker · not a valid modal | 1 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 1 |
| force | exact | 92.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 91.3% · 95.5% · 88.5% |
| | section precision · recall · Jaccard | 95.0% · 99.2% · 94.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 53.0% · 61.9% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 4 of 6 (66.7%) |
| | extracted terms with no gold equivalent | 2 of 6 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-03 | partial (strength) | C6 (PARK-PROC-06) | MUST | SHOULD | weaker |
| PARK-HILL-06 | covered | C27 (PARK-HILL-04) | SHOULD | MUST | stronger |
| PARK-CURB-01 | covered | C29 (PARK-CURB-01) | MUST | MUST NOT | same |
| PARK-CURB-02 | covered | C30 (PARK-CURB-02) | MUST | MUST NOT | same |
| PARK-CURB-03 | covered | C31 (PARK-CURB-03) | MUST | MUST NOT | same |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-03 | C6 (PARK-PROC-06) | INSTRUCTION | ADVICE |
| PARK-HILL-06 | C27 (PARK-HILL-04) | ADVICE | INSTRUCTION |
| PARK-CURB-05 | C33 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C34 (PARK-CURB-06) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C33 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (12)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-01 | C35 (PARK-LOC-01) | where permitted | (none) |
| PARK-GEN-06 | C17 (PARK-PROC-17), C18 (PARK-PROC-18) | look carefully | when safe |
| PARK-PAR-05 | C14 (PARK-PROC-14) | if needed | (none) |
| PARK-CURB-01 | C29 (PARK-CURB-01) | only long enough to pick up or drop off passengers | longer than that takes |
| PARK-CURB-02 | C30 (PARK-CURB-02) | a limited time | (none) |
| PARK-CURB-04 | C32 (PARK-CURB-04) | usually | the usual stay-with-the-vehicle requirement does not apply |
| PARK-PROH-13 | C49 (PARK-LOC-15), C50 (PARK-LOC-16) | emergency; specifically permitted | wrong side of the street |
| PARK-NOSTP-01 | C52 (PARK-STOP-02) | not enough space | (none) |
| PARK-NOSTP-02 | C55 (PARK-STOP-05), C56 (PARK-STOP-06) | enough room | (none) |
| PARK-EMER-07 | C63 (PARK-PULL-07), C76 (PARK-PULL-20) | emergency; not enough space | makes it safer to get out and stay away from traffic; it is safer to leave the vehicle and stay away from freeway lanes |
| PARK-EMER-14 | C69 (PARK-PULL-13) | when it is safer to do so | high winds |
| PARK-EMER-15 | C75 (PARK-PULL-19) | not enough space; safely stay away | as soon as possible; it is safer to remain outside the vehicle and away from freeway lanes |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARALLEL PARKING | PARALLEL PARK |
| BLIND SPOT | (no gold equivalent) |
| BICYCLE LANE | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
