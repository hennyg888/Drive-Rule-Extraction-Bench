# Field agreement: mto_overtaking_full-corpus_2026_11_23

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/mto_overtaking_full-corpus_2026_11_23.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 72 of 77 (69 covered, 3 partial), 75 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 84.0% |
| | same polarity (positive vs NOT) | 86.7% |
| | same strength (MUST > SHOULD > MAY) | 97.3% |
| | stronger · weaker · not a valid modal | 2 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 9 · 3 |
| force | exact | 92.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 98.7% |
| | same head term (after vocabulary mapping) | 44.0% |
| | whole actor | 33.3% |
| evidence | block precision · recall · Jaccard | 73.5% · 91.8% · 69.2% |
| | section precision · recall · Jaccard | 82.1% · 95.9% · 79.1% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 58.7% · 60.1% |
| penalty | gold penalties kept | 5 of 5 |
| | penalties added (none in gold) | 6 |
| vocabulary | gold terms mapped | 16 of 22 (72.7%) |
| | extracted terms with no gold equivalent | 1 of 17 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (12)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-03 | covered | C2 (PASS-GEN-02) | MUST | MUST NOT | same |
| PASS-GEN-06 | partial (action) | C3 (PASS-GEN-03) | SHOULD | SHOULD NOT | same |
| PASS-PROC-03 | covered | C4 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C10 (PASS-PROC-07) | MUST NOT | MUST | same |
| PASS-USER-05 | covered | C41 (PASS-BIKE-06) | MUST NOT | MUST | same |
| PASS-USER-06 | covered | C41 (PASS-BIKE-06) | MUST NOT | MUST | same |
| PASS-USER-07 | covered | C42 (PASS-USER-01) | MUST NOT | MUST | same |
| PASS-USER-09 | partial (strength) | C48 (PASS-USER-07) | SHOULD | MUST | stronger |
| PASS-USER-10 | covered | C45 (PASS-USER-04) | MUST NOT | MUST | same |
| PASS-USER-11 | covered | C46 (PASS-USER-05) | MUST NOT | MUST | same |
| PASS-USER-24 | partial (strength) | C38 (PASS-BIKE-03) | SHOULD | MUST | stronger |
| PASS-USER-25 | covered | C53 (PASS-BUS-05) | MUST | MUST NOT | same |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-PROC-01 | C4 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-03 | C4 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-USER-09 | C48 (PASS-USER-07) | ADVICE | INSTRUCTION |
| PASS-USER-16 | C55 (PASS-BUS-07) | REQUIREMENT | INSTRUCTION |
| PASS-USER-24 | C38 (PASS-BIKE-03) | ADVICE | INSTRUCTION |
| PASS-USER-25 | C53 (PASS-BUS-05) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (42)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-GEN-02 | C2 (PASS-GEN-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-01 | C23 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C26 (PASS-LOC-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C27 (PASS-LOC-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-04 | C22 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-05 | C24 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-06 | C33 (PASS-SIDE-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-07 | C32 (PASS-SIDE-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-08 | C25 (PASS-LOC-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-01 | C30 (PASS-LOC-09) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C31 (PASS-LOC-10) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIGN-01 | C28 (PASS-LOC-07) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIGN-02 | C74 (PASS-WORK-07) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-01 | C34 (PASS-SIDE-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-02 | C35 (PASS-SIDE-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-03 | C54 (PASS-BUS-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-02 | C39 (PASS-BIKE-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-03 | C40 (PASS-BIKE-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-04 | C38 (PASS-BIKE-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-05 | C41 (PASS-BIKE-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-06 | C41 (PASS-BIKE-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-09 | C48 (PASS-USER-07) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-10 | C45 (PASS-USER-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-11 | C46 (PASS-USER-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C75 (PASS-WX-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-14 | C79 (PASS-WX-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-15 | C47 (PASS-USER-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-16 | C55 (PASS-BUS-07) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-17 | C49 (PASS-BUS-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-18 | C70 (PASS-WORK-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-19 | C71 (PASS-WORK-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-20 | C73 (PASS-WORK-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-21 | C69 (PASS-WORK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-22 | C69 (PASS-WORK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-24 | C38 (PASS-BIKE-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-WX-01 | C76 (PASS-WX-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-WX-02 | C76 (PASS-WX-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-WX-03 | C78 (PASS-WX-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-BEING-07 | C36 (PASS-BIKE-01) | CYCLIST or rider of a moped | DRIVER of a bicycle or moped | no (CYCLIST vs DRIVER) |
| PASS-TOW-01 | C81 (PASS-TOW-02) | DRIVER towing a trailer | PASSER | yes (DRIVER) |
| PASS-TOW-02 | C81 (PASS-TOW-02) | DRIVER towing a trailer | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (23)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | sure | enough space and time; without danger |
| PASS-GEN-02 | C2 (PASS-GEN-02) | in doubt; safely | enough space and time; without danger |
| PASS-GEN-03 | C2 (PASS-GEN-02) | safely | enough space and time; without danger |
| PASS-GEN-04 | C15 (PASS-LANE-01) | preparing to turn left | (none) |
| PASS-GEN-05 | C20 (PASS-LANE-06) | not stay in that lane after passing | when possible |
| PASS-GEN-06 | C3 (PASS-GEN-03) | a few seconds | unnecessary |
| PASS-PROC-01 | C4 (PASS-PROC-01), C5 (PASS-PROC-02) | the way is clear | well before; safe gap |
| PASS-PROC-06 | C7 (PASS-PROC-04) | suddenly | cut in front |
| PASS-NIGHT-03 | C67 (PASS-LIGHT-02) | approaching the vehicle to be passed from behind | necessary; the way is clear |
| PASS-SIDE-02 | C35 (PASS-SIDE-04) | slower vehicle; move to the right | suddenly |
| PASS-USER-03 | C40 (PASS-BIKE-05) | the DRIVER feels the horn must be used | necessary; quickly and lightly; some distance away |
| PASS-USER-06 | C41 (PASS-BIKE-06) | moved right | the way is clear |
| PASS-USER-07 | C42 (PASS-USER-01) | closely | more room; space it needs to stop safely |
| PASS-USER-09 | C48 (PASS-USER-07) | anticipate | limited speed |
| PASS-USER-15 | C47 (PASS-USER-06) | watch carefully | (none) |
| PASS-USER-17 | C49 (PASS-BUS-01) | be prepared for pedestrians to make sudden or unexpected moves | reasonable speed |
| PASS-USER-21 | C69 (PASS-WORK-02) | slow down | with caution; if safe to do so |
| PASS-USER-24 | C38 (PASS-BIKE-03) | it is possible to change lanes | (none) |
| PASS-WX-02 | C76 (PASS-WX-02) | moving slowly | (none) |
| PASS-BEING-01 | C58 (PASS-BEING-03) | move to the right; wants to pass | in safety |
| PASS-BEING-05 | C59 (PASS-BEING-04) | be prepared to slow down | closer to the right side |
| PASS-BEING-06 | C17 (PASS-LANE-03) | a truck wants to pass | as soon as possible |
| PASS-TOW-02 | C81 (PASS-TOW-02) | too soon | enough time and room; more room |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| CYCLIST | CYCLIST |
| BLIND SPOT | BLIND SPOT |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| FREEWAY | FREEWAY |
| SCHOOL BUS | SCHOOL BUS |
| MEDIAN STRIP | MEDIAN STRIP |
| STREETCAR SAFETY ZONE | (no gold equivalent) |
| SLOW-MOVING VEHICLE SIGN | SLOW-MOVING VEHICLE SIGN |
| LONG COMMERCIAL VEHICLE | LONG COMMERCIAL VEHICLE |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
| SOLID LINE | SOLID LINE |
| BROKEN LINE | BROKEN LINE |
