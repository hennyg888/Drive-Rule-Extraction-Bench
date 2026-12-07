# Field agreement: mto_overtaking_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/mto_overtaking_full-corpus_2026_11_29.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 34 of 77 (28 covered, 6 partial), 37 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 78.4% |
| | same polarity (positive vs NOT) | 86.5% |
| | same strength (MUST > SHOULD > MAY) | 91.9% |
| | stronger · weaker · not a valid modal | 0 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 5 |
| force | exact | 89.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 97.3% |
| | same head term (after vocabulary mapping) | 64.9% |
| | whole actor | 48.6% |
| evidence | block precision · recall · Jaccard | 99.0% · 83.4% · 83.1% |
| | section precision · recall · Jaccard | 100.0% · 94.1% · 94.1% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 36.8% · 90.0% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 9 of 22 (40.9%) |
| | extracted terms with no gold equivalent | 3 of 12 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (8)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-05 | partial (strength) | C30 (PASS-HWY-01) | MUST | MUST NOT | same |
| PASS-GEN-05 | partial (strength) | C34 (PASS-HWY-05) | MUST | SHOULD | weaker |
| PASS-GEN-07 | covered | C32 (PASS-HWY-03) | MUST | MUST NOT | same |
| PASS-PROC-07 | partial (action) | C4 (PASS-GEN-04) | MUST | MUST NOT | same |
| PASS-SIGN-04 | partial (strength) | C36 (PASS-CLIMB-02) | MUST | SHOULD | weaker |
| PASS-SIDE-02 | covered | C16 (PASS-SIDE-03) | MUST | MUST NOT | same |
| PASS-USER-04 | covered | C23 (PASS-USER-05) | MUST | MUST NOT | same |
| PASS-USER-08 | partial (strength) | C29 (PASS-USER-11) | MUST | SHOULD | weaker |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-05 | C34 (PASS-HWY-05) | INSTRUCTION | ADVICE |
| PASS-SIGN-04 | C36 (PASS-CLIMB-02) | REQUIREMENT | ADVICE |
| PASS-USER-08 | C29 (PASS-USER-11) | INSTRUCTION | ADVICE |
| PASS-BEING-01 | C6 (PASS-BEING-02) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (13)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-GEN-02 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-GEN-07 | C32 (PASS-HWY-03) | DRIVER of a truck | truck | no (DRIVER vs TRUCK) |
| PASS-LOC-01 | C9 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C10 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C11 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-06 | C18 (PASS-SIDE-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-07 | C17 (PASS-SIDE-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-01 | C14 (PASS-SIDE-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-04 | C23 (PASS-USER-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-04 | C24 (PASS-USER-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C2 (PASS-GEN-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-14 | C3 (PASS-GEN-03) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (14)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | sure | without danger to the PASSER or others |
| PASS-GEN-02 | C1 (PASS-GEN-01) | in doubt; safely | without danger to the PASSER or others |
| PASS-GEN-05 | C30 (PASS-HWY-01), C34 (PASS-HWY-05) | not stay in that lane after passing | (none) |
| PASS-LOC-03 | C11 (PASS-LOC-03) | approaching the crest of a hill | not enough clear distance ahead to pass in safety |
| PASS-SIGN-04 | C36 (PASS-CLIMB-02) | safely | (none) |
| PASS-SIDE-02 | C15 (PASS-SIDE-02), C16 (PASS-SIDE-03) | suddenly; slower vehicle; move to the right | (none) |
| PASS-USER-02 | C21 (PASS-USER-03) | unnecessarily | (none) |
| PASS-USER-03 | C22 (PASS-USER-04) | quickly and lightly; the DRIVER feels the horn must be used | some distance away |
| PASS-USER-17 | C27 (PASS-USER-09) | be prepared for pedestrians to make sudden or unexpected moves | reasonable speed |
| PASS-WX-03 | C39 (PASS-WEAT-02) | moving slowly | (none) |
| PASS-BEING-01 | C6 (PASS-BEING-02) | move to the right; wants to pass; in safety | (none) |
| PASS-BEING-04 | C7 (PASS-BEING-03) | move closer to the right side of the lane | (none) |
| PASS-BEING-05 | C7 (PASS-BEING-03) | be prepared to slow down | (none) |
| PASS-BEING-06 | C8 (PASS-BEING-04) | as soon as possible; a truck wants to pass | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| CYCLIST | CYCLIST |
| SOLID LINE | SOLID LINE |
| BROKEN LINE | BROKEN LINE |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| SNOW PLOW | SNOW PLOW |
| STREETCAR | STREETCAR |
| LARGE VEHICLE | LARGE VEHICLE |
| CONTINUITY LINES | (no gold equivalent) |
| FOG | (no gold equivalent) |
| WHITEOUT | (no gold equivalent) |
