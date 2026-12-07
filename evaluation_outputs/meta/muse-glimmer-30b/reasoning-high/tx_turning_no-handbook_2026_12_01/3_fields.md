# Field agreement: tx_turning_no-handbook_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/tx_turning_no-handbook_2026_12_01.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | tx · turning · no-handbook |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 10 of 60 (7 covered, 3 partial), 13 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 84.6% |
| | same polarity (positive vs NOT) | 100.0% |
| | same strength (MUST > SHOULD > MAY) | 84.6% |
| | stronger · weaker · not a valid modal | 2 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 0 |
| force | exact | 61.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 25.0% · 100.0% |
| penalty | gold penalties kept | 0 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 10 (20.0%) |
| | extracted terms with no gold equivalent | 6 of 8 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (2)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-01 | covered | C6 (TURN-RIGHT-04) | MAY | MUST | stronger |
| TURN-SIG-02 | covered | C13 (TURN-LEFT-05) | MAY | MUST | stronger |

## Force differences (5)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-01 | C6 (TURN-RIGHT-04) | PERMISSION | REQUIREMENT |
| TURN-SIG-02 | C13 (TURN-LEFT-05) | PERMISSION | REQUIREMENT |
| TURN-PROC-10 | C4 (TURN-RIGHT-02) | INSTRUCTION | REQUIREMENT |
| TURN-IND-01 | C1 (TURN-SIG-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-03 | C3 (TURN-RIGHT-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (2)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-PROC-10 | C4 (TURN-RIGHT-02) | proper lane | (none) |
| TURN-RT-03 | C3 (TURN-RIGHT-01) | swinging wide | as close as practicable |

## Gold penalties not kept (3)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-05 | C11 (TURN-LEFT-03) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-SIG-06 | C11 (TURN-LEFT-03) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |
| TURN-LT-04 | C11 (TURN-LEFT-03) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PEDESTRIAN | PEDESTRIAN |
| INTERSECTION | (no gold equivalent) |
| TRAFFIC CONTROL SIGNAL | (no gold equivalent) |
| ONE-WAY ROAD | (no gold equivalent) |
| DIVIDED HIGHWAY | (no gold equivalent) |
| NO TURN ON RED SIGN | (no gold equivalent) |
| NO U-TURN SIGN | (no gold equivalent) |
