# Field agreement: mto_overtaking_full-corpus_2026_11_23

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/mto_overtaking_full-corpus_2026_11_23.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 28 of 77 (19 covered, 9 partial), 30 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 60.0% |
| | same polarity (positive vs NOT) | 76.7% |
| | same strength (MUST > SHOULD > MAY) | 76.7% |
| | stronger · weaker · not a valid modal | 0 · 7 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 9 |
| force | exact | 30.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 60.0% |
| | whole actor | 50.0% |
| evidence | block precision · recall · Jaccard | 89.3% · 62.7% · 60.3% |
| | section precision · recall · Jaccard | 98.2% · 89.9% · 88.1% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 26.2% · 66.7% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 6 of 22 (27.3%) |
| | extracted terms with no gold equivalent | 0 of 6 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (12)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-02 | partial (strength) | C4 (PASS-PROC-02) | MUST | SHOULD | weaker |
| PASS-PROC-03 | covered | C3 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-05 | partial (strength) | C6 (PASS-PROC-04) | MUST NOT | MAY | weaker |
| PASS-PROC-05 | partial (strength) | C24 (PASS-NIGHT-04) | MUST NOT | MAY | weaker |
| PASS-PROC-07 | covered | C8 (PASS-PROC-06) | MUST | MUST NOT | same |
| PASS-LOC-07 | partial (strength) | C25 (PASS-SIDE-01) | MAY ONLY | MAY | same |
| PASS-SIDE-02 | partial (strength) | C28 (PASS-SIDE-04) | MUST | SHOULD NOT | weaker |
| PASS-USER-04 | covered | C13 (PASS-USER-02) | MUST | MUST NOT | same |
| PASS-USER-08 | partial (strength) | C16 (PASS-USER-05) | MUST | MUST NOT | same |
| PASS-USER-15 | partial (strength) | C12 (PASS-USER-01) | MUST | SHOULD | weaker |
| PASS-BEING-01 | partial (strength) | C29 (PASS-BEING-01) | MUST | SHOULD | weaker |
| PASS-BEING-05 | partial (strength) | C30 (PASS-BEING-02) | MUST | SHOULD | weaker |

## Force differences (21)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-02 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C3 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C22 (PASS-NIGHT-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-02 | C4 (PASS-PROC-02) | INSTRUCTION | ADVICE |
| PASS-PROC-03 | C3 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-04 | C5 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-05 | C6 (PASS-PROC-04) | INSTRUCTION | PERMISSION |
| PASS-PROC-05 | C24 (PASS-NIGHT-04) | INSTRUCTION | PERMISSION |
| PASS-PROC-06 | C7 (PASS-PROC-05) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-07 | C8 (PASS-PROC-06) | INSTRUCTION | REQUIREMENT |
| PASS-NIGHT-03 | C21 (PASS-NIGHT-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C11 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-02 | C28 (PASS-SIDE-04) | INSTRUCTION | ADVICE |
| PASS-USER-04 | C13 (PASS-USER-02) | INSTRUCTION | REQUIREMENT |
| PASS-USER-07 | C16 (PASS-USER-05) | INSTRUCTION | REQUIREMENT |
| PASS-USER-08 | C16 (PASS-USER-05) | INSTRUCTION | REQUIREMENT |
| PASS-USER-13 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-USER-15 | C12 (PASS-USER-01) | INSTRUCTION | ADVICE |
| PASS-BEING-01 | C29 (PASS-BEING-01) | REQUIREMENT | ADVICE |
| PASS-BEING-05 | C30 (PASS-BEING-02) | INSTRUCTION | ADVICE |

## Actor differences (head term) (12)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-GEN-02 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-NIGHT-03 | C21 (PASS-NIGHT-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-01 | C9 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C10 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C11 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-06 | C26 (PASS-SIDE-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-01 | C27 (PASS-SIDE-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-02 | C28 (PASS-SIDE-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-03 | C19 (PASS-USER-08) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-04 | C13 (PASS-USER-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C2 (PASS-GEN-02) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (2)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PASS-LOC-06 | C26 (PASS-SIDE-02) | 10.38 | 10.37 | 100.0% |
| PASS-LOC-07 | C25 (PASS-SIDE-01) | 10.38 | 10.37 | 100.0% |

## Gold vague terms not found (11)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | sure; without danger | (none) |
| PASS-GEN-02 | C1 (PASS-GEN-01) | in doubt; safely | (none) |
| PASS-PROC-06 | C7 (PASS-PROC-05) | suddenly | (none) |
| PASS-NIGHT-03 | C21 (PASS-NIGHT-01) | approaching the vehicle to be passed from behind | (none) |
| PASS-LOC-03 | C11 (PASS-LOC-03) | approaching the crest of a hill | enough clear distance ahead to pass in safety |
| PASS-SIDE-02 | C28 (PASS-SIDE-04) | suddenly; slower vehicle; move to the right | (none) |
| PASS-USER-08 | C16 (PASS-USER-05) | more room | closely |
| PASS-USER-15 | C12 (PASS-USER-01) | watch carefully | (none) |
| PASS-USER-24 | C15 (PASS-USER-04) | it is possible to change lanes | (none) |
| PASS-BEING-01 | C29 (PASS-BEING-01) | move to the right; wants to pass; in safety | (none) |
| PASS-BEING-05 | C30 (PASS-BEING-02) | be prepared to slow down | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| SNOW PLOW | SNOW PLOW |
| CYCLIST | CYCLIST |
| LARGE COMMERCIAL VEHICLE | LARGE VEHICLE |
