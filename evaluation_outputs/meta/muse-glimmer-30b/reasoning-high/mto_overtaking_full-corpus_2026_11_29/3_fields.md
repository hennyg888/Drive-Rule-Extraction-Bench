# Field agreement: mto_overtaking_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/mto_overtaking_full-corpus_2026_11_29.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 25 of 77 (17 covered, 8 partial), 26 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 69.2% |
| | same polarity (positive vs NOT) | 84.6% |
| | same strength (MUST > SHOULD > MAY) | 88.5% |
| | stronger · weaker · not a valid modal | 0 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 5 |
| force | exact | 65.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 65.4% |
| | whole actor | 53.8% |
| evidence | block precision · recall · Jaccard | 100.0% · 69.4% · 69.4% |
| | section precision · recall · Jaccard | 100.0% · 87.0% · 87.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 16.7% · 100.0% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 22 (22.7%) |
| | extracted terms with no gold equivalent | 0 of 5 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (8)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-03 | covered | C6 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C7 (PASS-PROC-02) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C18 (PASS-NIGHT-03) | MUST NOT | MUST | same |
| PASS-PROC-07 | partial (action) | C8 (PASS-PROC-03) | MUST | MUST NOT | same |
| PASS-LOC-07 | partial (strength) | C19 (PASS-SHOULDER-01) | MAY ONLY | MAY | same |
| PASS-BEING-04 | partial (strength) | C14 (PASS-BEING-02) | MUST | SHOULD | weaker |
| PASS-BEING-05 | partial (strength) | C14 (PASS-BEING-02) | MUST | SHOULD | weaker |
| PASS-BEING-06 | partial (strength) | C15 (PASS-BEING-03) | MUST | SHOULD | weaker |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-02 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-07 | C8 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C5 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-USER-04 | C9 (PASS-PROC-04) | INSTRUCTION | REQUIREMENT |
| PASS-USER-13 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-04 | C14 (PASS-BEING-02) | INSTRUCTION | ADVICE |
| PASS-BEING-05 | C14 (PASS-BEING-02) | INSTRUCTION | ADVICE |
| PASS-BEING-06 | C15 (PASS-BEING-03) | INSTRUCTION | ADVICE |

## Actor differences (head term) (9)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-GEN-02 | C2 (PASS-GEN-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-01 | C3 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C4 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C5 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-06 | C20 (PASS-SHOULDER-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-07 | C19 (PASS-SHOULDER-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-04 | C9 (PASS-PROC-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | sure; without danger | (none) |
| PASS-GEN-02 | C2 (PASS-GEN-02) | in doubt; safely | (none) |
| PASS-PROC-01 | C6 (PASS-PROC-01) | the way is clear | (none) |
| PASS-NIGHT-03 | C16 (PASS-NIGHT-01) | approaching the vehicle to be passed from behind | (none) |
| PASS-LOC-03 | C5 (PASS-LOC-03) | to pass in safety; approaching the crest of a hill | enough clear distance |
| PASS-USER-24 | C11 (PASS-CYCLIST-02) | it is possible to change lanes | (none) |
| PASS-BEING-01 | C13 (PASS-BEING-01) | move to the right; wants to pass; in safety | (none) |
| PASS-BEING-04 | C14 (PASS-BEING-02) | move closer to the right side of the lane | (none) |
| PASS-BEING-05 | C14 (PASS-BEING-02) | be prepared to slow down | (none) |
| PASS-BEING-06 | C15 (PASS-BEING-03) | a truck wants to pass | as soon as possible |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| CYCLIST | CYCLIST |
| STREETCAR | STREETCAR |
