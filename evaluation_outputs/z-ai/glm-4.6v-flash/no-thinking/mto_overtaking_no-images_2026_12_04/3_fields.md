# Field agreement: mto_overtaking_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/z-ai/glm-4.6v-flash/no-thinking/mto_overtaking_no-images_2026_12_04.json` |
| Extractor | z-ai / glm-4.6v-flash / no-thinking |
| Handbook · topic · modality | mto · overtaking · no-images |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 14 of 77 (8 covered, 6 partial), 14 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 50.0% |
| | same polarity (positive vs NOT) | 71.4% |
| | same strength (MUST > SHOULD > MAY) | 71.4% |
| | stronger · weaker · not a valid modal | 0 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 3 · 4 |
| force | exact | 57.1% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 64.3% |
| | whole actor | 35.7% |
| evidence | block precision · recall · Jaccard | 89.3% · 71.6% · 70.8% |
| | section precision · recall · Jaccard | 100.0% · 83.9% · 83.9% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 12.5% · 20.0% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 22 (9.1%) |
| | extracted terms with no gold equivalent | 0 of 2 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (7)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-03 | covered | C1 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C1 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-07 | covered | C2 (PASS-PROC-02) | MUST | MUST NOT | same |
| PASS-SIDE-02 | partial (strength) | C7 (PASS-SIDE-02) | MUST | SHOULD NOT | weaker |
| PASS-USER-15 | partial (strength) | C5 (PASS-PROC-05) | MUST | SHOULD | weaker |
| PASS-BEING-04 | partial (strength) | C11 (PASS-BEING-02) | MUST | SHOULD | weaker |
| PASS-BEING-06 | partial (strength) | C12 (PASS-BEING-03) | MUST | SHOULD | weaker |

## Force differences (6)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-LOC-03 | C4 (PASS-PROC-04) | INSTRUCTION | REQUIREMENT |
| PASS-SIDE-02 | C7 (PASS-SIDE-02) | INSTRUCTION | ADVICE |
| PASS-USER-15 | C5 (PASS-PROC-05) | INSTRUCTION | ADVICE |
| PASS-BEING-01 | C10 (PASS-BEING-01) | REQUIREMENT | INSTRUCTION |
| PASS-BEING-04 | C11 (PASS-BEING-02) | INSTRUCTION | ADVICE |
| PASS-BEING-06 | C12 (PASS-BEING-03) | INSTRUCTION | ADVICE |

## Actor differences (head term) (5)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-LOC-01 | C3 (PASS-PROC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C4 (PASS-PROC-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-01 | C6 (PASS-SIDE-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-02 | C7 (PASS-SIDE-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-15 | C5 (PASS-PROC-05) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (7)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-PROC-01 | C1 (PASS-PROC-01) | the way is clear | check mirrors and blind spot |
| PASS-LOC-03 | C4 (PASS-PROC-04) | not enough clear distance ahead; to pass in safety; approaching the crest of a hill | (none) |
| PASS-SIDE-02 | C7 (PASS-SIDE-02) | suddenly; slower vehicle; move to the right | (none) |
| PASS-USER-15 | C5 (PASS-PROC-05) | watch carefully | (none) |
| PASS-BEING-01 | C10 (PASS-BEING-01) | move to the right; wants to pass; in safety | (none) |
| PASS-BEING-04 | C11 (PASS-BEING-02) | move closer to the right side of the lane | (none) |
| PASS-BEING-06 | C12 (PASS-BEING-03) | as soon as possible; a truck wants to pass | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
