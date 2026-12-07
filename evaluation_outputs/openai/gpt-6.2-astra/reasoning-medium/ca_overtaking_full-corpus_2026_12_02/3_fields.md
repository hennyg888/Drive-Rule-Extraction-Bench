# Field agreement: ca_overtaking_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/ca_overtaking_full-corpus_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 50 of 52 (44 covered, 6 partial), 54 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 90.7% |
| | same polarity (positive vs NOT) | 94.4% |
| | same strength (MUST > SHOULD > MAY) | 98.2% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 2 |
| force | exact | 94.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 51.8% |
| | whole actor | 51.8% |
| evidence | block precision · recall · Jaccard | 88.8% · 88.2% · 78.5% |
| | section precision · recall · Jaccard | 96.3% · 96.7% · 93.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 56.2% · 75.0% |
| penalty | gold penalties kept | 2 of 2 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 8 of 16 (50.0%) |
| | extracted terms with no gold equivalent | 1 of 9 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-02 | covered | C9 (PASS-PROC-03) | SHOULD NOT | SHOULD | same |
| PASS-MARK-02 | covered | C2 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-USER-04 | partial (strength) | C35 (PASS-TRANS-02) | MAY ONLY | MAY | same |
| PASS-USER-08 | covered | C43 (PASS-BIKE-05) | MUST | MUST NOT | same |
| PASS-USER-17 | partial (strength) | C51 (PASS-EMER-03) | SHOULD NOT | MUST NOT | stronger |

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-USER-08 | C43 (PASS-BIKE-05) | REQUIREMENT | INSTRUCTION |
| PASS-USER-17 | C51 (PASS-EMER-03) | ADVICE | INSTRUCTION |
| PASS-USER-19 | C39 (PASS-BIKE-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (26)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C8 (PASS-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-02 | C9 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-03 | C10 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-04 | C11 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-05 | C7 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-03 | C3 (PASS-MARK-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-01 | C13 (PASS-LOC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C14 (PASS-LOC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-03 | C15 (PASS-LOC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-07 | C6 (PASS-MARK-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C12 (PASS-PROC-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C16 (PASS-LOC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C20 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-02 | C21 (PASS-SIDE-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-02 | C33 (PASS-LARGE-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-03 | C33 (PASS-LARGE-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-05 | C36 (PASS-TRANS-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C42 (PASS-BIKE-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C43 (PASS-BIKE-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C39 (PASS-BIKE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-09 | C44 (PASS-BIKE-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-12 | C48 (PASS-BIKE-10) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-19 | C39 (PASS-BIKE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-19 | C42 (PASS-BIKE-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-21 | C30 (PASS-LARGE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-21 | C32 (PASS-LARGE-03) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (18)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C8 (PASS-PROC-02) | approaching | enough space |
| PASS-GEN-03 | C10 (PASS-PROC-04) | road conditions that may cause other vehicles to move into the PASSER's lane | (none) |
| PASS-LOC-01 | C13 (PASS-LOC-01) | approaching a hill or curve | (none) |
| PASS-LOC-03 | C15 (PASS-LOC-03) | at crossroads or driveways | (none) |
| PASS-PROC-01 | C12 (PASS-PROC-06) | open highway | (none) |
| PASS-SIDE-01 | C20 (PASS-SIDE-01) | open highway | safely pass |
| PASS-USER-05 | C36 (PASS-TRANS-03) | so close to the right side | (none) |
| PASS-USER-10 | C46 (PASS-BIKE-08) | approaching | be careful |
| PASS-USER-11 | C47 (PASS-BIKE-09) | slow down; plenty of space | (none) |
| PASS-USER-16 | C50 (PASS-EMER-02) | approaching | move over; slow down |
| PASS-USER-18 | C34 (PASS-TRANS-01) | approaching | (none) |
| PASS-USER-19 | C39 (PASS-BIKE-01), C42 (PASS-BIKE-04) | leave space | needed; safely |
| PASS-USER-20 | C38 (PASS-TRANS-05) | safely across | (none) |
| PASS-BEING-02 | C22 (PASS-BEING-01) | cars are behind the DRIVER; slower than the cars behind | (none) |
| PASS-BEING-04 | C27 (PASS-BEING-06) | move to the right | close behind; wishes to drive faster |
| PASS-BEING-05 | C29 (PASS-BEING-08) | a tailgater is behind the DRIVER | more space; when safe |
| PASS-BEING-07 | C26 (PASS-BEING-05) | a position that allows vehicles to pass | safe to move |
| PASS-BEING-08 | C49 (PASS-EMER-01) | approaches | as soon as safe |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| PASSING LANE | PASSING LANE |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| BLIND SPOT | (no gold equivalent) |
| SAFETY ZONE | SAFETY ZONE |
| CROSSWALK | CROSSWALK |
| ROUNDABOUT | ROUNDABOUT |
| TRAFFIC BREAK | TRAFFIC BREAK |
