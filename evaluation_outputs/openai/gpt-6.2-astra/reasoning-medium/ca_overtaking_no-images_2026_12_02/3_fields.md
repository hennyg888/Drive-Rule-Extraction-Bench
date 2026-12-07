# Field agreement: ca_overtaking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/ca_overtaking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | ca · overtaking · no-images |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 46 of 52 (40 covered, 6 partial), 49 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 91.8% |
| | same polarity (positive vs NOT) | 93.9% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 2 |
| force | exact | 95.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 73.5% |
| | whole actor | 71.4% |
| evidence | block precision · recall · Jaccard | 94.2% · 85.0% · 81.2% |
| | section precision · recall · Jaccard | 95.7% · 95.3% · 90.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 55.2% · 78.3% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 9 of 16 (56.2%) |
| | extracted terms with no gold equivalent | 2 of 11 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-02 | covered | C10 (PASS-CHECK-02) | SHOULD NOT | SHOULD | same |
| PASS-MARK-02 | partial (condition) | C2 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-USER-04 | partial (strength) | C35 (PASS-RAIL-02) | MAY ONLY | MAY | same |
| PASS-USER-08 | covered | C43 (PASS-BIKE-04) | MUST | MUST NOT | same |

## Force differences (2)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-USER-08 | C43 (PASS-BIKE-04) | REQUIREMENT | INSTRUCTION |
| PASS-USER-19 | C40 (PASS-BIKE-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (13)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-MARK-01 | C1 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C2 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-04 | C5 (PASS-MARK-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-04 | C18 (PASS-LOC-07) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-05 | C17 (PASS-LOC-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-06 | C7 (PASS-LANE-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-01 | C31 (PASS-TRUCK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-04 | C35 (PASS-RAIL-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-06 | C39 (PASS-MOTO-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-10 | C46 (PASS-BIKE-07) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-11 | C47 (PASS-BIKE-08) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-18 | C34 (PASS-RAIL-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-COND-01 | C19 (PASS-LOC-08) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (16)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C9 (PASS-CHECK-01) | approaching | enough space |
| PASS-GEN-03 | C11 (PASS-CHECK-03) | road conditions that may cause other vehicles to move into the PASSER's lane | (none) |
| PASS-LOC-01 | C12 (PASS-LOC-01) | approaching a hill or curve | (none) |
| PASS-LOC-03 | C14 (PASS-LOC-03) | at crossroads or driveways | (none) |
| PASS-PROC-01 | C20 (PASS-PROC-01) | open highway | (none) |
| PASS-SIDE-01 | C21 (PASS-SIDE-01) | open highway | safely pass on the right |
| PASS-USER-05 | C36 (PASS-RAIL-03) | so close to the right side | (none) |
| PASS-USER-10 | C46 (PASS-BIKE-07) | approaching | be careful |
| PASS-USER-11 | C47 (PASS-BIKE-08) | slow down; plenty of space | steady flow |
| PASS-USER-18 | C34 (PASS-RAIL-01) | approaching | (none) |
| PASS-USER-19 | C40 (PASS-BIKE-01), C42 (PASS-BIKE-03) | leave space | needed to safely pass; pass safely |
| PASS-USER-20 | C49 (PASS-SPEC-01) | safely across | (none) |
| PASS-BEING-02 | C23 (PASS-BEING-01) | cars are behind the DRIVER; slower than the cars behind | (none) |
| PASS-BEING-04 | C28 (PASS-BEING-06) | wishes to drive faster; move to the right | close behind |
| PASS-BEING-05 | C29 (PASS-BEING-07) | a tailgater is behind the DRIVER | more space ahead; when safe |
| PASS-BEING-07 | C27 (PASS-BEING-05) | a position that allows vehicles to pass | safe to move |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| CYCLIST | BICYCLIST |
| PASSING LANE | PASSING LANE |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| BLIND SPOT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| ROUNDABOUT | ROUNDABOUT |
| TRAFFIC BREAK | TRAFFIC BREAK |
| TAILGATER | (no gold equivalent) |
