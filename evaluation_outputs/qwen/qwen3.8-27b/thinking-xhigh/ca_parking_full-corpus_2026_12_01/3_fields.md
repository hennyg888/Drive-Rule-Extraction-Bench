# Field agreement: ca_parking_full-corpus_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | ca · parking · full-corpus |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 53 of 64 (41 covered, 12 partial), 57 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 86.0% |
| | same polarity (positive vs NOT) | 96.5% |
| | same strength (MUST > SHOULD > MAY) | 87.7% |
| | stronger · weaker · not a valid modal | 2 · 5 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 4 |
| force | exact | 61.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 95.3% · 73.4% · 72.3% |
| | section precision · recall · Jaccard | 100.0% · 96.9% · 96.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 41.7% · 71.4% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 2 of 6 (33.3%) |
| | extracted terms with no gold equivalent | 2 of 4 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (8)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-PAR-07 | partial (strength) | C22 (PARK-PROC-06) | SHOULD | MUST | stronger |
| PARK-HILL-06 | partial (strength) | C33 (PARK-HILL-04) | SHOULD | MUST | stronger |
| PARK-CURB-01 | covered | C35 (PARK-CURB-01) | MUST | MAY ONLY | weaker |
| PARK-CURB-02 | covered | C36 (PARK-CURB-02) | MUST | MAY ONLY | weaker |
| PARK-CURB-03 | covered | C37 (PARK-CURB-03) | MUST | MAY ONLY | weaker |
| PARK-CURB-03 | covered | C38 (PARK-CURB-04) | MUST | MUST NOT | same |
| PARK-CURB-06 | partial (condition) | C41 (PARK-CURB-07) | MUST NOT | MAY ONLY | weaker |
| PARK-EMER-13 | partial (strength) | C7 (PARK-STOP-07) | MUST | SHOULD | weaker |

## Force differences (22)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-PAR-07 | C22 (PARK-PROC-06) | ADVICE | INSTRUCTION |
| PARK-HILL-06 | C33 (PARK-HILL-04) | ADVICE | INSTRUCTION |
| PARK-CURB-01 | C35 (PARK-CURB-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-02 | C36 (PARK-CURB-02) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-03 | C37 (PARK-CURB-03) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-05 | C40 (PARK-CURB-06) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C41 (PARK-CURB-07) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C40 (PARK-CURB-06) | INSTRUCTION | REQUIREMENT |
| PARK-PROH-01 | C42 (PARK-NOP-01) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-02 | C43 (PARK-NOP-02) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-03 | C44 (PARK-NOP-03) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-04 | C45 (PARK-NOP-04) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-05 | C46 (PARK-NOP-05) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-06 | C47 (PARK-NOP-06) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-07 | C48 (PARK-NOP-07) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-08 | C49 (PARK-NOP-08) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-09 | C50 (PARK-NOP-09) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-10 | C51 (PARK-NOP-10) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-11 | C52 (PARK-NOP-11) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-12 | C53 (PARK-NOP-12) | REQUIREMENT | INSTRUCTION |
| PARK-PROH-13 | C54 (PARK-NOP-13) | REQUIREMENT | INSTRUCTION |
| PARK-EMER-13 | C7 (PARK-STOP-07) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (13)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-06 | C24 (PARK-PROC-08) | look carefully | when safe |
| PARK-PAR-05 | C22 (PARK-PROC-06) | if needed | (none) |
| PARK-CURB-01 | C35 (PARK-CURB-01) | only long enough to pick up or drop off passengers | (none) |
| PARK-CURB-04 | C39 (PARK-CURB-05) | usually | (none) |
| PARK-PROH-13 | C54 (PARK-NOP-13) | specifically permitted | in an emergency |
| PARK-EMER-03 | C3 (PARK-STOP-03) | where people can see the DRIVER and the vehicle from behind | (none) |
| PARK-EMER-04 | C4 (PARK-STOP-04) | just over a hill or just around a curve | (none) |
| PARK-EMER-05 | C8 (PARK-STOP-08) | safely | (none) |
| PARK-EMER-07 | C6 (PARK-STOP-06), C11 (PARK-STOP-11) | emergency; not enough space | an area to safely stay away from freeway lanes |
| PARK-EMER-13 | C7 (PARK-STOP-07) | wait for conditions to improve | too thick to drive safely |
| PARK-EMER-14 | C14 (PARK-STOP-14) | high winds; when it is safer to do so | pulling over is safer |
| PARK-EMER-15 | C9 (PARK-STOP-09) | as soon as the DRIVER can; not enough space; safely stay away | (none) |
| PARK-EMER-16 | C13 (PARK-STOP-13) | not enough space | an area to safely stay away from freeway lanes |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| BICYCLE LANE | (no gold equivalent) |
| BUS LANE | (no gold equivalent) |
| SAFETY ZONE | SAFETY ZONE |
