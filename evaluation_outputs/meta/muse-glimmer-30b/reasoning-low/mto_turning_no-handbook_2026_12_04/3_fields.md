# Field agreement: mto_turning_no-handbook_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/mto_turning_no-handbook_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | mto · turning · no-handbook |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 9 of 98 (0 covered, 9 partial), 10 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 80.0% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 80.0% |
| | stronger · weaker · not a valid modal | 0 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 2 |
| force | exact | 60.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 4 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 15 (26.7%) |
| | extracted terms with no gold equivalent | 5 of 9 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-01 | partial (strength) | C6 (TURN-RIGHT-03) | MUST | SHOULD | weaker |
| TURN-RT-10 | partial (action) | C4 (TURN-RIGHT-01) | MUST | MAY | weaker |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-01 | C6 (TURN-RIGHT-03) | REQUIREMENT | ADVICE |
| TURN-RT-10 | C4 (TURN-RIGHT-01) | INSTRUCTION | PERMISSION |
| TURN-RT-10 | C5 (TURN-RIGHT-02) | INSTRUCTION | REQUIREMENT |
| TURN-LTL-01 | C7 (TURN-LEFT-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | well before; the correct signal | (none) |
| TURN-RT-01 | C6 (TURN-RIGHT-03) | close to | (none) |
| TURN-RT-09 | C4 (TURN-RIGHT-01) | the way is clear | (none) |
| TURN-RT-10 | C4 (TURN-RIGHT-01), C5 (TURN-RIGHT-02) | the way is clear | (none) |
| TURN-LT-03 | C9 (TURN-LEFT-03) | approaching | (none) |
| TURN-LT-15 | C8 (TURN-LEFT-02) | the way is clear | (none) |

## Gold penalties not kept (4)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | Two demerit points for failing to signal. |
| TURN-RT-01 | C6 (TURN-RIGHT-03) | Two demerit points for an improper right turn. |
| TURN-LT-03 | C9 (TURN-LEFT-03) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIG-02 | C9 (TURN-LEFT-03) | Three demerit points for failing to yield the right-of-way. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| INTERSECTION | (no gold equivalent) |
| PEDESTRIAN CROSSWALK | CROSSWALK |
| TRAFFIC CONTROL SIGNAL | (no gold equivalent) |
| STOP LINE | STOP LINE |
| ONE WAY HIGHWAY | (no gold equivalent) |
| U-TURN | U-TURN |
| RIGHT TURN ON RED | (no gold equivalent) |
| LEFT TURN ON RED | (no gold equivalent) |
