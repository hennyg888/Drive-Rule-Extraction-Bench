# Field agreement: ca_overtaking_no-handbook_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_overtaking_no-handbook_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 26 of 52 (13 covered, 13 partial), 30 gold–extracted pairs |
| Checked | 2026-12-07T14:51:53 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 83.3% |
| | same polarity (positive vs NOT) | 86.7% |
| | same strength (MUST > SHOULD > MAY) | 96.7% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 4 |
| force | exact | 43.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 63.3% |
| | whole actor | 56.7% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 12.5% · 18.2% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 3 |
| vocabulary | gold terms mapped | 12 of 16 (75.0%) |
| | extracted terms with no gold equivalent | 19 of 31 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-04 | partial (strength) | C6 (PASS-GEN-06) | MUST NOT | SHOULD NOT | weaker |
| PASS-MARK-02 | partial (action) | C15 (PASS-MARK-01) | MUST | MUST NOT | same |
| PASS-USER-03 | covered | C38 (PASS-USER-13) | MUST | MUST NOT | same |
| PASS-USER-08 | partial (exception) | C27 (PASS-USER-02) | MUST | MUST NOT | same |
| PASS-BEING-01 | partial (action) | C43 (PASS-BEING-01) | MUST | MUST NOT | same |

## Force differences (17)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-04 | C6 (PASS-GEN-06) | INSTRUCTION | ADVICE |
| PASS-MARK-01 | C16 (PASS-MARK-02) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C15 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C9 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C10 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C11 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C12 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C12 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C30 (PASS-USER-05) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-06 | C21 (PASS-MARK-07) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C3 (PASS-GEN-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-02 | C24 (PASS-SIDE-02) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-01 | C23 (PASS-SIDE-01) | PERMISSION | REQUIREMENT |
| PASS-USER-05 | C34 (PASS-USER-09) | INSTRUCTION | REQUIREMENT |
| PASS-USER-19 | C26 (PASS-USER-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C43 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-04 | C44 (PASS-BEING-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (11)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-01 | C9 (PASS-LOC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C10 (PASS-LOC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C11 (PASS-LOC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C12 (PASS-LOC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-03 | C12 (PASS-LOC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-07 | C13 (PASS-LOC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-05 | C34 (PASS-USER-09) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C27 (PASS-USER-02) | PASSER | DRIVER of a motor vehicle | yes (DRIVER) |
| PASS-USER-19 | C26 (PASS-USER-01) | PASSER | DRIVER of a motor vehicle | yes (DRIVER) |
| PASS-BEING-01 | C43 (PASS-BEING-01) | DRIVER | OVERTAKEN DRIVER | yes (DRIVER) |
| PASS-BEING-04 | C44 (PASS-BEING-02) | DRIVER | OVERTAKEN DRIVER | yes (DRIVER) |

## Gold vague terms not found (14)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C4 (PASS-GEN-04) | road conditions that may cause other vehicles to move into the PASSER's lane | (none) |
| PASS-LOC-01 | C9 (PASS-LOC-01) | approaching a hill or curve | within such distance as to create a hazard |
| PASS-LOC-02 | C10 (PASS-LOC-02), C11 (PASS-LOC-03), C12 (PASS-LOC-04) | other hazardous area | (none) |
| PASS-LOC-03 | C12 (PASS-LOC-04) | at crossroads or driveways | (none) |
| PASS-PROC-01 | C3 (PASS-GEN-03) | open highway | reasonable safety; may be affected |
| PASS-SIDE-01 | C23 (PASS-SIDE-01) | safely; open highway | (none) |
| PASS-USER-03 | C38 (PASS-USER-13) | longer than needed | linger |
| PASS-USER-05 | C34 (PASS-USER-09) | so close to the right side | (none) |
| PASS-USER-16 | C36 (PASS-USER-11), C37 (PASS-USER-12) | approaching; move over; slow down | due caution; unsafe or impracticable; a reasonable and prudent speed |
| PASS-USER-19 | C26 (PASS-USER-01) | leave space | a safe distance |
| PASS-USER-20 | C31 (PASS-USER-06) | safely across | (none) |
| PASS-USER-21 | C39 (PASS-USER-14) | suddenly; directly in front | enough room |
| PASS-BEING-03 | C46 (PASS-BEING-04) | driving slowly; passing is unsafe | sufficient area for a safe turnout; other conditions |
| PASS-BEING-04 | C44 (PASS-BEING-02) | close behind; wishes to drive faster; move to the right | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| OVERTAKEN VEHICLE | (no gold equivalent) |
| OVERTAKEN DRIVER | (no gold equivalent) |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| TWO-LANE HIGHWAY | (no gold equivalent) |
| ONE-WAY ROADWAY | (no gold equivalent) |
| INTERSECTION | INTERSECTION |
| RAILROAD GRADE CROSSING | (no gold equivalent) |
| BUSINESS DISTRICT | (no gold equivalent) |
| RESIDENCE DISTRICT | (no gold equivalent) |
| DOUBLE SOLID YELLOW LINES | (no gold equivalent) |
| SOLID LINE | (no gold equivalent) |
| BROKEN LINE | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | CENTER LEFT TURN LANE |
| BICYCLE LANE | (no gold equivalent) |
| BICYCLE | (no gold equivalent) |
| CYCLIST | BICYCLIST |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN | (no gold equivalent) |
| SCHOOL BUS | (no gold equivalent) |
| STREETCAR | LIGHT RAIL VEHICLE |
| SAFETY ZONE | SAFETY ZONE |
| AUTHORIZED EMERGENCY VEHICLE | EMERGENCY VEHICLE |
| SLOW-MOVING VEHICLE | (no gold equivalent) |
| TURNOUT | TURNOUT |
| MOTORCYCLE | (no gold equivalent) |
| MOTORCYCLIST | MOTORCYCLIST |
| LANE SPLITTING | (no gold equivalent) |
