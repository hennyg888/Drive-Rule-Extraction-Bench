# Field agreement: ca_overtaking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/ca_overtaking_no-images_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | ca · overtaking · no-images |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 7 of 52 (5 covered, 2 partial), 7 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 100.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 0 |
| force | exact | 57.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 71.4% |
| | same head term (after vocabulary mapping) | 71.4% |
| | whole actor | 71.4% |
| evidence | block precision · recall · Jaccard | 100.0% · 59.8% · 59.8% |
| | section precision · recall · Jaccard | 100.0% · 76.2% · 76.2% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 16 (6.2%) |
| | extracted terms with no gold equivalent | 1 of 2 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (0)

None.

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-04 | C2 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C1 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-02 | C4 (PASS-PROC-03) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (2)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-BEING-01 | C6 (PASS-BEING-01) | DRIVER | DRIVEN VEHICLE | no (DRIVER vs DRIVEN VEHICLE) |
| PASS-BEING-10 | C6 (PASS-BEING-01) | DRIVER | DRIVEN VEHICLE | no (DRIVER vs DRIVEN VEHICLE) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (5)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-04 | C2 (PASS-PROC-02) | enough space | (none) |
| PASS-LOC-02 | C1 (PASS-LOC-01) | other hazardous area | (none) |
| PASS-PROC-01 | C5 (PASS-PROC-01) | open highway | (none) |
| PASS-SIDE-01 | C3 (PASS-SIDE-01) | safely; open highway | (none) |
| PASS-BEING-10 | C6 (PASS-BEING-01) | it is possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASSER | PASSER |
| DRIVEN VEHICLE | (no gold equivalent) |
