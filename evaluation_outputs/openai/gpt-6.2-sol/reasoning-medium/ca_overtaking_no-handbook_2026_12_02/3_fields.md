# Field agreement: ca_overtaking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/ca_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 27 of 52 (15 covered, 12 partial), 33 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 84.9% |
| | same polarity (positive vs NOT) | 87.9% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 2 |
| force | exact | 45.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 45.5% |
| | whole actor | 33.3% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 20.6% · 16.9% |
| penalty | gold penalties kept | 0 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 16 (12.5%) |
| | extracted terms with no gold equivalent | 1 of 3 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-04 | covered | C6 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-MARK-02 | partial (condition) | C15 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-USER-04 | partial (condition) | C34 (PASS-USER-09) | MAY ONLY | MAY | same |
| PASS-USER-19 | covered | C28 (PASS-USER-03) | MUST | MUST NOT | same |
| PASS-BEING-01 | covered | C43 (PASS-BEING-02) | MUST | MUST NOT | same |

## Force differences (18)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C6 (PASS-PROC-01) | REQUIREMENT | INSTRUCTION |
| PASS-MARK-01 | C17 (PASS-MARK-04) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C15 (PASS-MARK-02) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-04 | C18 (PASS-MARK-05) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C9 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C10 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C11 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C12 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C30 (PASS-USER-05) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-06 | C20 (PASS-MARK-07) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C4 (PASS-GEN-04) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-02 | C23 (PASS-SIDE-02) | INSTRUCTION | REQUIREMENT |
| PASS-USER-05 | C35 (PASS-USER-10) | INSTRUCTION | REQUIREMENT |
| PASS-USER-15 | C37 (PASS-USER-12) | INSTRUCTION | REQUIREMENT |
| PASS-USER-19 | C28 (PASS-USER-03) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C43 (PASS-BEING-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-02 | C45 (PASS-BEING-04) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-04 | C42 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (18)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C6 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-04 | C6 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-03 | C16 (PASS-MARK-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-01 | C9 (PASS-LOC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C13 (PASS-LOC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C10 (PASS-LOC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C11 (PASS-LOC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C12 (PASS-LOC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-03 | C13 (PASS-LOC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-07 | C14 (PASS-MARK-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C4 (PASS-GEN-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C7 (PASS-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C8 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C23 (PASS-SIDE-02) | PASSER | DRIVER of a motor vehicle | yes (DRIVER) |
| PASS-SIDE-01 | C22 (PASS-SIDE-01) | PASSER | DRIVER of a motor vehicle | yes (DRIVER) |
| PASS-USER-05 | C35 (PASS-USER-10) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C27 (PASS-USER-02) | PASSER | DRIVER of a motor vehicle | yes (DRIVER) |
| PASS-USER-19 | C28 (PASS-USER-03) | PASSER | DRIVER of a motor vehicle | yes (DRIVER) |

## Gold vague terms not found (15)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C6 (PASS-PROC-01) | approaching | enough space |
| PASS-MARK-03 | C16 (PASS-MARK-03) | it is safe | safely |
| PASS-LOC-01 | C9 (PASS-LOC-01) | approaching a hill or curve | within a distance that would create a hazard |
| PASS-LOC-03 | C13 (PASS-LOC-05) | at crossroads or driveways | other hazardous area |
| PASS-PROC-01 | C4 (PASS-GEN-04), C7 (PASS-PROC-02), C8 (PASS-PROC-03) | open highway | may be affected |
| PASS-SIDE-01 | C22 (PASS-SIDE-01) | open highway | about to make a left turn; wide enough for two or more lines of moving vehicles; wide enough and clearly marked; a grade of sufficient length and steepness; safely |
| PASS-USER-05 | C35 (PASS-USER-10) | so close to the right side | (none) |
| PASS-USER-15 | C37 (PASS-USER-12) | slow down; carefully | due caution; safe, practicable, and permitted; a reasonable and prudent speed safe for existing conditions |
| PASS-USER-16 | C37 (PASS-USER-12) | approaching; move over; slow down | due caution; safe, practicable, and permitted; a reasonable and prudent speed safe for existing conditions |
| PASS-USER-19 | C28 (PASS-USER-03) | leave space | a distance that does not permit safe passing |
| PASS-USER-20 | C31 (PASS-USER-06) | safely across | (none) |
| PASS-BEING-02 | C45 (PASS-BEING-04) | cars are behind the DRIVER; slower than the cars behind | the normal flow of traffic at that time and place; passing is unsafe; sufficient area for a safe turnoff |
| PASS-BEING-03 | C45 (PASS-BEING-04) | driving slowly | the normal flow of traffic at that time and place; passing is unsafe; sufficient area for a safe turnoff |
| PASS-BEING-04 | C42 (PASS-BEING-01) | close behind; wishes to drive faster; move to the right | safely; unsafe |
| PASS-BEING-10 | C44 (PASS-BEING-03) | it is possible | safety |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-USER-20 | C31 (PASS-USER-06) | Fine up to $1,000 and possible one-year suspension. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| ROADWAY | (no gold equivalent) |
