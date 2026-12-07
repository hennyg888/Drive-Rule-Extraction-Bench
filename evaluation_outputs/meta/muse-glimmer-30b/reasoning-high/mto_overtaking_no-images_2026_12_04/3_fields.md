# Field agreement: mto_overtaking_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/mto_overtaking_no-images_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | mto · overtaking · no-images |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 27 of 77 (21 covered, 6 partial), 29 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 86.2% |
| | same polarity (positive vs NOT) | 93.1% |
| | same strength (MUST > SHOULD > MAY) | 93.1% |
| | stronger · weaker · not a valid modal | 1 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 2 |
| force | exact | 69.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 55.2% |
| | whole actor | 37.9% |
| evidence | block precision · recall · Jaccard | 100.0% · 74.0% · 74.0% |
| | section precision · recall · Jaccard | 100.0% · 85.5% · 85.5% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 23.6% · 100.0% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 8 of 22 (36.4%) |
| | extracted terms with no gold equivalent | 0 of 8 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-03 | covered | C7 (PASS-PROC-02) | MUST NOT | MUST | same |
| PASS-PROC-07 | covered | C4 (PASS-GEN-04) | MUST | MUST NOT | same |
| PASS-MARK-01 | partial (strength) | C16 (PASS-MARK-01) | SHOULD NOT | MUST NOT | stronger |
| PASS-BEING-05 | partial (strength) | C31 (PASS-BEING-03) | MUST | SHOULD | weaker |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-02 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-03 | C7 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-07 | C4 (PASS-GEN-04) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-07 | C5 (PASS-GEN-05) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-01 | C16 (PASS-MARK-01) | ADVICE | REQUIREMENT |
| PASS-USER-13 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C29 (PASS-BEING-01) | REQUIREMENT | INSTRUCTION |
| PASS-BEING-05 | C31 (PASS-BEING-03) | INSTRUCTION | ADVICE |

## Actor differences (head term) (13)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-GEN-02 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-01 | C12 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C13 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C14 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-06 | C15 (PASS-LOC-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-01 | C16 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C17 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-01 | C18 (PASS-RIGHT-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-01 | C19 (PASS-RIGHT-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-03 | C20 (PASS-RIGHT-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-04 | C11 (PASS-PROC-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C2 (PASS-GEN-02) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | sure; without danger | (none) |
| PASS-GEN-02 | C1 (PASS-GEN-01) | in doubt; safely | (none) |
| PASS-PROC-01 | C6 (PASS-PROC-01) | the way is clear | (none) |
| PASS-PROC-06 | C10 (PASS-PROC-05) | suddenly | (none) |
| PASS-NIGHT-03 | C22 (PASS-NIGHT-01) | approaching the vehicle to be passed from behind | (none) |
| PASS-LOC-03 | C14 (PASS-LOC-03) | to pass in safety; approaching the crest of a hill | clear distance ahead is insufficient |
| PASS-USER-24 | C26 (PASS-CYCLIST-02) | it is possible to change lanes | (none) |
| PASS-BEING-01 | C29 (PASS-BEING-01) | move to the right; wants to pass; in safety | (none) |
| PASS-BEING-05 | C31 (PASS-BEING-03) | be prepared to slow down | (none) |
| PASS-BEING-06 | C32 (PASS-BEING-04) | a truck wants to pass | as soon as possible |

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
| SNOW PLOW | SNOW PLOW |
| BROKEN LINE | BROKEN LINE |
| SOLID LINE | SOLID LINE |
