# Field agreement: tx_parking_no-handbook_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-astra/reasoning-high/tx_parking_no-handbook_2026_12_02.json` |
| Extractor | openai / gpt-6.2-astra / reasoning-high |
| Handbook · topic · modality | tx · parking · no-handbook |
| Gold set | `gold_set/tx/parking/gold_set.json` |
| Matched gold rules | 43 of 59 (23 covered, 20 partial), 50 gold–extracted pairs |
| Checked | 2026-12-07T14:51:55 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 90.0% |
| | same polarity (positive vs NOT) | 90.0% |
| | same strength (MUST > SHOULD > MAY) | 100.0% |
| | stronger · weaker · not a valid modal | 0 · 0 · 0 |
| | differing pairs that stage 2 judged covered · partial | 2 · 3 |
| force | exact | 50.0% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | (no handbook, no citations) | n/a |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 28.6% · 20.4% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 5 |
| vocabulary | gold terms mapped | 8 of 9 (88.9%) |
| | extracted terms with no gold equivalent | 13 of 21 |
| | gold terms split over several extracted terms | 0 |


Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (5)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-GEN-02 | partial (condition) | C39 (PARK-LEAV-02) | MUST NOT | MUST | same |
| PARK-GEN-03 | partial (condition) | C38 (PARK-LEAV-01) | MUST NOT | MUST | same |
| PARK-GEN-03 | partial (condition) | C39 (PARK-LEAV-02) | MUST NOT | MUST | same |
| PARK-HWY-02 | covered | C24 (PARK-ROAD-01) | MUST | MUST NOT | same |
| PARK-HWY-03 | covered | C24 (PARK-ROAD-01) | MUST | MUST NOT | same |

## Force differences (25)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-NPSS-01 | C1 (PARK-HALT-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C2 (PARK-HALT-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-02 | C4 (PARK-HALT-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-03 | C3 (PARK-HALT-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-04 | C6 (PARK-HALT-06) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-05 | C7 (PARK-HALT-07) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-06 | C8 (PARK-HALT-08) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-07 | C9 (PARK-HALT-09) | INSTRUCTION | REQUIREMENT |
| PARK-NPSS-09 | C25 (PARK-ROAD-02) | REQUIREMENT | INSTRUCTION |
| PARK-NPS-01 | C11 (PARK-STND-01) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-02 | C12 (PARK-STND-02) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-03 | C13 (PARK-STND-03) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-04 | C14 (PARK-STND-04) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C15 (PARK-STND-05) | INSTRUCTION | REQUIREMENT |
| PARK-NPS-05 | C16 (PARK-STND-06) | INSTRUCTION | REQUIREMENT |
| PARK-NP-01 | C18 (PARK-LOC-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-01 | C24 (PARK-ROAD-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-02 | C24 (PARK-ROAD-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-03 | C24 (PARK-ROAD-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-04 | C45 (PARK-LAMP-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-04 | C46 (PARK-LAMP-02) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-05 | C45 (PARK-LAMP-01) | INSTRUCTION | REQUIREMENT |
| PARK-HWY-05 | C46 (PARK-LAMP-02) | INSTRUCTION | REQUIREMENT |
| PARK-DIS-05 | C49 (PARK-ACCS-03) | INSTRUCTION | REQUIREMENT |
| PARK-LEAVE-03 | C53 (PARK-EXIT-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Gold vague terms not found (11)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-03 | C38 (PARK-LEAV-01), C39 (PARK-LEAV-02) | similar device | effectively set |
| PARK-NPSS-01 | C1 (PARK-HALT-01) | or the like | (none) |
| PARK-NPSS-02 | C2 (PARK-HALT-02), C4 (PARK-HALT-04) | or the like | normal and reasonable movement |
| PARK-NPSS-03 | C3 (PARK-HALT-03) | or the like | (none) |
| PARK-NPSS-04 | C6 (PARK-HALT-06) | safety zone; or the like | (none) |
| PARK-NPSS-05 | C7 (PARK-HALT-07) | or the like | would obstruct traffic |
| PARK-NPSS-06 | C8 (PARK-HALT-08) | or the like | (none) |
| PARK-NPSS-08 | C10 (PARK-HALT-10) | or the like | (none) |
| PARK-NPSS-09 | C25 (PARK-ROAD-02) | other emergencies | emergency |
| PARK-HWY-02 | C24 (PARK-ROAD-01) | plenty of room | not practicable; an unobstructed width |
| PARK-PAR-03 | C32 (PARK-MAN-02) | will not interfere with oncoming traffic | slowly |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PERSON | (no gold equivalent) |
| CYCLIST | CYCLIST |
| STOP | STOP |
| STAND | STAND |
| PARK | PARK |
| HIGHWAY | HIGHWAY |
| ROADWAY | (no gold equivalent) |
| INTERSECTION | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| SAFETY ZONE | (no gold equivalent) |
| BUSINESS DISTRICT | (no gold equivalent) |
| RESIDENCE DISTRICT | (no gold equivalent) |
| TRAFFIC NECESSITY | (no gold equivalent) |
| ELEVATOR EXEMPTION | (no gold equivalent) |
| EMERGENCY PRIVILEGE | (no gold equivalent) |
| NIGHTTIME | (no gold equivalent) |
| ACCESS CREDENTIAL | (no gold equivalent) |
| ACCESS SPACE | DISABLED PARKING SPACE |
| ACCESS AISLE | (no gold equivalent) |
| QUALIFYING REMOTE START | (no gold equivalent) |
