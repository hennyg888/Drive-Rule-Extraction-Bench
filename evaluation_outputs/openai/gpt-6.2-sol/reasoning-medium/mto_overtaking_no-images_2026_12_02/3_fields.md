# Field agreement: mto_overtaking_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/mto_overtaking_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | mto · overtaking · no-images |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 68 of 77 (58 covered, 10 partial), 72 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 80.6% |
| | same polarity (positive vs NOT) | 84.7% |
| | same strength (MUST > SHOULD > MAY) | 95.8% |
| | stronger · weaker · not a valid modal | 1 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 9 · 5 |
| force | exact | 88.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 80.6% |
| | whole actor | 68.1% |
| evidence | block precision · recall · Jaccard | 75.4% · 88.6% · 69.8% |
| | section precision · recall · Jaccard | 83.2% · 95.7% · 80.7% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 76.0% · 53.0% |
| penalty | gold penalties kept | 5 of 5 |
| | penalties added (none in gold) | 7 |
| vocabulary | gold terms mapped | 6 of 22 (27.3%) |
| | extracted terms with no gold equivalent | 0 of 6 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (14)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-03 | covered | C2 (PASS-GEN-02) | MUST | MUST NOT | same |
| PASS-GEN-05 | partial (action) | C4 (PASS-GEN-04) | MUST | MUST NOT | same |
| PASS-PROC-03 | covered | C6 (PASS-PROC-02) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C9 (PASS-PROC-05) | MUST NOT | MUST | same |
| PASS-PROC-06 | covered | C9 (PASS-PROC-05) | MUST NOT | MUST | same |
| PASS-SIGN-03 | partial (strength) | C64 (PASS-BEING-06) | MUST | SHOULD | weaker |
| PASS-SIGN-04 | partial (strength) | C65 (PASS-BEING-07) | MUST | SHOULD | weaker |
| PASS-USER-05 | covered | C37 (PASS-USER-10) | MUST NOT | MUST | same |
| PASS-USER-06 | covered | C37 (PASS-USER-10) | MUST NOT | MUST | same |
| PASS-USER-07 | covered | C32 (PASS-USER-05) | MUST NOT | MUST | same |
| PASS-USER-10 | covered | C35 (PASS-USER-08) | MUST NOT | MUST | same |
| PASS-USER-11 | covered | C36 (PASS-USER-09) | MUST NOT | MUST | same |
| PASS-USER-24 | partial (strength) | C40 (PASS-USER-13) | SHOULD | MUST | stronger |
| PASS-USER-25 | partial (exception) | C46 (PASS-BUS-05) | MUST | MUST NOT | same |

## Force differences (8)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-NIGHT-03 | C54 (PASS-NIGHT-02) | INSTRUCTION | REQUIREMENT |
| PASS-NIGHT-04 | C53 (PASS-NIGHT-01) | INSTRUCTION | REQUIREMENT |
| PASS-SIGN-03 | C64 (PASS-BEING-06) | REQUIREMENT | ADVICE |
| PASS-SIGN-04 | C65 (PASS-BEING-07) | REQUIREMENT | ADVICE |
| PASS-USER-16 | C41 (PASS-USER-14) | REQUIREMENT | INSTRUCTION |
| PASS-USER-20 | C52 (PASS-WORK-06) | REQUIREMENT | INSTRUCTION |
| PASS-USER-24 | C40 (PASS-USER-13) | ADVICE | INSTRUCTION |
| PASS-USER-25 | C46 (PASS-BUS-05) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (14)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-03 | C2 (PASS-GEN-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-01 | C6 (PASS-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-02 | C8 (PASS-PROC-04) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-03 | C6 (PASS-PROC-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-04 | C9 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-05 | C9 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-06 | C9 (PASS-PROC-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-PROC-07 | C10 (PASS-PROC-06) | PASSER | DRIVER | yes (DRIVER) |
| PASS-NIGHT-03 | C54 (PASS-NIGHT-02) | PASSER | DRIVER | yes (DRIVER) |
| PASS-NIGHT-04 | C55 (PASS-NIGHT-03) | PASSER | DRIVER | yes (DRIVER) |
| PASS-NIGHT-04 | C53 (PASS-NIGHT-01) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-07 | C32 (PASS-USER-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-08 | C32 (PASS-USER-05) | PASSER | DRIVER | yes (DRIVER) |
| PASS-USER-12 | C36 (PASS-USER-09) | PASSER | DRIVER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (13)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C2 (PASS-GEN-02) | sure | enough space and time; without danger to yourself or others |
| PASS-GEN-02 | C2 (PASS-GEN-02) | in doubt; safely | enough space and time; without danger to yourself or others |
| PASS-GEN-03 | C2 (PASS-GEN-02) | safely | enough space and time; without danger to yourself or others |
| PASS-GEN-04 | C1 (PASS-GEN-01) | preparing to turn left | (none) |
| PASS-GEN-05 | C4 (PASS-GEN-04) | not stay in that lane after passing | (none) |
| PASS-PROC-06 | C9 (PASS-PROC-05) | suddenly | cutting off |
| PASS-NIGHT-03 | C54 (PASS-NIGHT-02) | approaching the vehicle to be passed from behind | as you approach |
| PASS-SIDE-02 | C25 (PASS-SIDE-04) | slower vehicle; move to the right | suddenly changing lanes |
| PASS-USER-06 | C37 (PASS-USER-10) | moved right | the way is clear |
| PASS-USER-17 | C28 (PASS-USER-01) | be prepared for pedestrians to make sudden or unexpected moves | a reasonable speed; be ready |
| PASS-USER-24 | C40 (PASS-USER-13) | it is possible to change lanes | (none) |
| PASS-BEING-01 | C61 (PASS-BEING-03) | move to the right; in safety | pass safely |
| PASS-TOW-02 | C68 (PASS-TOW-02) | too soon | more room than when passing without a trailer |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| MEDIAN | MEDIAN STRIP |
| FREEWAY | FREEWAY |
