# Field agreement: ca_overtaking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/ca_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 36 of 52 (22 covered, 14 partial), 40 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 75.0% |
| | same polarity (positive vs NOT) | 85.0% |
| | same strength (MUST > SHOULD > MAY) | 87.5% |
| | stronger · weaker · not a valid modal | 4 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 5 · 5 |
| force | exact | 55.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 97.5% |
| | same head term (after vocabulary mapping) | 47.5% |
| | whole actor | 45.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 27.8% · 27.5% |
| penalty | gold penalties kept | 0 of 1 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 6 of 16 (37.5%) |
| | extracted terms with no gold equivalent | 6 of 13 |
| | gold terms split over several extracted terms | 1 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (10)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-02 | covered | C6 (PASS-PROC-03) | SHOULD NOT | MUST | stronger |
| PASS-GEN-04 | covered | C4 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-GEN-05 | partial (condition) | C23 (PASS-LANE-01) | SHOULD | MUST | stronger |
| PASS-MARK-02 | partial (exception) | C20 (PASS-MARK-05) | MUST | MUST NOT | same |
| PASS-SIDE-01 | covered | C51 (PASS-TRANS-01) | MAY ONLY | MUST NOT | stronger |
| PASS-USER-03 | covered | C48 (PASS-LARGE-01) | MUST | MUST NOT | same |
| PASS-USER-04 | partial (strength) | C53 (PASS-TRANS-03) | MAY ONLY | MAY | same |
| PASS-USER-08 | partial (exception) | C40 (PASS-BIKE-03) | MUST | MUST NOT | same |
| PASS-USER-14 | partial (actor) | C41 (PASS-BIKE-04) | MUST | MAY | weaker |
| PASS-USER-17 | covered | C57 (PASS-SPEC-01) | SHOULD NOT | MUST NOT | stronger |

## Force differences (18)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C4 (PASS-PROC-01) | REQUIREMENT | INSTRUCTION |
| PASS-GEN-02 | C6 (PASS-PROC-03) | ADVICE | INSTRUCTION |
| PASS-GEN-05 | C23 (PASS-LANE-01) | ADVICE | INSTRUCTION |
| PASS-MARK-01 | C18 (PASS-MARK-03) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C20 (PASS-MARK-05) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-04 | C22 (PASS-MARK-07) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C10 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-06 | C26 (PASS-LANE-04) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-02 | C31 (PASS-SIDE-02) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-01 | C51 (PASS-TRANS-01) | PERMISSION | REQUIREMENT |
| PASS-USER-05 | C51 (PASS-TRANS-01) | INSTRUCTION | REQUIREMENT |
| PASS-USER-14 | C41 (PASS-BIKE-04) | REQUIREMENT | PERMISSION |
| PASS-USER-15 | C58 (PASS-SPEC-02) | INSTRUCTION | REQUIREMENT |
| PASS-USER-17 | C57 (PASS-SPEC-01) | ADVICE | INSTRUCTION |
| PASS-USER-18 | C54 (PASS-TRANS-04) | INSTRUCTION | REQUIREMENT |
| PASS-USER-19 | C38 (PASS-BIKE-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-02 | C37 (PASS-BEING-05) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-04 | C33 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (21)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C4 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-02 | C6 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-03 | C4 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-04 | C4 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-05 | C23 (PASS-LANE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-03 | C17 (PASS-MARK-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-01 | C10 (PASS-LOC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C13 (PASS-LOC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-03 | C13 (PASS-LOC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-07 | C16 (PASS-MARK-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C8 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C9 (PASS-PROC-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C31 (PASS-SIDE-02) | PASSER | MOTORIST | yes (DRIVER) |
| PASS-SIDE-01 | C30 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C51 (PASS-TRANS-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-02 | C32 (PASS-SIDE-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-03 | C48 (PASS-LARGE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-05 | C51 (PASS-TRANS-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C40 (PASS-BIKE-03) | PASSER | MOTORIST | yes (DRIVER) |
| PASS-USER-14 | C36 (PASS-BEING-04) | BICYCLIST | DRIVER | no (BICYCLIST vs DRIVER) |
| PASS-USER-19 | C38 (PASS-BIKE-01) | PASSER | MOTORIST | yes (DRIVER) |

## Gold vague terms not found (17)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C4 (PASS-PROC-01) | approaching | enough space |
| PASS-GEN-03 | C4 (PASS-PROC-01) | road conditions that may cause other vehicles to move into the PASSER's lane | enough space |
| PASS-LOC-01 | C10 (PASS-LOC-01) | approaching a hill or curve | obstructed enough to create a hazard |
| PASS-LOC-03 | C13 (PASS-LOC-04) | at crossroads or driveways | other hazardous area |
| PASS-PROC-01 | C8 (PASS-PROC-05), C9 (PASS-PROC-06) | open highway | when safe; enough clearance |
| PASS-SIDE-01 | C30 (PASS-SIDE-01), C51 (PASS-TRANS-01) | open highway | about to make a left turn; wide enough; sufficiently wide; safely |
| PASS-USER-03 | C48 (PASS-LARGE-01) | longer than needed | linger |
| PASS-USER-05 | C51 (PASS-TRANS-01) | so close to the right side | (none) |
| PASS-USER-15 | C58 (PASS-SPEC-02) | slow down; carefully | due caution; available lane; practicable; reasonable and prudent speed safe for the conditions |
| PASS-USER-16 | C58 (PASS-SPEC-02) | approaching; move over; slow down | due caution; available lane; practicable; reasonable and prudent speed safe for the conditions |
| PASS-USER-18 | C54 (PASS-TRANS-04) | approaching | (none) |
| PASS-USER-19 | C38 (PASS-BIKE-01) | leave space | safe distance; interfering with the safe operation |
| PASS-USER-20 | C56 (PASS-BUS-02) | safely across | (none) |
| PASS-BEING-02 | C37 (PASS-BEING-05) | cars are behind the DRIVER; slower than the cars behind | passing is unsafe; normal speed of traffic; sufficient area for a safe turnout |
| PASS-BEING-03 | C37 (PASS-BEING-05) | driving slowly | passing is unsafe; normal speed of traffic; sufficient area for a safe turnout |
| PASS-BEING-04 | C33 (PASS-BEING-01) | close behind; wishes to drive faster | safely move |
| PASS-BEING-10 | C35 (PASS-BEING-03) | it is possible | required for safety |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-USER-20 | C56 (PASS-BUS-02) | Fine up to $1,000 and possible one-year suspension. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| MOTORIST | DRIVER |
| CYCLIST | BICYCLIST |
| MOTORCYCLIST | MOTORCYCLIST |
| ROADWAY | (no gold equivalent) |
| BUSINESS DISTRICT | (no gold equivalent) |
| RESIDENCE DISTRICT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| BLIND SPOT | (no gold equivalent) |
| LANE SPLITTING | (no gold equivalent) |
| RESTRICTED HEAVY VEHICLE | (no gold equivalent) |

Gold terms split over several extracted terms: DRIVER ← DRIVER, MOTORIST
