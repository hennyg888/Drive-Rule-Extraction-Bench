# Field agreement: ca_overtaking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/ca_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 24 of 52 (12 covered, 12 partial), 33 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 63.6% |
| | same polarity (positive vs NOT) | 87.9% |
| | same strength (MUST > SHOULD > MAY) | 90.9% |
| | stronger · weaker · not a valid modal | 3 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 11 |
| force | exact | 48.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 78.8% |
| | whole actor | 66.7% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 30.8% · 27.1% |
| penalty | gold penalties kept | 0 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 16 (31.2%) |
| | extracted terms with no gold equivalent | 1 of 6 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (12)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-MARK-02 | partial (condition) | C16 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-SIDE-01 | partial (condition) | C1 (PASS-GEN-01) | MAY ONLY | MUST | stronger |
| PASS-SIDE-01 | partial (condition) | C20 (PASS-SIDE-01) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (condition) | C21 (PASS-SIDE-02) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (condition) | C22 (PASS-SIDE-03) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (condition) | C23 (PASS-SIDE-04) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (condition) | C24 (PASS-SIDE-05) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (condition) | C31 (PASS-USER-06) | MAY ONLY | MUST NOT | stronger |
| PASS-USER-03 | covered | C36 (PASS-USER-11) | MUST | MUST NOT | same |
| PASS-USER-04 | partial (condition) | C32 (PASS-USER-07) | MAY ONLY | MUST | stronger |
| PASS-USER-04 | partial (condition) | C33 (PASS-USER-08) | MAY ONLY | MAY | same |
| PASS-BEING-01 | partial (exception) | C39 (PASS-BEING-02) | MUST | MUST NOT | same |

## Force differences (17)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-MARK-01 | C16 (PASS-MARK-02) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C16 (PASS-MARK-02) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-04 | C19 (PASS-MARK-05) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C10 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C11 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C12 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C29 (PASS-USER-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-06 | C18 (PASS-MARK-04) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C6 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-02 | C25 (PASS-SIDE-06) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-01 | C1 (PASS-GEN-01) | PERMISSION | REQUIREMENT |
| PASS-SIDE-01 | C31 (PASS-USER-06) | PERMISSION | REQUIREMENT |
| PASS-USER-04 | C32 (PASS-USER-07) | PERMISSION | REQUIREMENT |
| PASS-USER-05 | C31 (PASS-USER-06) | INSTRUCTION | REQUIREMENT |
| PASS-USER-19 | C26 (PASS-USER-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C39 (PASS-BEING-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-04 | C38 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (7)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-MARK-01 | C16 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C16 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-04 | C19 (PASS-MARK-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-06 | C18 (PASS-MARK-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-PROC-02 | C25 (PASS-SIDE-06) | PASSER | DRIVER of a motor vehicle | yes (DRIVER) |
| PASS-USER-08 | C28 (PASS-USER-03) | PASSER | DRIVER of a motor vehicle | yes (DRIVER) |
| PASS-USER-19 | C26 (PASS-USER-01) | PASSER | DRIVER of a motor vehicle | yes (DRIVER) |

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-LOC-01 | C10 (PASS-LOC-01) | approaching a hill or curve | within such distance as to create a hazard |
| PASS-LOC-02 | C11 (PASS-LOC-02), C12 (PASS-LOC-03) | other hazardous area | view is obstructed |
| PASS-LOC-03 | C14 (PASS-LOC-05) | at crossroads or driveways | may turn into the path |
| PASS-PROC-01 | C5 (PASS-PROC-01), C6 (PASS-PROC-02) | open highway | reasonable safety; may be affected |
| PASS-SIDE-01 | C1 (PASS-GEN-01), C20 (PASS-SIDE-01), C21 (PASS-SIDE-02), C22 (PASS-SIDE-03), C23 (PASS-SIDE-04), C24 (PASS-SIDE-05), C31 (PASS-USER-06) | open highway | safe distance; interfering with its safe operation; about to make a left turn; safely; wide enough; safely; wide enough; safely; safely; safely; so close to the right side of the roadway that passing on the right is impracticable |
| PASS-USER-03 | C36 (PASS-USER-11) | longer than needed | linger; blind spot |
| PASS-USER-19 | C26 (PASS-USER-01) | leave space | safe distance; interfering with the safe operation |
| PASS-USER-20 | C30 (PASS-USER-05) | safely across | (none) |
| PASS-BEING-03 | C40 (PASS-BEING-03) | driving slowly | normal speed of traffic; passing is unsafe; sufficient area for a safe turnout |
| PASS-BEING-04 | C38 (PASS-BEING-01) | close behind; wishes to drive faster; move to the right | safely |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-USER-20 | C30 (PASS-USER-05) | Fine up to $1,000 and possible one-year suspension. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| CYCLIST | BICYCLIST |
| SAFETY ZONE | SAFETY ZONE |
| LANE SPLITTING | (no gold equivalent) |
