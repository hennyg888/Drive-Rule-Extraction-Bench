# Field agreement: mto_turning_full-corpus_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/mto_turning_full-corpus_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | mto · turning · full-corpus |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 91 of 98 (88 covered, 3 partial), 102 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 87.2% |
| | same polarity (positive vs NOT) | 92.2% |
| | same strength (MUST > SHOULD > MAY) | 97.1% |
| | stronger · weaker · not a valid modal | 0 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 13 · 0 |
| force | exact | 90.2% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 77.5% |
| evidence | block precision · recall · Jaccard | 60.2% · 89.3% · 57.0% |
| | section precision · recall · Jaccard | 78.6% · 91.3% · 72.3% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 74.5% · 52.2% |
| penalty | gold penalties kept | 11 of 11 |
| | penalties added (none in gold) | 6 |
| vocabulary | gold terms mapped | 10 of 15 (66.7%) |
| | extracted terms with no gold equivalent | 5 of 15 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (13)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-04 | covered | C7 (TURN-GEN-07) | MUST | SHOULD | weaker |
| TURN-RT-08 | covered | C18 (TURN-RGHT-02) | MUST | MUST NOT | same |
| TURN-RT-09 | covered | C56 (TURN-SIG-06) | MAY | MAY ONLY | same |
| TURN-RT-10 | covered | C56 (TURN-SIG-06) | MUST | MAY ONLY | weaker |
| TURN-RT-13 | covered | C19 (TURN-RGHT-03) | MUST | MUST NOT | same |
| TURN-LT-05 | covered | C29 (TURN-LEFT-08) | MUST NOT | MUST | same |
| TURN-LT-07 | covered | C31 (TURN-LEFT-10) | MUST NOT | MUST | same |
| TURN-LT-08 | covered | C31 (TURN-LEFT-10) | MUST NOT | MUST | same |
| TURN-LT-15 | covered | C57 (TURN-SIG-07) | MAY | MAY ONLY | same |
| TURN-LT-16 | covered | C57 (TURN-SIG-07) | MUST | MAY ONLY | weaker |
| TURN-LT-17 | covered | C25 (TURN-LEFT-04) | MUST | MUST NOT | same |
| TURN-LTL-04 | covered | C38 (TURN-LEFT-17) | MUST NOT | MUST | same |
| TURN-RBT-01 | covered | C81 (TURN-RND-02) | MUST NOT | MUST | same |

## Force differences (10)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-01 | C3 (TURN-GEN-03) | INSTRUCTION | REQUIREMENT |
| TURN-GEN-02 | C1 (TURN-GEN-01) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-17 | C3 (TURN-GEN-03) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C20 (TURN-RGHT-04) | REQUIREMENT | INSTRUCTION |
| TURN-RT-04 | C7 (TURN-GEN-07) | INSTRUCTION | ADVICE |
| TURN-RT-10 | C56 (TURN-SIG-06) | INSTRUCTION | PERMISSION |
| TURN-LT-01 | C27 (TURN-LEFT-06) | REQUIREMENT | INSTRUCTION |
| TURN-LT-16 | C57 (TURN-SIG-07) | REQUIREMENT | PERMISSION |
| TURN-USER-01 | C6 (TURN-GEN-06) | INSTRUCTION | REQUIREMENT |
| TURN-UT-04 | C76 (TURN-UTRN-04) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (1)

| Gold rule | Extracted rules | Gold blocks | Extracted blocks | Section recall |
|---|---|---|---|---|
| TURN-GEN-17 | C3 (TURN-GEN-03) | 29.44 | 5.11, 5.9, 7.25, 9.1, 9.3 | 0.0% |

## Gold vague terms not found (15)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | the correct signal | well before turning |
| TURN-GEN-07 | C101 (TURN-TEST-01) | if necessary | (none) |
| TURN-GEN-11 | C107 (TURN-TEST-07) | the way is not clear | (none) |
| TURN-GEN-17 | C3 (TURN-GEN-03) | another vehicle could overtake the DRIVER while turning | each relevant BLIND SPOT; the way is clear; enough space to complete the manoeuvre safely |
| TURN-GEN-20 | C116 (TURN-TEST-16), C14 (TURN-GEN-14) | without slowing down other traffic | safe to start; a steady speed slow enough to retain full control; gradually increase speed; gently feed it |
| TURN-GEN-23 | C119 (TURN-TEST-19) | moderately | normal traffic speed; accelerate smoothly to blend with traffic |
| TURN-RT-04 | C17 (TURN-RGHT-01), C7 (TURN-GEN-07) | other smaller vehicles | (none) |
| TURN-RT-07 | C20 (TURN-RGHT-04), C117 (TURN-TEST-17) | cannot be used for other reasons | close to the right side; as far right as possible; when safe; otherwise unusable |
| TURN-RT-08 | C18 (TURN-RGHT-02) | safely; extra care | safe to enter |
| TURN-RT-13 | C19 (TURN-RGHT-03) | well back | large vehicle |
| TURN-RT-14 | C117 (TURN-TEST-17) | cannot be used for other reasons | otherwise unusable |
| TURN-LT-17 | C25 (TURN-LEFT-04) | well back | large vehicle |
| TURN-SIG-06 | C62 (TURN-SIG-12) | cannot stop safely | able to do so safely; with caution |
| TURN-SIG-12 | C62 (TURN-SIG-12) | cannot stop safely | able to do so safely; with caution |
| TURN-UT-01 | C73 (TURN-UTRN-01) | not possible | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| PEDESTRIAN | PEDESTRIAN |
| BLIND SPOT | BLIND SPOT |
| YIELD | RIGHT-OF-WAY |
| STOP LINE | STOP LINE |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| BIKE LANE | BIKE LANE |
| BIKE BOX | (no gold equivalent) |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
| U-TURN | U-TURN |
| HAND-OVER-HAND STEERING | (no gold equivalent) |
| TRANSIT PRIORITY SIGNAL | (no gold equivalent) |
