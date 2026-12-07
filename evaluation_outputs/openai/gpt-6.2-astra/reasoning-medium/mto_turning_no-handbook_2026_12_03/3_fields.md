# Field agreement: mto_turning_no-handbook_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/mto_turning_no-handbook_2026_12_03.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | mto · turning · no-handbook |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 64 of 98 (33 covered, 31 partial), 86 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 83.7% |
| | same polarity (positive vs NOT) | 89.5% |
| | same strength (MUST > SHOULD > MAY) | 95.3% |
| | stronger · weaker · not a valid modal | 2 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 6 · 8 |
| force | exact | 67.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 95.3% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 14.8% · 16.0% |
| penalty | gold penalties kept | 0 of 12 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 6 of 15 (40.0%) |
| | extracted terms with no gold equivalent | 5 of 11 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (14)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-GEN-04 | partial (condition) | C19 (TURN-YLD-01) | MUST | MUST NOT | same |
| TURN-RT-01 | partial (exception) | C9 (TURN-LANE-02) | MUST | MUST NOT | same |
| TURN-RT-10 | partial (action) | C37 (TURN-SIG-08) | MUST | MAY | weaker |
| TURN-RT-13 | covered | C42 (TURN-USER-03) | MUST | MUST NOT | same |
| TURN-LT-03 | partial (condition) | C19 (TURN-YLD-01) | MUST | MUST NOT | same |
| TURN-LT-05 | covered | C20 (TURN-YLD-02) | MUST NOT | MUST | same |
| TURN-LT-06 | partial (strength) | C21 (TURN-YLD-03) | SHOULD | MUST | stronger |
| TURN-LT-15 | covered | C38 (TURN-SIG-09) | MAY | MAY ONLY | same |
| TURN-LT-16 | covered | C38 (TURN-SIG-09) | MUST | MAY ONLY | weaker |
| TURN-LTL-05 | covered | C18 (TURN-MARK-03) | MUST NOT | MUST | same |
| TURN-SIG-05 | partial (exception) | C35 (TURN-SIG-06) | MUST NOT | MUST | same |
| TURN-SIG-07 | partial (condition) | C33 (TURN-SIG-04) | MAY | MUST | stronger |
| TURN-RBT-01 | covered | C45 (TURN-ROUND-01) | MUST NOT | MUST | same |
| TURN-UT-04 | partial (condition) | C52 (TURN-UT-06) | MUST NOT | MUST | same |

