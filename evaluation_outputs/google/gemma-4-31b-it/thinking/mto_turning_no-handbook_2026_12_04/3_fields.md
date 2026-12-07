# Field agreement: mto_turning_no-handbook_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/google/gemma-4-31b-it/thinking/mto_turning_no-handbook_2026_12_04.json` |
| Extractor | google / gemma-4-31b-it / thinking |
| Handbook · topic · modality | mto · turning · no-handbook |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 10 of 98 (2 covered, 8 partial), 14 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 78.6% |
| | same polarity (positive vs NOT) | 92.9% |
| | same strength (MUST > SHOULD > MAY) | 78.6% |
| | stronger · weaker · not a valid modal | 2 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 1 |
| force | exact | 50.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 16.7% · 100.0% |
| penalty | gold penalties kept | 1 of 5 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 3 of 15 (20.0%) |
| | extracted terms with no gold equivalent | 2 of 5 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (3)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-09 | covered | C5 (TURN-RGT-03) | MAY | MUST | stronger |
| TURN-RT-09 | covered | C6 (TURN-RGT-04) | MAY | MUST | stronger |
| TURN-SIGN-03 | partial (strength) | C4 (TURN-RGT-02) | MUST NOT | MAY | weaker |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-21 | C2 (TURN-GEN-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-02 | C3 (TURN-RGT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-09 | C5 (TURN-RGT-03) | PERMISSION | REQUIREMENT |
| TURN-RT-09 | C6 (TURN-RGT-04) | PERMISSION | REQUIREMENT |
| TURN-RT-10 | C5 (TURN-RGT-03) | INSTRUCTION | REQUIREMENT |
| TURN-RT-10 | C6 (TURN-RGT-04) | INSTRUCTION | REQUIREMENT |
| TURN-SIGN-03 | C4 (TURN-RGT-02) | REQUIREMENT | PERMISSION |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (5)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | well before; the correct signal | (none) |
| TURN-RT-02 | C3 (TURN-RGT-01) | the way is clear; as far to the right of the road as possible | (none) |
| TURN-RT-09 | C4 (TURN-RGT-02), C5 (TURN-RGT-03), C6 (TURN-RGT-04) | the way is clear | (none) |
| TURN-RT-10 | C5 (TURN-RGT-03), C6 (TURN-RGT-04) | the way is clear | (none) |
| TURN-LT-03 | C8 (TURN-LFT-02), C9 (TURN-LFT-03) | approaching | (none) |

## Gold penalties not kept (4)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-LT-01 | C7 (TURN-LFT-01) | Two demerit points for an improper left turn. |
| TURN-LT-03 | C8 (TURN-LFT-02), C9 (TURN-LFT-03) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIGN-03 | C4 (TURN-RGT-02) | Two demerit points for prohibited turns. |
| TURN-UT-03 | C10 (TURN-UTN-01) | Two demerit points for prohibited turns. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| SIGNAL | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| ONCOMING TRAFFIC | (no gold equivalent) |
| U-TURN | U-TURN |
