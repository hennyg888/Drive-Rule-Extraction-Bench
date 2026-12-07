# Field agreement: ca_overtaking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/ca_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 36 of 52 (24 covered, 12 partial), 44 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 77.3% |
| | same polarity (positive vs NOT) | 84.1% |
| | same strength (MUST > SHOULD > MAY) | 88.6% |
| | stronger · weaker · not a valid modal | 3 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 5 · 5 |
| force | exact | 43.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 47.7% |
| | whole actor | 38.6% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 14.5% · 18.3% |
| penalty | gold penalties kept | 0 of 2 |
| | penalties added (none in gold) | 3 |
| vocabulary | gold terms mapped | 7 of 16 (43.8%) |
| | extracted terms with no gold equivalent | 6 of 13 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (10)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-01 | partial (condition) | C10 (PASS-LOC-01) | MUST | MUST NOT | same |
| PASS-MARK-02 | partial (condition) | C19 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-SIDE-01 | covered | C27 (PASS-SIDE-01) | MAY ONLY | MUST NOT | stronger |
| PASS-USER-04 | covered | C48 (PASS-USER-06) | MAY ONLY | MUST | stronger |
| PASS-USER-04 | covered | C49 (PASS-USER-07) | MAY ONLY | MUST NOT | stronger |
| PASS-USER-06 | covered | C39 (PASS-MOTO-02) | MUST NOT | MUST | same |
| PASS-USER-07 | covered | C3 (PASS-PROC-01) | MUST | MUST NOT | same |
| PASS-USER-08 | partial (exception) | C33 (PASS-BIKE-03) | MUST | MUST NOT | same |
| PASS-BEING-01 | partial (strength) | C55 (PASS-BEING-02) | MUST | SHOULD | weaker |
| PASS-BEING-10 | partial (strength) | C55 (PASS-BEING-02) | MUST | SHOULD | weaker |

