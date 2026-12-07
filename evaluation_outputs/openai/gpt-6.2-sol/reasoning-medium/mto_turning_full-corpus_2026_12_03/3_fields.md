# Field agreement: mto_turning_full-corpus_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/mto_turning_full-corpus_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | mto · turning · full-corpus |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 87 of 98 (70 covered, 17 partial), 94 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 88.3% |
| | same polarity (positive vs NOT) | 94.7% |
| | same strength (MUST > SHOULD > MAY) | 96.8% |
| | stronger · weaker · not a valid modal | 0 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 11 · 0 |
| force | exact | 90.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 76.6% |
| evidence | block precision · recall · Jaccard | 60.7% · 91.5% · 57.4% |
| | section precision · recall · Jaccard | 77.4% · 93.0% · 72.8% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 76.7% · 58.3% |
| penalty | gold penalties kept | 10 of 11 |
| | penalties added (none in gold) | 7 |
| vocabulary | gold terms mapped | 8 of 15 (53.3%) |
| | extracted terms with no gold equivalent | 1 of 9 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (11)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-09 | covered | C37 (TURN-CTRL-05) | MAY | MAY ONLY | same |
| TURN-RT-10 | covered | C37 (TURN-CTRL-05) | MUST | MAY ONLY | weaker |
| TURN-LT-07 | covered | C25 (TURN-PATH-07) | MUST NOT | MUST | same |
| TURN-LT-08 | covered | C25 (TURN-PATH-07) | MUST NOT | MUST | same |
| TURN-LT-15 | covered | C38 (TURN-CTRL-06) | MAY | MAY ONLY | same |
| TURN-LT-16 | covered | C38 (TURN-CTRL-06) | MUST | MAY ONLY | weaker |
| TURN-LTL-04 | covered | C31 (TURN-PATH-13) | MUST NOT | MUST | same |
| TURN-SIG-02 | covered | C43 (TURN-CTRL-11) | MUST | MAY | weaker |
| TURN-SIG-07 | covered | C49 (TURN-CTRL-17) | MAY | MAY ONLY | same |
| TURN-RBT-01 | covered | C70 (TURN-RNDA-01) | MUST NOT | MUST | same |
| TURN-UT-02 | covered | C59 (TURN-UTRN-02) | MUST | MUST NOT | same |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-01 | C4 (TURN-GEN-04) | INSTRUCTION | REQUIREMENT |
| TURN-GEN-17 | C4 (TURN-GEN-04) | INSTRUCTION | REQUIREMENT |
| TURN-RT-01 | C19 (TURN-PATH-01) | REQUIREMENT | INSTRUCTION |
| TURN-RT-10 | C37 (TURN-CTRL-05) | INSTRUCTION | PERMISSION |
| TURN-LT-01 | C21 (TURN-PATH-03) | REQUIREMENT | INSTRUCTION |
| TURN-LT-16 | C38 (TURN-CTRL-06) | REQUIREMENT | PERMISSION |
| TURN-SIG-02 | C43 (TURN-CTRL-11) | REQUIREMENT | PERMISSION |
| TURN-UT-02 | C59 (TURN-UTRN-02) | INSTRUCTION | REQUIREMENT |
| TURN-UT-04 | C61 (TURN-UTRN-04) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (12)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C1 (TURN-GEN-01) | the correct signal | well before |
| TURN-GEN-11 | C89 (TURN-TEST-06) | the way is not clear | when traffic conditions allow |
| TURN-GEN-17 | C4 (TURN-GEN-04), C94 (TURN-TEST-11) | another vehicle could overtake the DRIVER while turning | the way is clear; enough space to complete the turn safely; just before; nearby; if right-of-way is in doubt |
| TURN-GEN-20 | C97 (TURN-TEST-14) | gradually; steady speed | safe to start the turn; slow enough to maintain full control without slowing other traffic |
| TURN-RT-04 | C11 (TURN-YLD-02) | other smaller vehicles | (none) |
| TURN-RT-06 | C16 (TURN-YLD-07) | approaching | (none) |
| TURN-RT-07 | C19 (TURN-PATH-01), C98 (TURN-TEST-15) | it is safe; cannot be used for other reasons | close to the right side; as far right as possible; unusable |
| TURN-RT-14 | C98 (TURN-TEST-15) | cannot be used for other reasons | unusable |
| TURN-LT-03 | C15 (TURN-YLD-06) | approaching | (none) |
| TURN-SIG-06 | C48 (TURN-CTRL-16) | cannot stop safely | able to do so safely; with caution |
| TURN-SIG-12 | C48 (TURN-CTRL-16) | cannot stop safely | able to do so safely; with caution |
| TURN-UT-01 | C58 (TURN-UTRN-01) | not possible | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-02 | C43 (TURN-CTRL-11) | Three demerit points for failing to yield the right-of-way. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| BLIND SPOT | BLIND SPOT |
| CROSSWALK | CROSSWALK |
| STOP LINE | STOP LINE |
| BIKE LANE | BIKE LANE |
| U-TURN | U-TURN |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
