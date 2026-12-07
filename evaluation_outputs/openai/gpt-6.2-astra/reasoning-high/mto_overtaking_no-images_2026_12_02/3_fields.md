# Field agreement: mto_overtaking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/mto_overtaking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | mto · overtaking · no-images |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 67 of 77 (63 covered, 4 partial), 69 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 84.1% |
| | same polarity (positive vs NOT) | 87.0% |
| | same strength (MUST > SHOULD > MAY) | 97.1% |
| | stronger · weaker · not a valid modal | 0 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 9 · 2 |
| force | exact | 88.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 98.6% |
| | same head term (after vocabulary mapping) | 65.2% |
| | whole actor | 52.2% |
| evidence | block precision · recall · Jaccard | 77.4% · 90.3% · 72.8% |
| | section precision · recall · Jaccard | 85.4% · 96.3% · 82.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 62.7% · 55.4% |
| penalty | gold penalties kept | 5 of 5 |
| | penalties added (none in gold) | 4 |
| vocabulary | gold terms mapped | 13 of 22 (59.1%) |
| | extracted terms with no gold equivalent | 1 of 14 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (11)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-03 | covered | C1 (PASS-GEN-01) | MUST | MUST NOT | same |
| PASS-PROC-03 | covered | C3 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C8 (PASS-PROC-06) | MUST NOT | MUST | same |
| PASS-SIGN-03 | partial (strength) | C25 (PASS-LANE-04) | MUST | MAY | weaker |
| PASS-SIGN-04 | partial (strength) | C26 (PASS-LANE-05) | MUST | MAY | weaker |
| PASS-USER-03 | covered | C37 (PASS-USER-05) | MUST | MUST NOT | same |
| PASS-USER-05 | covered | C43 (PASS-USER-11) | MUST NOT | MUST | same |
| PASS-USER-06 | covered | C43 (PASS-USER-11) | MUST NOT | MUST | same |
| PASS-USER-07 | covered | C38 (PASS-USER-06) | MUST NOT | MUST | same |
| PASS-USER-10 | covered | C41 (PASS-USER-09) | MUST NOT | MUST | same |
| PASS-USER-11 | covered | C42 (PASS-USER-10) | MUST NOT | MUST | same |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-PROC-01 | C3 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-03 | C3 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-04 | C8 (PASS-PROC-06) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-05 | C8 (PASS-PROC-06) | INSTRUCTION | REQUIREMENT |
| PASS-SIGN-03 | C25 (PASS-LANE-04) | REQUIREMENT | PERMISSION |
| PASS-SIGN-04 | C26 (PASS-LANE-05) | REQUIREMENT | PERMISSION |
| PASS-USER-16 | C47 (PASS-USER-15) | REQUIREMENT | INSTRUCTION |
| PASS-USER-25 | C51 (PASS-BUS-03) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (24)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-GEN-02 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C16 (PASS-LOC-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C17 (PASS-LOC-07) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-06 | C29 (PASS-SIDE-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-07 | C28 (PASS-SIDE-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-08 | C15 (PASS-LOC-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-01 | C20 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C21 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-01 | C30 (PASS-SIDE-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-02 | C31 (PASS-SIDE-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-03 | C32 (PASS-SIDE-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-02 | C37 (PASS-USER-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-03 | C37 (PASS-USER-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-04 | C46 (PASS-USER-14) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-11 | C42 (PASS-USER-10) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C44 (PASS-USER-12) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-14 | C48 (PASS-USER-16) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-17 | C33 (PASS-USER-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-21 | C63 (PASS-WORK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-22 | C63 (PASS-WORK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-BEING-07 | C34 (PASS-USER-02) | CYCLIST or rider of a moped | DRIVER of a bicycle or moped | no (CYCLIST vs DRIVER) |
| PASS-TOW-01 | C70 (PASS-TOW-01) | DRIVER towing a trailer | PASSER | yes (DRIVER) |
| PASS-TOW-02 | C71 (PASS-TOW-02) | DRIVER towing a trailer | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (19)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | sure | enough space and time; without danger to anyone |
| PASS-GEN-02 | C1 (PASS-GEN-01) | in doubt; safely | enough space and time; without danger to anyone |
| PASS-GEN-03 | C1 (PASS-GEN-01) | safely | enough space and time; without danger to anyone |
| PASS-GEN-04 | C22 (PASS-LANE-01) | preparing to turn left | (none) |
| PASS-GEN-05 | C27 (PASS-LANE-06) | not stay in that lane after passing | when possible |
| PASS-NIGHT-03 | C60 (PASS-NIGHT-02) | approaching the vehicle to be passed from behind | (none) |
| PASS-SIDE-02 | C31 (PASS-SIDE-04) | slower vehicle; move to the right | suddenly |
| PASS-SIDE-04 | C19 (PASS-LOC-09) | slow down | (none) |
| PASS-USER-02 | C37 (PASS-USER-05) | unnecessarily | feels it is necessary; quickly and lightly; some distance away |
| PASS-USER-06 | C43 (PASS-USER-11) | moved right | the way is clear |
| PASS-USER-15 | C45 (PASS-USER-13) | watch carefully | (none) |
| PASS-USER-17 | C33 (PASS-USER-01) | be prepared for pedestrians to make sudden or unexpected moves | reasonable speed |
| PASS-USER-20 | C66 (PASS-WORK-04) | it is not safe to do so | safe to move over; well in advance; cautiously |
| PASS-USER-21 | C63 (PASS-WORK-01) | slow down | with caution; safe to do so |
| PASS-USER-25 | C50 (PASS-BUS-02), C51 (PASS-BUS-03) | a safe distance | (none) |
| PASS-WX-02 | C67 (PASS-WX-01) | moving slowly | (none) |
| PASS-BEING-01 | C53 (PASS-BEING-02) | move to the right; wants to pass; in safety | safely |
| PASS-BEING-05 | C54 (PASS-BEING-03) | be prepared to slow down | closer to the right side |
| PASS-BEING-06 | C24 (PASS-LANE-03) | a truck wants to pass | high-speed road; as soon as possible |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| LANE CHANGE | (no gold equivalent) |
| BLIND SPOT | BLIND SPOT |
| CYCLIST | CYCLIST |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| SOLID LINE | SOLID LINE |
| BROKEN LINE | BROKEN LINE |
| FREEWAY | FREEWAY |
| SCHOOL BUS | SCHOOL BUS |
| MEDIAN STRIP | MEDIAN STRIP |
