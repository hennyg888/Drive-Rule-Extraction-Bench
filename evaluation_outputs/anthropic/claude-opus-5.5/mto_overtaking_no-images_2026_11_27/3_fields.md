# Field agreement: mto_overtaking_no-images_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/mto_overtaking_no-images_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | mto · overtaking · no-images |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 67 of 77 (62 covered, 5 partial), 67 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 85.1% |
| | same polarity (positive vs NOT) | 88.1% |
| | same strength (MUST > SHOULD > MAY) | 97.0% |
| | stronger · weaker · not a valid modal | 0 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 7 · 3 |
| force | exact | 92.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 86.6% |
| | whole actor | 79.1% |
| evidence | block precision · recall · Jaccard | 87.7% · 83.6% · 74.9% |
| | section precision · recall · Jaccard | 93.0% · 96.2% · 89.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 44.4% · 78.6% |
| penalty | gold penalties kept | 4 of 4 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 16 of 22 (72.7%) |
| | extracted terms with no gold equivalent | 1 of 17 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (10)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-03 | covered | C1 (PASS-GEN-01) | MUST | MUST NOT | same |
| PASS-GEN-05 | partial (action) | C43 (PASS-LANE-02) | MUST | MUST NOT | same |
| PASS-PROC-03 | covered | C5 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C7 (PASS-PROC-03) | MUST NOT | MUST | same |
| PASS-SIGN-03 | partial (strength) | C44 (PASS-LANE-03) | MUST | SHOULD | weaker |
| PASS-SIGN-04 | partial (strength) | C45 (PASS-LANE-04) | MUST | SHOULD | weaker |
| PASS-USER-05 | covered | C27 (PASS-USER-06) | MUST NOT | MUST | same |
| PASS-USER-06 | covered | C27 (PASS-USER-06) | MUST NOT | MUST | same |
| PASS-USER-10 | covered | C30 (PASS-USER-09) | MUST NOT | MUST | same |
| PASS-TOW-04 | covered | C60 (PASS-TOW-04) | MUST | MUST NOT | same |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-LOC-05 | C14 (PASS-LOC-05) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-03 | C44 (PASS-LANE-03) | REQUIREMENT | ADVICE |
| PASS-SIGN-04 | C45 (PASS-LANE-04) | REQUIREMENT | ADVICE |
| PASS-USER-16 | C36 (PASS-USER-15) | REQUIREMENT | INSTRUCTION |
| PASS-USER-19 | C40 (PASS-USER-19) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (9)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-GEN-02 | C2 (PASS-GEN-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-NIGHT-02 | C51 (PASS-NIGHT-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-01 | C10 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C11 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C12 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C17 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-TOW-01 | C57 (PASS-TOW-01) | DRIVER towing a trailer | PASSER towing a trailer | yes (DRIVER) |
| PASS-TOW-02 | C58 (PASS-TOW-02) | DRIVER towing a trailer | PASSER towing a trailer | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (28)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | sure | enough space and time; without danger |
| PASS-GEN-02 | C2 (PASS-GEN-02) | safely | in doubt |
| PASS-GEN-03 | C1 (PASS-GEN-01) | safely | enough space and time; without danger |
| PASS-GEN-04 | C42 (PASS-LANE-01) | preparing to turn left | (none) |
| PASS-GEN-05 | C43 (PASS-LANE-02) | not stay in that lane after passing | (none) |
| PASS-PROC-06 | C8 (PASS-PROC-04) | suddenly | (none) |
| PASS-NIGHT-03 | C52 (PASS-NIGHT-02) | approaching the vehicle to be passed from behind | (none) |
| PASS-LOC-03 | C12 (PASS-LOC-03) | to pass in safety; approaching the crest of a hill | not enough clear distance ahead |
| PASS-SIGN-04 | C45 (PASS-LANE-04) | safely | (none) |
| PASS-SIDE-02 | C21 (PASS-SIDE-04) | suddenly; slower vehicle; move to the right | (none) |
| PASS-SIDE-04 | C15 (PASS-LOC-06) | slow down | (none) |
| PASS-USER-03 | C25 (PASS-USER-04) | quickly and lightly; the DRIVER feels the horn must be used | some distance away |
| PASS-USER-06 | C27 (PASS-USER-06) | moved right | the way is clear |
| PASS-USER-15 | C9 (PASS-PROC-05) | watch carefully | (none) |
| PASS-USER-17 | C37 (PASS-USER-16) | be prepared for pedestrians to make sudden or unexpected moves | reasonable speed |
| PASS-USER-18 | C40 (PASS-USER-19) | reduce speed | with caution |
| PASS-USER-19 | C40 (PASS-USER-19) | early and gradually | with caution |
| PASS-USER-20 | C41 (PASS-USER-20) | it is not safe to do so | well in advance |
| PASS-USER-21 | C38 (PASS-USER-17) | slow down | with caution |
| PASS-USER-22 | C39 (PASS-USER-18) | safe | (none) |
| PASS-WX-02 | C55 (PASS-WX-01) | moving slowly | (none) |
| PASS-WX-03 | C56 (PASS-WX-02) | moving slowly | (none) |
| PASS-BEING-01 | C46 (PASS-BEING-01) | move to the right; wants to pass; in safety | (none) |
| PASS-BEING-04 | C48 (PASS-BEING-03) | move closer to the right side of the lane | (none) |
| PASS-BEING-05 | C49 (PASS-BEING-04) | be prepared to slow down | (none) |
| PASS-BEING-06 | C50 (PASS-BEING-05) | a truck wants to pass | as soon as possible |
| PASS-TOW-03 | C59 (PASS-TOW-03) | holding up a line of traffic | (none) |
| PASS-TOW-04 | C60 (PASS-TOW-04) | carefully | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| SMALL VEHICLE | (no gold equivalent) |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| CROSSWALK | CROSSWALK |
| SOLID LINE | SOLID LINE |
| BROKEN LINE | BROKEN LINE |
| BLIND SPOT | BLIND SPOT |
| LARGE VEHICLE | LARGE VEHICLE |
| SLOW-MOVING VEHICLE SIGN | SLOW-MOVING VEHICLE SIGN |
| SNOW PLOW | SNOW PLOW |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| PASSING LANE | PASSING LANE |
| FREEWAY | FREEWAY |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
