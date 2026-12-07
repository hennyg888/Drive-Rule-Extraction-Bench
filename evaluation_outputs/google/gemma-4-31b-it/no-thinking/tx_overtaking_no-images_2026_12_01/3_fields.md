# Field agreement: tx_overtaking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 27 of 58 (19 covered, 8 partial), 30 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 70.0% |
| | same polarity (positive vs NOT) | 90.0% |
| | same strength (MUST > SHOULD > MAY) | 86.7% |
| | stronger · weaker · not a valid modal | 1 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 8 |
| force | exact | 70.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 100.0% · 81.5% · 81.5% |
| | section precision · recall · Jaccard | 100.0% · 90.7% · 90.7% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 27.1% · 71.4% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 16 (18.8%) |
| | extracted terms with no gold equivalent | 1 of 4 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-05 | partial (strength) | C4 (PASS-GEN-04) | SHOULD NOT | MUST | stronger |
| PASS-GEN-06 | partial (strength) | C25 (PASS-BLIND-01) | MUST | SHOULD NOT | weaker |
| PASS-SIDE-01 | partial (strength) | C16 (PASS-SIDE-01) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C17 (PASS-SIDE-02) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C18 (PASS-SIDE-03) | MAY ONLY | MAY | same |
| PASS-SIDE-02 | partial (strength) | C19 (PASS-SIDE-04) | MAY ONLY | MAY | same |
| PASS-USER-05 | partial (strength) | C26 (PASS-USER-01) | MUST | SHOULD | weaker |
| PASS-USER-06 | partial (strength) | C27 (PASS-USER-02) | MUST | SHOULD | weaker |
| PASS-USER-07 | covered | C28 (PASS-USER-03) | MUST NOT | MUST | same |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-05 | C4 (PASS-GEN-04) | ADVICE | INSTRUCTION |
| PASS-GEN-06 | C25 (PASS-BLIND-01) | INSTRUCTION | ADVICE |
| PASS-LOC-01 | C6 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C7 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C8 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C9 (PASS-LOC-05) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-03 | C20 (PASS-SIDE-05) | INSTRUCTION | REQUIREMENT |
| PASS-USER-05 | C26 (PASS-USER-01) | INSTRUCTION | ADVICE |
| PASS-USER-06 | C27 (PASS-USER-02) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (12)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C2 (PASS-GEN-02) | the proper signal | (none) |
| PASS-GEN-04 | C3 (PASS-GEN-03) | it is necessary | (none) |
| PASS-GEN-06 | C25 (PASS-BLIND-01) | linger | (none) |
| PASS-PROC-02 | C10 (PASS-PROC-01) | the roadway is clear | enough distance to see ahead clearly |
| PASS-PROC-04 | C11 (PASS-PROC-02) | well ahead | (none) |
| PASS-PROC-06 | C13 (PASS-PROC-04), C14 (PASS-PROC-05) | safely cleared | (none) |
| PASS-LOC-03 | C8 (PASS-LOC-04) | hill; curve | vision is limited |
| PASS-SIDE-02 | C19 (PASS-SIDE-04) | conditions permit doing so safely | (none) |
| PASS-USER-06 | C27 (PASS-USER-02) | as quickly as possible | (none) |
| PASS-USER-08 | C29 (PASS-USER-04) | having passed a TRUCK | (none) |
| PASS-BEING-03 | C23 (PASS-BEING-03) | safely; as far to the right as possible | (none) |
| PASS-BEING-04 | C24 (PASS-BEING-04) | as safe and easy as possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| NO PASSING ZONE | NO-PASSING ZONE |
| TWO-LANE ROAD | (no gold equivalent) |
