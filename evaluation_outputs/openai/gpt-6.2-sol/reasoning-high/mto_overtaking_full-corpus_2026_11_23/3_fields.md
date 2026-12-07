# Field agreement: mto_overtaking_full-corpus_2026_11_23

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/mto_overtaking_full-corpus_2026_11_23.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 70 of 77 (66 covered, 4 partial), 74 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 83.8% |
| | same polarity (positive vs NOT) | 85.1% |
| | same strength (MUST > SHOULD > MAY) | 98.7% |
| | stronger · weaker · not a valid modal | 1 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 10 · 2 |
| force | exact | 91.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 98.7% |
| | same head term (after vocabulary mapping) | 79.7% |
| | whole actor | 71.6% |
| evidence | block precision · recall · Jaccard | 72.2% · 90.3% · 67.3% |
| | section precision · recall · Jaccard | 80.9% · 95.4% · 77.7% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 65.1% · 58.3% |
| penalty | gold penalties kept | 5 of 5 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 10 of 22 (45.5%) |
| | extracted terms with no gold equivalent | 2 of 12 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (12)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-03 | covered | C8 (PASS-PROC-03) | MUST | MUST NOT | same |
| PASS-PROC-03 | covered | C9 (PASS-PROC-04) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C13 (PASS-PROC-08) | MUST NOT | MUST | same |
| PASS-PROC-06 | covered | C13 (PASS-PROC-08) | MUST NOT | MUST | same |
| PASS-PROC-06 | covered | C10 (PASS-PROC-05) | MUST NOT | MUST | same |
| PASS-USER-05 | covered | C48 (PASS-USER-11) | MUST NOT | MUST | same |
| PASS-USER-06 | covered | C48 (PASS-USER-11) | MUST NOT | MUST | same |
| PASS-USER-07 | covered | C42 (PASS-USER-05) | MUST NOT | MUST | same |
| PASS-USER-09 | partial (strength) | C55 (PASS-USER-18) | SHOULD | MUST | stronger |
| PASS-USER-10 | partial (condition) | C46 (PASS-USER-09) | MUST NOT | MUST | same |
| PASS-USER-11 | covered | C47 (PASS-USER-10) | MUST NOT | MUST | same |
| PASS-USER-25 | covered | C60 (PASS-BUS-05) | MUST | MUST NOT | same |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-NIGHT-01 | C16 (PASS-PROC-11) | REQUIREMENT | INSTRUCTION |
| PASS-SIGN-02 | C30 (PASS-LOC-13) | INSTRUCTION | REQUIREMENT |
| PASS-SIGN-04 | C4 (PASS-LANE-04) | REQUIREMENT | INSTRUCTION |
| PASS-USER-09 | C55 (PASS-USER-18) | ADVICE | INSTRUCTION |
| PASS-USER-16 | C63 (PASS-CAR-03) | REQUIREMENT | INSTRUCTION |
| PASS-USER-19 | C52 (PASS-USER-15) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (15)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-03 | C8 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C9 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C12 (PASS-PROC-07) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-03 | C9 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-04 | C13 (PASS-PROC-08) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-05 | C13 (PASS-PROC-08) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-06 | C13 (PASS-PROC-08) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-06 | C10 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-07 | C14 (PASS-PROC-09) | PASSER | DRIVER | yes (DRIVER) |
| PASS-NIGHT-03 | C16 (PASS-PROC-11) | PASSER | DRIVER | yes (DRIVER) |
| PASS-NIGHT-04 | C17 (PASS-PROC-12) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C42 (PASS-USER-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C42 (PASS-USER-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-12 | C47 (PASS-USER-10) | PASSER | DRIVER | yes (DRIVER) |
| PASS-BEING-07 | C38 (PASS-USER-01) | CYCLIST or rider of a moped | DRIVER of a bicycle or moped | no (CYCLIST vs DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (20)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C8 (PASS-PROC-03) | sure | enough space and time; without danger to anyone |
| PASS-GEN-02 | C8 (PASS-PROC-03) | in doubt; safely | enough space and time; without danger to anyone |
| PASS-GEN-03 | C8 (PASS-PROC-03) | safely | enough space and time; without danger to anyone |
| PASS-GEN-04 | C1 (PASS-LANE-01) | preparing to turn left | (none) |
| PASS-GEN-05 | C5 (PASS-LANE-05) | not stay in that lane after passing | when possible |
| PASS-PROC-06 | C13 (PASS-PROC-08), C10 (PASS-PROC-05) | suddenly | without cutting it off; gradually; gently increasing it; cutting in front |
| PASS-NIGHT-03 | C16 (PASS-PROC-11) | approaching the vehicle to be passed from behind | (none) |
| PASS-LOC-03 | C23 (PASS-LOC-06) | approaching the crest of a hill | not enough clear distance ahead to pass safely |
| PASS-SIDE-02 | C37 (PASS-SIDE-04) | slower vehicle; move to the right | suddenly |
| PASS-SIDE-04 | C31 (PASS-LOC-14) | slow down | (none) |
| PASS-USER-03 | C41 (PASS-USER-04) | the DRIVER feels the horn must be used | necessary; quickly and lightly; some distance |
| PASS-USER-06 | C48 (PASS-USER-11) | moved right | the way is clear |
| PASS-USER-09 | C55 (PASS-USER-18) | anticipate | extended length and limited speed |
| PASS-USER-15 | C15 (PASS-PROC-10) | watch carefully | (none) |
| PASS-USER-17 | C61 (PASS-CAR-01) | be prepared for pedestrians to make sudden or unexpected moves | reasonable speed |
| PASS-USER-21 | C51 (PASS-USER-14) | slow down | with caution; if safe |
| PASS-WX-02 | C25 (PASS-LOC-08) | moving slowly | (none) |
| PASS-BEING-01 | C65 (PASS-BEING-02) | move to the right; wants to pass | in safety |
| PASS-BEING-05 | C66 (PASS-BEING-03) | be prepared to slow down | closer to the right edge; if needed to prevent a collision |
| PASS-BEING-06 | C2 (PASS-LANE-02) | a truck wants to pass | as soon as possible |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| FREEWAY | FREEWAY |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| MEDIAN | MEDIAN STRIP |
| SCHOOL BUS | SCHOOL BUS |
| BUS BAY | (no gold equivalent) |
| SLOW-MOVING VEHICLE SIGN | SLOW-MOVING VEHICLE SIGN |
| LONG COMMERCIAL VEHICLE | LONG COMMERCIAL VEHICLE |
| WHITEOUT | (no gold equivalent) |
