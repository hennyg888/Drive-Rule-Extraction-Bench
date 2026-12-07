# Field agreement: ca_overtaking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/ca_overtaking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | ca · overtaking · no-images |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 46 of 52 (42 covered, 4 partial), 50 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 92.0% |
| | same polarity (positive vs NOT) | 92.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 1 |
| force | exact | 98.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 50.0% |
| | whole actor | 50.0% |
| evidence | block precision · recall · Jaccard | 88.6% · 85.3% · 77.3% |
| | section precision · recall · Jaccard | 96.4% · 96.4% · 92.8% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 78.7% · 68.9% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 9 of 16 (56.2%) |
| | extracted terms with no gold equivalent | 2 of 11 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-MARK-02 | partial (condition) | C7 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-USER-03 | covered | C27 (PASS-USER-06) | MUST | MUST NOT | same |
| PASS-USER-08 | covered | C35 (PASS-USER-14) | MUST | MUST NOT | same |
| PASS-USER-19 | covered | C35 (PASS-USER-14) | MUST | MUST NOT | same |

## Force differences (1)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-USER-19 | C35 (PASS-USER-14) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (25)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-02 | C3 (PASS-GEN-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-03 | C4 (PASS-GEN-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-04 | C5 (PASS-GEN-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-GEN-05 | C12 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-MARK-03 | C9 (PASS-MARK-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-01 | C14 (PASS-LOC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-02 | C15 (PASS-LOC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-03 | C16 (PASS-LOC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C13 (PASS-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C17 (PASS-LOC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-01 | C20 (PASS-SIDE-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-SIDE-02 | C21 (PASS-SIDE-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-02 | C26 (PASS-USER-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-03 | C27 (PASS-USER-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-03 | C28 (PASS-USER-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-05 | C31 (PASS-USER-10) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C34 (PASS-USER-13) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C35 (PASS-USER-14) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-09 | C36 (PASS-USER-15) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-12 | C41 (PASS-USER-20) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-19 | C34 (PASS-USER-13) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-19 | C35 (PASS-USER-14) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-21 | C23 (PASS-USER-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-21 | C25 (PASS-USER-04) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | approaching | enough space |
| PASS-LOC-01 | C14 (PASS-LOC-01) | approaching a hill or curve | unable to see whether other traffic is approaching |
| PASS-LOC-03 | C16 (PASS-LOC-03) | at crossroads or driveways | (none) |
| PASS-USER-10 | C37 (PASS-USER-16) | approaching | be careful |
| PASS-USER-11 | C40 (PASS-USER-19) | plenty of space | slow down |
| PASS-USER-18 | C29 (PASS-USER-08) | approaching | (none) |
| PASS-BEING-02 | C43 (PASS-BEING-01) | cars are behind the DRIVER; slower than the cars behind | vehicles behind need to pass |
| PASS-BEING-04 | C48 (PASS-BEING-06) | move to the right | close behind; wishes to drive faster |
| PASS-BEING-05 | C50 (PASS-BEING-08) | a tailgater is behind the DRIVER | following too closely; more space ahead; when safe |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| PASS | PASS |
| PASSING LANE | PASSING LANE |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| DOUBLE-YELLOW BARRIER | (no gold equivalent) |
| BLIND SPOT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| ROUNDABOUT | ROUNDABOUT |
| SAFETY ZONE | SAFETY ZONE |
| TRAFFIC BREAK | TRAFFIC BREAK |
