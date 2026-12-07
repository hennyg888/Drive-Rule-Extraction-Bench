# Field agreement: ca_overtaking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/ca_overtaking_no-handbook_2026_12_02.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | ca · overtaking · no-handbook |
| Gold set | `gold_set/ca/overtaking/gold_set.json` |
| Matched gold rules | 4 of 52 (1 covered, 3 partial), 4 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 100.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 0 |
| force | exact | 25.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 50.0% |
| | whole actor | 50.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 2 of 16 (12.5%) |
| | extracted terms with no gold equivalent | 3 of 5 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (0)

None.

## Force differences (3)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-LOC-01 | C1 (OVTG-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-02 | C7 (OVTG-USER-03) | INSTRUCTION | REQUIREMENT |
| PASS-USER-19 | C5 (OVTG-USER-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (2)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-USER-08 | C5 (OVTG-USER-01) | PASSER | DRIVER of a motor vehicle | yes (DRIVER) |
| PASS-USER-19 | C5 (OVTG-USER-01) | PASSER | DRIVER of a motor vehicle | yes (DRIVER) |

## Gold vague terms not found (2)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-LOC-01 | C1 (OVTG-LOC-01) | approaching a hill or curve | (none) |
| PASS-USER-19 | C5 (OVTG-USER-01) | leave space | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| OVERTAKE | PASS |
| PASSER | PASSER |
| PASSEED | (no gold equivalent) |
| ONCOMING TRAFFIC | (no gold equivalent) |
| BICYCLE | (no gold equivalent) |
