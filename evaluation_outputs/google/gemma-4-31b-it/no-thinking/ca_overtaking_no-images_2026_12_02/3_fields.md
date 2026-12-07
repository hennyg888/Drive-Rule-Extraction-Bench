# Field agreement: ca_overtaking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/ca_overtaking_no-images_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | ca · overtaking · no-images |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 16 of 52 (12 covered, 4 partial), 18 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 77.8% |
| | same polarity (positive vs NOT) | 94.4% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 3 |
| force | exact | 55.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 88.9% |
| | whole actor | 77.8% |
| evidence | block precision · recall · Jaccard | 100.0% · 70.9% · 70.9% |
| | section precision · recall · Jaccard | 100.0% · 83.3% · 83.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 30.0% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 16 (12.5%) |
| | extracted terms with no gold equivalent | 0 of 2 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-MARK-02 | covered | C2 (PASS-MARK-02) | MUST | MUST NOT | same |
| PASS-SIDE-01 | partial (strength) | C12 (PASS-SIDE-01) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C13 (PASS-SIDE-02) | MAY ONLY | MAY | same |
| PASS-SIDE-01 | partial (strength) | C14 (PASS-SIDE-03) | MAY ONLY | MAY | same |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-04 | C10 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-01 | C1 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C2 (PASS-MARK-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C7 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C8 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C9 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-02 | C15 (PASS-SIDE-04) | INSTRUCTION | REQUIREMENT |
| PASS-USER-02 | C17 (PASS-USER-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (2)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-MARK-01 | C1 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C2 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C5 (PASS-GEN-01) | approaching | enough space |
| PASS-GEN-03 | C6 (PASS-GEN-02) | road conditions that may cause other vehicles to move into the PASSER's lane | (none) |
| PASS-MARK-03 | C4 (PASS-MARK-04) | it is safe | (none) |
| PASS-LOC-01 | C7 (PASS-LOC-01) | approaching a hill or curve | (none) |
| PASS-LOC-03 | C9 (PASS-LOC-03) | at crossroads or driveways | (none) |
| PASS-PROC-01 | C11 (PASS-PROC-01) | open highway | (none) |
| PASS-SIDE-01 | C12 (PASS-SIDE-01), C13 (PASS-SIDE-02), C14 (PASS-SIDE-03) | open highway | safe |
| PASS-BEING-10 | C16 (PASS-BEING-01) | it is possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
