# Field agreement: ca_overtaking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_overtaking_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · overtaking · no-images |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 36 of 52 (25 covered, 11 partial), 43 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 79.1% |
| | same polarity (positive vs NOT) | 88.4% |
| | same strength (MUST > SHOULD > MAY) | 93.0% |
| | stronger · weaker · not a valid modal | 0 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 5 |
| force | exact | 88.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 34.9% |
| | whole actor | 34.9% |
| evidence | block precision · recall · Jaccard | 100.0% · 75.7% · 75.7% |
| | section precision · recall · Jaccard | 100.0% · 92.6% · 92.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 45.8% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 6 of 16 (37.5%) |
| | extracted terms with no gold equivalent | 4 of 10 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-02 | covered | C7 (PASS-GEN-02) | SHOULD NOT | SHOULD | same |
| PASS-GEN-04 | covered | C9 (PASS-GEN-04) | MUST NOT | MUST | same |
| PASS-MARK-02 | partial (exception) | C2 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-USER-03 | covered | C30 (PASS-LGV-03) | MUST | MUST NOT | same |
| PASS-USER-04 | partial (strength) | C33 (PASS-BUS-01) | MAY ONLY | MAY | same |
| PASS-USER-08 | covered | C42 (PASS-CYCL-05) | MUST | MUST NOT | same |
| PASS-USER-11 | partial (strength) | C49 (PASS-CYCL-12) | MUST | SHOULD | weaker |
| PASS-USER-12 | partial (strength) | C50 (PASS-CYCL-13) | MUST | SHOULD | weaker |
| PASS-BEING-06 | partial (strength) | C37 (PASS-MOTO-03) | MUST | SHOULD | weaker |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-USER-08 | C41 (PASS-CYCL-04) | REQUIREMENT | INSTRUCTION |
| PASS-USER-08 | C42 (PASS-CYCL-05) | REQUIREMENT | INSTRUCTION |
| PASS-USER-11 | C49 (PASS-CYCL-12) | INSTRUCTION | ADVICE |
| PASS-USER-12 | C50 (PASS-CYCL-13) | INSTRUCTION | ADVICE |
| PASS-BEING-06 | C37 (PASS-MOTO-03) | INSTRUCTION | ADVICE |

## Actor differences (head term) (28)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C6 (PASS-GEN-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-02 | C7 (PASS-GEN-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-03 | C8 (PASS-GEN-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-04 | C9 (PASS-GEN-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-03 | C3 (PASS-MARK-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-01 | C10 (PASS-LOC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C11 (PASS-LOC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-03 | C12 (PASS-LOC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C15 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C16 (PASS-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C17 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C18 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C19 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C22 (PASS-SIDE-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C20 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-02 | C21 (PASS-SIDE-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-02 | C31 (PASS-LGV-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-03 | C32 (PASS-LGV-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-03 | C30 (PASS-LGV-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-05 | C34 (PASS-RAIL-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C39 (PASS-CYCL-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C41 (PASS-CYCL-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C42 (PASS-CYCL-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-09 | C43 (PASS-CYCL-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-12 | C50 (PASS-CYCL-13) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-19 | C40 (PASS-CYCL-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-21 | C28 (PASS-LGV-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-21 | C29 (PASS-LGV-02) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (16)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C6 (PASS-GEN-01) | approaching | enough space |
| PASS-GEN-03 | C8 (PASS-GEN-03) | road conditions that may cause other vehicles to move into the PASSER's lane | (none) |
| PASS-LOC-01 | C10 (PASS-LOC-01) | approaching a hill or curve | (none) |
| PASS-LOC-03 | C12 (PASS-LOC-03) | at crossroads or driveways | (none) |
| PASS-PROC-01 | C15 (PASS-PROC-01), C16 (PASS-PROC-02), C17 (PASS-PROC-03), C18 (PASS-PROC-04), C19 (PASS-PROC-05) | open highway | (none) |
| PASS-SIDE-01 | C20 (PASS-SIDE-01) | open highway | safely pass on the right |
| PASS-USER-07 | C39 (PASS-CYCL-02) | safely | (none) |
| PASS-USER-10 | C48 (PASS-CYCL-11) | approaching; be careful | (none) |
| PASS-USER-11 | C49 (PASS-CYCL-12) | slow down; plenty of space | (none) |
| PASS-USER-12 | C50 (PASS-CYCL-13) | steady flow of oncoming vehicles | as safely possible |
| PASS-USER-21 | C28 (PASS-LGV-01), C29 (PASS-LGV-02) | directly in front | suddenly |
| PASS-BEING-02 | C4 (PASS-TURN-01) | cars are behind the DRIVER; slower than the cars behind | (none) |
| PASS-BEING-03 | C5 (PASS-TURN-02) | driving slowly | passing is unsafe |
| PASS-BEING-04 | C24 (PASS-BEING-02) | close behind; wishes to drive faster; move to the right | (none) |
| PASS-BEING-07 | C38 (PASS-CYCL-01) | a position that allows vehicles to pass | it is safe |
| PASS-BEING-10 | C23 (PASS-BEING-01) | it is possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| MOTORCYCLIST | MOTORCYCLIST |
| LARGE VEHICLE | LARGE VEHICLE |
| PASSING LANE | PASSING LANE |
| BICYCLE LANE | (no gold equivalent) |
| TURNOUT AREA | TURNOUT |
| SINGLE SOLID YELLOW LINE | (no gold equivalent) |
| DOUBLE SOLID YELLOW LINES | (no gold equivalent) |
| BROKEN YELLOW LINE | (no gold equivalent) |
