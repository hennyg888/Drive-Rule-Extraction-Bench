# Field agreement: tx_overtaking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 11 of 58 (3 covered, 8 partial), 11 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 100.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 0 |
| force | exact | 72.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 72.7% |
| | whole actor | 72.7% |
| evidence | block precision · recall · Jaccard | 0.0% · 0.0% · 0.0% |
| | section precision · recall · Jaccard | 77.3% · 90.9% · 68.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 21.4% · 16.7% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 16 (12.5%) |
| | extracted terms with no gold equivalent | 1 of 3 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (0)

None.

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-LOC-02 | C2 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C3 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C3 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (3)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-02 | C2 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C3 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-04 | C3 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (11)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PASS-GEN-04 | C5 (PASS-PROC-01) | 7.32, 7.37 | 7.34 | 50.0% |
| PASS-GEN-06 | C7 (PASS-PROC-03) | 10.48, 7.53 | 7.52 | 50.0% |
| PASS-PROC-01 | C5 (PASS-PROC-01) | 7.35 | 7.34 | 100.0% |
| PASS-PROC-02 | C5 (PASS-PROC-01) | 7.35 | 7.34 | 100.0% |
| PASS-PROC-03 | C5 (PASS-PROC-01) | 7.35 | 7.34 | 100.0% |
| PASS-LOC-02 | C2 (PASS-LOC-02) | 7.17, 7.21 | 7.16, 8.21 | 100.0% |
| PASS-LOC-03 | C3 (PASS-LOC-03) | 7.17, 7.22 | 7.16, 8.21 | 100.0% |
| PASS-LOC-04 | C3 (PASS-LOC-03) | 7.17, 7.23 | 7.16, 8.21 | 100.0% |
| PASS-SIDE-01 | C4 (PASS-SIDE-01) | 7.42, 7.43, 7.44 | 7.16, 7.41 | 100.0% |
| PASS-SIDE-02 | C4 (PASS-SIDE-01) | 7.42, 7.45 | 7.16, 7.41 | 100.0% |
| PASS-BEING-02 | C6 (PASS-PROC-02) | 7.49 | 7.47 | 100.0% |

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-06 | C7 (PASS-PROC-03) | linger | (none) |
| PASS-PROC-01 | C5 (PASS-PROC-01) | see ahead clearly | keep distance; tap horn when necessary |
| PASS-PROC-02 | C5 (PASS-PROC-01) | the roadway is clear | keep distance; tap horn when necessary |
| PASS-LOC-03 | C3 (PASS-LOC-03) | hill; curve; vision is limited | (none) |
| PASS-SIDE-01 | C4 (PASS-SIDE-01) | conditions permit doing so safely | wide enough for two or more lanes in each direction |
| PASS-SIDE-02 | C4 (PASS-SIDE-01) | conditions permit doing so safely | wide enough for two or more lanes in each direction |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASSER | PASSER |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| NO PASSING ZONE | NO-PASSING ZONE |
