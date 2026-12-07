# Field agreement: tx_parking_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/tx_parking_no-handbook_2026_12_01.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | tx · parking · no-handbook |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 8 of 59 (3 covered, 5 partial), 8 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 87.5% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 87.5% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 1 |
| force | exact | 25.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 7 |
| vocabulary | gold terms mapped | 0 of 9 (0.0%) |
| | extracted terms with no gold equivalent | 2 of 2 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-NP-04 | partial (strength) | C17 (PARK-ADVISORY-02) | MUST NOT | SHOULD NOT | weaker |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-02 | C1 (PARK-NOT-ALLOWED-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-01 | C2 (PARK-NOT-ALLOWED-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C6 (PARK-NOT-ALLOWED-06) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C4 (PARK-NOT-ALLOWED-04) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C5 (PARK-NOT-ALLOWED-05) | INSTRUCTION | REQUIREMENT |
| PARK-NP-04 | C17 (PARK-ADVISORY-02) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (2)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-NPSS-02 | C1 (PARK-NOT-ALLOWED-01) | or the like | (none) |
| PARK-NP-04 | C17 (PARK-ADVISORY-02) | interferes with | areas where it may obstruct emergency vehicles |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| STANDING AREA | (no gold equivalent) |
| NO STANDING ZONE | (no gold equivalent) |
