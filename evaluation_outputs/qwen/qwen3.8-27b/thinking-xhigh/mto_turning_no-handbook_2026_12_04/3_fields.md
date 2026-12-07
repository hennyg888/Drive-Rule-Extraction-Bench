# Field agreement: mto_turning_no-handbook_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/mto_turning_no-handbook_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | mto · turning · no-handbook |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 25 of 98 (10 covered, 15 partial), 41 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 87.8% |
| | same polarity (positive vs NOT) | 95.1% |
| | same strength (MUST > SHOULD > MAY) | 90.2% |
| | stronger · weaker · not a valid modal | 1 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 2 |
| force | exact | 78.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 10.0% · 4.4% |
| penalty | gold penalties kept | 0 of 12 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 15 (26.7%) |
| | extracted terms with no gold equivalent | 22 of 26 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-05 | partial (strength) | C42 (TURN-USER-03) | MUST | SHOULD | weaker |
| TURN-RT-10 | partial (action) | C19 (TURN-SIG-02) | MUST | MAY | weaker |
| TURN-LT-15 | covered | C20 (TURN-SIG-03) | MAY | MUST NOT | stronger |
| TURN-LT-16 | covered | C21 (TURN-SIG-04) | MUST | MAY | weaker |
| TURN-LT-16 | covered | C20 (TURN-SIG-03) | MUST | MUST NOT | same |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-02 | C2 (TURN-GEN-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-02 | C4 (TURN-GEN-04) | INSTRUCTION | REQUIREMENT |
| TURN-RT-05 | C42 (TURN-USER-03) | INSTRUCTION | ADVICE |
| TURN-RT-07 | C4 (TURN-GEN-04) | INSTRUCTION | REQUIREMENT |
| TURN-RT-07 | C6 (TURN-GEN-06) | INSTRUCTION | REQUIREMENT |
| TURN-RT-10 | C19 (TURN-SIG-02) | INSTRUCTION | PERMISSION |
| TURN-LT-15 | C20 (TURN-SIG-03) | PERMISSION | REQUIREMENT |
| TURN-LT-16 | C21 (TURN-SIG-04) | REQUIREMENT | PERMISSION |
| TURN-USER-01 | C40 (TURN-USER-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C12 (TURN-SIGL-01), C13 (TURN-SIGL-02), C14 (TURN-SIGL-03), C15 (TURN-SIGL-04) | well before; the correct signal | (none) |
| TURN-RT-01 | C2 (TURN-GEN-02), C4 (TURN-GEN-04) | close to | as near the right-hand side of the roadway as is practicable |
| TURN-RT-02 | C2 (TURN-GEN-02), C4 (TURN-GEN-04) | the way is clear; as far to the right of the road as possible | as near the right-hand side of the roadway as is practicable |
| TURN-RT-06 | C40 (TURN-USER-01), C22 (TURN-SIG-05) | approaching | lawfully in; lawfully in |
| TURN-RT-07 | C4 (TURN-GEN-04), C6 (TURN-GEN-06) | it is safe; cannot be used for other reasons | (none) |
| TURN-RT-09 | C19 (TURN-SIG-02) | the way is clear | lawfully in |
| TURN-RT-10 | C19 (TURN-SIG-02) | the way is clear | lawfully in |
| TURN-LT-15 | C20 (TURN-SIG-03), C21 (TURN-SIG-04) | the way is clear | lawfully in |
| TURN-LT-16 | C21 (TURN-SIG-04), C20 (TURN-SIG-03) | the way is clear | lawfully in |

## Gold penalties not kept (12)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-02 | C12 (TURN-SIGL-01), C13 (TURN-SIGL-02), C14 (TURN-SIGL-03), C15 (TURN-SIGL-04) | Two demerit points for failing to signal. |
| TURN-GEN-04 | C7 (TURN-GEN-07), C8 (TURN-GEN-08) | Three demerit points for failing to yield the right-of-way. |
| TURN-GEN-26 | C9 (TURN-GEN-09) | Three demerit points for failing to yield the right-of-way. |
| TURN-RT-01 | C2 (TURN-GEN-02), C4 (TURN-GEN-04) | Two demerit points for an improper right turn. |
| TURN-RT-06 | C40 (TURN-USER-01), C22 (TURN-SIG-05) | Three demerit points for failing to yield the right-of-way. |
| TURN-LT-01 | C1 (TURN-GEN-01), C3 (TURN-GEN-03) | Two demerit points for an improper left turn. |
| TURN-LT-03 | C7 (TURN-GEN-07), C23 (TURN-SIG-06), C40 (TURN-USER-01) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIG-02 | C22 (TURN-SIG-05), C23 (TURN-SIG-06) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIGN-01 | C31 (TURN-CTRL-03) | Two demerit points for prohibited turns. |
| TURN-SIGN-02 | C31 (TURN-CTRL-03) | Two demerit points for prohibited turns. |
| TURN-SIGN-03 | C33 (TURN-CTRL-05) | Two demerit points for prohibited turns. |
| TURN-UT-03 | C43 (TURN-UTRN-01) | Two demerit points for prohibited turns. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| LEFT TURN | (no gold equivalent) |
| RIGHT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| TRAFFIC CONTROL DEVICE | (no gold equivalent) |
| STOP SIGN | (no gold equivalent) |
| YIELD SIGN | (no gold equivalent) |
| RED LIGHT | (no gold equivalent) |
| GREEN LIGHT | (no gold equivalent) |
| YELLOW LIGHT | (no gold equivalent) |
| FLASHING RED LIGHT | (no gold equivalent) |
| FLASHING YELLOW LIGHT | (no gold equivalent) |
| RED ARROW | (no gold equivalent) |
| GREEN ARROW | (no gold equivalent) |
| ONE-WAY STREET | (no gold equivalent) |
| RIGHT TURN ONLY LANE | (no gold equivalent) |
| LEFT TURN ONLY LANE | (no gold equivalent) |
| CENTRE TURN LANE | TWO-WAY LEFT-TURN LANE |
| DOUBLE SOLID LINE | (no gold equivalent) |
| PRIVATE DRIVEWAY | (no gold equivalent) |
| ALLEY | (no gold equivalent) |
| PARKING LOT | (no gold equivalent) |
| EXPRESSWAY | (no gold equivalent) |
| RAILWAY CROSSING | (no gold equivalent) |
