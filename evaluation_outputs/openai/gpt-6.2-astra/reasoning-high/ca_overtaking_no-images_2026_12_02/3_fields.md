# Field agreement: ca_overtaking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/ca_overtaking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | ca · overtaking · no-images |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 50 of 52 (43 covered, 7 partial), 55 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 89.1% |
| | same polarity (positive vs NOT) | 92.7% |
| | same strength (MUST > SHOULD > MAY) | 98.2% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 3 |
| force | exact | 94.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 52.7% |
| | whole actor | 52.7% |
| evidence | block precision · recall · Jaccard | 89.5% · 86.6% · 79.3% |
| | section precision · recall · Jaccard | 94.2% · 98.0% · 92.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 65.1% · 75.9% |
| penalty | gold penalties kept | 2 of 2 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 9 of 16 (56.2%) |
| | extracted terms with no gold equivalent | 4 of 13 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-02 | covered | C8 (PASS-PLAN-02) | SHOULD NOT | SHOULD | same |
| PASS-GEN-05 | partial (strength) | C12 (PASS-PROC-02) | SHOULD | MUST | stronger |
| PASS-MARK-02 | partial (condition) | C2 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-MARK-04 | covered | C5 (PASS-MARK-05) | MUST NOT | MUST | same |
| PASS-USER-04 | partial (strength) | C38 (PASS-TRANS-02) | MAY ONLY | MAY | same |
| PASS-USER-08 | covered | C49 (PASS-BIKE-05) | MUST | MUST NOT | same |

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-05 | C12 (PASS-PROC-02) | ADVICE | INSTRUCTION |
| PASS-USER-08 | C49 (PASS-BIKE-05) | REQUIREMENT | INSTRUCTION |
| PASS-USER-19 | C45 (PASS-BIKE-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (26)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C7 (PASS-PLAN-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-02 | C8 (PASS-PLAN-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-03 | C9 (PASS-PLAN-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-04 | C10 (PASS-PLAN-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-05 | C12 (PASS-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-03 | C4 (PASS-MARK-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-01 | C17 (PASS-LOC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C18 (PASS-LOC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-03 | C19 (PASS-LOC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C14 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C13 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C20 (PASS-LOC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C15 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-02 | C16 (PASS-SIDE-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-02 | C36 (PASS-TRUCK-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-03 | C36 (PASS-TRUCK-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-05 | C39 (PASS-TRANS-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C48 (PASS-BIKE-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C49 (PASS-BIKE-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C45 (PASS-BIKE-01) | PASSER | DRIVER of a car | yes (DRIVER) |
| PASS-USER-09 | C50 (PASS-BIKE-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-12 | C56 (PASS-BIKE-12) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-19 | C45 (PASS-BIKE-01) | PASSER | DRIVER of a car | yes (DRIVER) |
| PASS-USER-19 | C48 (PASS-BIKE-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-21 | C33 (PASS-TRUCK-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-21 | C35 (PASS-TRUCK-03) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (16)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C9 (PASS-PLAN-03) | road conditions that may cause other vehicles to move into the PASSER's lane | (none) |
| PASS-LOC-03 | C19 (PASS-LOC-03) | at crossroads or driveways | (none) |
| PASS-PROC-01 | C14 (PASS-PROC-04), C13 (PASS-PROC-03) | open highway | enough space |
| PASS-SIDE-01 | C15 (PASS-SIDE-01) | open highway | safely pass on the right |
| PASS-USER-05 | C39 (PASS-TRANS-03) | so close to the right side | (none) |
| PASS-USER-10 | C54 (PASS-BIKE-10) | approaching | be careful |
| PASS-USER-11 | C55 (PASS-BIKE-11) | plenty of space | slow down |
| PASS-USER-13 | C47 (PASS-BIKE-03) | not able to be passed | safe distance |
| PASS-USER-16 | C58 (PASS-EMERG-02) | approaching | move over; slow down |
| PASS-USER-18 | C37 (PASS-TRANS-01) | approaching | (none) |
| PASS-USER-20 | C41 (PASS-TRANS-05) | safely across | (none) |
| PASS-BEING-02 | C24 (PASS-BEING-01) | cars are behind the DRIVER; slower than the cars behind | (none) |
| PASS-BEING-04 | C30 (PASS-BEING-07) | move to the right | close behind; wishes to drive faster |
| PASS-BEING-05 | C32 (PASS-BEING-09) | a tailgater is behind the DRIVER | more space ahead; when safe |
| PASS-BEING-07 | C29 (PASS-BEING-06) | a position that allows vehicles to pass | safe to move |
| PASS-BEING-08 | C57 (PASS-EMERG-01) | approaches | as soon as it is safe |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| PEDESTRIAN | (no gold equivalent) |
| BLIND SPOT | (no gold equivalent) |
| PASSING LANE | PASSING LANE |
| DOUBLE YELLOW BARRIER | (no gold equivalent) |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| TURNOUT | TURNOUT |
| CROSSWALK | CROSSWALK |
| ROUNDABOUT | ROUNDABOUT |
| SAFETY ZONE | SAFETY ZONE |
| BIKE LANE | (no gold equivalent) |
| TRAFFIC BREAK | TRAFFIC BREAK |
