# Field agreement: mto_overtaking_full-corpus_2026_11_23

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/mto_overtaking_full-corpus_2026_11_23.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | mto · overtaking · full-corpus |
| Gold set | `gold_set/mto/overtaking/gold_set.json` |
| Matched gold rules | 71 of 77 (65 covered, 6 partial), 71 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 81.7% |
| | same polarity (positive vs NOT) | 84.5% |
| | same strength (MUST > SHOULD > MAY) | 97.2% |
| | stronger · weaker · not a valid modal | 2 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 11 · 2 |
| force | exact | 94.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 40.8% |
| | whole actor | 28.2% |
| evidence | block precision · recall · Jaccard | 72.3% · 91.9% · 69.0% |
| | section precision · recall · Jaccard | 80.9% · 96.9% · 79.4% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 52.3% · 58.5% |
| penalty | gold penalties kept | 4 of 4 |
| | penalties added (none in gold) | 9 |
| vocabulary | gold terms mapped | 10 of 22 (45.5%) |
| | extracted terms with no gold equivalent | 2 of 12 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (13)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PASS-GEN-03 | covered | C1 (PASS-GEN-01) | MUST | MUST NOT | same |
| PASS-PROC-03 | covered | C3 (PASS-PROC-01) | MUST NOT | MUST | same |
| PASS-PROC-05 | covered | C5 (PASS-PROC-03) | MUST NOT | MUST | same |
| PASS-PROC-06 | covered | C5 (PASS-PROC-03) | MUST NOT | MUST | same |
| PASS-SIDE-04 | covered | C12 (PASS-LOC-04) | MUST | MUST NOT | same |
| PASS-USER-03 | covered | C33 (PASS-USER-05) | MUST | MUST NOT | same |
| PASS-USER-05 | covered | C41 (PASS-USER-13) | MUST NOT | MUST | same |
| PASS-USER-06 | covered | C41 (PASS-USER-13) | MUST NOT | MUST | same |
| PASS-USER-07 | covered | C34 (PASS-USER-06) | MUST NOT | MUST | same |
| PASS-USER-09 | partial (strength) | C48 (PASS-USER-20) | SHOULD | MUST | stronger |
| PASS-USER-10 | covered | C37 (PASS-USER-09) | MUST NOT | MUST | same |
| PASS-USER-11 | covered | C38 (PASS-USER-10) | MUST NOT | MUST | same |
| PASS-USER-24 | partial (strength) | C32 (PASS-USER-04) | SHOULD | MUST | stronger |

## Force differences (4)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PASS-USER-09 | C48 (PASS-USER-20) | ADVICE | INSTRUCTION |
| PASS-USER-16 | C44 (PASS-USER-16) | REQUIREMENT | INSTRUCTION |
| PASS-USER-19 | C46 (PASS-USER-18) | INSTRUCTION | REQUIREMENT |
| PASS-USER-24 | C32 (PASS-USER-04) | ADVICE | INSTRUCTION |

