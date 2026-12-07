# Field agreement: ca_turning_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/ca_turning_no-handbook_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | ca · turning · no-handbook |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 10 of 85 (2 covered, 8 partial), 14 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 85.7% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 85.7% |
| | stronger · weaker · not a valid modal | 2 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 2 |
| force | exact | 14.3% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 19 (21.1%) |
| | extracted terms with no gold equivalent | 5 of 9 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIGNL-01 | partial (condition) | C2 (TURN-RIGHT-02) | MAY | MUST | stronger |
| TURN-SIGNL-03 | partial (condition) | C5 (TURN-LEFT-02) | MAY | MUST | stronger |

## Force differences (12)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-01 | C13 (TURN-SIGNAL-01) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-02 | C13 (TURN-SIGNAL-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C3 (TURN-RIGHT-03) | INSTRUCTION | REQUIREMENT |
| TURN-RT-07 | C3 (TURN-RIGHT-03) | INSTRUCTION | REQUIREMENT |
| TURN-LT-01 | C6 (TURN-LEFT-03) | INSTRUCTION | REQUIREMENT |
| TURN-SIGNL-01 | C1 (TURN-RIGHT-01) | PERMISSION | REQUIREMENT |
| TURN-SIGNL-01 | C2 (TURN-RIGHT-02) | PERMISSION | REQUIREMENT |
| TURN-SIGNL-03 | C4 (TURN-LEFT-01) | PERMISSION | REQUIREMENT |
| TURN-SIGNL-03 | C5 (TURN-LEFT-02) | PERMISSION | REQUIREMENT |
| TURN-UT-12 | C9 (TURN-UTURN-02) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C7 (TURN-LEFT-04) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C12 (TURN-YIELD-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (6)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C13 (TURN-SIGNAL-01) | about 100 feet | (none) |
| TURN-RT-01 | C3 (TURN-RIGHT-03) | close to | (none) |
| TURN-LT-01 | C6 (TURN-LEFT-03) | close to | (none) |
| TURN-SIGNL-01 | C1 (TURN-RIGHT-01), C2 (TURN-RIGHT-02) | it is safe | the turn cannot be made safely |
| TURN-SIGNL-03 | C4 (TURN-LEFT-01), C5 (TURN-LEFT-02) | it is safe | the turn cannot be made safely |
| TURN-YLD-02 | C7 (TURN-LEFT-04), C12 (TURN-YIELD-02) | close enough to be dangerous | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PEDESTRIAN | PEDESTRIAN |
| INTERSECTION | INTERSECTION |
| ONE WAY STREET | (no gold equivalent) |
| RIGHT TURN ON RED | (no gold equivalent) |
| LEFT TURN ON RED | (no gold equivalent) |
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
