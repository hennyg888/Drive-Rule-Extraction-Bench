# Field agreement: tx_overtaking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/tx_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | tx · overtaking · no-handbook |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 32 of 58 (20 covered, 12 partial), 37 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 70.3% |
| | same polarity (positive vs NOT) | 75.7% |
| | same strength (MUST > SHOULD > MAY) | 91.9% |
| | stronger · weaker · not a valid modal | 2 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 6 · 5 |
| force | exact | 43.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 70.3% |
| | whole actor | 62.2% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 33.3% · 18.9% |
| penalty | gold penalties kept | 2 of 2 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 16 (31.2%) |
| | extracted terms with no gold equivalent | 7 of 12 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (11)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-02 | partial (condition) | C2 (PASS-GEN-02) | MUST | MUST NOT | same |
| PASS-GEN-05 | covered | C1 (PASS-GEN-01) | SHOULD NOT | MUST | stronger |
| PASS-GEN-06 | partial (condition) | C34 (PASS-USER-08) | MUST | MUST NOT | same |
| PASS-PROC-06 | covered | C10 (PASS-PROC-05) | MUST | MUST NOT | same |
| PASS-SIDE-02 | covered | C25 (PASS-SIDE-03) | MAY ONLY | MAY | same |
| PASS-SIDE-02 | covered | C24 (PASS-SIDE-02) | MAY ONLY | MUST NOT | stronger |
| PASS-USER-02 | partial (condition) | C27 (PASS-USER-01) | MUST NOT | MUST | same |
| PASS-USER-06 | covered | C34 (PASS-USER-08) | MUST | MUST NOT | same |
| PASS-USER-07 | covered | C35 (PASS-USER-09) | MUST NOT | MUST | same |
| PASS-USER-13 | partial (exception) | C32 (PASS-USER-06) | MUST | MUST NOT | same |
| PASS-BEING-05 | partial (strength) | C44 (PASS-BEING-06) | MUST | SHOULD | weaker |

## Force differences (21)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-02 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-03 | C7 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-05 | C1 (PASS-GEN-01) | ADVICE | REQUIREMENT |
| PASS-PROC-03 | C7 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-05 | C3 (PASS-GEN-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-07 | C7 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C16 (PASS-LOC-06) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C12 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C13 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C11 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C14 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C18 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-03 | C18 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-02 | C24 (PASS-SIDE-02) | PERMISSION | REQUIREMENT |
| PASS-SIDE-03 | C24 (PASS-SIDE-02) | INSTRUCTION | REQUIREMENT |
| PASS-USER-13 | C32 (PASS-USER-06) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C40 (PASS-BEING-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-05 | C44 (PASS-BEING-06) | INSTRUCTION | ADVICE |

## Actor differences (head term) (11)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-01 | C16 (PASS-LOC-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C12 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C13 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C11 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C2 (PASS-GEN-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-04 | C14 (PASS-LOC-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C18 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C2 (PASS-GEN-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-03 | C18 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIGN-01 | C18 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C32 (PASS-USER-06) | DRIVER | PASSER of a motor vehicle | yes (DRIVER) |

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-02 | C2 (PASS-GEN-02) | the way is clear | clearly visible; a distance sufficient to pass without interfering |
| PASS-GEN-03 | C7 (PASS-PROC-02) | the proper signal | (none) |
| PASS-GEN-05 | C1 (PASS-GEN-01) | too quickly | at a safe distance; safely clear |
| PASS-PROC-02 | C6 (PASS-PROC-01) | the roadway is clear | (none) |
| PASS-LOC-03 | C11 (PASS-LOC-01), C2 (PASS-GEN-02) | hill; curve; vision is limited | within a distance that would create a hazard; clearly visible; a distance sufficient to pass without interfering |
| PASS-MARK-01 | C19 (PASS-MARK-02) | it is safe | can be completed safely |
| PASS-MARK-02 | C18 (PASS-MARK-01), C2 (PASS-GEN-02) | not safe | clearly visible; a distance sufficient to pass without interfering |
| PASS-SIDE-02 | C25 (PASS-SIDE-03), C24 (PASS-SIDE-02) | conditions permit doing so safely | necessary; it can be done safely |
| PASS-USER-06 | C34 (PASS-USER-08) | as quickly as possible | large truck; linger |
| PASS-USER-13 | C32 (PASS-USER-06) | near a MOTORCYCLE | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| ROADWAY | (no gold equivalent) |
| IMPROVED SHOULDER | (no gold equivalent) |
| TRAFFIC CONTROL DEVICE | (no gold equivalent) |
| NO PASSING ZONE | NO-PASSING ZONE |
| CROSSWALK | (no gold equivalent) |
| CYCLIST | CYCLIST |
| SEPARATE ROADWAYS | (no gold equivalent) |
| MOVE OVER VEHICLE | SERVICE VEHICLE |
| STREETCAR | (no gold equivalent) |
| SAFETY ZONE | (no gold equivalent) |