## Force differences (25)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-MARK-01 | C20 (PASS-MARK-03) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C19 (PASS-MARK-02) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-04 | C24 (PASS-MARK-07) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C11 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C13 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C14 (PASS-LOC-05) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C15 (PASS-LOC-06) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C43 (PASS-USER-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-06 | C26 (PASS-MARK-09) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C4 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-02 | C28 (PASS-SIDE-02) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-01 | C27 (PASS-SIDE-01) | PERMISSION | REQUIREMENT |
| PASS-USER-04 | C48 (PASS-USER-06) | PERMISSION | REQUIREMENT |
| PASS-USER-04 | C49 (PASS-USER-07) | PERMISSION | INSTRUCTION |
| PASS-USER-05 | C46 (PASS-USER-04) | INSTRUCTION | REQUIREMENT |
| PASS-USER-07 | C32 (PASS-BIKE-02) | INSTRUCTION | REQUIREMENT |
| PASS-USER-07 | C3 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-USER-15 | C53 (PASS-USER-11) | INSTRUCTION | REQUIREMENT |
| PASS-USER-18 | C50 (PASS-USER-08) | INSTRUCTION | REQUIREMENT |
| PASS-USER-19 | C31 (PASS-BIKE-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C55 (PASS-BEING-02) | INSTRUCTION | ADVICE |
| PASS-BEING-01 | C54 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-02 | C57 (PASS-BEING-04) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-04 | C54 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-10 | C55 (PASS-BEING-02) | INSTRUCTION | ADVICE |

## Actor differences (head term) (23)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C10 (PASS-LOC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-02 | C12 (PASS-LOC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-03 | C5 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-04 | C6 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-03 | C21 (PASS-MARK-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-01 | C11 (PASS-LOC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C13 (PASS-LOC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C14 (PASS-LOC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C15 (PASS-LOC-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-03 | C16 (PASS-LOC-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-07 | C18 (PASS-MARK-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C4 (PASS-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C5 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C7 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C28 (PASS-SIDE-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C27 (PASS-SIDE-01) | PASSER | DRIVER of a motor vehicle | yes (DRIVER) |
| PASS-SIDE-02 | C29 (PASS-SIDE-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-03 | C51 (PASS-USER-09) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-05 | C46 (PASS-USER-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C32 (PASS-BIKE-02) | PASSER | DRIVER of a motor vehicle | yes (DRIVER) |
| PASS-USER-07 | C3 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C33 (PASS-BIKE-03) | PASSER | DRIVER of a motor vehicle | yes (DRIVER) |
| PASS-USER-19 | C31 (PASS-BIKE-01) | PASSER | DRIVER of a motor vehicle | yes (DRIVER) |

## Gold vague terms not found (21)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C10 (PASS-LOC-01) | approaching | clearly visible; far enough ahead; without interfering with the safe operation |
| PASS-GEN-03 | C5 (PASS-PROC-03) | road conditions that may cause other vehicles to move into the PASSER's lane | (none) |
| PASS-LOC-01 | C11 (PASS-LOC-02) | approaching a hill or curve | close enough to create a hazard |
| PASS-LOC-02 | C13 (PASS-LOC-04), C14 (PASS-LOC-05), C15 (PASS-LOC-06) | other hazardous area | (none) |
| PASS-LOC-03 | C16 (PASS-LOC-07) | at crossroads or driveways | (none) |
| PASS-PROC-01 | C4 (PASS-PROC-02), C5 (PASS-PROC-03), C7 (PASS-PROC-05) | open highway | another vehicle may be affected; with reasonable safety |
| PASS-SIDE-01 | C27 (PASS-SIDE-01) | safely; open highway | about to make a left turn; wide enough for at least two lines of moving vehicles; wide enough and clearly marked |
| PASS-USER-03 | C51 (PASS-USER-09) | longer than needed | large truck or bus; lingering |
| PASS-USER-05 | C46 (PASS-USER-04) | so close to the right side | (none) |
| PASS-USER-07 | C32 (PASS-BIKE-02), C3 (PASS-PROC-01) | safely | another available lane; with due regard for safety and traffic conditions; not practicable; with reasonable safety |
| PASS-USER-15 | C53 (PASS-USER-11) | slow down; carefully | due caution; available nonadjacent lane; safe, practicable, and lawful; a reasonable and prudent speed for the conditions |
| PASS-USER-16 | C53 (PASS-USER-11) | approaching; move over; slow down | due caution; available nonadjacent lane; safe, practicable, and lawful; a reasonable and prudent speed for the conditions |
| PASS-USER-18 | C50 (PASS-USER-08) | approaching | (none) |
| PASS-USER-19 | C31 (PASS-BIKE-01) | leave space | a safe distance; without interfering with the safe operation |
| PASS-USER-20 | C44 (PASS-USER-02) | safely across | (none) |
| PASS-BEING-02 | C57 (PASS-BEING-04) | cars are behind the DRIVER; slower than the cars behind | the normal flow of traffic; passing is unsafe; sufficient area for a safe turnout |
| PASS-BEING-03 | C57 (PASS-BEING-04) | driving slowly | the normal flow of traffic; passing is unsafe; sufficient area for a safe turnout |
| PASS-BEING-04 | C54 (PASS-BEING-01) | close behind; wishes to drive faster | safely move |
| PASS-BEING-08 | C58 (PASS-BEING-05) | approaches | immediately approaching; with reasonable safety |
| PASS-BEING-09 | C58 (PASS-BEING-05) | as soon as it is safe | immediately approaching; with reasonable safety |
| PASS-BEING-10 | C55 (PASS-BEING-02) | it is possible | (none) |

## Gold penalties not kept (2)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-USER-20 | C44 (PASS-USER-02) | Fine up to $1,000 and possible one-year suspension. |
| PASS-BEING-08 | C58 (PASS-BEING-05) | Failure to pull over may result in a ticket. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| ROADWAY | (no gold equivalent) |
| BUSINESS DISTRICT | (no gold equivalent) |
| RESIDENCE DISTRICT | (no gold equivalent) |
| CYCLIST | BICYCLIST |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| TWO-WAY LEFT-TURN LANE | CENTER LEFT TURN LANE |
| LANE SPLITTING | (no gold equivalent) |
| LANE-RESTRICTED VEHICLE | (no gold equivalent) |
| AUTHORIZED EMERGENCY VEHICLE | EMERGENCY VEHICLE |
| MOVE-OVER VEHICLE | (no gold equivalent) |
