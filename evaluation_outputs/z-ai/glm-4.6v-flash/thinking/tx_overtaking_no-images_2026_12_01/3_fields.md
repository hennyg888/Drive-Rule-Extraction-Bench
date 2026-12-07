# Field agreement: tx_overtaking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/tx_overtaking_no-images_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | tx · overtaking · no-images |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 8 of 58 (4 covered, 4 partial), 8 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 87.5% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 87.5% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 1 |
| force | exact | 75.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 75.0% · 44.2% · 44.2% |
| | section precision · recall · Jaccard | 100.0% · 85.4% · 85.4% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 12.5% · 33.3% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 16 (18.8%) |
| | extracted terms with no gold equivalent | 2 of 5 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-BEING-03 | partial (strength) | C7 (PASS-USER-03) | MUST | SHOULD | weaker |

## Force differences (2)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-LOC-02 | C1 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C2 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (2)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| PASS-LOC-02 | C1 (PASS-LOC-01) | 7.17, 7.21 | 7.19 | 100.0% |
| PASS-SIDE-02 | C4 (PASS-SIDE-01) | 7.42, 7.45 | 7.43 | 100.0% |

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-LOC-03 | C2 (PASS-LOC-02) | hill; curve; vision is limited | (none) |
| PASS-SIDE-01 | C4 (PASS-SIDE-01) | conditions permit doing so safely | wide enough for two or more lanes in each direction |
| PASS-SIDE-02 | C4 (PASS-SIDE-01) | conditions permit doing so safely | wide enough for two or more lanes in each direction |
| PASS-BEING-03 | C7 (PASS-USER-03) | safely | move as far to the right as possible |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| LEFT LANE | (no gold equivalent) |
| RIGHT LANE | (no gold equivalent) |
| NO PASSING ZONE | NO-PASSING ZONE |
