# Field agreement: mto_overtaking_full-corpus_2026_11_29

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/no-thinking/mto_overtaking_full-corpus_2026_11_29.json` |
| Extractor | qwen / qwen3.8-27b / no-thinking |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 27 of 77 (17 covered, 10 partial), 27 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 59.3% |
| | same polarity (positive vs NOT) | 88.9% |
| | same strength (MUST > SHOULD > MAY) | 66.7% |
| | stronger · weaker · not a valid modal | 0 · 9 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 9 |
| force | exact | 55.6% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 55.6% |
| | whole actor | 40.7% |
| evidence | block precision · recall · Jaccard | 100.0% · 66.9% · 66.9% |
| | section precision · recall · Jaccard | 100.0% · 83.6% · 83.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 19.4% · 66.7% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 2 of 22 (9.1%) |
| | extracted terms with no gold equivalent | 1 of 3 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (11)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-PROC-02 | partial (strength) | C4 (PASS-PROC-02) | MUST | SHOULD | weaker |
| PASS-PROC-03 | covered | C3 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C5 (PASS-PROC-03) | MUST NOT | MUST | same |
| PASS-PROC-06 | partial (strength) | C6 (PASS-PROC-04) | MUST NOT | SHOULD NOT | weaker |
| PASS-LOC-03 | partial (strength) | C11 (PASS-LOC-03) | MUST NOT | SHOULD NOT | weaker |
| PASS-SIDE-02 | partial (strength) | C18 (PASS-SIDE-04) | MUST | SHOULD NOT | weaker |
| PASS-USER-04 | partial (strength) | C22 (PASS-USER-04) | MUST | SHOULD | weaker |
| PASS-BEING-01 | partial (strength) | C23 (PASS-BEING-01) | MUST | SHOULD | weaker |
| PASS-BEING-04 | partial (strength) | C24 (PASS-BEING-02) | MUST | SHOULD | weaker |
| PASS-BEING-05 | partial (strength) | C24 (PASS-BEING-02) | MUST | SHOULD | weaker |
| PASS-BEING-06 | partial (strength) | C25 (PASS-BEING-03) | MUST | SHOULD | weaker |

## Force differences (12)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-GEN-02 | C1 (PASS-GEN-01) | INSTRUCTION | REQUIREMENT |
| PASS-PROC-02 | C4 (PASS-PROC-02) | INSTRUCTION | ADVICE |
| PASS-PROC-06 | C6 (PASS-PROC-04) | INSTRUCTION | ADVICE |
| PASS-LOC-03 | C11 (PASS-LOC-03) | INSTRUCTION | ADVICE |
| PASS-SIDE-02 | C18 (PASS-SIDE-04) | INSTRUCTION | ADVICE |
| PASS-USER-04 | C22 (PASS-USER-04) | INSTRUCTION | ADVICE |
| PASS-USER-13 | C2 (PASS-GEN-02) | INSTRUCTION | REQUIREMENT |
| PASS-BEING-01 | C23 (PASS-BEING-01) | REQUIREMENT | ADVICE |
| PASS-BEING-04 | C24 (PASS-BEING-02) | INSTRUCTION | ADVICE |
| PASS-BEING-05 | C24 (PASS-BEING-02) | INSTRUCTION | ADVICE |
| PASS-BEING-06 | C25 (PASS-BEING-03) | INSTRUCTION | ADVICE |

## Actor differences (head term) (12)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-GEN-02 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-01 | C9 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C10 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C11 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-06 | C16 (PASS-SIDE-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-07 | C15 (PASS-SIDE-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-01 | C17 (PASS-SIDE-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-02 | C18 (PASS-SIDE-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-03 | C19 (PASS-USER-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-04 | C22 (PASS-USER-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C2 (PASS-GEN-02) | DRIVER | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (11)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | sure | without danger to self or others |
| PASS-GEN-02 | C1 (PASS-GEN-01) | in doubt; safely | without danger to self or others |
| PASS-PROC-06 | C6 (PASS-PROC-04) | suddenly | (none) |
| PASS-NIGHT-03 | C12 (PASS-NIGHT-01) | approaching the vehicle to be passed from behind | (none) |
| PASS-LOC-03 | C11 (PASS-LOC-03) | to pass in safety; approaching the crest of a hill | enough clear distance |
| PASS-SIDE-02 | C18 (PASS-SIDE-04) | suddenly; slower vehicle; move to the right | (none) |
| PASS-USER-17 | C21 (PASS-USER-03) | be prepared for pedestrians to make sudden or unexpected moves | reasonable speed |
| PASS-BEING-01 | C23 (PASS-BEING-01) | move to the right; wants to pass; in safety | (none) |
| PASS-BEING-04 | C24 (PASS-BEING-02) | move closer to the right side of the lane | (none) |
| PASS-BEING-05 | C24 (PASS-BEING-02) | be prepared to slow down | (none) |
| PASS-BEING-06 | C25 (PASS-BEING-03) | as soon as possible; a truck wants to pass | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| PASSED VEHICLE | (no gold equivalent) |
