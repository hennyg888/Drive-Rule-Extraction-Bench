# Field agreement: ca_turning_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/ca_turning_no-images_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | ca · turning · no-images |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 34 of 85 (25 covered, 9 partial), 40 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 87.5% |
| | same polarity (positive vs NOT) | 90.0% |
| | same strength (MUST > SHOULD > MAY) | 97.5% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 2 |
| force | exact | 70.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 97.1% · 44.5% · 44.5% |
| | section precision · recall · Jaccard | 98.0% · 83.4% · 81.5% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 36.4% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 19 (26.3%) |
| | extracted terms with no gold equivalent | 2 of 7 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-07 | partial (exception) | C9 (TURN-RIGHT-09) | MUST | MUST NOT | same |
| TURN-LT-02 | covered | C18 (TURN-LEFT-04) | MUST | MUST NOT | same |
| TURN-LT-06 | partial (exception) | C25 (TURN-LEFT-11) | MUST | MUST NOT | same |
| TURN-CTL-02 | covered | C19 (TURN-LEFT-05) | MUST | MAY | weaker |
| TURN-CTL-02 | covered | C40 (TURN-LANE-01) | MUST | MUST NOT | same |

## Force differences (12)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-LT-02 | C18 (TURN-LEFT-04) | INSTRUCTION | REQUIREMENT |
| TURN-LT-04 | C22 (TURN-LEFT-08) | REQUIREMENT | INSTRUCTION |
| TURN-CTL-02 | C19 (TURN-LEFT-05) | INSTRUCTION | PERMISSION |
| TURN-CTL-02 | C40 (TURN-LANE-01) | INSTRUCTION | REQUIREMENT |
| TURN-CTL-06 | C20 (TURN-LEFT-06) | INSTRUCTION | REQUIREMENT |
| TURN-UT-07 | C34 (TURN-U-TURN-06) | INSTRUCTION | REQUIREMENT |
| TURN-UT-08 | C35 (TURN-U-TURN-07) | INSTRUCTION | REQUIREMENT |
| TURN-UT-09 | C36 (TURN-U-TURN-08) | INSTRUCTION | REQUIREMENT |
| TURN-UT-10 | C37 (TURN-U-TURN-09) | INSTRUCTION | REQUIREMENT |
| TURN-UT-11 | C38 (TURN-U-TURN-10) | INSTRUCTION | REQUIREMENT |
| TURN-UT-12 | C39 (TURN-U-TURN-11) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C28 (TURN-LEFT-14) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-SIG-01 | C1 (TURN-RIGHT-01), C15 (TURN-LEFT-01) | 9.28, 9.33, 9.38 | 10.115, 10.93, 9.34 | 100.0% |

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C1 (TURN-RIGHT-01), C15 (TURN-LEFT-01) | about 100 feet | (none) |
| TURN-RT-01 | C2 (TURN-RIGHT-02) | close to | (none) |
| TURN-LT-01 | C16 (TURN-LEFT-02) | close to | (none) |
| TURN-LT-06 | C24 (TURN-LEFT-10), C25 (TURN-LEFT-11) | too soon | (none) |
| TURN-SIGNL-01 | C10 (TURN-RIGHT-10) | it is safe | (none) |
| TURN-SIGNL-03 | C27 (TURN-LEFT-13) | it is safe | (none) |
| TURN-UT-03 | C30 (TURN-U-TURN-02) | residential district | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| LIMIT LINE | LIMIT LINE |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| BUS LANE | PUBLIC TRANSIT BUS LANE |
| NO TURN ON RED SIGN | (no gold equivalent) |
| NO U-TURN SIGN | (no gold equivalent) |
| PEDESTRIAN | PEDESTRIAN |
