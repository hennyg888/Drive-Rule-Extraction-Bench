# Field agreement: ca_turning_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/ca_turning_no-handbook_2026_12_02.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | ca · turning · no-handbook |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 12 of 85 (7 covered, 5 partial), 12 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 91.7% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 0 |
| force | exact | 33.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 16.7% · 100.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 5 |
| vocabulary | gold terms mapped | 4 of 19 (21.1%) |
| | extracted terms with no gold equivalent | 1 of 5 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIGNL-03 | covered | C7 (TURN-LEFT-03) | MAY | MAY ONLY | same |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-01 | C1 (TURN-GEN-01) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-02 | C1 (TURN-GEN-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C3 (TURN-RIGHT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-01 | C5 (TURN-LEFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-10 | C5 (TURN-LEFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-13 | C5 (TURN-LEFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-UT-12 | C8 (TURN-UTURN-01) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C6 (TURN-LEFT-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (5)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C1 (TURN-GEN-01) | about 100 feet | (none) |
| TURN-LT-01 | C5 (TURN-LEFT-01) | close to | (none) |
| TURN-SIGNL-01 | C4 (TURN-RIGHT-02) | it is safe | (none) |
| TURN-SIGNL-03 | C7 (TURN-LEFT-03) | it is safe | (none) |
| TURN-YLD-02 | C6 (TURN-LEFT-02) | close enough to be dangerous | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| INTERSECTION | INTERSECTION |
| ONE-WAY ROAD | (no gold equivalent) |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| U-TURN | U-TURN |
