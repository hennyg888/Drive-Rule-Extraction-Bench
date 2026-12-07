# Field agreement: ca_overtaking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/ca_overtaking_no-images_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | ca · overtaking · no-images |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 21 of 52 (13 covered, 8 partial), 22 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 54.5% |
| | same polarity (positive vs NOT) | 77.3% |
| | same strength (MUST > SHOULD > MAY) | 72.7% |
| | stronger · weaker · not a valid modal | 1 · 5 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 6 |
| force | exact | 31.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 90.9% |
| | whole actor | 90.9% |
| evidence | block precision · recall · Jaccard | 95.2% · 64.0% · 64.0% |
| | section precision · recall · Jaccard | 100.0% · 89.7% · 89.7% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 53.8% · 88.9% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 16 (25.0%) |
| | extracted terms with no gold equivalent | 0 of 4 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (10)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-01 | partial (strength) | C9 (PASS-PROC-02) | MUST | SHOULD | weaker |
| PASS-GEN-02 | covered | C10 (PASS-PROC-03) | SHOULD NOT | SHOULD | same |
| PASS-GEN-05 | partial (strength) | C8 (PASS-PROC-01) | SHOULD | MUST | stronger |
| PASS-MARK-02 | covered | C2 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-USER-03 | partial (strength) | C15 (PASS-USER-02) | MUST | SHOULD NOT | weaker |
| PASS-USER-07 | partial (strength) | C16 (PASS-USER-03) | MUST | MAY | weaker |
| PASS-USER-08 | covered | C18 (PASS-USER-05) | MUST | MUST NOT | same |
| PASS-USER-09 | partial (strength) | C19 (PASS-USER-06) | MUST | SHOULD | weaker |
| PASS-USER-19 | covered | C18 (PASS-USER-05) | MUST | MUST NOT | same |
| PASS-BEING-01 | partial (strength) | C20 (PASS-BEING-01) | MUST | SHOULD | weaker |

## Force differences (15)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C9 (PASS-PROC-02) | REQUIREMENT | ADVICE |
| PASS-GEN-04 | C11 (PASS-PROC-04) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-05 | C8 (PASS-PROC-01) | ADVICE | INSTRUCTION |
| PASS-MARK-01 | C1 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C2 (PASS-MARK-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C4 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C5 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C6 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-02 | C7 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-USER-02 | C14 (PASS-USER-01) | INSTRUCTION | REQUIREMENT |
| PASS-USER-03 | C15 (PASS-USER-02) | INSTRUCTION | ADVICE |
| PASS-USER-07 | C16 (PASS-USER-03) | INSTRUCTION | PERMISSION |
| PASS-USER-09 | C19 (PASS-USER-06) | INSTRUCTION | ADVICE |
| PASS-USER-19 | C18 (PASS-USER-05) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C20 (PASS-BEING-01) | INSTRUCTION | ADVICE |

## Actor differences (head term) (2)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-MARK-01 | C1 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C2 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PASS-USER-19 | C18 (PASS-USER-05) | 13.110, 13.112, 13.114 | 13.115 | 100.0% |

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C9 (PASS-PROC-02) | approaching | enough space |
| PASS-LOC-01 | C4 (PASS-LOC-01) | approaching a hill or curve | (none) |
| PASS-LOC-03 | C6 (PASS-LOC-03) | at crossroads or driveways | (none) |
| PASS-PROC-01 | C12 (PASS-PROC-05) | open highway | (none) |
| PASS-SIDE-01 | C13 (PASS-SIDE-01) | open highway | safely pass |
| PASS-USER-07 | C16 (PASS-USER-03) | safely | space |
| PASS-USER-19 | C18 (PASS-USER-05) | leave space | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASSER | PASSER |
| BICYCLIST | BICYCLIST |
| LARGE VEHICLE | LARGE VEHICLE |
| PASSING LANE | PASSING LANE |
