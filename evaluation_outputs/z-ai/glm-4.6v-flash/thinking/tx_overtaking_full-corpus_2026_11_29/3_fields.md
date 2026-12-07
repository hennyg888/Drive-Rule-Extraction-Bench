# Field agreement: tx_overtaking_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/tx_overtaking_full-corpus_2026_11_29.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | tx · overtaking · full-corpus |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 13 of 58 (8 covered, 5 partial), 13 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 76.9% |
| | same polarity (positive vs NOT) | 92.3% |
| | same strength (MUST > SHOULD > MAY) | 84.6% |
| | stronger · weaker · not a valid modal | 1 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 2 |
| force | exact | 46.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 53.8% |
| | whole actor | 53.8% |
| evidence | block precision · recall · Jaccard | 92.3% · 62.2% · 62.2% |
| | section precision · recall · Jaccard | 100.0% · 88.5% · 88.5% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 16 (12.5%) |
| | extracted terms with no gold equivalent | 1 of 3 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (3)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-04 | partial (strength) | C5 (PASS-PROC-02) | MUST | MAY | weaker |
| PASS-GEN-05 | partial (strength) | C6 (PASS-PROC-03) | SHOULD NOT | MUST NOT | stronger |
| PASS-GEN-06 | covered | C12 (PASS-BLINDSPOT-01) | MUST | MUST NOT | same |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-02 | C7 (PASS-PROC-04) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-03 | C4 (PASS-PROC-01) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-05 | C6 (PASS-PROC-03) | ADVICE | INSTRUCTION |
| PASS-GEN-06 | C12 (PASS-BLINDSPOT-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C1 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C2 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C3 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (6)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-02 | C1 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C2 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-04 | C3 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-BEING-01 | C9 (PASS-BEING-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-BEING-02 | C10 (PASS-BEING-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-BEING-03 | C11 (PASS-BEING-03) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PASS-SIDE-02 | C8 (PASS-SIDE-01) | 7.42, 7.45 | 7.43 | 100.0% |

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-02 | C7 (PASS-PROC-04) | the way is clear | (none) |
| PASS-GEN-03 | C4 (PASS-PROC-01) | the proper signal | (none) |
| PASS-GEN-04 | C5 (PASS-PROC-02) | it is necessary | (none) |
| PASS-GEN-05 | C6 (PASS-PROC-03) | too quickly | (none) |
| PASS-GEN-06 | C12 (PASS-BLINDSPOT-01) | linger | (none) |
| PASS-LOC-03 | C2 (PASS-LOC-02) | hill; curve; vision is limited | (none) |
| PASS-SIDE-01 | C8 (PASS-SIDE-01) | conditions permit doing so safely | (none) |
| PASS-SIDE-02 | C8 (PASS-SIDE-01) | conditions permit doing so safely | (none) |
| PASS-BEING-03 | C11 (PASS-BEING-03) | safely; as far to the right as possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASSER | PASSER |
| NO PASSING ZONE | NO-PASSING ZONE |
| LEFT LANE FOR PASSING ONLY | (no gold equivalent) |
