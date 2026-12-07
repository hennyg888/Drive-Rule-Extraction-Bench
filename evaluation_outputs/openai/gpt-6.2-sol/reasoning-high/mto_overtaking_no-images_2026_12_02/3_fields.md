# Field agreement: mto_overtaking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/mto_overtaking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | mto · overtaking · no-images |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 70 of 77 (61 covered, 9 partial), 74 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 85.1% |
| | same polarity (positive vs NOT) | 87.8% |
| | same strength (MUST > SHOULD > MAY) | 97.3% |
| | stronger · weaker · not a valid modal | 1 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 8 · 3 |
| force | exact | 87.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 98.7% |
| | same head term (after vocabulary mapping) | 79.7% |
| | whole actor | 67.6% |
| evidence | block precision · recall · Jaccard | 69.9% · 90.1% · 64.1% |
| | section precision · recall · Jaccard | 78.6% · 96.1% · 75.5% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 72.0% · 54.5% |
| penalty | gold penalties kept | 5 of 5 |
| | penalties added (none in gold) | 5 |
| vocabulary | gold terms mapped | 9 of 22 (40.9%) |
| | extracted terms with no gold equivalent | 2 of 11 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (11)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-03 | covered | C2 (PASS-GEN-02) | MUST | MUST NOT | same |
| PASS-PROC-03 | covered | C3 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C8 (PASS-PROC-06) | MUST NOT | MUST | same |
| PASS-USER-05 | covered | C43 (PASS-USER-14) | MUST NOT | MUST | same |
| PASS-USER-06 | covered | C44 (PASS-USER-15) | MUST NOT | MUST | same |
| PASS-USER-07 | covered | C34 (PASS-USER-05) | MUST NOT | MUST | same |
| PASS-USER-10 | covered | C38 (PASS-USER-09) | MUST NOT | MUST | same |
| PASS-USER-11 | covered | C39 (PASS-USER-10) | MUST NOT | MUST | same |
| PASS-USER-24 | partial (strength) | C47 (PASS-USER-18) | SHOULD | MUST | stronger |
| PASS-USER-25 | partial (condition) | C42 (PASS-USER-13) | MUST | MUST NOT | same |
| PASS-BEING-03 | partial (strength) | C58 (PASS-BEING-08) | MUST NOT | SHOULD NOT | weaker |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-NIGHT-01 | C62 (PASS-WEAT-04) | REQUIREMENT | INSTRUCTION |
| PASS-NIGHT-04 | C59 (PASS-WEAT-01) | INSTRUCTION | REQUIREMENT |
| PASS-SIGN-03 | C22 (PASS-SIDE-01) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-04 | C23 (PASS-SIDE-02) | REQUIREMENT | INSTRUCTION |
| PASS-USER-16 | C49 (PASS-USER-20) | REQUIREMENT | INSTRUCTION |
| PASS-USER-20 | C81 (PASS-RESP-15) | REQUIREMENT | INSTRUCTION |
| PASS-USER-24 | C47 (PASS-USER-18) | ADVICE | INSTRUCTION |
| PASS-USER-25 | C42 (PASS-USER-13) | REQUIREMENT | INSTRUCTION |
| PASS-BEING-03 | C58 (PASS-BEING-08) | REQUIREMENT | ADVICE |

## Actor differences (head term) (15)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-03 | C2 (PASS-GEN-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C3 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C7 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-03 | C3 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-04 | C8 (PASS-PROC-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-05 | C8 (PASS-PROC-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-06 | C6 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-07 | C9 (PASS-PROC-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-NIGHT-03 | C62 (PASS-WEAT-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-NIGHT-04 | C63 (PASS-WEAT-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-NIGHT-04 | C59 (PASS-WEAT-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C34 (PASS-USER-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C34 (PASS-USER-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-12 | C39 (PASS-USER-10) | PASSER | DRIVER | yes (DRIVER) |
| PASS-BEING-07 | C30 (PASS-USER-01) | CYCLIST or rider of a moped | DRIVER of a bicycle or moped | no (CYCLIST vs DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (15)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | sure | enough space and time; without danger to anyone |
| PASS-GEN-02 | C2 (PASS-GEN-02) | in doubt; safely | enough space and time; without danger to anyone |
| PASS-GEN-03 | C2 (PASS-GEN-02) | safely | enough space and time; without danger to anyone |
| PASS-GEN-04 | C1 (PASS-GEN-01) | preparing to turn left | (none) |
| PASS-GEN-05 | C28 (PASS-SIDE-07) | not stay in that lane after passing | when possible |
| PASS-PROC-06 | C6 (PASS-PROC-04) | suddenly | sudden lane change; cuts in front |
| PASS-NIGHT-03 | C62 (PASS-WEAT-04) | approaching the vehicle to be passed from behind | on the approach |
| PASS-SIDE-02 | C27 (PASS-SIDE-06) | slower vehicle; move to the right | suddenly changing lanes |
| PASS-SIDE-04 | C19 (PASS-LOC-09) | slow down | (none) |
| PASS-USER-03 | C33 (PASS-USER-04) | the DRIVER feels the horn must be used | judging that the horn is necessary; quickly and lightly; some distance away |
| PASS-USER-06 | C44 (PASS-USER-15) | moved right | (none) |
| PASS-USER-24 | C47 (PASS-USER-18) | it is possible to change lanes | (none) |
| PASS-USER-25 | C41 (PASS-USER-12), C42 (PASS-USER-13) | a safe distance | (none) |
| PASS-WX-02 | C64 (PASS-WEAT-06) | moving slowly | (none) |
| PASS-BEING-01 | C55 (PASS-BEING-05) | move to the right | about to overtake; pass in safety |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| BLIND SPOT | BLIND SPOT |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
| FREEWAY | FREEWAY |
| BUS BAY | (no gold equivalent) |
| SCHOOL BUS | SCHOOL BUS |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