## Force differences (28)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-01 | C1 (TURN-PREP-01) | INSTRUCTION | REQUIREMENT |
| TURN-GEN-02 | C4 (TURN-PREP-04) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-21 | C14 (TURN-LANE-07) | INSTRUCTION | REQUIREMENT |
| TURN-GEN-26 | C26 (TURN-YLD-08) | REQUIREMENT | INSTRUCTION |
| TURN-RT-01 | C9 (TURN-LANE-02) | REQUIREMENT | INSTRUCTION |
| TURN-RT-02 | C8 (TURN-LANE-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-07 | C8 (TURN-LANE-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-10 | C36 (TURN-SIG-07) | INSTRUCTION | REQUIREMENT |
| TURN-RT-10 | C37 (TURN-SIG-08) | INSTRUCTION | PERMISSION |
| TURN-LT-02 | C10 (TURN-LANE-03) | INSTRUCTION | REQUIREMENT |
| TURN-LT-06 | C21 (TURN-YLD-03) | ADVICE | INSTRUCTION |
| TURN-LT-10 | C10 (TURN-LANE-03) | INSTRUCTION | REQUIREMENT |
| TURN-LT-10 | C12 (TURN-LANE-05) | INSTRUCTION | REQUIREMENT |
| TURN-LT-11 | C10 (TURN-LANE-03) | INSTRUCTION | REQUIREMENT |
| TURN-LT-11 | C13 (TURN-LANE-06) | INSTRUCTION | REQUIREMENT |
| TURN-LT-12 | C11 (TURN-LANE-04) | INSTRUCTION | REQUIREMENT |
| TURN-LT-12 | C12 (TURN-LANE-05) | INSTRUCTION | REQUIREMENT |
| TURN-LT-13 | C11 (TURN-LANE-04) | INSTRUCTION | REQUIREMENT |
| TURN-LT-13 | C13 (TURN-LANE-06) | INSTRUCTION | REQUIREMENT |
| TURN-LT-16 | C38 (TURN-SIG-09) | REQUIREMENT | PERMISSION |
| TURN-LTL-01 | C14 (TURN-LANE-07) | INSTRUCTION | REQUIREMENT |
| TURN-LTL-05 | C18 (TURN-MARK-03) | REQUIREMENT | INSTRUCTION |
| TURN-SIG-05 | C35 (TURN-SIG-06) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-06 | C35 (TURN-SIG-06) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-07 | C33 (TURN-SIG-04) | PERMISSION | REQUIREMENT |
| TURN-SIG-12 | C35 (TURN-SIG-06) | INSTRUCTION | REQUIREMENT |
| TURN-USER-01 | C22 (TURN-YLD-04) | INSTRUCTION | REQUIREMENT |
| TURN-UT-04 | C52 (TURN-UT-06) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (29)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-01 | C1 (TURN-PREP-01), C4 (TURN-PREP-04) | enough space; the way is clear; safely | in safety; well before the turn; when safe |
| TURN-GEN-02 | C2 (TURN-PREP-02), C4 (TURN-PREP-04) | the correct signal | may be affected; plainly visible; well before the turn; when safe |
| TURN-GEN-03 | C1 (TURN-PREP-01) | the way is clear | in safety |
| TURN-GEN-07 | C4 (TURN-PREP-04), C6 (TURN-PREP-06) | if necessary | well before the turn; when safe; slow down |
| TURN-GEN-16 | C6 (TURN-PREP-06) | the way is clear; just before | slow down |
| TURN-GEN-17 | C4 (TURN-PREP-04) | another vehicle could overtake the DRIVER while turning | well before the turn; when safe |
| TURN-RT-01 | C8 (TURN-LANE-01), C9 (TURN-LANE-02) | close to | necessitates a departure; ordinary right turn |
| TURN-RT-02 | C8 (TURN-LANE-01) | the way is clear; as far to the right of the road as possible | necessitates a departure |
| TURN-RT-04 | C40 (TURN-USER-01) | other smaller vehicles | (none) |
| TURN-RT-06 | C22 (TURN-YLD-04) | approaching | (none) |
| TURN-RT-07 | C8 (TURN-LANE-01) | it is safe; cannot be used for other reasons | necessitates a departure |
| TURN-RT-08 | C41 (TURN-USER-02) | safely; extra care | (none) |
| TURN-RT-09 | C37 (TURN-SIG-08) | the way is clear | (none) |
| TURN-RT-10 | C36 (TURN-SIG-07), C37 (TURN-SIG-08) | the way is clear | (none) |
| TURN-RT-13 | C42 (TURN-USER-03) | well back | (none) |
| TURN-LT-02 | C4 (TURN-PREP-04), C10 (TURN-LANE-03) | the way is clear | well before the turn; when safe; immediately to the right |
| TURN-LT-03 | C19 (TURN-YLD-01), C22 (TURN-YLD-04) | approaching | reasonable opportunity |
| TURN-LT-10 | C10 (TURN-LANE-03), C12 (TURN-LANE-05) | when possible | immediately to the right; immediately to the right |
| TURN-LT-12 | C11 (TURN-LANE-04), C12 (TURN-LANE-05) | when possible | as close as practicable; immediately to the right |
| TURN-LT-15 | C38 (TURN-SIG-09) | the way is clear | (none) |
| TURN-LT-16 | C36 (TURN-SIG-07), C38 (TURN-SIG-09) | the way is clear | (none) |
| TURN-SIG-06 | C35 (TURN-SIG-06) | cannot stop safely | can be stopped safely; with caution |
| TURN-SIG-07 | C33 (TURN-SIG-04) | the way is clear | (none) |
| TURN-SIG-08 | C39 (TURN-SIG-10) | when it is safe | the way is clear |
| TURN-SIG-11 | C39 (TURN-SIG-10) | with caution | the way is clear |
| TURN-SIG-12 | C35 (TURN-SIG-06) | cannot stop safely | can be stopped safely; with caution |
| TURN-UT-01 | C54 (TURN-UT-08) | not possible | (none) |
| TURN-UT-07 | C53 (TURN-UT-07) | quickly and sharply | the way is clear |
| TURN-UT-10 | C55 (TURN-UT-09) | slowly; smoothly; sharply | when clear |

## Gold penalties not kept (12)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-02 | C2 (TURN-PREP-02), C4 (TURN-PREP-04) | Two demerit points for failing to signal. |
| TURN-GEN-04 | C19 (TURN-YLD-01), C22 (TURN-YLD-04) | Three demerit points for failing to yield the right-of-way. |
| TURN-GEN-26 | C25 (TURN-YLD-07), C26 (TURN-YLD-08) | Three demerit points for failing to yield the right-of-way. |
| TURN-RT-01 | C8 (TURN-LANE-01), C9 (TURN-LANE-02) | Two demerit points for an improper right turn. |
| TURN-RT-06 | C22 (TURN-YLD-04) | Three demerit points for failing to yield the right-of-way. |
| TURN-LT-01 | C10 (TURN-LANE-03), C11 (TURN-LANE-04), C12 (TURN-LANE-05), C13 (TURN-LANE-06) | Two demerit points for an improper left turn. |
| TURN-LT-03 | C19 (TURN-YLD-01), C22 (TURN-YLD-04) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIG-02 | C22 (TURN-YLD-04) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIGN-01 | C16 (TURN-MARK-01) | Two demerit points for prohibited turns. |
| TURN-SIGN-02 | C16 (TURN-MARK-01) | Two demerit points for prohibited turns. |
| TURN-SIGN-03 | C16 (TURN-MARK-01) | Two demerit points for prohibited turns. |
| TURN-UT-03 | C16 (TURN-MARK-01) | Two demerit points for prohibited turns. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| BLIND SPOT | BLIND SPOT |
| U-TURN | U-TURN |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
