# Field agreement: ca_parking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/ca_parking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 60 of 64 (55 covered, 5 partial), 66 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 93.9% |
| | same polarity (positive vs NOT) | 97.0% |
| | same strength (MUST > SHOULD > MAY) | 97.0% |
| | stronger · weaker · not a valid modal | 1 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 2 |
| force | exact | 69.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 88.0% · 88.0% · 77.7% |
| | section precision · recall · Jaccard | 94.7% · 99.2% · 93.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 57.9% · 64.3% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 6 (66.7%) |
| | extracted terms with no gold equivalent | 4 of 8 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-03 | partial (strength) | C5 (PARK-MAN-05) | MUST | SHOULD | weaker |
| PARK-HILL-06 | partial (strength) | C30 (PARK-HILL-04) | SHOULD | MUST | stronger |
| PARK-CURB-01 | covered | C32 (PARK-CURB-01) | MUST | MUST NOT | same |
| PARK-CURB-03 | covered | C34 (PARK-CURB-03) | MUST | MUST NOT | same |

## Force differences (20)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-03 | C5 (PARK-MAN-05) | INSTRUCTION | ADVICE |
| PARK-HILL-06 | C30 (PARK-HILL-04) | ADVICE | INSTRUCTION |
| PARK-CURB-01 | C32 (PARK-CURB-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-02 | C33 (PARK-CURB-02) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-03 | C34 (PARK-CURB-03) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-05 | C36 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C37 (PARK-CURB-06) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C36 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-PROH-02 | C42 (PARK-LOC-05) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-03 | C43 (PARK-LOC-06) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-04 | C44 (PARK-LOC-07) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-05 | C45 (PARK-LOC-08) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-06 | C46 (PARK-LOC-09) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-07 | C47 (PARK-LOC-10) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-08 | C48 (PARK-LOC-11) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-09 | C49 (PARK-LOC-12) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-10 | C50 (PARK-LOC-13) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-11 | C51 (PARK-LOC-14) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-12 | C52 (PARK-LOC-15) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-13 | C53 (PARK-LOC-16) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (11)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-06 | C14 (PARK-MAN-14), C23 (PARK-PARA-08) | look carefully | when safe |
| PARK-PAR-05 | C20 (PARK-PARA-05) | if needed | (none) |
| PARK-CURB-01 | C32 (PARK-CURB-01) | only long enough to pick up or drop off passengers | longer than needed |
| PARK-CURB-02 | C33 (PARK-CURB-02) | a limited time | (none) |
| PARK-CURB-04 | C35 (PARK-CURB-04) | usually | where staying with the vehicle is required |
| PARK-PROH-13 | C53 (PARK-LOC-16) | specifically permitted | an emergency |
| PARK-NOSTP-01 | C55 (PARK-LOC-18) | not enough space | (none) |
| PARK-NOSTP-02 | C58 (PARK-LOC-21), C59 (PARK-LOC-22) | enough room | (none) |
| PARK-EMER-07 | C65 (PARK-STOP-06), C79 (PARK-STOP-20) | emergency; not enough space | it is safer to get out and stay away from freeway lanes; it is safer to get out and stay away from the freeway lanes |
| PARK-EMER-14 | C71 (PARK-STOP-12) | when it is safer to do so | high winds; if that would be safer |
| PARK-EMER-15 | C78 (PARK-STOP-19) | not enough space; safely stay away | as soon as possible; it is safer to remain outside away from the freeway lanes |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARALLEL PARKING | PARALLEL PARK |
| BLIND SPOT | (no gold equivalent) |
| LIMIT LINE | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| HOV LANE | (no gold equivalent) |
| TRAFFIC BREAK | (no gold equivalent) |
