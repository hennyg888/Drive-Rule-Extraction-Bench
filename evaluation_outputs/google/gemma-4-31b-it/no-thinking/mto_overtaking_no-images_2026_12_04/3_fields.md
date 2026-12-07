# Field agreement: mto_overtaking_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/mto_overtaking_no-images_2026_12_04.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | mto · overtaking · no-images |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 23 of 77 (18 covered, 5 partial), 25 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 72.0% |
| | same polarity (positive vs NOT) | 76.0% |
| | same strength (MUST > SHOULD > MAY) | 92.0% |
| | stronger · weaker · not a valid modal | 0 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 3 |
| force | exact | 56.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 88.0% |
| | same head term (after vocabulary mapping) | 40.0% |
| | whole actor | 40.0% |
| evidence | block precision · recall · Jaccard | 100.0% · 70.2% · 70.2% |
| | section precision · recall · Jaccard | 100.0% · 87.3% · 87.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 18.5% · 66.7% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 22 (13.6%) |
| | extracted terms with no gold equivalent | 1 of 4 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (7)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-03 | covered | C3 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C5 (PASS-PROC-03) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C14 (PASS-NIGHT-03) | MUST NOT | MUST | same |
| PASS-PROC-07 | partial (action) | C6 (PASS-PROC-04) | MUST | MUST NOT | same |
| PASS-SIDE-02 | partial (strength) | C18 (PASS-SIDE-04) | MUST | SHOULD NOT | weaker |
| PASS-USER-04 | covered | C11 (PASS-USER-01) | MUST | MUST NOT | same |
| PASS-USER-15 | partial (strength) | C10 (PASS-LOC-04) | MUST | SHOULD | weaker |

## Force differences (11)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-02 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-01 | C3 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-03 | C3 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-04 | C5 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-05 | C5 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-02 | C18 (PASS-SIDE-04) | INSTRUCTION | ADVICE |
| PASS-USER-04 | C11 (PASS-USER-01) | INSTRUCTION | REQUIREMENT |
| PASS-USER-13 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-USER-15 | C10 (PASS-LOC-04) | INSTRUCTION | ADVICE |
| PASS-BEING-01 | C19 (PASS-BEING-01) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (15)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-GEN-02 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-01 | C7 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C8 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C9 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-06 | C16 (PASS-SIDE-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-07 | C15 (PASS-SIDE-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-01 | C17 (PASS-SIDE-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-02 | C18 (PASS-SIDE-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-04 | C11 (PASS-USER-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C2 (PASS-GEN-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-15 | C10 (PASS-LOC-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-BEING-01 | C19 (PASS-BEING-01) | DRIVER being passed | Slower Vehicle | no (DRIVER vs SLOWER) |
| PASS-BEING-02 | C21 (PASS-BEING-03) | DRIVER being passed | Slower Vehicle | no (DRIVER vs SLOWER) |
| PASS-BEING-04 | C20 (PASS-BEING-02) | DRIVER being passed | Slower Vehicle | no (DRIVER vs SLOWER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | sure; without danger | (none) |
| PASS-GEN-02 | C1 (PASS-GEN-01) | in doubt; safely | (none) |
| PASS-NIGHT-03 | C12 (PASS-NIGHT-01) | approaching the vehicle to be passed from behind | (none) |
| PASS-LOC-03 | C9 (PASS-LOC-03) | approaching the crest of a hill | not enough clear distance ahead to pass in safety |
| PASS-SIDE-02 | C18 (PASS-SIDE-04) | suddenly; slower vehicle; move to the right | (none) |
| PASS-USER-15 | C10 (PASS-LOC-04) | watch carefully | (none) |
| PASS-BEING-01 | C19 (PASS-BEING-01) | move to the right; wants to pass; in safety | (none) |
| PASS-BEING-04 | C20 (PASS-BEING-02) | move closer to the right side of the lane | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| SLOWER VEHICLE | (no gold equivalent) |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
