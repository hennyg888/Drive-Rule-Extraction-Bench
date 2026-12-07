# Field agreement: tx_parking_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/tx_parking_no-handbook_2026_12_01.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | tx · parking · no-handbook |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 14 of 59 (3 covered, 11 partial), 22 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 100.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 0 |
| force | exact | 27.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 1 of 9 (11.1%) |
| | extracted terms with no gold equivalent | 0 of 1 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (0)

None.

## Force differences (16)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-02 | C10 (PARK-LOC-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C17 (PARK-LOC-08) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C21 (PARK-LOC-12) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C14 (PARK-LOC-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C18 (PARK-LOC-09) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C22 (PARK-LOC-13) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C25 (PARK-LOC-16) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-07 | C16 (PARK-LOC-07) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-07 | C19 (PARK-LOC-10) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-07 | C23 (PARK-LOC-14) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C11 (PARK-LOC-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C13 (PARK-LOC-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C12 (PARK-LOC-03) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C16 (PARK-LOC-07) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-01 | C1 (PARK-GEN-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-01 | C2 (PARK-GEN-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-NPSS-02 | C10 (PARK-LOC-01), C17 (PARK-LOC-08), C21 (PARK-LOC-12) | or the like | (none) |
| PARK-NPSS-03 | C14 (PARK-LOC-05), C18 (PARK-LOC-09), C22 (PARK-LOC-13) | or the like | (none) |
| PARK-NPSS-06 | C25 (PARK-LOC-16) | or the like | (none) |
| PARK-NPSS-08 | C34 (PARK-SIGN-02) | or the like | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
