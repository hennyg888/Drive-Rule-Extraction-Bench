# Field agreement: ca_turning_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/ca_turning_no-images_2026_12_02.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | ca · turning · no-images |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 37 of 85 (24 covered, 13 partial), 37 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 97.3% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 97.3% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 1 |
| force | exact | 75.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 84.7% · 55.3% · 52.0% |
| | section precision · recall · Jaccard | 89.2% · 89.2% · 83.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 19 (15.8%) |
| | extracted terms with no gold equivalent | 0 of 3 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-02 | partial (strength) | C5 (TURN-RGT-02) | MUST | SHOULD | weaker |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-02 | C5 (TURN-RGT-02) | INSTRUCTION | ADVICE |
| TURN-RT-05 | C3 (TURN-GEN-03) | REQUIREMENT | INSTRUCTION |
| TURN-LT-04 | C3 (TURN-GEN-03) | REQUIREMENT | INSTRUCTION |
| TURN-CTL-06 | C14 (TURN-LFT-04) | INSTRUCTION | REQUIREMENT |
| TURN-UT-07 | C23 (TURN-UTN-07) | INSTRUCTION | REQUIREMENT |
| TURN-UT-09 | C24 (TURN-UTN-08) | INSTRUCTION | REQUIREMENT |
| TURN-UT-10 | C25 (TURN-UTN-09) | INSTRUCTION | REQUIREMENT |
| TURN-UT-11 | C26 (TURN-UTN-10) | INSTRUCTION | REQUIREMENT |
| TURN-UT-12 | C27 (TURN-UTN-11) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-SIG-01 | C1 (TURN-GEN-01) | 9.28, 9.33, 9.38 | 10.115, 10.93 | 0.0% |

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C1 (TURN-GEN-01) | about 100 feet | (none) |
| TURN-RT-01 | C4 (TURN-RGT-01) | close to | (none) |
| TURN-LT-07 | C15 (TURN-LFT-05) | safe to start the turn | (none) |
| TURN-CTL-05 | C13 (TURN-LFT-03) | when it is safe | (none) |
| TURN-SIGNL-01 | C8 (TURN-RGT-05) | it is safe | (none) |
| TURN-SIGNL-03 | C16 (TURN-LFT-06) | it is safe | (none) |
| TURN-SIGNL-05 | C29 (TURN-SIG-02) | with caution | (none) |
| TURN-UT-03 | C19 (TURN-UTN-03) | residential district | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| LIMIT LINE | LIMIT LINE |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
