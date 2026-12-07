# Field agreement: ca_overtaking_no-images_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_overtaking_no-images_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · overtaking · no-images |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 48 of 52 (39 covered, 9 partial), 49 gold–extracted pairs |
| Checked | 2026-12-07T14:51:53 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 87.8% |
| | same polarity (positive vs NOT) | 89.8% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 5 · 1 |
| force | exact | 98.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 79.6% |
| | whole actor | 79.6% |
| evidence | block precision · recall · Jaccard | 95.0% · 78.9% · 75.8% |
| | section precision · recall · Jaccard | 99.0% · 95.5% · 94.4% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 53.8% · 90.9% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 12 of 16 (75.0%) |
| | extracted terms with no gold equivalent | 4 of 16 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-02 | covered | C2 (PASS-GEN-02) | SHOULD NOT | SHOULD | same |
| PASS-MARK-02 | partial (condition) | C11 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-USER-03 | covered | C28 (PASS-USER-03) | MUST | MUST NOT | same |
| PASS-USER-04 | covered | C26 (PASS-USER-01) | MAY ONLY | MAY | same |
| PASS-USER-08 | covered | C33 (PASS-USER-08) | MUST | MUST NOT | same |
| PASS-USER-19 | covered | C33 (PASS-USER-08) | MUST | MUST NOT | same |

## Force differences (1)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-USER-19 | C33 (PASS-USER-08) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (10)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-04 | C18 (PASS-LOC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-02 | C11 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-04 | C13 (PASS-MARK-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-01 | C15 (PASS-LOC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C16 (PASS-LOC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-03 | C17 (PASS-LOC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-03 | C28 (PASS-USER-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-05 | C25 (PASS-SIDE-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-21 | C29 (PASS-USER-04) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (19)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | approaching | enough space |
| PASS-LOC-01 | C15 (PASS-LOC-01) | approaching a hill or curve | (none) |
| PASS-LOC-03 | C17 (PASS-LOC-03) | at crossroads or driveways | (none) |
| PASS-PROC-01 | C20 (PASS-PROC-01) | open highway | (none) |
| PASS-SIDE-01 | C22 (PASS-SIDE-01) | open highway | safely |
| PASS-USER-05 | C25 (PASS-SIDE-04) | so close to the right side | (none) |
| PASS-USER-10 | C35 (PASS-USER-10) | approaching | be careful |
| PASS-USER-11 | C36 (PASS-USER-11) | slow down; plenty of space | (none) |
| PASS-USER-13 | C31 (PASS-USER-06) | not able to be passed | a safe distance |
| PASS-USER-14 | C38 (PASS-USER-13) | as close as possible | too narrow |
| PASS-USER-15 | C7 (PASS-GEN-07) | slow down | carefully |
| PASS-USER-16 | C39 (PASS-USER-14) | approaching | move over; slow down |
| PASS-USER-18 | C27 (PASS-USER-02) | approaching | (none) |
| PASS-USER-21 | C29 (PASS-USER-04) | suddenly; directly in front | (none) |
| PASS-BEING-02 | C41 (PASS-BEING-02) | cars are behind the DRIVER; slower than the cars behind | (none) |
| PASS-BEING-04 | C43 (PASS-BEING-04) | wishes to drive faster; move to the right | close behind |
| PASS-BEING-05 | C44 (PASS-BEING-05) | a tailgater is behind the DRIVER | more space; when safe to do so |
| PASS-BEING-07 | C46 (PASS-BEING-07) | a position that allows vehicles to pass | it is safe |
| PASS-BEING-10 | C40 (PASS-BEING-01) | it is possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| PASSING LANE | PASSING LANE |
| SINGLE SOLID YELLOW LINE | (no gold equivalent) |
| DOUBLE SOLID YELLOW LINES | (no gold equivalent) |
| BROKEN YELLOW LINE | (no gold equivalent) |
| DOUBLE SOLID WHITE LINES | (no gold equivalent) |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| TURNOUT | TURNOUT |
| ROUNDABOUT | ROUNDABOUT |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| TRAFFIC BREAK | TRAFFIC BREAK |
| LARGE VEHICLE | LARGE VEHICLE |