## Actor differences (head term) (42)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-GEN-02 | C1 (PASS-GEN-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-GEN-05 | C27 (PASS-SIDE-09) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-01 | C10 (PASS-LOC-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-02 | C13 (PASS-LOC-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-03 | C14 (PASS-LOC-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-04 | C9 (PASS-LOC-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-05 | C11 (PASS-LOC-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-06 | C24 (PASS-SIDE-06) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-07 | C23 (PASS-SIDE-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-LOC-08 | C12 (PASS-LOC-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-01 | C17 (PASS-MARK-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-MARK-02 | C18 (PASS-MARK-02) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIGN-01 | C15 (PASS-LOC-07) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIGN-02 | C16 (PASS-LOC-08) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-01 | C25 (PASS-SIDE-07) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-02 | C26 (PASS-SIDE-08) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-03 | C43 (PASS-USER-15) | DRIVER | PASSER | yes (DRIVER) |
| PASS-SIDE-04 | C12 (PASS-LOC-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-02 | C33 (PASS-USER-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-03 | C33 (PASS-USER-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-04 | C32 (PASS-USER-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-05 | C41 (PASS-USER-13) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-06 | C41 (PASS-USER-13) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-09 | C48 (PASS-USER-20) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-10 | C37 (PASS-USER-09) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-11 | C38 (PASS-USER-10) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-13 | C42 (PASS-USER-14) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-14 | C42 (PASS-USER-14) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-15 | C7 (PASS-PROC-05) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-17 | C29 (PASS-USER-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-18 | C46 (PASS-USER-18) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-19 | C46 (PASS-USER-18) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-20 | C47 (PASS-USER-19) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-21 | C45 (PASS-USER-17) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-22 | C45 (PASS-USER-17) | DRIVER | PASSER | yes (DRIVER) |
| PASS-USER-24 | C32 (PASS-USER-04) | DRIVER | PASSER | yes (DRIVER) |
| PASS-WX-01 | C49 (PASS-WX-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-WX-02 | C49 (PASS-WX-01) | DRIVER | PASSER | yes (DRIVER) |
| PASS-WX-03 | C51 (PASS-WX-03) | DRIVER | PASSER | yes (DRIVER) |
| PASS-TOW-01 | C57 (PASS-TOW-01) | DRIVER towing a trailer | PASSER | yes (DRIVER) |
| PASS-TOW-02 | C57 (PASS-TOW-01) | DRIVER towing a trailer | PASSER | yes (DRIVER) |

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (26)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PASS-GEN-01 | C1 (PASS-GEN-01) | sure; without danger | enough space and time to complete it safely |
| PASS-GEN-02 | C1 (PASS-GEN-01) | in doubt | enough space and time to complete it safely |
| PASS-GEN-04 | C19 (PASS-SIDE-01) | preparing to turn left | (none) |
| PASS-GEN-05 | C27 (PASS-SIDE-09) | not stay in that lane after passing | when possible |
| PASS-PROC-01 | C3 (PASS-PROC-01) | the way is clear | safe space |
| PASS-PROC-06 | C5 (PASS-PROC-03) | suddenly | gradually; the way is clear |
| PASS-NIGHT-03 | C8 (PASS-PROC-06) | approaching the vehicle to be passed from behind | necessary; the way is clear |
| PASS-LOC-03 | C14 (PASS-LOC-06) | to pass in safety | approaching; enough clear distance ahead |
| PASS-SIDE-02 | C26 (PASS-SIDE-08) | slower vehicle; move to the right | suddenly |
| PASS-SIDE-04 | C12 (PASS-LOC-04) | slow down | near |
| PASS-USER-03 | C33 (PASS-USER-05) | the DRIVER feels the horn must be used | necessary; quickly and lightly; some distance away |
| PASS-USER-06 | C41 (PASS-USER-13) | moved right | (none) |
| PASS-USER-07 | C34 (PASS-USER-06) | closely | more room |
| PASS-USER-09 | C48 (PASS-USER-20) | limited speed; anticipate | (none) |
| PASS-USER-15 | C7 (PASS-PROC-05) | watch carefully | (none) |
| PASS-USER-17 | C29 (PASS-USER-01) | be prepared for pedestrians to make sudden or unexpected moves | reasonable speed |
| PASS-USER-19 | C46 (PASS-USER-18) | early and gradually | reduce speed; with caution |
| PASS-USER-20 | C47 (PASS-USER-19) | it is not safe to do so | moving over is safe; well in advance |
| PASS-USER-21 | C45 (PASS-USER-17) | slow down | with caution; safe to do so |
| PASS-USER-24 | C32 (PASS-USER-04) | it is possible to change lanes | (none) |
| PASS-USER-25 | C40 (PASS-USER-12) | a safe distance | (none) |
| PASS-WX-02 | C49 (PASS-WX-01) | moving slowly | (none) |
| PASS-BEING-01 | C53 (PASS-BEING-02) | move to the right; wants to pass | in safety |
| PASS-BEING-05 | C54 (PASS-BEING-03) | be prepared to slow down | closer to the right side |
| PASS-BEING-06 | C20 (PASS-SIDE-02) | a truck wants to pass | as soon as possible |
| PASS-TOW-02 | C57 (PASS-TOW-01) | too soon | enough time and room; more room |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PASS | PASS |
| PASSER | PASSER |
| BLIND SPOT | BLIND SPOT |
| CYCLIST | CYCLIST |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | PEDESTRIAN CROSSOVER |
| MEDIAN STRIP | MEDIAN STRIP |
| SHARROW | (no gold equivalent) |
| FREEWAY | FREEWAY |
| LONG COMMERCIAL VEHICLE | LONG COMMERCIAL VEHICLE |
| WHITEOUT | (no gold equivalent) |
