# Field agreement: tx_turning_no-images_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/tx_turning_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` |
| Matched gold rules | 59 of 60 (56 covered, 3 partial), 66 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 87.9% |
| | same polarity (positive vs NOT) | 93.9% |
| | same strength (MUST > SHOULD > MAY) | 90.9% |
| | stronger · weaker · not a valid modal | 1 · 5 · 0 |
| | differing pairs that stage 2 judged covered · partial | 7 · 1 |
| force | exact | 89.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 60.8% · 87.5% · 53.5% |
| | section precision · recall · Jaccard | 68.3% · 96.8% · 66.6% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 84.6% · 75.0% |
| penalty | gold penalties kept | 4 of 5 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 6 of 10 (60.0%) |
| | extracted terms with no gold equivalent | 4 of 10 |
| | gold terms split over several extracted terms | 0 |

For no-images, figure and caption ids were removed from the gold citations before scoring.

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (8)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-SIG-03 | covered | C12 (TURN-SIG-03) | MUST | MAY | weaker |
| TURN-SIG-03 | covered | C13 (TURN-SIG-04) | MUST | MAY | weaker |
| TURN-SIG-06 | covered | C18 (TURN-SIG-09) | MUST | MAY | weaker |
| TURN-SIG-10 | covered | C36 (TURN-SIGN-12) | MUST NOT | MAY ONLY | weaker |
| TURN-SIGN-01 | covered | C31 (TURN-SIGN-07) | MUST | MUST NOT | same |
| TURN-PROC-08 | covered | C51 (TURN-PROC-07) | MUST NOT | MUST | same |
| TURN-USER-05 | partial (strength) | C85 (TURN-USER-09) | MUST NOT | SHOULD | weaker |
| TURN-COND-01 | covered | C73 (TURN-HAZ-08) | SHOULD | MUST | stronger |

## Force differences (7)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-03 | C12 (TURN-SIG-03) | REQUIREMENT | PERMISSION |
| TURN-SIG-03 | C13 (TURN-SIG-04) | REQUIREMENT | PERMISSION |
| TURN-SIG-06 | C18 (TURN-SIG-09) | REQUIREMENT | PERMISSION |
| TURN-SIG-10 | C36 (TURN-SIGN-12) | REQUIREMENT | PERMISSION |
| TURN-LT-04 | C53 (TURN-PROC-09) | REQUIREMENT | INSTRUCTION |
| TURN-USER-05 | C85 (TURN-USER-09) | INSTRUCTION | ADVICE |
| TURN-COND-01 | C73 (TURN-HAZ-08) | ADVICE | INSTRUCTION |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (5)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-04 | C19 (TURN-SIG-10) | it is safe to do so | can be made safely |
| TURN-SIG-08 | C23 (TURN-SIG-14) | safely | safe to enter the intersection |
| TURN-SIGN-10 | C69 (TURN-HAZ-04), C7 (TURN-YLD-07) | if necessary | (none) |
| TURN-RT-03 | C57 (TURN-PROC-13) | swinging wide | as close as possible |
| TURN-USER-04 | C85 (TURN-USER-09) | merge with the bicycle traffic | slow down; safe right TURN |

## Gold penalties not kept (1)

| Gold rule | Extracted rules | Gold penalty |
|---|---|---|
| TURN-SIG-06 | C18 (TURN-SIG-09) | A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury. |

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| VEHICLE | (no gold equivalent) |
| TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| YIELD | YIELD |
| PEDESTRIAN | PEDESTRIAN |
| BICYCLIST | CYCLIST |
| BLIND SPOT | (no gold equivalent) |
| SHARED LEFT-TURN LANE | SHARED LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
