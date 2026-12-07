# Field agreement: ca_overtaking_full-corpus_2026_11_18

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/ca_overtaking_full-corpus_2026_11_18.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | ca · overtaking · full-corpus |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 43 of 52 (36 covered, 7 partial), 44 gold–extracted pairs |
| Checked | 2026-12-07T14:51:53 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 90.9% |
| | same polarity (positive vs NOT) | 95.5% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 2 |
| force | exact | 97.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 95.5% |
| evidence | block precision · recall · Jaccard | 93.9% · 83.6% · 78.3% |
| | section precision · recall · Jaccard | 97.3% · 95.0% · 92.2% |
| | cited ids not in the corpus | 2 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 63.1% · 91.3% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 14 of 16 (87.5%) |
| | extracted terms with no gold equivalent | 0 of 14 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-02 | covered | C2 (PASS-GEN-02) | SHOULD NOT | SHOULD | same |
| PASS-MARK-02 | covered | C7 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-MARK-03 | partial (strength) | C8 (PASS-MARK-03) | MAY | MAY ONLY | same |
| PASS-USER-04 | partial (strength) | C21 (PASS-USER-04) | MAY ONLY | MAY | same |

## Force differences (1)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-USER-19 | C25 (PASS-USER-08) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (15)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | approaching | enough space |
| PASS-LOC-01 | C9 (PASS-LOC-01) | approaching a hill or curve | (none) |
| PASS-LOC-03 | C11 (PASS-LOC-03) | at crossroads or driveways | (none) |
| PASS-USER-05 | C22 (PASS-USER-05) | so close to the right side | (none) |
| PASS-USER-10 | C27 (PASS-USER-10) | approaching | be careful |
| PASS-USER-11 | C28 (PASS-USER-11) | slow down; plenty of space | (none) |
| PASS-USER-12 | C29 (PASS-USER-12) | steady flow of oncoming vehicles | as much of the left lane as the PASSER safely can |
| PASS-USER-13 | C30 (PASS-USER-13) | not able to be passed | safe distance |
| PASS-USER-15 | C32 (PASS-USER-15) | slow down | carefully |
| PASS-USER-16 | C33 (PASS-USER-16) | approaching | move over; slow down |
| PASS-BEING-02 | C37 (PASS-BEING-02) | cars are behind the DRIVER; slower than the cars behind | (none) |
| PASS-BEING-04 | C39 (PASS-BEING-04) | wishes to drive faster; move to the right | close behind |
| PASS-BEING-05 | C40 (PASS-BEING-05) | a tailgater is behind the DRIVER | more space; when safe to do so |
| PASS-BEING-07 | C42 (PASS-BEING-07) | a position that allows vehicles to pass | it is safe |
| PASS-BEING-10 | C36 (PASS-BEING-01) | it is possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| DRIVER | DRIVER |
| BICYCLIST | BICYCLIST |
| MOTORCYCLIST | MOTORCYCLIST |
| PASSING LANE | PASSING LANE |
| TURNOUT | TURNOUT |
| CROSSWALK | CROSSWALK |
| INTERSECTION | INTERSECTION |
| ROUNDABOUT | ROUNDABOUT |
| SAFETY ZONE | SAFETY ZONE |
| LARGE VEHICLE | LARGE VEHICLE |
| LIGHT RAIL VEHICLE | LIGHT RAIL VEHICLE |
| TRAFFIC BREAK | TRAFFIC BREAK |
