# Field agreement: mto_overtaking_no-images_2026_12_04

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/qwen/qwen3.8-27b/thinking-xhigh/mto_overtaking_no-images_2026_12_04.json` |
| Extractor | qwen / qwen3.8-27b / thinking-xhigh |
| Handbook · topic · modality | mto · overtaking · no-images |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 49 of 77 (40 covered, 9 partial), 57 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 70.2% |
| | same polarity (positive vs NOT) | 80.7% |
| | same strength (MUST > SHOULD > MAY) | 89.5% |
| | stronger · weaker · not a valid modal | 0 · 6 · 0 |
| | differing pairs that stage 2 judged covered · partial | 10 · 7 |
| force | exact | 87.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 79.0% |
| | whole actor | 50.9% |
| evidence | block precision · recall · Jaccard | 96.9% · 83.3% · 81.2% |
| | section precision · recall · Jaccard | 99.0% · 91.0% · 90.0% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 56.9% · 95.2% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 13 of 22 (59.1%) |
| | extracted terms with no gold equivalent | 0 of 13 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (17)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-05 | partial (exception) | C30 (PASS-FREW-02) | MUST | MUST NOT | same |
| PASS-GEN-07 | covered | C51 (PASS-BEING-06) | MUST | MUST NOT | same |
| PASS-PROC-03 | covered | C4 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C6 (PASS-PROC-03) | MUST NOT | MUST | same |
| PASS-PROC-06 | partial (strength) | C7 (PASS-PROC-04) | MUST NOT | SHOULD NOT | weaker |
| PASS-PROC-07 | covered | C8 (PASS-PROC-05) | MUST | MUST NOT | same |
| PASS-SIGN-03 | partial (strength) | C27 (PASS-LANE-02) | MUST | MAY | weaker |
| PASS-SIGN-03 | partial (strength) | C26 (PASS-LANE-01) | MUST | MAY | weaker |
| PASS-SIGN-04 | partial (strength) | C28 (PASS-LANE-03) | MUST | MAY | weaker |
| PASS-SIDE-01 | partial (strength) | C21 (PASS-SIDE-03) | MAY | MAY ONLY | same |
| PASS-SIDE-02 | covered | C22 (PASS-SIDE-04) | MUST | MUST NOT | same |
| PASS-USER-04 | covered | C43 (PASS-USER-12) | MUST | MUST NOT | same |
| PASS-USER-06 | covered | C40 (PASS-USER-09) | MUST NOT | MUST | same |
| PASS-USER-11 | covered | C37 (PASS-USER-06) | MUST NOT | MAY ONLY | weaker |
| PASS-USER-12 | partial (strength) | C38 (PASS-USER-07) | MUST | SHOULD | weaker |
| PASS-TOW-02 | covered | C55 (PASS-TOW-03) | MUST | MUST NOT | same |
| PASS-TOW-04 | covered | C57 (PASS-TOW-05) | MUST | MUST NOT | same |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-PROC-06 | C7 (PASS-PROC-04) | INSTRUCTION | ADVICE |
| PASS-SIGN-03 | C27 (PASS-LANE-02) | REQUIREMENT | PERMISSION |
| PASS-SIGN-03 | C26 (PASS-LANE-01) | REQUIREMENT | PERMISSION |
| PASS-SIGN-04 | C28 (PASS-LANE-03) | REQUIREMENT | PERMISSION |
| PASS-USER-11 | C37 (PASS-USER-06) | INSTRUCTION | PERMISSION |
| PASS-USER-12 | C38 (PASS-USER-07) | INSTRUCTION | ADVICE |
| PASS-BEING-01 | C47 (PASS-BEING-02) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (12)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-03 | C1 (PASS-GEN-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C4 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C5 (PASS-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-03 | C4 (PASS-PROC-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-04 | C6 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-05 | C6 (PASS-PROC-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-06 | C7 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-NIGHT-03 | C15 (PASS-NIGHT-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-NIGHT-04 | C16 (PASS-NIGHT-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C34 (PASS-USER-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C35 (PASS-USER-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-12 | C38 (PASS-USER-07) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (16)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | sure | without danger to the DRIVER or others |
| PASS-GEN-02 | C3 (PASS-GEN-03) | safely | in doubt |
| PASS-GEN-03 | C1 (PASS-GEN-01) | safely | enough space and time |
| PASS-GEN-05 | C29 (PASS-FREW-01), C30 (PASS-FREW-02) | not stay in that lane after passing | (none) |
| PASS-NIGHT-03 | C15 (PASS-NIGHT-01) | approaching the vehicle to be passed from behind | (none) |
| PASS-LOC-03 | C12 (PASS-LOC-03) | approaching the crest of a hill | not enough clear distance ahead to pass in safety |
| PASS-SIDE-02 | C22 (PASS-SIDE-04), C23 (PASS-SIDE-05) | slower vehicle; move to the right | suddenly |
| PASS-USER-06 | C40 (PASS-USER-09) | moved right | (none) |
| PASS-USER-15 | C42 (PASS-USER-11) | watch carefully | (none) |
| PASS-USER-17 | C25 (PASS-STCAR-02) | be prepared for pedestrians to make sudden or unexpected moves | reasonable speed |
| PASS-BEING-01 | C47 (PASS-BEING-02) | move to the right; wants to pass; in safety | (none) |
| PASS-BEING-04 | C48 (PASS-BEING-03) | move closer to the right side of the lane | (none) |
| PASS-BEING-05 | C49 (PASS-BEING-04) | be prepared to slow down | (none) |
| PASS-BEING-06 | C50 (PASS-BEING-05) | a truck wants to pass | as soon as the DRIVER can |
| PASS-TOW-03 | C56 (PASS-TOW-04) | holding up a line of traffic | (none) |
| PASS-TOW-04 | C57 (PASS-TOW-05), C58 (PASS-TOW-06) | carefully | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| PASS | PASS |
| PASSER | PASSER |
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| SOLID LINE | SOLID LINE |
| BROKEN LINE | BROKEN LINE |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| SNOW PLOW | SNOW PLOW |
| SLOW-MOVING VEHICLE SIGN | SLOW-MOVING VEHICLE SIGN |
| LARGE COMMERCIAL VEHICLE | LARGE VEHICLE |
| FREWAY | FREEWAY |
| TRUCK PASSING LANE | TRUCK PASSING LANE |
| PASSING OR CLIMBING LANE | PASSING LANE |
