# Field agreement: mto_turning_no-images_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/mto_turning_no-images_2026_12_03.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | mto · turning · no-images |
| Gold set | `gold_set/mto/turning/gold_set.json` |
| Matched gold rules | 88 of 98 (80 covered, 8 partial), 99 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 85.9% |
| | same polarity (positive vs NOT) | 91.9% |
| | same strength (MUST > SHOULD > MAY) | 95.0% |
| | stronger · weaker · not a valid modal | 1 · 4 · 0 |
| | differing pairs that stage 2 judged covered · partial | 13 · 1 |
| force | exact | 87.9% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 73.7% |
| evidence | block precision · recall · Jaccard | 70.2% · 87.4% · 65.4% |
| | section precision · recall · Jaccard | 82.2% · 91.5% · 76.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 74.5% · 63.1% |
| penalty | gold penalties kept | 8 of 9 |
| | penalties added (none in gold) | 9 |
| vocabulary | gold terms mapped | 9 of 15 (60.0%) |
| | extracted terms with no gold equivalent | 3 of 12 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (14)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-GEN-03 | covered | C5 (TURN-GEN-05) | MUST | MUST NOT | same |
| TURN-RT-08 | covered | C17 (TURN-RGHT-02) | MUST | MUST NOT | same |
| TURN-RT-09 | covered | C22 (TURN-RGHT-07) | MAY | MAY ONLY | same |
| TURN-RT-10 | covered | C22 (TURN-RGHT-07) | MUST | MAY ONLY | weaker |
| TURN-LT-07 | covered | C31 (TURN-LEFT-09) | MUST NOT | MUST | same |
| TURN-LT-08 | covered | C31 (TURN-LEFT-09) | MUST NOT | MUST | same |
| TURN-LT-15 | covered | C35 (TURN-LEFT-13) | MAY | MAY ONLY | same |
| TURN-LT-16 | covered | C35 (TURN-LEFT-13) | MUST | MAY ONLY | weaker |
| TURN-LTL-04 | covered | C34 (TURN-LEFT-12) | MUST NOT | MUST | same |
| TURN-SIG-02 | covered | C43 (TURN-CTRL-08) | MUST | MAY | weaker |
| TURN-SIG-07 | covered | C26 (TURN-LEFT-04) | MAY | MUST | stronger |
| TURN-SIGN-03 | covered | C22 (TURN-RGHT-07) | MUST NOT | MAY ONLY | weaker |
| TURN-SIGN-04 | partial (condition) | C7 (TURN-GEN-07) | MUST | MUST NOT | same |
| TURN-RBT-01 | covered | C74 (TURN-RNDB-01) | MUST NOT | MUST | same |

## Force differences (12)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-RT-02 | C19 (TURN-RGHT-04) | INSTRUCTION | REQUIREMENT |
| TURN-RT-07 | C19 (TURN-RGHT-04) | INSTRUCTION | REQUIREMENT |
| TURN-RT-10 | C22 (TURN-RGHT-07) | INSTRUCTION | PERMISSION |
| TURN-LT-10 | C27 (TURN-LEFT-05) | INSTRUCTION | REQUIREMENT |
| TURN-LT-11 | C27 (TURN-LEFT-05) | INSTRUCTION | REQUIREMENT |
| TURN-LT-12 | C27 (TURN-LEFT-05) | INSTRUCTION | REQUIREMENT |
| TURN-LT-13 | C27 (TURN-LEFT-05) | INSTRUCTION | REQUIREMENT |
| TURN-LT-16 | C35 (TURN-LEFT-13) | REQUIREMENT | PERMISSION |
| TURN-SIG-02 | C43 (TURN-CTRL-08) | REQUIREMENT | PERMISSION |
| TURN-SIG-07 | C26 (TURN-LEFT-04) | PERMISSION | REQUIREMENT |
| TURN-SIGN-03 | C22 (TURN-RGHT-07) | REQUIREMENT | PERMISSION |
| TURN-UT-04 | C72 (TURN-UTRN-05) | REQUIREMENT | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (14)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-GEN-02 | C3 (TURN-GEN-03) | the correct signal | well before turning |
| TURN-GEN-07 | C90 (TURN-TEST-01) | if necessary | (none) |
| TURN-GEN-17 | C102 (TURN-TEST-13) | another vehicle could overtake the DRIVER while turning | (none) |
| TURN-GEN-20 | C105 (TURN-TEST-16) | gradually; steady speed | safe to start; slow enough to keep full control without slowing other traffic |
| TURN-GEN-23 | C107 (TURN-TEST-18) | moderately; normal traffic speed | smoothly to blend with traffic |
| TURN-RT-01 | C19 (TURN-RGHT-04) | close to | the way is clear; as far right as possible; it is safe |
| TURN-RT-04 | C16 (TURN-RGHT-01) | other smaller vehicles | (none) |
| TURN-RT-06 | C18 (TURN-RGHT-03) | approaching | (none) |
| TURN-RT-07 | C19 (TURN-RGHT-04), C106 (TURN-TEST-17) | cannot be used for other reasons | the way is clear; as far right as possible; it is safe; otherwise unusable |
| TURN-RT-08 | C17 (TURN-RGHT-02) | safely; extra care | safe to do so |
| TURN-RT-14 | C106 (TURN-TEST-17) | cannot be used for other reasons | otherwise unusable |
| TURN-LT-03 | C26 (TURN-LEFT-04) | approaching | (none) |
| TURN-SIG-07 | C43 (TURN-CTRL-08), C26 (TURN-LEFT-04) | the way is clear | (none) |
| TURN-UT-01 | C68 (TURN-UTRN-01) | not possible | (none) |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIGN-03 | C22 (TURN-RGHT-07) | Two demerit points for prohibited turns. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| CYCLIST | CYCLIST |
| BLIND SPOT | BLIND SPOT |
| CROSSWALK | CROSSWALK |
| STOP LINE | STOP LINE |
| YIELD | RIGHT-OF-WAY |
| U-TURN | U-TURN |
| TWO-WAY LEFT-TURN LANE | TWO-WAY LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
| TRANSIT PRIORITY SIGNAL | (no gold equivalent) |
| TRAFFIC BEACON | (no gold equivalent) |
| EMERGENCY VEHICLE | EMERGENCY VEHICLE |
