# Field agreement: ca_parking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/ca_parking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | ca · parking · no-handbook |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 35 of 64 (13 covered, 22 partial), 42 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 83.3% |
| | same polarity (positive vs NOT) | 95.2% |
| | same strength (MUST > SHOULD > MAY) | 88.1% |
| | stronger · weaker · not a valid modal | 2 · 3 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 5 |
| force | exact | 71.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 92.9% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 10.0% · 3.3% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 3 of 6 (50.0%) |
| | extracted terms with no gold equivalent | 4 of 7 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (7)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-06 | covered | C47 (PARK-EXIT-02) | MUST | MUST NOT | same |
| PARK-PAR-01 | partial (strength) | C38 (PARK-PROC-01) | MUST | SHOULD | weaker |
| PARK-PAR-07 | partial (strength) | C34 (PARK-POS-01) | SHOULD | MUST | stronger |
| PARK-HILL-06 | partial (strength) | C42 (PARK-HILL-02) | SHOULD | MUST | stronger |
| PARK-CURB-01 | partial (exception) | C24 (PARK-ZONE-03) | MUST | MAY ONLY | weaker |
| PARK-CURB-03 | covered | C26 (PARK-ZONE-05) | MUST | MAY ONLY | weaker |
| PARK-PROH-01 | partial (exception) | C22 (PARK-ZONE-01) | MUST NOT | MUST | same |

## Force differences (12)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-GEN-06 | C47 (PARK-EXIT-02) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-01 | C38 (PARK-PROC-01) | INSTRUCTION | ADVICE |
| PARK-PAR-06 | C46 (PARK-EXIT-01) | INSTRUCTION | REQUIREMENT |
| PARK-PAR-07 | C34 (PARK-POS-01) | ADVICE | REQUIREMENT |
| PARK-HILL-06 | C42 (PARK-HILL-02) | ADVICE | INSTRUCTION |
| PARK-CURB-01 | C24 (PARK-ZONE-03) | INSTRUCTION | PERMISSION |
| PARK-CURB-02 | C25 (PARK-ZONE-04) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-03 | C26 (PARK-ZONE-05) | INSTRUCTION | PERMISSION |
| PARK-CURB-05 | C23 (PARK-ZONE-02) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-06 | C30 (PARK-ACC-01) | INSTRUCTION | REQUIREMENT |
| PARK-CURB-07 | C23 (PARK-ZONE-02) | INSTRUCTION | REQUIREMENT |
| PARK-NOSTP-03 | C2 (PARK-LOC-02) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (5)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-06 | C47 (PARK-EXIT-02), C49 (PARK-EXIT-04) | look carefully | reasonably safe; without interfering with moving traffic |
| PARK-HILL-04 | C42 (PARK-HILL-02) | a few inches | gently touches |
| PARK-CURB-01 | C24 (PARK-ZONE-03) | only long enough to pick up or drop off passengers | (none) |
| PARK-CURB-02 | C25 (PARK-ZONE-04) | a limited time | (none) |
| PARK-PROH-13 | C20 (PARK-ROAD-03) | emergency; specifically permitted | necessary to avoid injury or damage; necessary to report a crash or other incident |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARK | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | SAFETY ZONE |
| CURB EXTENSION | (no gold equivalent) |
| DISABILITY CREDENTIAL | (no gold equivalent) |
| FIRE LANE | (no gold equivalent) |
