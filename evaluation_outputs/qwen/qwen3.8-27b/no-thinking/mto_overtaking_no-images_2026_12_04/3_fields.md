# Field agreement: mto_overtaking_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/mto_overtaking_no-images_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | mto · overtaking · no-images |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 25 of 77 (14 covered, 11 partial), 26 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 61.5% |
| | same polarity (positive vs NOT) | 92.3% |
| | same strength (MUST > SHOULD > MAY) | 69.2% |
| | stronger · weaker · not a valid modal | 0 · 8 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 8 |
| force | exact | 65.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 50.0% |
| | whole actor | 34.6% |
| evidence | block precision · recall · Jaccard | 100.0% · 70.9% · 70.9% |
| | section precision · recall · Jaccard | 100.0% · 84.3% · 84.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 30.3% · 100.0% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 22 (9.1%) |
| | extracted terms with no gold equivalent | 1 of 3 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (10)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-02 | partial (strength) | C5 (PASS-PROC-03) | MUST | SHOULD | weaker |
| PASS-PROC-03 | covered | C3 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C6 (PASS-PROC-04) | MUST NOT | MUST | same |
| PASS-PROC-06 | partial (strength) | C7 (PASS-PROC-05) | MUST NOT | SHOULD NOT | weaker |
| PASS-LOC-03 | partial (strength) | C11 (PASS-LOC-03) | MUST NOT | SHOULD NOT | weaker |
| PASS-SIDE-02 | partial (strength) | C15 (PASS-SIDE-04) | MUST | SHOULD | weaker |
| PASS-BEING-01 | partial (strength) | C20 (PASS-BEING-01) | MUST | SHOULD | weaker |
| PASS-BEING-06 | partial (strength) | C22 (PASS-BEING-03) | MUST | SHOULD | weaker |
| PASS-TOW-01 | partial (strength) | C27 (PASS-TOW-02) | MUST | SHOULD | weaker |
| PASS-TOW-02 | partial (strength) | C26 (PASS-TOW-01) | MUST | SHOULD | weaker |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-02 | C5 (PASS-PROC-03) | INSTRUCTION | ADVICE |
| PASS-PROC-06 | C7 (PASS-PROC-05) | INSTRUCTION | ADVICE |
| PASS-LOC-03 | C11 (PASS-LOC-03) | INSTRUCTION | ADVICE |
| PASS-SIDE-02 | C15 (PASS-SIDE-04) | INSTRUCTION | ADVICE |
| PASS-BEING-01 | C20 (PASS-BEING-01) | REQUIREMENT | ADVICE |
| PASS-BEING-06 | C22 (PASS-BEING-03) | INSTRUCTION | ADVICE |
| PASS-TOW-01 | C27 (PASS-TOW-02) | INSTRUCTION | ADVICE |
| PASS-TOW-02 | C26 (PASS-TOW-01) | INSTRUCTION | ADVICE |

## Actor differences (head term) (13)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-01 | C9 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C10 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C11 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-06 | C13 (PASS-SIDE-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-07 | C12 (PASS-SIDE-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-01 | C14 (PASS-SIDE-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-02 | C15 (PASS-SIDE-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C2 (PASS-GEN-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-BEING-01 | C20 (PASS-BEING-01) | DRIVER being passed | PASSED VEHICLE driver | yes (DRIVER) |
| PASS-BEING-02 | C21 (PASS-BEING-02) | DRIVER being passed | PASSED VEHICLE driver | yes (DRIVER) |
| PASS-TOW-01 | C27 (PASS-TOW-02) | DRIVER towing a trailer | PASSER towing a trailer | yes (DRIVER) |
| PASS-TOW-02 | C26 (PASS-TOW-01) | DRIVER towing a trailer | PASSER towing a trailer | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (9)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | sure | without danger to self or others |
| PASS-PROC-01 | C3 (PASS-PROC-01), C4 (PASS-PROC-02) | the way is clear | (none) |
| PASS-PROC-06 | C7 (PASS-PROC-05) | suddenly | (none) |
| PASS-NIGHT-03 | C23 (PASS-NIGHT-01) | approaching the vehicle to be passed from behind | (none) |
| PASS-LOC-03 | C11 (PASS-LOC-03) | to pass in safety; approaching the crest of a hill | not enough clear distance |
| PASS-SIDE-02 | C15 (PASS-SIDE-04) | suddenly; slower vehicle; move to the right | (none) |
| PASS-BEING-01 | C20 (PASS-BEING-01) | move to the right; wants to pass; in safety | (none) |
| PASS-BEING-06 | C22 (PASS-BEING-03) | as soon as possible; a truck wants to pass | (none) |
| PASS-TOW-02 | C26 (PASS-TOW-01) | too soon | more room |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| PASSED VEHICLE | (no gold equivalent) |
