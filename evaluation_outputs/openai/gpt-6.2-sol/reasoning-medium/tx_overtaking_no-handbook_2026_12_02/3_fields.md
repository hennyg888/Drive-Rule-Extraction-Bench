# Field agreement: tx_overtaking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/tx_overtaking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | tx · overtaking · no-handbook |
| Gold set | `gold_set/tx/overtaking/gold_set.json` |
| Matched gold rules | 29 of 58 (18 covered, 11 partial), 34 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 79.4% |
| | same polarity (positive vs NOT) | 85.3% |
| | same strength (MUST > SHOULD > MAY) | 94.1% |
| | stronger · weaker · not a valid modal | 2 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 5 · 2 |
| force | exact | 38.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 61.8% |
| | whole actor | 58.8% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 23.1% · 15.4% |
| penalty | gold penalties kept | 2 of 3 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 5 of 16 (31.2%) |
| | extracted terms with no gold equivalent | 7 of 12 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (7)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-05 | covered | C2 (PASS-GEN-02) | SHOULD NOT | MUST NOT | stronger |
| PASS-PROC-04 | partial (action) | C3 (PASS-GEN-03) | MUST | MUST NOT | same |
| PASS-PROC-06 | covered | C2 (PASS-GEN-02) | MUST | MUST NOT | same |
| PASS-SIDE-02 | covered | C26 (PASS-SIDE-03) | MAY ONLY | MAY | same |
| PASS-SIDE-02 | covered | C25 (PASS-SIDE-02) | MAY ONLY | MUST NOT | stronger |
| PASS-USER-02 | covered | C29 (PASS-USER-02) | MUST NOT | MUST | same |
| PASS-USER-13 | partial (condition) | C32 (PASS-USER-05) | MUST | MUST NOT | same |

## Force differences (21)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-03 | C8 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-05 | C2 (PASS-GEN-02) | ADVICE | REQUIREMENT |
| PASS-PROC-03 | C8 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-04 | C3 (PASS-GEN-03) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-05 | C4 (PASS-GEN-04) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-06 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-07 | C8 (PASS-PROC-02) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-01 | C16 (PASS-LOC-04) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-02 | C13 (PASS-LOC-01) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C15 (PASS-LOC-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-03 | C3 (PASS-GEN-03) | INSTRUCTION | REQUIREMENT |
| PASS-LOC-04 | C14 (PASS-LOC-02) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C18 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-02 | C3 (PASS-GEN-03) | INSTRUCTION | REQUIREMENT |
| PASS-MARK-03 | C18 (PASS-MARK-01) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-02 | C25 (PASS-SIDE-02) | PERMISSION | REQUIREMENT |
| PASS-SIDE-03 | C25 (PASS-SIDE-02) | INSTRUCTION | REQUIREMENT |
| PASS-USER-13 | C32 (PASS-USER-05) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C36 (PASS-BEING-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-03 | C35 (PASS-BEING-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (13)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-01 | C16 (PASS-LOC-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C13 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C15 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C3 (PASS-GEN-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-04 | C14 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-05 | C20 (PASS-MARK-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C18 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C3 (PASS-GEN-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-03 | C18 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIGN-01 | C18 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIGN-02 | C15 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-BEING-01 | C36 (PASS-BEING-02) | DRIVER | PASSED DRIVER | yes (DRIVER) |
| PASS-BEING-03 | C35 (PASS-BEING-01) | DRIVER | PASSED DRIVER | yes (DRIVER) |

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-03 | C8 (PASS-PROC-02) | the proper signal | (none) |
| PASS-GEN-05 | C2 (PASS-GEN-02) | too quickly | safely clear |
| PASS-PROC-02 | C10 (PASS-PROC-04) | the roadway is clear | (none) |
| PASS-PROC-04 | C3 (PASS-GEN-03) | well ahead | clearly visible; a distance sufficient to pass without interfering with the passed vehicle or approaching traffic |
| PASS-LOC-03 | C15 (PASS-LOC-03), C3 (PASS-GEN-03) | hill; curve; vision is limited | within a distance that creates a hazard if a vehicle approaches from the opposite direction; clearly visible; a distance sufficient to pass without interfering with the passed vehicle or approaching traffic |
| PASS-MARK-02 | C18 (PASS-MARK-01), C3 (PASS-GEN-03) | not safe | clearly visible to an ordinarily observant person; clearly visible; a distance sufficient to pass without interfering with the passed vehicle or approaching traffic |
| PASS-SIGN-02 | C15 (PASS-LOC-03) | the curve or winding section ahead | within a distance that creates a hazard if a vehicle approaches from the opposite direction |
| PASS-SIDE-02 | C26 (PASS-SIDE-03), C25 (PASS-SIDE-02) | conditions permit doing so safely | is necessary; can be done safely; preparing to turn left |
| PASS-USER-13 | C32 (PASS-USER-05) | near a MOTORCYCLE | (none) |
| PASS-BEING-03 | C35 (PASS-BEING-01) | safely; as far to the right as possible | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| PASS-SIGN-02 | C15 (PASS-LOC-03) | A fine of $1 to $200, doubled in a work zone with workers present. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASSER | PASSER |
| PASSED DRIVER | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| IMPROVED SHOULDER | (no gold equivalent) |
| NO PASSING ZONE | NO-PASSING ZONE |
| CYCLIST | CYCLIST |
| MOTORCYCLIST | (no gold equivalent) |
| CROSSWALK | (no gold equivalent) |
| SCHOOL BUS | (no gold equivalent) |
| SEPARATE ROADWAYS | (no gold equivalent) |
| MOVE OVER VEHICLE | SERVICE VEHICLE |
