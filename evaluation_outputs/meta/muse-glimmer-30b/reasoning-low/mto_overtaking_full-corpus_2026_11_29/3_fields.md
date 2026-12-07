# Field agreement: mto_overtaking_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/mto_overtaking_full-corpus_2026_11_29.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 25 of 77 (18 covered, 7 partial), 25 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 76.0% |
| | same polarity (positive vs NOT) | 88.0% |
| | same strength (MUST > SHOULD > MAY) | 92.0% |
| | stronger · weaker · not a valid modal | 1 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 3 |
| force | exact | 48.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 72.0% |
| | whole actor | 60.0% |
| evidence | block precision · recall · Jaccard | 100.0% · 61.2% · 61.2% |
| | section precision · recall · Jaccard | 100.0% · 79.7% · 79.7% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 33.3% · 100.0% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 22 (22.7%) |
| | extracted terms with no gold equivalent | 0 of 5 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-03 | covered | C3 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C5 (PASS-PROC-03) | MUST NOT | MUST | same |
| PASS-PROC-06 | covered | C5 (PASS-PROC-03) | MUST NOT | MUST | same |
| PASS-LOC-07 | partial (strength) | C12 (PASS-SIDE-01) | MAY ONLY | MAY | same |
| PASS-MARK-01 | partial (strength) | C10 (PASS-MARK-01) | SHOULD NOT | MUST NOT | stronger |
| PASS-BEING-06 | partial (strength) | C22 (PASS-BEING-02) | MUST | SHOULD | weaker |

## Force differences (13)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C3 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-02 | C4 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-03 | C3 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-04 | C5 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-05 | C5 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C5 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-NIGHT-03 | C15 (PASS-NIGHT-01) | INSTRUCTION | REQUIREMENT |
| PASS-NIGHT-04 | C16 (PASS-NIGHT-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C9 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-01 | C10 (PASS-MARK-01) | ADVICE | REQUIREMENT |
| PASS-USER-13 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-06 | C22 (PASS-BEING-02) | INSTRUCTION | ADVICE |

## Actor differences (head term) (7)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-01 | C7 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C8 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C9 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-01 | C10 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C11 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C2 (PASS-GEN-02) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-PROC-01 | C3 (PASS-PROC-01) | the way is clear | (none) |
| PASS-PROC-06 | C5 (PASS-PROC-03) | suddenly | (none) |
| PASS-NIGHT-03 | C15 (PASS-NIGHT-01) | approaching the vehicle to be passed from behind | (none) |
| PASS-LOC-03 | C9 (PASS-LOC-03) | to pass in safety; approaching the crest of a hill | enough clear distance ahead |
| PASS-USER-24 | C18 (PASS-USER-02) | it is possible to change lanes | (none) |
| PASS-BEING-01 | C21 (PASS-BEING-01) | move to the right; wants to pass; in safety | (none) |
| PASS-BEING-06 | C22 (PASS-BEING-02) | as soon as possible; a truck wants to pass | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| BROKEN LINE | BROKEN LINE |
| SOLID LINE | SOLID LINE |
