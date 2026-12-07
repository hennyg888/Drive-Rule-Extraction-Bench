# Field agreement: mto_overtaking_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/mto_overtaking_no-images_2026_12_04.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | mto · overtaking · no-images |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 33 of 77 (26 covered, 7 partial), 33 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 78.8% |
| | same polarity (positive vs NOT) | 87.9% |
| | same strength (MUST > SHOULD > MAY) | 90.9% |
| | stronger · weaker · not a valid modal | 0 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 3 |
| force | exact | 54.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 45.5% |
| | whole actor | 30.3% |
| evidence | block precision · recall · Jaccard | 87.9% · 58.5% · 58.5% |
| | section precision · recall · Jaccard | 97.0% · 83.6% · 83.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 29.2% · 75.0% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 4 of 22 (18.2%) |
| | extracted terms with no gold equivalent | 1 of 5 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (7)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-05 | covered | C9 (PASS-PROC-03) | MUST NOT | MUST | same |
| PASS-PROC-07 | covered | C11 (PASS-PROC-05) | MUST | MUST NOT | same |
| PASS-SIDE-02 | covered | C27 (PASS-SIDE-04) | MUST | MUST NOT | same |
| PASS-USER-04 | covered | C19 (PASS-USER-05) | MUST | MUST NOT | same |
| PASS-USER-07 | partial (strength) | C17 (PASS-USER-03) | MUST NOT | SHOULD NOT | weaker |
| PASS-WX-01 | partial (strength) | C33 (PASS-COND-01) | MUST NOT | SHOULD NOT | weaker |
| PASS-BEING-05 | partial (strength) | C30 (PASS-BEING-03) | MUST | SHOULD | weaker |

## Force differences (15)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-02 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-03 | C3 (PASS-GEN-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C4 (PASS-GEN-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C14 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C18 (PASS-USER-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-08 | C6 (PASS-GEN-06) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-02 | C27 (PASS-SIDE-04) | INSTRUCTION | REQUIREMENT |
| PASS-USER-04 | C19 (PASS-USER-05) | INSTRUCTION | REQUIREMENT |
| PASS-USER-07 | C17 (PASS-USER-03) | INSTRUCTION | ADVICE |
| PASS-USER-13 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-WX-01 | C33 (PASS-COND-01) | INSTRUCTION | ADVICE |
| PASS-BEING-01 | C29 (PASS-BEING-02) | REQUIREMENT | INSTRUCTION |
| PASS-BEING-02 | C28 (PASS-BEING-01) | REQUIREMENT | INSTRUCTION |
| PASS-BEING-05 | C30 (PASS-BEING-03) | INSTRUCTION | ADVICE |

## Actor differences (head term) (18)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-GEN-02 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-01 | C12 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C13 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C14 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-04 | C18 (PASS-USER-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-06 | C25 (PASS-SIDE-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-07 | C24 (PASS-SIDE-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-08 | C6 (PASS-GEN-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-01 | C26 (PASS-SIDE-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-02 | C27 (PASS-SIDE-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-03 | C20 (PASS-USER-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-04 | C19 (PASS-USER-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C2 (PASS-GEN-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-24 | C16 (PASS-USER-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-WX-01 | C33 (PASS-COND-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-WX-02 | C34 (PASS-COND-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-WX-03 | C36 (PASS-COND-04) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (4)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PASS-PROC-03 | C3 (PASS-GEN-03) | 10.16, 10.17, 10.19 | 10.4 | 0.0% |
| PASS-LOC-06 | C25 (PASS-SIDE-02) | 10.38 | 10.37 | 100.0% |
| PASS-LOC-07 | C24 (PASS-SIDE-01) | 10.38 | 10.37 | 100.0% |
| PASS-SIDE-01 | C26 (PASS-SIDE-03) | 10.40 | 10.39 | 100.0% |

## Gold vague terms not found (12)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | sure; without danger | (none) |
| PASS-GEN-02 | C1 (PASS-GEN-01) | in doubt; safely | (none) |
| PASS-PROC-06 | C4 (PASS-GEN-04) | suddenly | sudden lane changes |
| PASS-NIGHT-03 | C21 (PASS-NIGHT-01) | approaching the vehicle to be passed from behind | (none) |
| PASS-LOC-03 | C14 (PASS-LOC-03) | to pass in safety; approaching the crest of a hill | enough clear distance |
| PASS-SIDE-02 | C27 (PASS-SIDE-04) | slower vehicle; move to the right | suddenly |
| PASS-USER-24 | C16 (PASS-USER-02) | it is possible to change lanes | (none) |
| PASS-WX-02 | C34 (PASS-COND-02) | moving slowly | (none) |
| PASS-WX-03 | C36 (PASS-COND-04) | moving slowly | (none) |
| PASS-BEING-01 | C29 (PASS-BEING-02) | move to the right; wants to pass; in safety | (none) |
| PASS-BEING-05 | C30 (PASS-BEING-03) | be prepared to slow down | (none) |
| PASS-BEING-06 | C31 (PASS-BEING-04) | as soon as possible; a truck wants to pass | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| PASSED VEHICLE | (no gold equivalent) |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| BLIND SPOT | BLIND SPOT |
