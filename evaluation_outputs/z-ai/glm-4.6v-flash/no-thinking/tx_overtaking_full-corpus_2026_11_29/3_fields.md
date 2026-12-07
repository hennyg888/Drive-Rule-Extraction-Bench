# Field agreement: tx_overtaking_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/tx_overtaking_full-corpus_2026_11_29.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 13 of 58 (3 covered, 10 partial), 13 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 61.5% |
| | same polarity (positive vs NOT) | 84.6% |
| | same strength (MUST > SHOULD > MAY) | 61.5% |
| | stronger · weaker · not a valid modal | 0 · 5 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 4 |
| force | exact | 53.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 92.3% |
| | whole actor | 69.2% |
| evidence | block precision · recall · Jaccard | 15.4% · 12.2% · 8.6% |
| | section precision · recall · Jaccard | 84.6% · 69.2% · 69.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 35.7% · 16.7% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 16 (6.2%) |
| | extracted terms with no gold equivalent | 1 of 2 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-06 | partial (strength) | C6 (PASS-USER-02) | MUST | SHOULD | weaker |
| PASS-SIDE-03 | covered | C4 (PASS-SIDE-01) | MUST NOT | MAY ONLY | weaker |
| PASS-BEING-01 | partial (strength) | C5 (PASS-USER-01) | MUST NOT | SHOULD | weaker |
| PASS-BEING-02 | partial (strength) | C5 (PASS-USER-01) | MUST | SHOULD | weaker |
| PASS-BEING-03 | partial (strength) | C5 (PASS-USER-01) | MUST | SHOULD | weaker |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-06 | C6 (PASS-USER-02) | INSTRUCTION | ADVICE |
| PASS-LOC-02 | C2 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-03 | C4 (PASS-SIDE-01) | INSTRUCTION | PERMISSION |
| PASS-BEING-01 | C5 (PASS-USER-01) | INSTRUCTION | ADVICE |
| PASS-BEING-02 | C5 (PASS-USER-01) | INSTRUCTION | ADVICE |
| PASS-BEING-03 | C5 (PASS-USER-01) | INSTRUCTION | ADVICE |

## Actor differences (head term) (1)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-02 | C2 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (9)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PASS-GEN-02 | C3 (PASS-PROC-01) | 7.30 | 7.34, 7.40 | 0.0% |
| PASS-GEN-03 | C3 (PASS-PROC-01) | 7.31 | 7.34, 7.40 | 0.0% |
| PASS-GEN-04 | C3 (PASS-PROC-01) | 7.32, 7.37 | 7.34, 7.40 | 50.0% |
| PASS-PROC-03 | C3 (PASS-PROC-01) | 7.35 | 7.34, 7.40 | 100.0% |
| PASS-PROC-07 | C3 (PASS-PROC-01) | 7.39, 7.45 | 7.34, 7.40 | 50.0% |
| PASS-LOC-02 | C2 (PASS-LOC-02) | 7.17, 7.21 | 7.16, 7.19 | 100.0% |
| PASS-SIDE-03 | C4 (PASS-SIDE-01) | 7.46 | 7.41, 7.42 | 100.0% |
| PASS-BEING-02 | C5 (PASS-USER-01) | 7.49 | 7.47, 7.48 | 100.0% |
| PASS-BEING-03 | C5 (PASS-USER-01) | 7.50 | 7.47, 7.48 | 100.0% |

## Gold vague terms not found (5)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C3 (PASS-PROC-01) | the proper signal | clear way; tap horn when necessary |
| PASS-GEN-06 | C6 (PASS-USER-02) | linger | another driver's blind spot |
| PASS-SIDE-01 | C4 (PASS-SIDE-01) | conditions permit doing so safely | wide enough for two lanes in each direction; slowing/stopped/disabled/left-turning |
| PASS-SIDE-02 | C4 (PASS-SIDE-01) | conditions permit doing so safely | wide enough for two lanes in each direction; slowing/stopped/disabled/left-turning |
| PASS-BEING-03 | C5 (PASS-USER-01) | safely | move as far right as possible if lanes unmarked |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASSER | PASSER |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
