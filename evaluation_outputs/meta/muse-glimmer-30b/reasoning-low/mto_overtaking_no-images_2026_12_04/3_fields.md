# Field agreement: mto_overtaking_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/mto_overtaking_no-images_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | mto · overtaking · no-images |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 24 of 77 (17 covered, 7 partial), 24 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 70.8% |
| | same polarity (positive vs NOT) | 79.2% |
| | same strength (MUST > SHOULD > MAY) | 83.3% |
| | stronger · weaker · not a valid modal | 0 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 5 |
| force | exact | 50.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 70.8% |
| | whole actor | 33.3% |
| evidence | block precision · recall · Jaccard | 94.4% · 72.7% · 71.3% |
| | section precision · recall · Jaccard | 100.0% · 85.8% · 85.8% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 36.7% · 80.0% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 22 (18.2%) |
| | extracted terms with no gold equivalent | 0 of 4 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (7)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-03 | covered | C3 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C5 (PASS-PROC-03) | MUST NOT | MUST | same |
| PASS-PROC-07 | partial (action) | C6 (PASS-PROC-04) | MUST | MUST NOT | same |
| PASS-SIDE-02 | partial (strength) | C16 (PASS-RIGHT-02) | MUST | SHOULD NOT | weaker |
| PASS-USER-04 | partial (strength) | C11 (PASS-PROC-06) | MUST | SHOULD NOT | weaker |
| PASS-BEING-04 | partial (strength) | C22 (PASS-BEING-02) | MUST | SHOULD | weaker |
| PASS-BEING-05 | partial (strength) | C22 (PASS-BEING-02) | MUST | SHOULD | weaker |

## Force differences (12)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C3 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-03 | C3 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-04 | C5 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-05 | C5 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-07 | C6 (PASS-PROC-04) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-02 | C16 (PASS-RIGHT-02) | INSTRUCTION | ADVICE |
| PASS-USER-04 | C11 (PASS-PROC-06) | INSTRUCTION | ADVICE |
| PASS-USER-13 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C21 (PASS-BEING-01) | REQUIREMENT | INSTRUCTION |
| PASS-BEING-04 | C22 (PASS-BEING-02) | INSTRUCTION | ADVICE |
| PASS-BEING-05 | C22 (PASS-BEING-02) | INSTRUCTION | ADVICE |

## Actor differences (head term) (7)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-01 | C7 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C8 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C9 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-04 | C11 (PASS-PROC-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C2 (PASS-GEN-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-15 | C10 (PASS-PROC-05) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-NIGHT-03 | C12 (PASS-NIGHT-01) | approaching the vehicle to be passed from behind | (none) |
| PASS-LOC-03 | C9 (PASS-LOC-03) | approaching the crest of a hill | enough clear distance ahead; in safety |
| PASS-SIDE-02 | C16 (PASS-RIGHT-02) | suddenly; slower vehicle; move to the right | (none) |
| PASS-USER-15 | C10 (PASS-PROC-05) | watch carefully | (none) |
| PASS-BEING-01 | C21 (PASS-BEING-01) | move to the right; wants to pass; in safety | (none) |
| PASS-BEING-04 | C22 (PASS-BEING-02) | move closer to the right side of the lane | (none) |
| PASS-BEING-05 | C22 (PASS-BEING-02) | be prepared to slow down | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| CYCLIST | CYCLIST |
