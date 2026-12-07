# Field agreement: mto_overtaking_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/mto_overtaking_no-images_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | mto · overtaking · no-images |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 9 of 77 (7 covered, 2 partial), 9 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 77.8% |
| | same polarity (positive vs NOT) | 88.9% |
| | same strength (MUST > SHOULD > MAY) | 88.9% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 1 |
| force | exact | 66.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 44.4% |
| | whole actor | 22.2% |
| evidence | block precision · recall · Jaccard | 88.9% · 63.3% · 63.3% |
| | section precision · recall · Jaccard | 100.0% · 86.1% · 86.1% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 20.0% · 50.0% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 22 (22.7%) |
| | extracted terms with no gold equivalent | 1 of 6 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-03 | covered | C2 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-BEING-01 | partial (strength) | C8 (PASS-BEING-01) | MUST | SHOULD | weaker |

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C5 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C8 (PASS-BEING-01) | REQUIREMENT | ADVICE |

## Actor differences (head term) (5)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-PROC-01 | C2 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-03 | C2 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-LOC-01 | C3 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C4 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C5 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PASS-SIDE-01 | C6 (PASS-SIDE-01) | 10.40 | 10.39 | 100.0% |

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | sure; without danger | it is safe to do so |
| PASS-PROC-01 | C2 (PASS-PROC-01) | the way is clear | (none) |
| PASS-LOC-03 | C5 (PASS-LOC-03) | not enough clear distance ahead; to pass in safety; approaching the crest of a hill | (none) |
| PASS-BEING-01 | C8 (PASS-BEING-01) | move to the right; wants to pass; in safety | (none) |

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
| LEFT-TURNING VEHICLE | (no gold equivalent) |
