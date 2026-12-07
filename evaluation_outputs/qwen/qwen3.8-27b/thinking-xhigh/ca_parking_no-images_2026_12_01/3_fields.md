# Field agreement: ca_parking_no-images_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_parking_no-images_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · parking · no-images |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 47 of 64 (41 covered, 6 partial), 55 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 90.9% |
| | same polarity (positive vs NOT) | 96.4% |
| | same strength (MUST > SHOULD > MAY) | 92.7% |
| | stronger · weaker · not a valid modal | 0 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 2 |
| force | exact | 92.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 91.1% · 73.3% · 64.8% |
| | section precision · recall · Jaccard | 100.0% · 98.9% · 98.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 66.7% · 80.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 6 (16.7%) |
| | extracted terms with no gold equivalent | 0 of 1 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-PAR-05 | covered | C15 (PARK-PAR-10) | MUST | MAY | weaker |
| PARK-CURB-02 | covered | C27 (PARK-CURB-02) | MUST | MAY ONLY | weaker |
| PARK-CURB-03 | covered | C29 (PARK-CURB-04) | MUST | MUST NOT | same |
| PARK-CURB-06 | partial (condition) | C32 (PARK-CURB-07) | MUST NOT | MAY ONLY | weaker |
| PARK-EMER-13 | partial (strength) | C54 (PARK-WEA-02) | MUST | SHOULD | weaker |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-PAR-05 | C15 (PARK-PAR-10) | INSTRUCTION | PERMISSION |
| PARK-CURB-02 | C27 (PARK-CURB-02) | INSTRUCTION | PERMISSION |
| PARK-CURB-06 | C32 (PARK-CURB-07) | INSTRUCTION | PERMISSION |
| PARK-EMER-13 | C54 (PARK-WEA-02) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-PAR-05 | C14 (PARK-PAR-09), C15 (PARK-PAR-10) | if needed | (none) |
| PARK-CURB-01 | C26 (PARK-CURB-01) | only long enough to pick up or drop off passengers | (none) |
| PARK-CURB-04 | C30 (PARK-CURB-05) | usually | (none) |
| PARK-EMER-07 | C51 (PARK-FRE-06), C46 (PARK-FRE-01) | emergency | not enough space; safely stay away |
| PARK-EMER-13 | C54 (PARK-WEA-02) | wait for conditions to improve | too thick to drive safely |
| PARK-EMER-14 | C53 (PARK-WEA-01) | high winds | if it is safer |
| PARK-EMER-15 | C50 (PARK-FRE-05) | not enough space; safely stay away | as soon as possible |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
