# Field agreement: mto_turning_no-handbook_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/mto_turning_no-handbook_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | mto · turning · no-handbook |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 44 of 98 (37 covered, 7 partial), 63 gold–extracted pairs |
| Checked | 2026-12-07T14:51:57 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 85.7% |
| | same polarity (positive vs NOT) | 90.5% |
| | same strength (MUST > SHOULD > MAY) | 93.7% |
| | stronger · weaker · not a valid modal | 0 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 8 · 1 |
| force | exact | 63.5% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 19.4% · 11.8% |
| penalty | gold penalties kept | 0 of 11 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 4 of 15 (26.7%) |
| | extracted terms with no gold equivalent | 4 of 8 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-05 | partial (exception) | C39 (TURN-USER-02) | MUST | MUST NOT | same |
| TURN-RT-10 | covered | C23 (TURN-SIG-05) | MUST | MAY | weaker |
| TURN-RT-13 | covered | C44 (TURN-USER-07) | MUST | MUST NOT | same |
| TURN-LT-03 | covered | C31 (TURN-YLD-01) | MUST | MUST NOT | same |
| TURN-LT-05 | covered | C14 (TURN-POS-08) | MUST NOT | MUST | same |
| TURN-LT-16 | covered | C24 (TURN-SIG-06) | MUST | MAY | weaker |
| TURN-LTL-05 | covered | C17 (TURN-MARK-03) | MUST NOT | MAY ONLY | weaker |
| TURN-SIG-02 | covered | C19 (TURN-SIG-01) | MUST | MAY | weaker |
| TURN-RBT-01 | covered | C51 (TURN-RND-01) | MUST NOT | MUST | same |

## Force differences (23)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-GEN-02 | C6 (TURN-GEN-06) | REQUIREMENT | INSTRUCTION |
| TURN-GEN-21 | C13 (TURN-POS-07) | INSTRUCTION | REQUIREMENT |
| TURN-GEN-26 | C41 (TURN-USER-04) | REQUIREMENT | INSTRUCTION |
| TURN-RT-02 | C7 (TURN-POS-01) | INSTRUCTION | REQUIREMENT |
| TURN-RT-06 | C40 (TURN-USER-03) | REQUIREMENT | INSTRUCTION |
| TURN-RT-07 | C8 (TURN-POS-02) | INSTRUCTION | REQUIREMENT |
| TURN-RT-10 | C22 (TURN-SIG-04) | INSTRUCTION | REQUIREMENT |
| TURN-RT-10 | C23 (TURN-SIG-05) | INSTRUCTION | PERMISSION |
| TURN-LT-03 | C40 (TURN-USER-03) | REQUIREMENT | INSTRUCTION |
| TURN-LT-10 | C9 (TURN-POS-03) | INSTRUCTION | REQUIREMENT |
| TURN-LT-10 | C11 (TURN-POS-05) | INSTRUCTION | REQUIREMENT |
| TURN-LT-11 | C9 (TURN-POS-03) | INSTRUCTION | REQUIREMENT |
| TURN-LT-11 | C12 (TURN-POS-06) | INSTRUCTION | REQUIREMENT |
| TURN-LT-12 | C10 (TURN-POS-04) | INSTRUCTION | REQUIREMENT |
| TURN-LT-12 | C11 (TURN-POS-05) | INSTRUCTION | REQUIREMENT |
| TURN-LT-13 | C10 (TURN-POS-04) | INSTRUCTION | REQUIREMENT |
| TURN-LT-13 | C12 (TURN-POS-06) | INSTRUCTION | REQUIREMENT |
| TURN-LT-16 | C24 (TURN-SIG-06) | REQUIREMENT | PERMISSION |
| TURN-LTL-01 | C13 (TURN-POS-07) | INSTRUCTION | REQUIREMENT |
| TURN-LTL-01 | C16 (TURN-MARK-02) | INSTRUCTION | REQUIREMENT |
| TURN-LTL-05 | C17 (TURN-MARK-03) | REQUIREMENT | PERMISSION |
| TURN-SIG-02 | C19 (TURN-SIG-01) | REQUIREMENT | PERMISSION |
| TURN-UT-04 | C49 (TURN-UTRN-05) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (15)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C2 (TURN-GEN-02), C6 (TURN-GEN-06) | the correct signal | may affect the operation of another vehicle; plainly visible; well before the turn; slow down |
| TURN-GEN-03 | C1 (TURN-GEN-01) | the way is clear | can be made in safety |
| TURN-RT-02 | C7 (TURN-POS-01) | the way is clear; as far to the right of the road as possible | where practicable; as close as practicable |
| TURN-RT-04 | C38 (TURN-USER-01) | other smaller vehicles | (none) |
| TURN-RT-06 | C40 (TURN-USER-03) | approaching | (none) |
| TURN-RT-07 | C8 (TURN-POS-02) | it is safe; cannot be used for other reasons | where practicable; as close as practicable |
| TURN-RT-09 | C23 (TURN-SIG-05) | the way is clear | (none) |
| TURN-RT-10 | C22 (TURN-SIG-04), C23 (TURN-SIG-05) | the way is clear | (none) |
| TURN-RT-13 | C44 (TURN-USER-07) | well back | large truck |
| TURN-LT-03 | C31 (TURN-YLD-01), C40 (TURN-USER-03) | approaching | a reasonable opportunity to avoid a collision |
| TURN-LT-10 | C9 (TURN-POS-03), C11 (TURN-POS-05) | when possible | as close as practicable; as close as practicable |
| TURN-LT-12 | C10 (TURN-POS-04), C11 (TURN-POS-05) | when possible | as close as practicable; as close as practicable |
| TURN-LT-15 | C24 (TURN-SIG-06) | the way is clear | (none) |
| TURN-LT-16 | C22 (TURN-SIG-04), C24 (TURN-SIG-06) | the way is clear | (none) |
| TURN-SIG-07 | C19 (TURN-SIG-01) | the way is clear | (none) |

## Gold penalties not kept (11)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-GEN-02 | C2 (TURN-GEN-02), C6 (TURN-GEN-06) | Two demerit points for failing to signal. |
| TURN-GEN-26 | C32 (TURN-YLD-02), C41 (TURN-USER-04) | Three demerit points for failing to yield the right-of-way. |
| TURN-RT-01 | C7 (TURN-POS-01), C8 (TURN-POS-02) | Two demerit points for an improper right turn. |
| TURN-RT-06 | C40 (TURN-USER-03) | Three demerit points for failing to yield the right-of-way. |
| TURN-LT-01 | C9 (TURN-POS-03), C10 (TURN-POS-04), C11 (TURN-POS-05), C12 (TURN-POS-06) | Two demerit points for an improper left turn. |
| TURN-LT-03 | C31 (TURN-YLD-01), C40 (TURN-USER-03) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIG-02 | C19 (TURN-SIG-01) | Three demerit points for failing to yield the right-of-way. |
| TURN-SIGN-01 | C15 (TURN-MARK-01) | Two demerit points for prohibited turns. |
| TURN-SIGN-02 | C15 (TURN-MARK-01) | Two demerit points for prohibited turns. |
| TURN-SIGN-03 | C15 (TURN-MARK-01) | Two demerit points for prohibited turns. |
| TURN-UT-03 | C15 (TURN-MARK-01) | Two demerit points for prohibited turns. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| HIGHWAY | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| U-TURN | U-TURN |
| SHARED LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
