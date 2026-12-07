# Field agreement: mto_parking_no-handbook_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/mto_parking_no-handbook_2026_12_04.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | mto · parking · no-handbook |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 8 of 90 (5 covered, 3 partial), 11 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 100.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 0 |
| force | exact | 36.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 5 |
| vocabulary | gold terms mapped | 2 of 11 (18.2%) |
| | extracted terms with no gold equivalent | 7 of 9 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (0)

None.

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-LOC-04 | C1 (PRK-LOC-01) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-04 | C2 (PRK-LOC-02) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-04 | C4 (PRK-LOC-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-05 | C5 (PRK-DIST-01) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-08 | C7 (PRK-DIST-03) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-10 | C8 (PRK-DIST-04) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-11 | C14 (PRK-GEN-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (1)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-11 | C14 (PRK-GEN-02) | get in the way of | obstruct traffic |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| STOP | (no gold equivalent) |
| PARK | PARK |
| STAND | (no gold equivalent) |
| FIRE HYDRANT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| DRIVEWAY | (no gold equivalent) |
| BUS STOP | (no gold equivalent) |
| SIDEWALK | (no gold equivalent) |
| RAILWAY CROSSING | (no gold equivalent) |
