# Field agreement: ca_turning_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/ca_turning_full-corpus_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 37 of 85 (23 covered, 14 partial), 40 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 90.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 90.0% |
| | stronger · weaker · not a valid modal | 0 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 2 |
| force | exact | 42.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 96.4% · 43.8% · 43.3% |
| | section precision · recall · Jaccard | 97.3% · 85.6% · 82.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 50.0% · 66.7% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 19 (26.3%) |
| | extracted terms with no gold equivalent | 2 of 7 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-02 | partial (strength) | C2 (TURN-GEN-02) | MUST | SHOULD | weaker |
| TURN-RT-12 | covered | C11 (TURN-RGT-08) | MUST | MAY | weaker |
| TURN-CTL-06 | covered | C14 (TURN-LFT-02) | MUST | MAY | weaker |
| TURN-YLD-03 | partial (condition) | C20 (TURN-LFT-08) | MUST | MAY | weaker |

## Force differences (23)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-01 | C1 (TURN-GEN-01) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-02 | C2 (TURN-GEN-02) | INSTRUCTION | ADVICE |
| TURN-RT-01 | C4 (TURN-RGT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-03 | C32 (TURN-ROW-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-07 | C4 (TURN-RGT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-07 | C7 (TURN-RGT-04) | INSTRUCTION | REQUIREMENT |
| TURN-RT-12 | C11 (TURN-RGT-08) | REQUIREMENT | PERMISSION |
| TURN-LT-01 | C13 (TURN-LFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-07 | C16 (TURN-LFT-04) | INSTRUCTION | REQUIREMENT |
| TURN-LT-09 | C13 (TURN-LFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-09 | C18 (TURN-LFT-06) | INSTRUCTION | REQUIREMENT |
| TURN-LT-12 | C13 (TURN-LFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-12 | C19 (TURN-LFT-07) | INSTRUCTION | REQUIREMENT |
| TURN-CTL-06 | C14 (TURN-LFT-02) | INSTRUCTION | PERMISSION |
| TURN-UT-07 | C26 (TURN-UTURN-06) | INSTRUCTION | REQUIREMENT |
| TURN-UT-08 | C27 (TURN-UTURN-07) | INSTRUCTION | REQUIREMENT |
| TURN-UT-09 | C28 (TURN-UTURN-08) | INSTRUCTION | REQUIREMENT |
| TURN-UT-10 | C29 (TURN-UTURN-09) | INSTRUCTION | REQUIREMENT |
| TURN-UT-11 | C30 (TURN-UTURN-10) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C31 (TURN-ROW-01) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-03 | C20 (TURN-LFT-08) | REQUIREMENT | PERMISSION |
| TURN-USER-01 | C35 (TURN-SPC-03) | INSTRUCTION | REQUIREMENT |
| TURN-RAB-01 | C33 (TURN-SPC-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C2 (TURN-GEN-02) | about 100 feet | (none) |
| TURN-SIG-03 | C3 (TURN-GEN-03) | shortly after | almost through the intersection |
| TURN-SIGNL-01 | C8 (TURN-RGT-05) | it is safe | (none) |
| TURN-SIGNL-03 | C17 (TURN-LFT-05) | it is safe | (none) |
| TURN-UT-03 | C22 (TURN-UTURN-02) | residential district | (none) |
| TURN-USER-01 | C35 (TURN-SPC-03) | approaching | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| LIMIT LINE | LIMIT LINE |
| BUS LANE | PUBLIC TRANSIT BUS LANE |
| NO TURN ON RED SIGN | (no gold equivalent) |
| NO U-TURN SIGN | (no gold equivalent) |
| LIGHT RAIL VEHICLE | LIGHT RAIL VEHICLE |
