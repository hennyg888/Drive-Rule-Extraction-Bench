# Field agreement: ca_overtaking_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/ca_overtaking_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 51 of 52 (40 covered, 11 partial), 56 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 91.1% |
| | same polarity (positive vs NOT) | 94.6% |
| | same strength (MUST > SHOULD > MAY) | 98.2% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 3 |
| force | exact | 94.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 50.0% |
| | whole actor | 50.0% |
| evidence | block precision · recall · Jaccard | 81.5% · 91.3% · 74.3% |
| | section precision · recall · Jaccard | 93.7% · 97.1% · 90.7% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 58.6% · 69.6% |
| penalty | gold penalties kept | 2 of 2 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 7 of 16 (43.8%) |
| | extracted terms with no gold equivalent | 4 of 11 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-02 | covered | C17 (PASS-LOC-01) | SHOULD NOT | SHOULD | same |
| PASS-MARK-02 | partial (condition) | C2 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-USER-04 | partial (strength) | C34 (PASS-TRANS-02) | MAY ONLY | MAY | same |
| PASS-USER-08 | covered | C47 (PASS-BIKE-06) | MUST | MUST NOT | same |
| PASS-USER-14 | partial (action) | C43 (PASS-BIKE-02) | MUST | MAY | weaker |

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-USER-08 | C47 (PASS-BIKE-06) | REQUIREMENT | INSTRUCTION |
| PASS-USER-14 | C43 (PASS-BIKE-02) | REQUIREMENT | PERMISSION |
| PASS-USER-19 | C42 (PASS-BIKE-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (28)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C12 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-02 | C17 (PASS-LOC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-03 | C13 (PASS-PROC-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-04 | C21 (PASS-LOC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-05 | C10 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-03 | C4 (PASS-MARK-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-01 | C18 (PASS-LOC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C19 (PASS-LOC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-03 | C20 (PASS-LOC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-07 | C23 (PASS-LOC-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C14 (PASS-PROC-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C8 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C11 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C22 (PASS-LOC-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C26 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-02 | C27 (PASS-SIDE-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-02 | C31 (PASS-LARGE-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-03 | C32 (PASS-LARGE-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-05 | C35 (PASS-TRANS-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C46 (PASS-BIKE-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C47 (PASS-BIKE-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C42 (PASS-BIKE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-09 | C48 (PASS-BIKE-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-12 | C51 (PASS-BIKE-10) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-19 | C46 (PASS-BIKE-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-19 | C42 (PASS-BIKE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-21 | C28 (PASS-LARGE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-21 | C30 (PASS-LARGE-03) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (18)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C12 (PASS-PROC-05) | approaching | enough space to pass |
| PASS-LOC-01 | C18 (PASS-LOC-02) | approaching a hill or curve | (none) |
| PASS-LOC-03 | C20 (PASS-LOC-04) | at crossroads or driveways | (none) |
| PASS-SIDE-01 | C26 (PASS-SIDE-01) | safely | open highway; safe to pass on the right |
| PASS-USER-05 | C35 (PASS-TRANS-03) | so close to the right side | (none) |
| PASS-USER-10 | C49 (PASS-BIKE-08) | approaching | be careful |
| PASS-USER-11 | C50 (PASS-BIKE-09) | slow down; plenty of space | steady flow of oncoming vehicles |
| PASS-USER-13 | C44 (PASS-BIKE-03) | not able to be passed | safe following distance |
| PASS-USER-14 | C43 (PASS-BIKE-02) | as close as possible | (none) |
| PASS-USER-15 | C63 (PASS-HAZ-04) | slow down | pass carefully |
| PASS-USER-18 | C33 (PASS-TRANS-01) | approaching | (none) |
| PASS-USER-20 | C37 (PASS-TRANS-05) | safely across | (none) |
| PASS-BEING-02 | C52 (PASS-BEING-01) | cars are behind the DRIVER; slower than the cars behind | (none) |
| PASS-BEING-04 | C57 (PASS-BEING-06) | move to the right | close behind; wishes to drive faster |
| PASS-BEING-05 | C59 (PASS-BEING-08) | a tailgater is behind the DRIVER | more space ahead; when safe |
| PASS-BEING-07 | C45 (PASS-BIKE-04) | a position that allows vehicles to pass | safe to move over |
| PASS-BEING-08 | C56 (PASS-BEING-05) | approaches | as soon as it is safe |
| PASS-BEING-10 | C54 (PASS-BEING-03) | it is possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| BLIND SPOTS | (no gold equivalent) |
| PASSING LANE | PASSING LANE |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| TURNOUT | TURNOUT |
| CROSSWALK | CROSSWALK |
| DO NOT PASS SIGN | (no gold equivalent) |
| SLOWER TRAFFIC KEEP RIGHT SIGN | (no gold equivalent) |
| SAFETY ZONE | SAFETY ZONE |
| LANE SPLITTING | (no gold equivalent) |
