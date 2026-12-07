# Field agreement: ca_overtaking_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/ca_overtaking_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 52 of 52 (46 covered, 6 partial), 56 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 94.6% |
| | same polarity (positive vs NOT) | 94.6% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 1 |
| force | exact | 96.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 78.6% |
| | whole actor | 78.6% |
| evidence | block precision · recall · Jaccard | 78.3% · 88.9% · 70.0% |
| | section precision · recall · Jaccard | 91.7% · 96.8% · 89.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 61.8% · 77.0% |
| penalty | gold penalties kept | 2 of 2 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 10 of 16 (62.5%) |
| | extracted terms with no gold equivalent | 1 of 11 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (3)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-02 | covered | C10 (PASS-GEN-03) | SHOULD NOT | SHOULD | same |
| PASS-MARK-02 | partial (condition) | C2 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-USER-08 | covered | C48 (PASS-BIKE-06) | MUST | MUST NOT | same |

## Force differences (2)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-USER-08 | C48 (PASS-BIKE-06) | REQUIREMENT | INSTRUCTION |
| PASS-USER-19 | C43 (PASS-BIKE-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (12)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-MARK-01 | C1 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C2 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-04 | C5 (PASS-MARK-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-06 | C6 (PASS-MARK-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-07 | C7 (PASS-MARK-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-01 | C33 (PASS-LRG-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-04 | C38 (PASS-RAIL-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-08 | C43 (PASS-BIKE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-10 | C51 (PASS-BIKE-09) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-11 | C52 (PASS-BIKE-10) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-18 | C37 (PASS-RAIL-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-19 | C43 (PASS-BIKE-01) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (17)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C9 (PASS-GEN-02) | approaching | enough space |
| PASS-GEN-03 | C11 (PASS-GEN-04) | road conditions that may cause other vehicles to move into the PASSER's lane | (none) |
| PASS-LOC-01 | C17 (PASS-LOC-01) | approaching a hill or curve | (none) |
| PASS-LOC-03 | C19 (PASS-LOC-03) | at crossroads or driveways | (none) |
| PASS-USER-05 | C39 (PASS-RAIL-03) | so close to the right side | (none) |
| PASS-USER-10 | C51 (PASS-BIKE-09) | approaching | be careful |
| PASS-USER-11 | C52 (PASS-BIKE-10) | slow down; plenty of space | steady flow |
| PASS-USER-13 | C45 (PASS-BIKE-03) | not able to be passed | safe distance |
| PASS-USER-16 | C55 (PASS-EMER-02) | approaching | move over; slow down |
| PASS-USER-18 | C37 (PASS-RAIL-01) | approaching | (none) |
| PASS-USER-19 | C43 (PASS-BIKE-01), C47 (PASS-BIKE-05) | leave space | needed to pass safely |
| PASS-USER-20 | C59 (PASS-BUS-02) | safely across | (none) |
| PASS-BEING-02 | C25 (PASS-BEING-01) | cars are behind the DRIVER; slower than the cars behind | (none) |
| PASS-BEING-04 | C29 (PASS-BEING-05) | move to the right | close behind; wishes to drive faster |
| PASS-BEING-05 | C31 (PASS-BEING-07) | a tailgater is behind the DRIVER | more space ahead; when safe |
| PASS-BEING-07 | C46 (PASS-BIKE-04) | a position that allows vehicles to pass | safe to move |
| PASS-BEING-08 | C54 (PASS-EMER-01) | approaches | as soon as safe |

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
| TURNOUT | TURNOUT |
| ROUNDABOUT | ROUNDABOUT |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| TRAFFIC BREAK | TRAFFIC BREAK |
