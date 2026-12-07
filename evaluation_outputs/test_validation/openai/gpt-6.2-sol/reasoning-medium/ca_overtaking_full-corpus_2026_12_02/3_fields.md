# Field agreement: ca_overtaking_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/ca_overtaking_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 49 of 52 (44 covered, 5 partial), 51 gold–extracted pairs |
| Checked | 2026-12-05T21:42:33 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 90.2% |
| | same polarity (positive vs NOT) | 94.1% |
| | same strength (MUST > SHOULD > MAY) | 98.0% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 2 |
| force | exact | 92.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 52.9% |
| | whole actor | 52.9% |
| evidence | block precision · recall · Jaccard | 84.0% · 83.1% · 72.6% |
| | section precision · recall · Jaccard | 94.6% · 94.6% · 90.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 50.5% · 72.2% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 7 of 16 (43.8%) |
| | extracted terms with no gold equivalent | 1 of 8 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-02 | covered | C12 (PASS-PROC-05) | SHOULD NOT | SHOULD | same |
| PASS-MARK-02 | covered | C2 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-MARK-03 | partial (strength) | C4 (PASS-MARK-04) | MAY | MAY ONLY | same |
| PASS-USER-08 | covered | C44 (PASS-BIKE-06) | MUST | MUST NOT | same |
| PASS-USER-14 | partial (action) | C40 (PASS-BIKE-02) | MUST | MAY | weaker |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-USER-08 | C44 (PASS-BIKE-06) | REQUIREMENT | INSTRUCTION |
| PASS-USER-14 | C40 (PASS-BIKE-02) | REQUIREMENT | PERMISSION |
| PASS-USER-16 | C50 (PASS-HAZ-01) | REQUIREMENT | INSTRUCTION |
| PASS-USER-19 | C39 (PASS-BIKE-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (24)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C11 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-02 | C12 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-03 | C13 (PASS-PROC-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-04 | C19 (PASS-LOC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-05 | C8 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-03 | C4 (PASS-MARK-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-01 | C16 (PASS-LOC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C17 (PASS-LOC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-03 | C18 (PASS-LOC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-07 | C7 (PASS-MARK-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C14 (PASS-PROC-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C20 (PASS-LOC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C25 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-02 | C26 (PASS-SIDE-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-02 | C31 (PASS-LARGE-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-03 | C31 (PASS-LARGE-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-05 | C34 (PASS-TRANS-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C43 (PASS-BIKE-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C44 (PASS-BIKE-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-09 | C45 (PASS-BIKE-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-12 | C49 (PASS-BIKE-11) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-19 | C39 (PASS-BIKE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-21 | C28 (PASS-LARGE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-21 | C30 (PASS-LARGE-03) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PASS-USER-19 | C39 (PASS-BIKE-01) | 13.110, 13.111, 13.112, 13.113, 13.114 | 10.70, 10.71, 13.115, 17.13 | 100.0% |

## Gold vague terms not found (19)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C11 (PASS-PROC-04) | approaching | enough space |
| PASS-GEN-03 | C13 (PASS-PROC-06) | road conditions that may cause other vehicles to move into the PASSER's lane | (none) |
| PASS-LOC-01 | C16 (PASS-LOC-01) | approaching a hill or curve | (none) |
| PASS-LOC-03 | C18 (PASS-LOC-03) | at crossroads or driveways | (none) |
| PASS-USER-03 | C31 (PASS-LARGE-04) | longer than needed | large vehicle; no more time beside it than necessary |
| PASS-USER-05 | C34 (PASS-TRANS-03) | so close to the right side | (none) |
| PASS-USER-10 | C47 (PASS-BIKE-09) | approaching | be careful |
| PASS-USER-11 | C48 (PASS-BIKE-10) | slow down; plenty of space | steady flow of oncoming vehicles |
| PASS-USER-13 | C41 (PASS-BIKE-03) | not able to be passed | safe distance |
| PASS-USER-14 | C40 (PASS-BIKE-02) | as close as possible | (none) |
| PASS-USER-16 | C50 (PASS-HAZ-01), C51 (PASS-HAZ-02) | approaching | move over; slow down; move over; slow down |
| PASS-USER-18 | C32 (PASS-TRANS-01) | approaching | (none) |
| PASS-USER-19 | C39 (PASS-BIKE-01) | leave space | (none) |
| PASS-USER-20 | C53 (PASS-HAZ-04) | safely across | (none) |
| PASS-BEING-02 | C56 (PASS-BEING-01) | cars are behind the DRIVER; slower than the cars behind | (none) |
| PASS-BEING-04 | C61 (PASS-BEING-06) | move to the right | close behind; wishes to drive faster |
| PASS-BEING-05 | C63 (PASS-BEING-08) | a tailgater is behind the DRIVER; when safe to do so | following too closely; more space ahead; safe to change lanes |
| PASS-BEING-06 | C38 (PASS-MOTO-04) | it is possible | can move to one side of the lane |
| PASS-BEING-10 | C59 (PASS-BEING-04) | it is possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| PASS | PASS |
| PASSING LANE | PASSING LANE |
| BLIND SPOT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| TRAFFIC BREAK | TRAFFIC BREAK |
