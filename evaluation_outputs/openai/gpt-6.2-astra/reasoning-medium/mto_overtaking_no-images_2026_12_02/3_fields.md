# Field agreement: mto_overtaking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/mto_overtaking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | mto · overtaking · no-images |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 69 of 77 (65 covered, 4 partial), 71 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 81.7% |
| | same polarity (positive vs NOT) | 85.9% |
| | same strength (MUST > SHOULD > MAY) | 95.8% |
| | stronger · weaker · not a valid modal | 1 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 11 · 2 |
| force | exact | 87.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 98.6% |
| | same head term (after vocabulary mapping) | 46.5% |
| | whole actor | 35.2% |
| evidence | block precision · recall · Jaccard | 74.6% · 90.7% · 70.7% |
| | section precision · recall · Jaccard | 81.1% · 95.7% · 79.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 58.5% · 57.3% |
| penalty | gold penalties kept | 5 of 5 |
| | penalties added (none in gold) | 7 |
| vocabulary | gold terms mapped | 9 of 22 (40.9%) |
| | extracted terms with no gold equivalent | 0 of 9 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (13)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-03 | covered | C1 (PASS-GEN-01) | MUST | MUST NOT | same |
| PASS-GEN-06 | covered | C2 (PASS-GEN-02) | SHOULD | SHOULD NOT | same |
| PASS-PROC-03 | covered | C9 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C13 (PASS-PROC-05) | MUST NOT | MUST | same |
| PASS-PROC-06 | covered | C13 (PASS-PROC-05) | MUST NOT | MUST | same |
| PASS-SIGN-03 | partial (strength) | C5 (PASS-LANE-02) | MUST | MAY | weaker |
| PASS-SIGN-04 | partial (strength) | C6 (PASS-LANE-03) | MUST | MAY | weaker |
| PASS-USER-05 | covered | C41 (PASS-USER-12) | MUST NOT | MUST | same |
| PASS-USER-06 | covered | C41 (PASS-USER-12) | MUST NOT | MUST | same |
| PASS-USER-07 | covered | C34 (PASS-USER-05) | MUST NOT | MUST | same |
| PASS-USER-10 | covered | C37 (PASS-USER-08) | MUST NOT | MUST | same |
| PASS-USER-11 | covered | C38 (PASS-USER-09) | MUST NOT | MUST | same |
| PASS-USER-24 | covered | C31 (PASS-USER-02) | SHOULD | MUST | stronger |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-05 | C8 (PASS-LANE-05) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C9 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-03 | C9 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-NIGHT-01 | C60 (PASS-DARK-01) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-03 | C5 (PASS-LANE-02) | REQUIREMENT | PERMISSION |
| PASS-SIGN-04 | C6 (PASS-LANE-03) | REQUIREMENT | PERMISSION |
| PASS-USER-16 | C45 (PASS-USER-16) | REQUIREMENT | INSTRUCTION |
| PASS-USER-19 | C48 (PASS-USER-19) | INSTRUCTION | REQUIREMENT |
| PASS-USER-24 | C31 (PASS-USER-02) | ADVICE | INSTRUCTION |

## Actor differences (head term) (38)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-GEN-02 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-NIGHT-01 | C60 (PASS-DARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-01 | C17 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C21 (PASS-LOC-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C22 (PASS-LOC-07) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-04 | C16 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-05 | C18 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-06 | C27 (PASS-SIDE-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-07 | C26 (PASS-SIDE-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-08 | C20 (PASS-LOC-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-01 | C24 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C25 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-01 | C28 (PASS-SIDE-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-02 | C29 (PASS-SIDE-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-03 | C44 (PASS-USER-15) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-01 | C30 (PASS-USER-01) | DRIVER | PASSER of a cyclist | yes (DRIVER) |
| PASS-USER-02 | C32 (PASS-USER-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-03 | C33 (PASS-USER-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-04 | C31 (PASS-USER-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-10 | C37 (PASS-USER-08) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-11 | C38 (PASS-USER-09) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C42 (PASS-USER-13) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-14 | C42 (PASS-USER-13) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-15 | C43 (PASS-USER-14) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-17 | C46 (PASS-USER-17) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-18 | C48 (PASS-USER-19) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-19 | C48 (PASS-USER-19) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-20 | C50 (PASS-USER-21) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-21 | C47 (PASS-USER-18) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-22 | C47 (PASS-USER-18) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-24 | C31 (PASS-USER-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-WX-01 | C62 (PASS-WX-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-WX-02 | C62 (PASS-WX-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-WX-03 | C64 (PASS-WX-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-BEING-07 | C51 (PASS-BEING-01) | CYCLIST or rider of a moped | DRIVER of a bicycle or moped | no (CYCLIST vs DRIVER) |
| PASS-TOW-01 | C65 (PASS-TOW-01) | DRIVER towing a trailer | PASSER | yes (DRIVER) |
| PASS-TOW-02 | C66 (PASS-TOW-02) | DRIVER towing a trailer | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (23)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | sure | enough space and time; without danger |
| PASS-GEN-02 | C1 (PASS-GEN-01) | in doubt; safely | enough space and time; without danger |
| PASS-GEN-03 | C1 (PASS-GEN-01) | safely | enough space and time; without danger |
| PASS-GEN-04 | C4 (PASS-LANE-01) | preparing to turn left | (none) |
| PASS-GEN-05 | C7 (PASS-LANE-04), C8 (PASS-LANE-05) | not stay in that lane after passing | when possible; large truck |
| PASS-GEN-06 | C2 (PASS-GEN-02) | a few seconds | unnecessary; heavy traffic; bad weather |
| PASS-PROC-06 | C13 (PASS-PROC-05) | suddenly | (none) |
| PASS-NIGHT-03 | C60 (PASS-DARK-01) | approaching the vehicle to be passed from behind | (none) |
| PASS-LOC-03 | C22 (PASS-LOC-07) | to pass in safety; approaching the crest of a hill | enough clear distance ahead |
| PASS-SIDE-02 | C29 (PASS-SIDE-04) | slower vehicle; move to the right | suddenly |
| PASS-USER-03 | C33 (PASS-USER-04) | the DRIVER feels the horn must be used | necessary; quickly and lightly; some distance away |
| PASS-USER-06 | C41 (PASS-USER-12) | moved right | the way is clear |
| PASS-USER-15 | C43 (PASS-USER-14) | watch carefully | (none) |
| PASS-USER-17 | C46 (PASS-USER-17) | be prepared for pedestrians to make sudden or unexpected moves | reasonable speed |
| PASS-USER-18 | C48 (PASS-USER-19) | reduce speed | with caution; early and gradually |
| PASS-USER-20 | C50 (PASS-USER-21) | it is not safe to do so | safe to move over; well in advance; safely |
| PASS-USER-21 | C47 (PASS-USER-18) | slow down | with caution; if safe to do so |
| PASS-USER-24 | C31 (PASS-USER-02) | it is possible to change lanes | (none) |
| PASS-USER-25 | C40 (PASS-USER-11) | a safe distance | (none) |
| PASS-WX-02 | C62 (PASS-WX-01) | moving slowly | (none) |
| PASS-BEING-01 | C55 (PASS-BEING-05) | move to the right; wants to pass | in safety |
| PASS-BEING-05 | C56 (PASS-BEING-06) | be prepared to slow down | closer to the right side |
| PASS-BEING-06 | C57 (PASS-BEING-07) | a truck wants to pass | as soon as possible |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| BLIND SPOT | BLIND SPOT |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| FREEWAY | FREEWAY |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| MEDIAN | MEDIAN STRIP |
