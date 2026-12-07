# Field agreement: tx_turning_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/tx_turning_no-handbook_2026_12_01.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | tx · turning · no-handbook |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 9 of 60 (5 covered, 4 partial), 9 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 88.9% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 88.9% |
| | stronger · weaker · not a valid modal | 0 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 1 |
| force | exact | 33.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 10 (20.0%) |
| | extracted terms with no gold equivalent | 2 of 4 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (1)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-03 | partial (condition) | C3 (TURN-RGT-02) | MUST | MAY | weaker |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-03 | C3 (TURN-RGT-02) | REQUIREMENT | PERMISSION |
| TURN-PROC-06 | C9 (TURN-ONE-01) | INSTRUCTION | REQUIREMENT |
| TURN-IND-01 | C1 (TURN-SIG-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C2 (TURN-RGT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-03 | C2 (TURN-RGT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-01 | C4 (TURN-LFT-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (4)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-PROC-06 | C9 (TURN-ONE-01) | well in advance | (none) |
| TURN-RT-01 | C2 (TURN-RGT-01) | well ahead; when it is safe | (none) |
| TURN-RT-03 | C2 (TURN-RGT-01) | as close as possible; swinging wide | (none) |
| TURN-LT-01 | C4 (TURN-LFT-01) | well ahead; when it is safe; center lane | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-LT-04 | C5 (TURN-LFT-02) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CROSSWALK | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| U-TURN | U-TURN |
