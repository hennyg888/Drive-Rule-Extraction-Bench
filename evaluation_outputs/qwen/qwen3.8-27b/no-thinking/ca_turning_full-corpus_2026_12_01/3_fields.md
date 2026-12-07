# Field agreement: ca_turning_full-corpus_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/ca_turning_full-corpus_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 33 of 85 (21 covered, 12 partial), 41 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 85.4% |
| | same polarity (positive vs NOT) | 95.1% |
| | same strength (MUST > SHOULD > MAY) | 90.2% |
| | stronger · weaker · not a valid modal | 0 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 6 |
| force | exact | 68.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 90.3% · 44.0% · 42.6% |
| | section precision · recall · Jaccard | 95.5% · 81.1% · 79.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 36.4% · 66.7% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 19 (10.5%) |
| | extracted terms with no gold equivalent | 0 of 2 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-02 | partial (strength) | C2 (TURN-RGT-02) | MUST | SHOULD | weaker |
| TURN-RT-05 | partial (condition) | C10 (TURN-RGT-10) | MUST | MAY | weaker |
| TURN-LT-06 | partial (exception) | C17 (TURN-LFT-07) | MUST | MUST NOT | same |
| TURN-LT-06 | partial (exception) | C33 (TURN-GEN-04) | MUST | MAY | weaker |
| TURN-LT-06 | partial (exception) | C34 (TURN-GEN-05) | MUST | MAY | weaker |
| TURN-LT-07 | partial (action) | C17 (TURN-LFT-07) | MUST | MUST NOT | same |

## Force differences (13)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-02 | C2 (TURN-RGT-02) | INSTRUCTION | ADVICE |
| TURN-RT-05 | C5 (TURN-RGT-05) | REQUIREMENT | INSTRUCTION |
| TURN-RT-05 | C10 (TURN-RGT-10) | REQUIREMENT | PERMISSION |
| TURN-LT-04 | C15 (TURN-LFT-05) | REQUIREMENT | INSTRUCTION |
| TURN-LT-06 | C33 (TURN-GEN-04) | INSTRUCTION | PERMISSION |
| TURN-LT-06 | C34 (TURN-GEN-05) | INSTRUCTION | PERMISSION |
| TURN-UT-07 | C24 (TURN-UTN-06) | INSTRUCTION | REQUIREMENT |
| TURN-UT-08 | C25 (TURN-UTN-07) | INSTRUCTION | REQUIREMENT |
| TURN-UT-09 | C26 (TURN-UTN-08) | INSTRUCTION | REQUIREMENT |
| TURN-UT-10 | C27 (TURN-UTN-09) | INSTRUCTION | REQUIREMENT |
| TURN-UT-11 | C28 (TURN-UTN-10) | INSTRUCTION | REQUIREMENT |
| TURN-UT-12 | C29 (TURN-UTN-11) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C31 (TURN-GEN-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-SIG-01 | C4 (TURN-RGT-04), C14 (TURN-LFT-04) | 9.28, 9.33, 9.38 | 10.115, 10.93 | 0.0% |

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-RT-01 | C1 (TURN-RGT-01) | close to | (none) |
| TURN-LT-01 | C11 (TURN-LFT-01) | close to | (none) |
| TURN-LT-07 | C17 (TURN-LFT-07) | safe to start the turn | too soon |
| TURN-LT-11 | C33 (TURN-GEN-04), C34 (TURN-GEN-05) | any lane that is open | (none) |
| TURN-SIGNL-01 | C7 (TURN-RGT-07) | it is safe | (none) |
| TURN-SIGNL-03 | C18 (TURN-LFT-08) | it is safe | (none) |
| TURN-UT-03 | C20 (TURN-UTN-02) | residential district | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| LIMIT LINE | LIMIT LINE |
| U-TURN | U-TURN |
