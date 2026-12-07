# Field agreement: ca_parking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-medium/ca_parking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-medium |
| Handbook · topic · modality | ca · parking · no-handbook |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 34 of 64 (15 covered, 19 partial), 41 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 82.9% |
| | same polarity (positive vs NOT) | 87.8% |
| | same strength (MUST > SHOULD > MAY) | 95.1% |
| | stronger · weaker · not a valid modal | 2 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 1 · 6 |
| force | exact | 65.8% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 97.6% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 11.1% · 5.0% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 6 (50.0%) |
| | extracted terms with no gold equivalent | 5 of 8 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (7)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-PAR-07 | partial (strength) | C32 (PARK-POS-01) | SHOULD | MUST | stronger |
| PARK-HILL-06 | partial (strength) | C42 (PARK-HILL-02) | SHOULD | MUST | stronger |
| PARK-CURB-01 | partial (exception) | C22 (PARK-SIGN-05) | MUST | MUST NOT | same |
| PARK-CURB-02 | partial (exception) | C23 (PARK-SIGN-06) | MUST | MUST NOT | same |
| PARK-CURB-03 | covered | C24 (PARK-SIGN-07) | MUST | MUST NOT | same |
| PARK-PROH-13 | partial (condition) | C32 (PARK-POS-01) | MUST NOT | MUST | same |
| PARK-EMER-02 | partial (condition) | C37 (PARK-ROAD-01) | MUST | MUST NOT | same |

## Force differences (14)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-PAR-06 | C45 (PARK-LEAV-01) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-07 | C32 (PARK-POS-01) | ADVICE | REQUIREMENT |
| PARK-HILL-06 | C42 (PARK-HILL-02) | ADVICE | INSTRUCTION |
| PARK-CURB-01 | C22 (PARK-SIGN-05) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-02 | C23 (PARK-SIGN-06) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-03 | C24 (PARK-SIGN-07) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-04 | C25 (PARK-SIGN-08) | REQUIREMENT | INSTRUCTION |
| PARK-CURB-05 | C21 (PARK-SIGN-04) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C28 (PARK-ACC-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C21 (PARK-SIGN-04) | INSTRUCTION | REQUIREMENT |
| PARK-PROH-04 | C14 (PARK-LOC-14) | REQUIREMENT | INSTRUCTION |
| PARK-NOSTP-03 | C2 (PARK-LOC-02) | INSTRUCTION | REQUIREMENT |
| PARK-EMER-02 | C37 (PARK-ROAD-01) | INSTRUCTION | REQUIREMENT |
| PARK-EMER-03 | C38 (PARK-ROAD-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (8)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-CURB-01 | C22 (PARK-SIGN-05) | only long enough to pick up or drop off passengers | longer than needed |
| PARK-CURB-02 | C23 (PARK-SIGN-06) | a limited time | (none) |
| PARK-CURB-04 | C25 (PARK-SIGN-08) | usually | (none) |
| PARK-PROH-13 | C39 (PARK-ROAD-03), C32 (PARK-POS-01) | emergency; specifically permitted | (none) |
| PARK-EMER-02 | C37 (PARK-ROAD-01) | if possible | practicable |
| PARK-EMER-03 | C38 (PARK-ROAD-02) | where people can see the DRIVER and the vehicle from behind | for free passage |
| PARK-EMER-05 | C40 (PARK-ROAD-04) | safely | unsafe to remain |
| PARK-EMER-07 | C40 (PARK-ROAD-04) | emergency; not enough space; safely stay away | unsafe to remain |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| STOP | (no gold equivalent) |
| STAND | (no gold equivalent) |
| PARK | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| DISABILITY CREDENTIAL | (no gold equivalent) |
| FREEWAY | (no gold equivalent) |
