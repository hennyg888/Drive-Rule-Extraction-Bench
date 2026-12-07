# Field agreement: mto_overtaking_full-corpus_2026_11_14

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/mto_overtaking_full-corpus_2026_11_14.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 69 of 77 (60 covered, 9 partial), 69 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 95.7% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 95.7% |
| | stronger · weaker · not a valid modal | 0 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 3 |
| force | exact | 88.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 94.6% · 82.3% · 77.8% |
| | section precision · recall · Jaccard | 97.1% · 93.9% · 91.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 52.8% · 93.8% |
| penalty | gold penalties kept | 4 of 4 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 19 of 22 (86.4%) |
| | extracted terms with no gold equivalent | 0 of 19 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (3)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-06 | partial (strength) | C12 (PASS-PROC-06) | MUST NOT | SHOULD NOT | weaker |
| PASS-SIGN-04 | partial (strength) | C31 (PASS-SIGN-05) | MUST | SHOULD | weaker |
| PASS-USER-03 | partial (strength) | C38 (PASS-USER-04) | MUST | SHOULD | weaker |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-PROC-06 | C12 (PASS-PROC-06) | INSTRUCTION | ADVICE |
| PASS-LOC-05 | C22 (PASS-LOC-05) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C28 (PASS-SIGN-02) | INSTRUCTION | REQUIREMENT |
| PASS-SIGN-04 | C31 (PASS-SIGN-05) | REQUIREMENT | ADVICE |
| PASS-USER-03 | C38 (PASS-USER-04) | INSTRUCTION | ADVICE |
| PASS-USER-16 | C50 (PASS-USER-16) | REQUIREMENT | INSTRUCTION |
| PASS-USER-19 | C52 (PASS-USER-18) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C59 (PASS-BEING-01) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (24)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-02 | C2 (PASS-GEN-02) | safely | in doubt |
| PASS-GEN-03 | C3 (PASS-GEN-03) | safely | enough space and time |
| PASS-GEN-04 | C4 (PASS-GEN-04) | preparing to turn left | (none) |
| PASS-GEN-05 | C5 (PASS-GEN-05) | not stay in that lane after passing | (none) |
| PASS-NIGHT-03 | C16 (PASS-NIGHT-03) | approaching the vehicle to be passed from behind | (none) |
| PASS-LOC-03 | C20 (PASS-LOC-03) | to pass in safety; approaching the crest of a hill | not enough clear distance ahead |
| PASS-SIDE-02 | C33 (PASS-SIDE-02) | suddenly; slower vehicle; move to the right | (none) |
| PASS-USER-03 | C38 (PASS-USER-04) | quickly and lightly; the DRIVER feels the horn must be used | some distance |
| PASS-USER-06 | C40 (PASS-USER-06) | moved right | (none) |
| PASS-USER-09 | C43 (PASS-USER-09) | limited speed; anticipate | (none) |
| PASS-USER-15 | C49 (PASS-USER-15) | watch carefully | (none) |
| PASS-USER-17 | C51 (PASS-USER-17) | be prepared for pedestrians to make sudden or unexpected moves | reasonable speed |
| PASS-USER-18 | C52 (PASS-USER-18) | reduce speed | proceed with caution; early and gradually |
| PASS-USER-20 | C53 (PASS-USER-19) | it is not safe to do so | well in advance |
| PASS-USER-21 | C54 (PASS-USER-20) | slow down | with caution |
| PASS-USER-24 | C36 (PASS-USER-02) | it is possible to change lanes | (none) |
| PASS-WX-02 | C57 (PASS-WX-02) | moving slowly | (none) |
| PASS-WX-03 | C58 (PASS-WX-03) | moving slowly | (none) |
| PASS-BEING-01 | C59 (PASS-BEING-01) | move to the right; wants to pass; in safety | (none) |
| PASS-BEING-04 | C62 (PASS-BEING-04) | move closer to the right side of the lane | (none) |
| PASS-BEING-05 | C63 (PASS-BEING-05) | be prepared to slow down | (none) |
| PASS-BEING-06 | C64 (PASS-BEING-06) | a truck wants to pass | as soon as possible |
| PASS-TOW-03 | C67 (PASS-TOW-03) | holding up a line of traffic | (none) |
| PASS-TOW-04 | C68 (PASS-TOW-04) | carefully | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| CROSSWALK | CROSSWALK |
| SOLID LINE | SOLID LINE |
| BROKEN LINE | BROKEN LINE |
| STREETCAR | STREETCAR |
| LARGE VEHICLE | LARGE VEHICLE |
| LONG COMMERCIAL VEHICLE | LONG COMMERCIAL VEHICLE |
| SLOW-MOVING VEHICLE SIGN | SLOW-MOVING VEHICLE SIGN |
| HORSE-DRAWN VEHICLE | HORSE-DRAWN VEHICLE |
| SNOW PLOW | SNOW PLOW |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| PASSING LANE | PASSING LANE |
| FREEWAY | FREEWAY |
| TRUCK PASSING LANE | TRUCK PASSING LANE |
