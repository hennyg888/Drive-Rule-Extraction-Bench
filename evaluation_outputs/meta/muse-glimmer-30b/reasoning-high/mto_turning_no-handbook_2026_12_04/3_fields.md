# Field agreement: mto_turning_no-handbook_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/mto_turning_no-handbook_2026_12_04.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | mto · turning · no-handbook |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 12 of 98 (7 covered, 5 partial), 16 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 87.5% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 87.5% |
| | stronger · weaker · not a valid modal | 0 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 0 |
| force | exact | 56.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 6 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 15 (20.0%) |
| | extracted terms with no gold equivalent | 4 of 7 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-10 | covered | C5 (TURN-RIGHT-02) | MUST | MAY | weaker |
| TURN-LT-16 | covered | C10 (TURN-LEFT-03) | MUST | MAY | weaker |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-21 | C2 (TURN-GEN-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-02 | C4 (TURN-RIGHT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-10 | C1 (TURN-GEN-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-10 | C5 (TURN-RIGHT-02) | INSTRUCTION | PERMISSION |
| TURN-RT-10 | C6 (TURN-RIGHT-03) | INSTRUCTION | REQUIREMENT |
| TURN-RT-10 | C7 (TURN-RIGHT-04) | INSTRUCTION | REQUIREMENT |
| TURN-LT-16 | C10 (TURN-LEFT-03) | REQUIREMENT | PERMISSION |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | well before; the correct signal | (none) |
| TURN-RT-02 | C4 (TURN-RIGHT-01) | the way is clear; as far to the right of the road as possible | (none) |
| TURN-RT-06 | C3 (TURN-GEN-03) | approaching | (none) |
| TURN-RT-09 | C5 (TURN-RIGHT-02) | the way is clear | (none) |
| TURN-RT-10 | C1 (TURN-GEN-01), C5 (TURN-RIGHT-02), C6 (TURN-RIGHT-03), C7 (TURN-RIGHT-04) | the way is clear | (none) |
| TURN-LT-03 | C3 (TURN-GEN-03), C8 (TURN-LEFT-01) | approaching | (none) |
| TURN-LT-15 | C10 (TURN-LEFT-03) | the way is clear | (none) |
| TURN-LT-16 | C10 (TURN-LEFT-03) | the way is clear | (none) |

## Gold penalties not kept (6)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | Two demerit points for failing to signal. |
| TURN-RT-06 | C3 (TURN-GEN-03) | Three demerit points for failing to yield the right-of-way. |
| TURN-LT-01 | C9 (TURN-LEFT-02) | Two demerit points for an improper left turn. |
| TURN-LT-03 | C3 (TURN-GEN-03), C8 (TURN-LEFT-01) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIG-02 | C3 (TURN-GEN-03) | Three demerit points for failing to yield the right-of-way. |
| TURN-UT-03 | C14 (TURN-UTURN-04) | Two demerit points for prohibited turns. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| INTERSECTION | (no gold equivalent) |
| TRAFFIC CONTROL SIGNAL | (no gold equivalent) |
| PEDESTRIAN | PEDESTRIAN |
| PEDESTRIAN CROSSWALK | CROSSWALK |
| ONE-WAY STREET | (no gold equivalent) |
| DIVIDED HIGHWAY | (no gold equivalent) |
