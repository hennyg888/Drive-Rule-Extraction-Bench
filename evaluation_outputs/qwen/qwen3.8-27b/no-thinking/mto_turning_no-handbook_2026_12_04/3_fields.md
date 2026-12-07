# Field agreement: mto_turning_no-handbook_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/mto_turning_no-handbook_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | mto · turning · no-handbook |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 16 of 98 (7 covered, 9 partial), 19 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 52.6% |
| | same polarity (positive vs NOT) | 89.5% |
| | same strength (MUST > SHOULD > MAY) | 73.7% |
| | stronger · weaker · not a valid modal | 0 · 5 · 0 |
| | differing pairs that stage 2 judged covered · partial | 5 · 4 |
| force | exact | 63.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 94.7% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 12.5% · 20.0% |
| penalty | gold penalties kept | 3 of 6 |
| | penalties added (none in gold) | 1 |
| vocabulary | gold terms mapped | 2 of 15 (13.3%) |
| | extracted terms with no gold equivalent | 6 of 8 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-09 | covered | C8 (TURN-RIGHT-03) | MAY | MAY ONLY | same |
| TURN-RT-10 | partial (action) | C8 (TURN-RIGHT-03) | MUST | MAY ONLY | weaker |
| TURN-LT-15 | partial (condition) | C5 (TURN-LEFT-03) | MAY | MAY ONLY | same |
| TURN-SIG-04 | covered | C9 (TURN-SIG-01) | MAY | MAY ONLY | same |
| TURN-SIG-05 | partial (strength) | C10 (TURN-SIG-02) | MUST NOT | SHOULD NOT | weaker |
| TURN-SIG-06 | partial (strength) | C10 (TURN-SIG-02) | MUST | SHOULD NOT | weaker |
| TURN-SIG-09 | covered | C9 (TURN-SIG-01) | MAY | MAY ONLY | same |
| TURN-SIGN-03 | covered | C8 (TURN-RIGHT-03) | MUST NOT | MAY ONLY | weaker |
| TURN-SIGN-04 | covered | C17 (TURN-MARK-02) | MUST | MAY | weaker |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-02 | C6 (TURN-RIGHT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-07 | C7 (TURN-RIGHT-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-10 | C8 (TURN-RIGHT-03) | INSTRUCTION | PERMISSION |
| TURN-SIG-05 | C10 (TURN-SIG-02) | INSTRUCTION | ADVICE |
| TURN-SIG-06 | C10 (TURN-SIG-02) | INSTRUCTION | ADVICE |
| TURN-SIGN-03 | C8 (TURN-RIGHT-03) | REQUIREMENT | PERMISSION |
| TURN-SIGN-04 | C17 (TURN-MARK-02) | REQUIREMENT | PERMISSION |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C2 (TURN-GEN-02) | well before; the correct signal | longer if necessary |
| TURN-RT-01 | C6 (TURN-RIGHT-01), C7 (TURN-RIGHT-02) | close to | (none) |
| TURN-RT-02 | C6 (TURN-RIGHT-01) | the way is clear; as far to the right of the road as possible | (none) |
| TURN-RT-07 | C7 (TURN-RIGHT-02) | it is safe; cannot be used for other reasons | (none) |
| TURN-RT-09 | C8 (TURN-RIGHT-03) | the way is clear | (none) |
| TURN-RT-10 | C8 (TURN-RIGHT-03) | the way is clear | (none) |
| TURN-LT-15 | C5 (TURN-LEFT-03) | the way is clear | (none) |

## Gold penalties not kept (3)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-RT-01 | C6 (TURN-RIGHT-01), C7 (TURN-RIGHT-02) | Two demerit points for an improper right turn. |
| TURN-LT-01 | C3 (TURN-LEFT-01), C4 (TURN-LEFT-02) | Two demerit points for an improper left turn. |
| TURN-SIGN-03 | C8 (TURN-RIGHT-03) | Two demerit points for prohibited turns. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| INTERSECTION | (no gold equivalent) |
| TRAFFIC SIGNAL | (no gold equivalent) |
| STOP SIGN | (no gold equivalent) |
| YIELD SIGN | (no gold equivalent) |
| PEDESTRIAN CROSSING | CROSSWALK |
| LANE POSITION | (no gold equivalent) |
| TURN LANE | (no gold equivalent) |
