# Field agreement: mto_turning_no-handbook_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/no-thinking/mto_turning_no-handbook_2026_12_04.json` |
| Extractor | google / gemma-4-31b-it / no-thinking |
| Handbook · topic · modality | mto · turning · no-handbook |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 8 of 98 (3 covered, 5 partial), 9 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 100.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 0 |
| force | exact | 100.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 40.0% · 40.0% |
| penalty | gold penalties kept | 1 of 7 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 15 (13.3%) |
| | extracted terms with no gold equivalent | 1 of 3 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (0)

None.

## Force differences (0)

None.

## Actor differences (head term) (0)

None.

## Gold vague terms not found (3)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-SIG-01) | well before; the correct signal | (none) |
| TURN-RT-06 | C5 (TURN-YLD-02) | approaching | (none) |
| TURN-LT-03 | C4 (TURN-YLD-01), C5 (TURN-YLD-02) | approaching | close enough to be a hazard |

## Gold penalties not kept (6)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-RT-01 | C2 (TURN-POS-01) | Two demerit points for an improper right turn. |
| TURN-RT-06 | C5 (TURN-YLD-02) | Three demerit points for failing to yield the right-of-way. |
| TURN-LT-01 | C3 (TURN-POS-02) | Two demerit points for an improper left turn. |
| TURN-LT-03 | C4 (TURN-YLD-01), C5 (TURN-YLD-02) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIG-02 | C5 (TURN-YLD-02) | Three demerit points for failing to yield the right-of-way. |
| TURN-UT-03 | C7 (TURN-UT-01) | Two demerit points for prohibited turns. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| U-TURN | U-TURN |
| INTERSECTION | (no gold equivalent) |
