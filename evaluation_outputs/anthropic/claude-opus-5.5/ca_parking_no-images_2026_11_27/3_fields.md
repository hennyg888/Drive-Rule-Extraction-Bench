# Field agreement: ca_parking_no-images_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_parking_no-images_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 60 of 64 (48 covered, 12 partial), 66 gold–extracted pairs |
| Checked | 2026-12-07T14:51:53 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 90.9% |
| | same polarity (positive vs NOT) | 95.5% |
| | same strength (MUST > SHOULD > MAY) | 95.5% |
| | stronger · weaker · not a valid modal | 2 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 3 |
| force | exact | 66.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 96.7% · 79.3% · 77.8% |
| | section precision · recall · Jaccard | 100.0% · 99.2% · 99.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 53.2% · 77.8% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 3 |
| vocabulary | gold terms mapped | 5 of 6 (83.3%) |
| | extracted terms with no gold equivalent | 3 of 8 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-PAR-07 | partial (strength) | C12 (PARK-PAR-06) | SHOULD | MUST | stronger |
| PARK-HILL-06 | partial (strength) | C16 (PARK-HILL-04) | SHOULD | MUST | stronger |
| PARK-CURB-01 | covered | C18 (PARK-CURB-01) | MUST | MUST NOT | same |
| PARK-CURB-02 | covered | C19 (PARK-CURB-02) | MUST | MUST NOT | same |
| PARK-CURB-03 | covered | C20 (PARK-CURB-03) | MUST | MUST NOT | same |
| PARK-EMER-13 | partial (strength) | C58 (PARK-EMER-13) | MUST | SHOULD | weaker |

## Force differences (22)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-PAR-07 | C12 (PARK-PAR-06) | ADVICE | INSTRUCTION |
| PARK-HILL-06 | C16 (PARK-HILL-04) | ADVICE | INSTRUCTION |
| PARK-CURB-05 | C22 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C23 (PARK-CURB-06) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C22 (PARK-CURB-05) | INSTRUCTION | REQUIREMENT |
| PARK-PROH-01 | C24 (PARK-PROH-01) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-02 | C25 (PARK-PROH-02) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-03 | C26 (PARK-PROH-03) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-03 | C27 (PARK-PROH-04) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-04 | C28 (PARK-PROH-05) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-05 | C29 (PARK-PROH-06) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-06 | C30 (PARK-PROH-07) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-07 | C31 (PARK-PROH-08) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-08 | C32 (PARK-PROH-09) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-09 | C33 (PARK-PROH-10) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-10 | C34 (PARK-PROH-11) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-10 | C35 (PARK-PROH-12) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-11 | C36 (PARK-PROH-13) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-12 | C37 (PARK-PROH-14) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-13 | C38 (PARK-PROH-15) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-13 | C39 (PARK-PROH-16) | REQUIREMENT | INSTRUCTION |
| PARK-EMER-13 | C58 (PARK-EMER-13) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (12)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-06 | C5 (PARK-GEN-05) | look carefully | when safe |
| PARK-PAR-05 | C12 (PARK-PAR-06) | if needed | (none) |
| PARK-CURB-01 | C18 (PARK-CURB-01) | only long enough to pick up or drop off passengers | (none) |
| PARK-PROH-13 | C38 (PARK-PROH-15), C39 (PARK-PROH-16) | specifically permitted | emergency; emergency |
| PARK-NOSTP-01 | C42 (PARK-STOP-02) | not enough space | (none) |
| PARK-NOSTP-02 | C43 (PARK-STOP-03) | enough room | (none) |
| PARK-EMER-03 | C48 (PARK-EMER-03) | where people can see the DRIVER and the vehicle from behind | (none) |
| PARK-EMER-05 | C52 (PARK-EMER-07) | safely | (none) |
| PARK-EMER-07 | C51 (PARK-EMER-06), C54 (PARK-EMER-09) | emergency; not enough space; safely stay away | (none) |
| PARK-EMER-13 | C58 (PARK-EMER-13) | wait for conditions to improve | too thick to drive safely |
| PARK-EMER-15 | C53 (PARK-EMER-08) | not enough space; safely stay away | as soon as possible |
| PARK-EMER-16 | C56 (PARK-EMER-11) | safely stay away; stay away | not enough space |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| BICYCLE LANE | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| ROUNDABOUT | ROUNDABOUT |
| HOV LANE | (no gold equivalent) |
| NO PARKING SIGN | (no gold equivalent) |
