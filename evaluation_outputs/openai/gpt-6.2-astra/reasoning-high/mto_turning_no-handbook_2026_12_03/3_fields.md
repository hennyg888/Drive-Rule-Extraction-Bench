# Field agreement: mto_turning_no-handbook_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/mto_turning_no-handbook_2026_12_03.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | mto · turning · no-handbook |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 65 of 98 (50 covered, 15 partial), 81 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 90.1% |
| | same polarity (positive vs NOT) | 93.8% |
| | same strength (MUST > SHOULD > MAY) | 96.3% |
| | stronger · weaker · not a valid modal | 0 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 5 |
| force | exact | 76.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 93.8% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 47.0% · 36.2% |
| penalty | gold penalties kept | 7 of 11 |
| | penalties added (none in gold) | 6 |
| vocabulary | gold terms mapped | 5 of 15 (33.3%) |
| | extracted terms with no gold equivalent | 5 of 10 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (8)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-08 | partial (condition) | C19 (TURN-RGT-04) | MUST | MAY | weaker |
| TURN-RT-10 | partial (action) | C36 (TURN-CTRL-07) | MUST | MAY | weaker |
| TURN-RT-13 | partial (action) | C52 (TURN-USER-09) | MUST | MUST NOT | same |
| TURN-LT-03 | partial (action) | C26 (TURN-LFT-06) | MUST | MUST NOT | same |
| TURN-LT-04 | partial (action) | C26 (TURN-LFT-06) | MUST | MUST NOT | same |
| TURN-LT-05 | covered | C27 (TURN-LFT-07) | MUST NOT | MUST | same |
| TURN-LT-16 | covered | C37 (TURN-CTRL-08) | MUST | MAY | weaker |
| TURN-RBT-01 | covered | C67 (TURN-RND-01) | MUST NOT | MUST | same |

## Force differences (19)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-02 | C3 (TURN-PREP-03) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-26 | C48 (TURN-USER-05) | REQUIREMENT | INSTRUCTION |
| TURN-RT-02 | C16 (TURN-RGT-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-06 | C45 (TURN-USER-02) | REQUIREMENT | INSTRUCTION |
| TURN-RT-07 | C17 (TURN-RGT-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-08 | C19 (TURN-RGT-04) | INSTRUCTION | PERMISSION |
| TURN-RT-10 | C36 (TURN-CTRL-07) | INSTRUCTION | PERMISSION |
| TURN-LT-03 | C45 (TURN-USER-02) | REQUIREMENT | INSTRUCTION |
| TURN-LT-10 | C21 (TURN-LFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-11 | C22 (TURN-LFT-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-12 | C23 (TURN-LFT-03) | INSTRUCTION | REQUIREMENT |
| TURN-LT-13 | C24 (TURN-LFT-04) | INSTRUCTION | REQUIREMENT |
| TURN-LT-16 | C37 (TURN-CTRL-08) | REQUIREMENT | PERMISSION |
| TURN-LTL-01 | C11 (TURN-SIGN-02) | INSTRUCTION | REQUIREMENT |
| TURN-LTL-01 | C12 (TURN-SIGN-03) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-06 | C42 (TURN-CTRL-13) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-12 | C42 (TURN-CTRL-13) | INSTRUCTION | REQUIREMENT |
| TURN-USER-01 | C44 (TURN-USER-01) | INSTRUCTION | REQUIREMENT |
| TURN-UT-04 | C60 (TURN-UTRN-05) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (18)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-01 | C6 (TURN-PREP-06) | enough space; safely | the way is clear |
| TURN-GEN-02 | C2 (TURN-PREP-02), C3 (TURN-PREP-03) | the correct signal | may affect; plainly visible; well before; would mislead others |
| TURN-GEN-03 | C1 (TURN-PREP-01) | the way is clear | in safety |
| TURN-GEN-16 | C8 (TURN-PREP-08) | the way is clear; just before | (none) |
| TURN-RT-02 | C16 (TURN-RGT-01) | the way is clear; as far to the right of the road as possible | not practicable; as close as practicable |
| TURN-RT-04 | C18 (TURN-RGT-03) | other smaller vehicles | (none) |
| TURN-RT-07 | C17 (TURN-RGT-02) | it is safe; cannot be used for other reasons | as close as practicable; make that course impracticable |
| TURN-RT-08 | C19 (TURN-RGT-04) | safely; extra care | without cutting off |
| TURN-RT-13 | C52 (TURN-USER-09) | well back | large vehicle |
| TURN-LT-10 | C21 (TURN-LFT-01), C29 (TURN-LFT-09) | when possible | the way is clear |
| TURN-LT-12 | C23 (TURN-LFT-03), C29 (TURN-LFT-09) | when possible | the way is clear |
| TURN-LT-14 | C29 (TURN-LFT-09) | when it is safe to do so; normal traffic speed | the way is clear |
| TURN-SIG-06 | C42 (TURN-CTRL-13) | cannot stop safely | can be made safely; with caution |
| TURN-SIG-11 | C43 (TURN-CTRL-14) | with caution | when safe; the turn path is clear |
| TURN-SIG-12 | C42 (TURN-CTRL-13) | cannot stop safely | can be made safely; with caution |
| TURN-UT-09 | C66 (TURN-UTRN-11) | as far as possible off the travelled part of the road | slowly |
| TURN-UT-10 | C66 (TURN-UTRN-11) | the way is clear; smoothly; sharply | slowly |
| TURN-UT-12 | C66 (TURN-UTRN-11) | the way is clear | slowly |

## Gold penalties not kept (4)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-26 | C48 (TURN-USER-05), C49 (TURN-USER-06) | Three demerit points for failing to yield the right-of-way. |
| TURN-RT-06 | C45 (TURN-USER-02) | Three demerit points for failing to yield the right-of-way. |
| TURN-LT-03 | C26 (TURN-LFT-06), C45 (TURN-USER-02) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIG-02 | C44 (TURN-USER-01) | Three demerit points for failing to yield the right-of-way. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| ROADWAY | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| U-TURN | U-TURN |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| CENTRE TURN LANE | TWO-WAY LEFT-TURN LANE |
| BIKE BOX | (no gold equivalent) |
| ROUNDABOUT | (no gold equivalent) |
