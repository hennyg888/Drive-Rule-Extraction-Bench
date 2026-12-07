# Field agreement: mto_turning_no-handbook_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/mto_turning_no-handbook_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | mto · turning · no-handbook |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 55 of 98 (37 covered, 18 partial), 79 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 86.1% |
| | same polarity (positive vs NOT) | 92.4% |
| | same strength (MUST > SHOULD > MAY) | 93.7% |
| | stronger · weaker · not a valid modal | 1 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 6 · 5 |
| force | exact | 65.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 94.9% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 26.8% · 30.7% |
| penalty | gold penalties kept | 0 of 12 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 8 of 15 (53.3%) |
| | extracted terms with no gold equivalent | 6 of 14 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (11)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-05 | partial (actor) | C48 (TURN-USER-02) | MUST | MUST NOT | same |
| TURN-RT-10 | partial (action) | C30 (TURN-CTRL-08) | MUST | MAY | weaker |
| TURN-RT-13 | covered | C49 (TURN-USER-03) | MUST | MUST NOT | same |
| TURN-LT-03 | partial (condition) | C36 (TURN-YLD-01) | MUST | MUST NOT | same |
| TURN-LT-05 | covered | C13 (TURN-POS-06) | MUST NOT | MUST | same |
| TURN-LT-06 | partial (strength) | C14 (TURN-POS-07) | SHOULD | MUST | stronger |
| TURN-LT-15 | covered | C31 (TURN-CTRL-09) | MAY | MAY ONLY | same |
| TURN-LT-16 | covered | C31 (TURN-CTRL-09) | MUST | MAY ONLY | weaker |
| TURN-LTL-01 | covered | C16 (TURN-LANE-02) | MUST | MAY | weaker |
| TURN-SIG-05 | partial (exception) | C28 (TURN-CTRL-06) | MUST NOT | MUST | same |
| TURN-SIGN-03 | covered | C30 (TURN-CTRL-08) | MUST NOT | MAY | weaker |

