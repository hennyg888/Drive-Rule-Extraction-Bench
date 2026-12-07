# Field agreement: mto_overtaking_full-corpus_2026_11_23

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/mto_overtaking_full-corpus_2026_11_23.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 69 of 77 (64 covered, 5 partial), 72 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 86.1% |
| | same polarity (positive vs NOT) | 86.1% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 8 · 2 |
| force | exact | 94.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 81.9% |
| | whole actor | 69.4% |
| evidence | block precision · recall · Jaccard | 75.5% · 90.8% · 70.2% |
| | section precision · recall · Jaccard | 84.3% · 95.3% · 80.4% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 65.5% · 62.1% |
| penalty | gold penalties kept | 4 of 4 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 9 of 22 (40.9%) |
| | extracted terms with no gold equivalent | 1 of 10 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (10)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-03 | covered | C2 (PASS-GEN-02) | MUST | MUST NOT | same |
| PASS-PROC-03 | covered | C3 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C5 (PASS-PROC-03) | MUST NOT | MUST | same |
| PASS-PROC-06 | covered | C5 (PASS-PROC-03) | MUST NOT | MUST | same |
| PASS-USER-05 | covered | C37 (PASS-BIKE-06) | MUST NOT | MUST | same |
| PASS-USER-06 | covered | C37 (PASS-BIKE-06) | MUST NOT | MUST | same |
| PASS-USER-07 | covered | C39 (PASS-USER-01) | MUST NOT | MUST | same |
| PASS-USER-10 | partial (condition) | C43 (PASS-USER-05) | MUST NOT | MUST | same |
| PASS-USER-11 | covered | C44 (PASS-USER-06) | MUST NOT | MUST | same |
| PASS-USER-25 | partial (exception) | C54 (PASS-BUS-04) | MUST | MUST NOT | same |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-SIGN-02 | C72 (PASS-HAZ-15) | INSTRUCTION | REQUIREMENT |
| PASS-USER-16 | C56 (PASS-TRAM-02) | REQUIREMENT | INSTRUCTION |
| PASS-USER-20 | C68 (PASS-HAZ-11) | REQUIREMENT | INSTRUCTION |
| PASS-USER-25 | C54 (PASS-BUS-04) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (13)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-03 | C2 (PASS-GEN-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C3 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C4 (PASS-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-03 | C3 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-04 | C5 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-05 | C5 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-06 | C5 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-07 | C6 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-NIGHT-03 | C7 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-NIGHT-04 | C8 (PASS-PROC-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C39 (PASS-USER-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C39 (PASS-USER-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-12 | C45 (PASS-USER-07) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (20)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | sure | enough space and time; without danger to anyone |
| PASS-GEN-02 | C2 (PASS-GEN-02) | in doubt; safely | enough space and time; without danger to anyone |
| PASS-GEN-03 | C2 (PASS-GEN-02) | safely | enough space and time; without danger to anyone |
| PASS-GEN-04 | C1 (PASS-GEN-01) | preparing to turn left | (none) |
| PASS-GEN-05 | C24 (PASS-LANE-04) | not stay in that lane after passing | when possible |
| PASS-PROC-06 | C5 (PASS-PROC-03) | suddenly | without cutting it off |
| PASS-LOC-03 | C12 (PASS-LOC-04) | approaching the crest of a hill | not enough clear distance ahead to pass in safety |
| PASS-SIDE-02 | C20 (PASS-SIDE-04) | slower vehicle; move to the right | suddenly changing lanes |
| PASS-SIDE-04 | C27 (PASS-LANE-07) | slow down | (none) |
| PASS-USER-03 | C36 (PASS-BIKE-05) | the DRIVER feels the horn must be used | a horn warning is needed; quickly and lightly; some distance away |
| PASS-USER-06 | C37 (PASS-BIKE-06) | moved right | the way is clear |
| PASS-USER-09 | C50 (PASS-USER-12) | anticipate | allow for the vehicle's extended length and limited speed |
| PASS-USER-15 | C46 (PASS-USER-08) | watch carefully | (none) |
| PASS-USER-17 | C57 (PASS-TRAM-03) | be prepared for pedestrians to make sudden or unexpected moves | a reasonable speed |
| PASS-USER-21 | C60 (PASS-HAZ-03) | slow down | pass with caution; if safe to do so |
| PASS-WX-02 | C69 (PASS-HAZ-12) | moving slowly | (none) |
| PASS-BEING-01 | C28 (PASS-BEING-01) | move to the right; wants to pass; in safety | safely |
| PASS-BEING-05 | C30 (PASS-BEING-03) | be prepared to slow down | closer to the right side of the lane |
| PASS-BEING-06 | C31 (PASS-BEING-04) | a truck wants to pass | as soon as possible |
| PASS-TOW-02 | C74 (PASS-TOW-02) | too soon | allow more room |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PASS | PASS |
| BLIND SPOT | BLIND SPOT |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| MEDIAN | MEDIAN STRIP |
| FREEWAY | FREEWAY |
| SHARROW | (no gold equivalent) |
| SLOW-MOVING VEHICLE SIGN | SLOW-MOVING VEHICLE SIGN |
| LONG COMMERCIAL VEHICLE | LONG COMMERCIAL VEHICLE |
