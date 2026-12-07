# Field agreement: mto_parking_no-handbook_2026_12_03

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/mto_parking_no-handbook_2026_12_03.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | mto · parking · no-handbook |
| Gold set | `gold_set/mto/parking/gold_set.json` |
| Matched gold rules | 51 of 90 (39 covered, 12 partial), 60 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 85.0% |
| | same polarity (positive vs NOT) | 88.3% |
| | same strength (MUST > SHOULD > MAY) | 91.7% |
| | stronger · weaker · not a valid modal | 3 · 2 · 0 |
| | differing pairs that stage 2 judged covered · partial | 6 · 3 |
| force | exact | 85.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 96.7% |
| | whole actor | 96.7% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 31.4% · 29.2% |
| penalty | gold penalties kept | 1 of 1 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 6 of 11 (54.5%) |
| | extracted terms with no gold equivalent | 7 of 13 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (9)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-LOC-13 | covered | C28 (PARK-LOC-15) | MUST NOT | MUST | same |
| PARK-SIGN-01 | partial (strength) | C4 (PARK-SIGN-04) | MAY | MUST NOT | stronger |
| PARK-ACC-03 | covered | C9 (PARK-SPEC-01) | MAY | MUST NOT | stronger |
| PARK-ACC-03 | covered | C11 (PARK-SPEC-03) | MAY | MUST NOT | stronger |
| PARK-DOOR-02 | partial (strength) | C49 (PARK-DOOR-02) | MUST | SHOULD | weaker |
| PARK-DOOR-03 | covered | C50 (PARK-DOOR-03) | MUST | MUST NOT | same |
| PARK-PAR-02 | covered | C30 (PARK-POS-02) | MUST | MAY | weaker |
| PARK-PAR-07 | partial (action) | C35 (PARK-PROC-04) | MUST NOT | MUST | same |
| PARK-RS-05 | covered | C37 (PARK-PROC-06) | MUST NOT | MUST | same |

## Force differences (9)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-LOC-01 | C14 (PARK-LOC-01) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-01 | C15 (PARK-LOC-02) | INSTRUCTION | REQUIREMENT |
| PARK-LOC-11 | C26 (PARK-LOC-13) | INSTRUCTION | REQUIREMENT |
| PARK-SIGN-01 | C4 (PARK-SIGN-04) | PERMISSION | REQUIREMENT |
| PARK-ACC-03 | C9 (PARK-SPEC-01) | PERMISSION | REQUIREMENT |
| PARK-ACC-03 | C11 (PARK-SPEC-03) | PERMISSION | REQUIREMENT |
| PARK-DOOR-02 | C49 (PARK-DOOR-02) | INSTRUCTION | ADVICE |
| PARK-DOOR-03 | C50 (PARK-DOOR-03) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-02 | C30 (PARK-POS-02) | INSTRUCTION | PERMISSION |

## Actor differences (head term) (2)

| Gold rule | Extracted rule | Gold actor | Extracted actor | Same family? |
|---|---|---|---|---|
| PARK-DOOR-01 | C48 (PARK-DOOR-01) | DRIVER | OCCUPANT | yes (DRIVER) |
| PARK-DOOR-03 | C50 (PARK-DOOR-03) | DRIVER | OCCUPANT | yes (DRIVER) |

## Gold vague terms not found (13)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-LOC-03 | C16 (PARK-LOC-03) | on a curve; on a hill | clear view |
| PARK-LOC-11 | C26 (PARK-LOC-13) | get in the way of | interfere with the movement of traffic or the clearing of snow |
| PARK-LOC-13 | C28 (PARK-LOC-15) | has trouble | as far off the ROADWAY as possible |
| PARK-DOOR-01 | C48 (PARK-DOOR-01) | endanger any other person or vehicle; interfere with traffic | due precautions |
| PARK-DOOR-02 | C49 (PARK-DOOR-02) | extra precautions | (none) |
| PARK-DOOR-03 | C50 (PARK-DOOR-03) | next to traffic | longer than is necessary |
| PARK-PAR-08 | C35 (PARK-PROC-04), C36 (PARK-PROC-05) | carefully | the way is clear; slowly; as needed |
| PARK-PAR-09 | C36 (PARK-PROC-05) | leave room for the vehicle in front or behind to pull out | as needed |
| PARK-SEC-01 | C43 (PARK-SEC-01), C44 (PARK-SEC-02) | properly | (none) |
| PARK-RS-01 | C33 (PARK-PROC-02) | the way is clear | (none) |
| PARK-RS-03 | C37 (PARK-PROC-06) | not more than about 30 centimetres | steadily |
| PARK-OUT-01 | C39 (PARK-PROC-08) | when it is safe | the way is clear |
| PARK-COND-03 | C28 (PARK-LOC-15) | first sign of vehicle trouble | as far off the ROADWAY as possible |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| OCCUPANT | (no gold equivalent) |
| HIGHWAY | (no gold equivalent) |
| ROADWAY | TRAVELLED PART OF THE ROAD |
| PARK | PARK |
| STAND | STAND |
| STOP | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| PEDESTRIAN CROSSOVER | (no gold equivalent) |
| ACCESSIBLE PARKING PERMIT | ACCESSIBLE PARKING PERMIT |
| ELECTRIC VEHICLE | (no gold equivalent) |
| BLIND SPOT | (no gold equivalent) |
