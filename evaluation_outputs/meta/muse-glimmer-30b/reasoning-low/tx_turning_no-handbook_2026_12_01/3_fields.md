# Field agreement: tx_turning_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-low/tx_turning_no-handbook_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-low |
| Handbook · topic · modality | tx · turning · no-handbook |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 8 of 60 (6 covered, 2 partial), 10 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 50.0% |
| | same polarity (positive vs NOT) | 87.5% |
| | same strength (MUST > SHOULD > MAY) | 62.5% |
| | stronger · weaker · not a valid modal | 1 · 2 · 2 |
| | differing pairs that stage 2 judged covered · partial | 4 · 1 |
| force | exact | 50.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 0 of 2 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 10 (20.0%) |
| | extracted terms with no gold equivalent | 4 of 6 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-01 | covered | C5 (TURN-RIGHT-02) | MAY | MUST NOT | stronger |
| TURN-SIG-03 | covered | C4 (TURN-RIGHT-01) | MUST | MAY | weaker |
| TURN-SIG-03 | covered | C7 (TURN-LEFT-01) | MUST | MAY | weaker |
| TURN-SIG-05 | covered | C8 (TURN-LEFT-02) | MUST | MUST YIELD | invalid |
| TURN-LT-04 | partial (condition) | C8 (TURN-LEFT-02) | MUST | MUST YIELD | invalid |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-01 | C5 (TURN-RIGHT-02) | PERMISSION | REQUIREMENT |
| TURN-SIG-03 | C4 (TURN-RIGHT-01) | REQUIREMENT | PERMISSION |
| TURN-SIG-03 | C7 (TURN-LEFT-01) | REQUIREMENT | PERMISSION |
| TURN-PROC-03 | C2 (TURN-GEN-02) | INSTRUCTION | REQUIREMENT |
| TURN-IND-01 | C1 (TURN-GEN-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (1)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-PROC-03 | C2 (TURN-GEN-02) | proper lane; as soon as possible | (none) |

## Gold penalties not kept (2)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-05 | C8 (TURN-LEFT-02) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-LT-04 | C8 (TURN-LEFT-02) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| INTERSECTION | (no gold equivalent) |
| ONE-WAY STREET | (no gold equivalent) |
| TRAFFIC CONTROL SIGNAL | (no gold equivalent) |
| STOP | (no gold equivalent) |
| PEDESTRIAN | PEDESTRIAN |
