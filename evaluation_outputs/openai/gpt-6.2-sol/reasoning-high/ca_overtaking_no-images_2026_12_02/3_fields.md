# Field agreement: ca_overtaking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/ca_overtaking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | ca · overtaking · no-images |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 49 of 52 (43 covered, 6 partial), 55 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 89.1% |
| | same polarity (positive vs NOT) | 90.9% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 2 |
| force | exact | 94.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 52.7% |
| | whole actor | 52.7% |
| evidence | block precision · recall · Jaccard | 90.5% · 87.6% · 80.3% |
| | section precision · recall · Jaccard | 95.9% · 96.6% · 94.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 80.7% · 66.4% |
| penalty | gold penalties kept | 2 of 2 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 10 of 16 (62.5%) |
| | extracted terms with no gold equivalent | 2 of 12 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-02 | covered | C9 (PASS-PROC-03) | SHOULD NOT | SHOULD | same |
| PASS-MARK-02 | partial (condition) | C2 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-USER-03 | covered | C34 (PASS-TRUCK-04) | MUST | MUST NOT | same |
| PASS-USER-04 | partial (strength) | C38 (PASS-TRANS-02) | MAY ONLY | MAY | same |
| PASS-USER-08 | covered | C51 (PASS-BIKE-05) | MUST | MUST NOT | same |
| PASS-USER-19 | covered | C51 (PASS-BIKE-05) | MUST | MUST NOT | same |

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-USER-08 | C51 (PASS-BIKE-05) | REQUIREMENT | INSTRUCTION |
| PASS-USER-16 | C44 (PASS-EMERG-02) | REQUIREMENT | INSTRUCTION |
| PASS-BEING-09 | C45 (PASS-EMERG-03) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (26)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C8 (PASS-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-02 | C9 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-03 | C10 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-04 | C11 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-05 | C7 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-03 | C4 (PASS-MARK-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-01 | C13 (PASS-LOC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C14 (PASS-LOC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-03 | C15 (PASS-LOC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C12 (PASS-PROC-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C22 (PASS-SIDE-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C20 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-02 | C21 (PASS-SIDE-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-02 | C35 (PASS-TRUCK-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-03 | C34 (PASS-TRUCK-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-03 | C36 (PASS-TRUCK-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-05 | C39 (PASS-TRANS-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C50 (PASS-BIKE-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C51 (PASS-BIKE-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C47 (PASS-BIKE-01) | PASSER | DRIVER of a car | yes (DRIVER) |
| PASS-USER-09 | C52 (PASS-BIKE-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-12 | C55 (PASS-BIKE-09) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-19 | C50 (PASS-BIKE-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-19 | C51 (PASS-BIKE-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-21 | C31 (PASS-TRUCK-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-21 | C33 (PASS-TRUCK-03) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C8 (PASS-PROC-02) | approaching | enough space to pass |
| PASS-LOC-01 | C13 (PASS-LOC-01) | approaching a hill or curve | (none) |
| PASS-USER-10 | C53 (PASS-BIKE-07) | approaching | be careful |
| PASS-USER-11 | C54 (PASS-BIKE-08) | plenty of space | slow down; steady flow of oncoming vehicles |
| PASS-USER-16 | C44 (PASS-EMERG-02), C46 (PASS-EMERG-04) | approaching | move over; slow down; move over; slow down |
| PASS-USER-18 | C37 (PASS-TRANS-01) | approaching | (none) |
| PASS-BEING-02 | C23 (PASS-BEING-01) | cars are behind the DRIVER; slower than the cars behind | need to pass |
| PASS-BEING-04 | C27 (PASS-BEING-05) | move to the right | close behind you; wishes to drive faster |
| PASS-BEING-08 | C43 (PASS-EMERG-01) | approaches | needs to pass |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| MOTORCYCLIST | MOTORCYCLIST |
| PASSING LANE | PASSING LANE |
| DOUBLE YELLOW BARRIER | (no gold equivalent) |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| TURNOUT | TURNOUT |
| BLIND SPOTS | (no gold equivalent) |
| ROUNDABOUT | ROUNDABOUT |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| TRAFFIC BREAK | TRAFFIC BREAK |