## Force differences (27)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-01 | C1 (TURN-GEN-01) | INSTRUCTION | REQUIREMENT |
| TURN-GEN-02 | C3 (TURN-GEN-03) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-21 | C17 (TURN-LANE-03) | INSTRUCTION | REQUIREMENT |
| TURN-GEN-26 | C44 (TURN-YLD-09) | REQUIREMENT | INSTRUCTION |
| TURN-RT-02 | C8 (TURN-POS-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-07 | C8 (TURN-POS-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-10 | C30 (TURN-CTRL-08) | INSTRUCTION | PERMISSION |
| TURN-RT-10 | C29 (TURN-CTRL-07) | INSTRUCTION | REQUIREMENT |
| TURN-LT-02 | C9 (TURN-POS-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-02 | C10 (TURN-POS-03) | INSTRUCTION | REQUIREMENT |
| TURN-LT-06 | C14 (TURN-POS-07) | ADVICE | INSTRUCTION |
| TURN-LT-10 | C9 (TURN-POS-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-10 | C11 (TURN-POS-04) | INSTRUCTION | REQUIREMENT |
| TURN-LT-11 | C9 (TURN-POS-02) | INSTRUCTION | REQUIREMENT |
| TURN-LT-11 | C12 (TURN-POS-05) | INSTRUCTION | REQUIREMENT |
| TURN-LT-12 | C10 (TURN-POS-03) | INSTRUCTION | REQUIREMENT |
| TURN-LT-12 | C11 (TURN-POS-04) | INSTRUCTION | REQUIREMENT |
| TURN-LT-13 | C10 (TURN-POS-03) | INSTRUCTION | REQUIREMENT |
| TURN-LT-13 | C12 (TURN-POS-05) | INSTRUCTION | REQUIREMENT |
| TURN-LT-16 | C31 (TURN-CTRL-09) | REQUIREMENT | PERMISSION |
| TURN-LTL-01 | C16 (TURN-LANE-02) | INSTRUCTION | PERMISSION |
| TURN-LTL-01 | C17 (TURN-LANE-03) | INSTRUCTION | REQUIREMENT |
| TURN-LTL-01 | C18 (TURN-LANE-04) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-05 | C28 (TURN-CTRL-06) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-06 | C28 (TURN-CTRL-06) | INSTRUCTION | REQUIREMENT |
| TURN-SIGN-03 | C30 (TURN-CTRL-08) | REQUIREMENT | PERMISSION |
| TURN-UT-04 | C57 (TURN-UTRN-07) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (21)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-01 | C6 (TURN-GEN-06), C1 (TURN-GEN-01) | enough space; the way is clear; safely | can be made in safety |
| TURN-GEN-03 | C1 (TURN-GEN-01) | the way is clear | can be made in safety |
| TURN-GEN-16 | C7 (TURN-GEN-07) | the way is clear; just before | (none) |
| TURN-GEN-17 | C6 (TURN-GEN-06) | another vehicle could overtake the DRIVER while turning | (none) |
| TURN-RT-01 | C8 (TURN-POS-01) | close to | as closely as practicable |
| TURN-RT-02 | C8 (TURN-POS-01) | the way is clear; as far to the right of the road as possible | as closely as practicable |
| TURN-RT-04 | C6 (TURN-GEN-06), C47 (TURN-USER-01) | other smaller vehicles | (none) |
| TURN-RT-06 | C37 (TURN-YLD-02) | approaching | (none) |
| TURN-RT-07 | C8 (TURN-POS-01) | it is safe; cannot be used for other reasons | as closely as practicable |
| TURN-RT-08 | C47 (TURN-USER-01) | safely; extra care | (none) |
| TURN-RT-13 | C49 (TURN-USER-03) | well back | large vehicle |
| TURN-LT-02 | C9 (TURN-POS-02), C10 (TURN-POS-03), C6 (TURN-GEN-06), C7 (TURN-GEN-07) | the way is clear | (none) |
| TURN-LT-03 | C36 (TURN-YLD-01), C37 (TURN-YLD-02) | approaching | a reasonable opportunity to avoid a collision |
| TURN-LT-10 | C9 (TURN-POS-02), C11 (TURN-POS-04) | when possible | (none) |
| TURN-LT-12 | C10 (TURN-POS-03), C11 (TURN-POS-04) | when possible | (none) |
| TURN-LTL-02 | C20 (TURN-LANE-06) | shortly before | near the intended turn |
| TURN-SIG-06 | C28 (TURN-CTRL-06) | cannot stop safely | can be stopped safely |
| TURN-SIG-07 | C25 (TURN-CTRL-03) | the way is clear | (none) |
| TURN-SIG-11 | C34 (TURN-CTRL-12) | with caution | as soon as it is safe to do so |
| TURN-SIG-12 | C34 (TURN-CTRL-12) | cannot stop safely; with caution | as soon as it is safe to do so |
| TURN-UT-07 | C59 (TURN-UTRN-09) | quickly and sharply | traffic is clear in both directions |

## Gold penalties not kept (12)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-02 | C2 (TURN-GEN-02), C3 (TURN-GEN-03) | Two demerit points for failing to signal. |
| TURN-GEN-04 | C37 (TURN-YLD-02) | Three demerit points for failing to yield the right-of-way. |
| TURN-GEN-26 | C43 (TURN-YLD-08), C44 (TURN-YLD-09) | Three demerit points for failing to yield the right-of-way. |
| TURN-RT-01 | C8 (TURN-POS-01) | Two demerit points for an improper right turn. |
| TURN-RT-06 | C37 (TURN-YLD-02) | Three demerit points for failing to yield the right-of-way. |
| TURN-LT-01 | C9 (TURN-POS-02), C10 (TURN-POS-03), C11 (TURN-POS-04), C12 (TURN-POS-05) | Two demerit points for an improper left turn. |
| TURN-LT-03 | C36 (TURN-YLD-01), C37 (TURN-YLD-02) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIG-02 | C37 (TURN-YLD-02) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIGN-01 | C23 (TURN-CTRL-01) | Two demerit points for prohibited turns. |
| TURN-SIGN-02 | C23 (TURN-CTRL-01) | Two demerit points for prohibited turns. |
| TURN-SIGN-03 | C23 (TURN-CTRL-01), C30 (TURN-CTRL-08) | Two demerit points for prohibited turns. |
| TURN-UT-03 | C23 (TURN-CTRL-01) | Two demerit points for prohibited turns. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| ROADWAY | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CENTRE LINE | (no gold equivalent) |
| ONE-WAY ROADWAY | (no gold equivalent) |
| TWO-WAY ROADWAY | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| U-TURN | U-TURN |
| SHARED LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| BICYCLE LANE | BIKE LANE |
| BLIND SPOT | BLIND SPOT |
| YIELD | RIGHT-OF-WAY |
