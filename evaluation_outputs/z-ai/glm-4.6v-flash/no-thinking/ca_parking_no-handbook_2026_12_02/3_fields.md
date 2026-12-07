# Field agreement: ca_parking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/ca_parking_no-handbook_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | ca · parking · no-handbook |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 3 of 64 (0 covered, 3 partial), 4 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 75.0% |
| | same polarity (positive vs NOT) | 75.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 1 |
| force | exact | 50.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | n/a · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 3 |
| vocabulary | gold terms mapped | 0 of 6 (0.0%) |
| | extracted terms with no gold equivalent | 3 of 3 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-CURB-06 | partial (exception) | C11 (PARK-PERMIT-11) | MUST NOT | MUST | same |

## Force differences (2)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-CURB-06 | C10 (PARK-PROHIB-10) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C11 (PARK-PERMIT-11) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (0)

None.

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| STOPPING | (no gold equivalent) |
| STANDING | (no gold equivalent) |
| PARKING | (no gold equivalent) |
