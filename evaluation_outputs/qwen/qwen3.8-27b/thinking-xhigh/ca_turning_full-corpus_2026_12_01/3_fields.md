# Field agreement: ca_turning_full-corpus_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_turning_full-corpus_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 64 of 85 (45 covered, 19 partial), 67 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 91.0% |
| | same polarity (positive vs NOT) | 94.0% |
| | same strength (MUST > SHOULD > MAY) | 92.5% |
| | stronger · weaker · not a valid modal | 2 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 2 |
| force | exact | 85.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 91.1% · 59.7% · 56.0% |
| | section precision · recall · Jaccard | 98.4% · 89.6% · 89.4% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 47.4% · 81.8% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 8 of 19 (42.1%) |
| | extracted terms with no gold equivalent | 2 of 10 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (6)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-10 | covered | C52 (TURN-MK-05) | MAY | MUST NOT | stronger |
| TURN-RT-11 | covered | C24 (TURN-RGT-09) | MAY | MUST | stronger |
| TURN-CTL-01 | covered | C50 (TURN-MK-03) | MUST NOT | MAY ONLY | weaker |
| TURN-CTL-02 | covered | C50 (TURN-MK-03) | MUST | MAY ONLY | weaker |
| TURN-BIKE-01 | partial (strength) | C18 (TURN-RGT-03) | MUST NOT | MAY | weaker |
| TURN-BIKE-01 | partial (strength) | C54 (TURN-MK-07) | MUST NOT | MUST | same |

## Force differences (10)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-05 | C4 (TURN-GEN-04) | REQUIREMENT | INSTRUCTION |
| TURN-RT-10 | C52 (TURN-MK-05) | PERMISSION | REQUIREMENT |
| TURN-RT-11 | C24 (TURN-RGT-09) | PERMISSION | REQUIREMENT |
| TURN-LT-04 | C4 (TURN-GEN-04) | REQUIREMENT | INSTRUCTION |
| TURN-CTL-01 | C50 (TURN-MK-03) | INSTRUCTION | PERMISSION |
| TURN-CTL-02 | C50 (TURN-MK-03) | INSTRUCTION | PERMISSION |
| TURN-YLD-01 | C5 (TURN-GEN-05) | REQUIREMENT | INSTRUCTION |
| TURN-USER-02 | C67 (TURN-TRK-02) | INSTRUCTION | REQUIREMENT |
| TURN-BIKE-01 | C18 (TURN-RGT-03) | REQUIREMENT | PERMISSION |
| TURN-BIKE-01 | C54 (TURN-MK-07) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-03 | C3 (TURN-GEN-03) | shortly after; almost through | (none) |
| TURN-RT-01 | C16 (TURN-RGT-01) | close to | (none) |
| TURN-LT-01 | C26 (TURN-LFT-02) | close to | (none) |
| TURN-LT-06 | C31 (TURN-LFT-07) | too soon | (none) |
| TURN-LT-08 | C33 (TURN-LFT-09) | smoothly | (none) |
| TURN-LT-11 | C58 (TURN-TYP-04), C61 (TURN-TYP-07) | any lane that is open | (none) |
| TURN-UT-03 | C38 (TURN-UTR-03) | residential district | (none) |
| TURN-USER-01 | C66 (TURN-TRK-01) | approaching | (none) |
| TURN-BIKE-02 | C19 (TURN-RGT-04) | when it is safe | (none) |
| TURN-BIKE-03 | C53 (TURN-MK-06) | safely; in the path toward the turn | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | BICYCLIST |
| U-TURN | U-TURN |
| LIMIT LINE | LIMIT LINE |
| CENTER TURN LANE | CENTER LEFT TURN LANE |
| DOUBLE SOLID YELLOW LINES | (no gold equivalent) |
| BICYCLE LANE | BIKE LANE |
| BUS LANE | PUBLIC TRANSIT BUS LANE |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| PROTECTED TURN | (no gold equivalent) |
