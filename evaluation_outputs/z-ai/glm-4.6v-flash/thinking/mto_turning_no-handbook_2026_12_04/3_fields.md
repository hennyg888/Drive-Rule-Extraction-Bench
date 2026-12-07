# Field agreement: mto_turning_no-handbook_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/thinking/mto_turning_no-handbook_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / thinking |
| Handbook · topic · modality | mto · turning · no-handbook |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 4 of 98 (1 covered, 3 partial), 6 gold–extracted pairs |
| Checked | 2026-12-07T14:51:58 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 33.3% |
| | same polarity (positive vs NOT) | 33.3% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 2 |
| force | exact | 100.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 16.7% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 4 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 15 (13.3%) |
| | extracted terms with no gold equivalent | 6 of 8 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-06 | partial (condition) | C1 (TURN_RIGHT-PED_CROSS-01) | MUST | MUST NOT | same |
| TURN-LT-03 | partial (condition) | C7 (TURN_LEFT-PED_CROSS-01) | MUST | MUST NOT | same |
| TURN-SIG-02 | covered | C1 (TURN_RIGHT-PED_CROSS-01) | MUST | MUST NOT | same |
| TURN-SIG-02 | covered | C7 (TURN_LEFT-PED_CROSS-01) | MUST | MUST NOT | same |

## Force differences (0)

None.

## Actor differences (head term) (0)

None.

## Gold vague terms not found (3)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C11 (SIGNALING-BEFORE_TURNS-01) | well before; the correct signal | (none) |
| TURN-RT-06 | C1 (TURN_RIGHT-PED_CROSS-01) | approaching | (none) |
| TURN-LT-03 | C6 (TURN_LEFT-STOP_SIGN-01), C7 (TURN_LEFT-PED_CROSS-01) | approaching | (none) |

## Gold penalties not kept (4)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-02 | C11 (SIGNALING-BEFORE_TURNS-01) | Two demerit points for failing to signal. |
| TURN-RT-06 | C1 (TURN_RIGHT-PED_CROSS-01) | Three demerit points for failing to yield the right-of-way. |
| TURN-LT-03 | C6 (TURN_LEFT-STOP_SIGN-01), C7 (TURN_LEFT-PED_CROSS-01) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIG-02 | C1 (TURN_RIGHT-PED_CROSS-01), C7 (TURN_LEFT-PED_CROSS-01) | Three demerit points for failing to yield the right-of-way. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| INTERSECTION | (no gold equivalent) |
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| PEDESTRIAN CROSSING | CROSSWALK |
| ONCOMING TRAFFIC | (no gold equivalent) |
| STOP SIGN CONTROLLED INTERSECTION | (no gold equivalent) |
| TRAFFIC LIGHT CONTROLLED INTERSECTION | (no gold equivalent) |
