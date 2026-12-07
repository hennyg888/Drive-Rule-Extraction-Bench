# Field agreement: tx_turning_no-handbook_2026_11_27

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/anthropic/claude-opus-5.5/tx_turning_no-handbook_2026_11_27.json` |
| Extractor | anthropic / claude-opus-5.5 |
| Handbook · topic · modality | tx · turning · no-handbook |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 26 of 60 (20 covered, 6 partial), 32 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 56.2% |
| | same polarity (positive vs NOT) | 93.8% |
| | same strength (MUST > SHOULD > MAY) | 62.5% |
| | stronger · weaker · not a valid modal | 3 · 9 · 0 |
| | differing pairs that stage 2 judged covered · partial | 8 · 6 |
| force | exact | 31.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · 0.0% |
| penalty | gold penalties kept | 2 of 3 |
| | penalties added (none in gold) | 14 |
| vocabulary | gold terms mapped | 5 of 10 (50.0%) |
| | extracted terms with no gold equivalent | 11 of 16 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (14)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-01 | covered | C28 (TURN-SGNL-03) | MAY | MUST | stronger |
| TURN-SIG-03 | covered | C29 (TURN-SGNL-04) | MUST | MAY | weaker |
| TURN-SIG-03 | covered | C30 (TURN-SGNL-05) | MUST | MAY | weaker |
| TURN-SIG-04 | covered | C1 (TURN-GEN-01) | MAY | MUST NOT | stronger |
| TURN-SIG-07 | covered | C27 (TURN-SGNL-02) | MAY | MAY ONLY | same |
| TURN-SIG-08 | covered | C27 (TURN-SGNL-02) | MAY | MAY ONLY | same |
| TURN-SIG-09 | covered | C27 (TURN-SGNL-02) | SHOULD | MAY ONLY | weaker |
| TURN-SIGN-05 | covered | C32 (TURN-LANE-01) | MAY | MUST | stronger |
| TURN-PROC-03 | partial (strength) | C4 (TURN-GEN-04) | MUST | SHOULD | weaker |
| TURN-RT-02 | partial (strength) | C4 (TURN-GEN-04) | MUST | SHOULD | weaker |
| TURN-LT-02 | partial (strength) | C4 (TURN-GEN-04) | MUST | SHOULD | weaker |
| TURN-USER-02 | partial (strength) | C25 (TURN-YLD-08) | MUST | SHOULD | weaker |
| TURN-USER-05 | partial (strength) | C25 (TURN-YLD-08) | MUST NOT | SHOULD | weaker |
| TURN-USER-06 | partial (strength) | C25 (TURN-YLD-08) | MUST | SHOULD | weaker |

## Force differences (22)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-01 | C28 (TURN-SGNL-03) | PERMISSION | REQUIREMENT |
| TURN-SIG-03 | C29 (TURN-SGNL-04) | REQUIREMENT | PERMISSION |
| TURN-SIG-03 | C30 (TURN-SGNL-05) | REQUIREMENT | PERMISSION |
| TURN-SIG-04 | C1 (TURN-GEN-01) | PERMISSION | REQUIREMENT |
| TURN-SIG-06 | C31 (TURN-SGNL-06) | REQUIREMENT | INSTRUCTION |
| TURN-SIG-07 | C27 (TURN-SGNL-02) | PERMISSION | REQUIREMENT |
| TURN-SIG-08 | C27 (TURN-SGNL-02) | PERMISSION | REQUIREMENT |
| TURN-SIG-09 | C27 (TURN-SGNL-02) | ADVICE | REQUIREMENT |
| TURN-SIGN-05 | C32 (TURN-LANE-01) | PERMISSION | REQUIREMENT |
| TURN-SIGN-08 | C34 (TURN-LANE-03) | REQUIREMENT | INSTRUCTION |
| TURN-PROC-03 | C4 (TURN-GEN-04) | INSTRUCTION | ADVICE |
| TURN-IND-01 | C12 (TURN-SIG-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C5 (TURN-POS-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C11 (TURN-SIG-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-02 | C4 (TURN-GEN-04) | INSTRUCTION | ADVICE |
| TURN-RT-03 | C5 (TURN-POS-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-01 | C6 (TURN-POS-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-01 | C11 (TURN-SIG-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-02 | C4 (TURN-GEN-04) | INSTRUCTION | ADVICE |
| TURN-USER-02 | C25 (TURN-YLD-08) | INSTRUCTION | ADVICE |
| TURN-USER-05 | C25 (TURN-YLD-08) | INSTRUCTION | ADVICE |
| TURN-USER-06 | C25 (TURN-YLD-08) | INSTRUCTION | ADVICE |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-04 | C26 (TURN-SGNL-01), C1 (TURN-GEN-01) | it is safe to do so | can be made safely |
| TURN-SIG-07 | C27 (TURN-SGNL-02) | carefully | cautiously |
| TURN-SIG-08 | C27 (TURN-SGNL-02) | safely | cautiously |
| TURN-SIG-09 | C27 (TURN-SGNL-02) | use caution | cautiously |
| TURN-PROC-03 | C4 (TURN-GEN-04) | proper lane; as soon as possible | well before the turn |
| TURN-RT-01 | C5 (TURN-POS-01), C11 (TURN-SIG-01) | well ahead; when it is safe | as closely as practicable |
| TURN-RT-03 | C5 (TURN-POS-01) | as close as possible; swinging wide | as closely as practicable |
| TURN-LT-01 | C6 (TURN-POS-02), C11 (TURN-SIG-01) | well ahead; when it is safe; center lane | (none) |
| TURN-USER-02 | C25 (TURN-YLD-08) | carefully | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-06 | C31 (TURN-SGNL-06) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | (no gold equivalent) |
| PEDESTRIAN | PEDESTRIAN |
| CYCLIST | CYCLIST |
| U-TURN | U-TURN |
| ONE-WAY ROADWAY | (no gold equivalent) |
| CIRCULAR GREEN SIGNAL | (no gold equivalent) |
| GREEN ARROW | (no gold equivalent) |
| STEADY RED SIGNAL | (no gold equivalent) |
| FLASHING YELLOW ARROW | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | SHARED LEFT-TURN LANE |
| IMPROVED SHOULDER | (no gold equivalent) |
| TURN SIGNAL | (no gold equivalent) |
| WHITE CANE | (no gold equivalent) |
| ASSISTANCE ANIMAL | (no gold equivalent) |
