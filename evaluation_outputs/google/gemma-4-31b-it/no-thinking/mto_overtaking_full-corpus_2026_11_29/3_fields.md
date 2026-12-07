# Field agreement: mto_overtaking_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/mto_overtaking_full-corpus_2026_11_29.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 24 of 77 (18 covered, 6 partial), 24 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 75.0% |
| | same polarity (positive vs NOT) | 83.3% |
| | same strength (MUST > SHOULD > MAY) | 91.7% |
| | stronger · weaker · not a valid modal | 0 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 3 |
| force | exact | 45.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 50.0% |
| | whole actor | 33.3% |
| evidence | block precision · recall · Jaccard | 100.0% · 66.6% · 66.6% |
| | section precision · recall · Jaccard | 100.0% · 83.0% · 83.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 18.3% · 60.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 22 (13.6%) |
| | extracted terms with no gold equivalent | 0 of 3 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-03 | covered | C3 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C5 (PASS-PROC-03) | MUST NOT | MUST | same |
| PASS-PROC-07 | covered | C6 (PASS-PROC-04) | MUST | MUST NOT | same |
| PASS-LOC-07 | partial (strength) | C18 (PASS-SIDE-01) | MAY ONLY | MAY | same |
| PASS-SIDE-02 | partial (strength) | C21 (PASS-SIDE-04) | MUST | SHOULD NOT | weaker |
| PASS-USER-15 | partial (strength) | C10 (PASS-USER-01) | MUST | SHOULD | weaker |

## Force differences (13)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-02 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C3 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-03 | C3 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-04 | C5 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-05 | C5 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-07 | C6 (PASS-PROC-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C9 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-02 | C21 (PASS-SIDE-04) | INSTRUCTION | ADVICE |
| PASS-USER-04 | C11 (PASS-USER-02) | INSTRUCTION | REQUIREMENT |
| PASS-USER-13 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-USER-15 | C10 (PASS-USER-01) | INSTRUCTION | ADVICE |
| PASS-BEING-01 | C12 (PASS-BEING-01) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (12)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-GEN-02 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-01 | C7 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C8 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C9 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-06 | C19 (PASS-SIDE-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-07 | C18 (PASS-SIDE-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-01 | C20 (PASS-SIDE-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-02 | C21 (PASS-SIDE-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-04 | C11 (PASS-USER-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C2 (PASS-GEN-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-15 | C10 (PASS-USER-01) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | sure | without danger |
| PASS-GEN-02 | C1 (PASS-GEN-01) | in doubt; safely | without danger |
| PASS-NIGHT-03 | C15 (PASS-NIGHT-01) | approaching the vehicle to be passed from behind | (none) |
| PASS-LOC-03 | C9 (PASS-LOC-03) | to pass in safety; approaching the crest of a hill | enough clear distance |
| PASS-SIDE-02 | C21 (PASS-SIDE-04) | suddenly; slower vehicle; move to the right | (none) |
| PASS-USER-15 | C10 (PASS-USER-01) | watch carefully | (none) |
| PASS-BEING-01 | C12 (PASS-BEING-01) | move to the right; wants to pass; in safety | (none) |
| PASS-BEING-04 | C13 (PASS-BEING-02) | move closer to the right side of the lane | (none) |
| PASS-BEING-05 | C13 (PASS-BEING-02) | be prepared to slow down | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
