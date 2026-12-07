# Field agreement: ca_parking_full-corpus_2026_12_01

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-medium/ca_parking_full-corpus_2026_12_01.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-medium |
| Handbook · topic · modality | ca · parking · full-corpus |
| Gold set | `gold_set/ca/parking/gold_set.json` |
| Matched gold rules | 58 of 64 (54 covered, 4 partial), 61 gold–extracted pairs |
| Checked | 2026-12-07T14:51:56 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 93.4% |
| | same polarity (positive vs NOT) | 96.7% |
| | same strength (MUST > SHOULD > MAY) | 96.7% |
| | stronger · weaker · not a valid modal | 1 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 4 · 0 |
| force | exact | 96.7% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 98.4% |
| evidence | block precision · recall · Jaccard | 83.8% · 89.3% · 76.9% |
| | section precision · recall · Jaccard | 92.5% · 100.0% · 92.5% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 61.4% · 56.5% |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 2 |
| vocabulary | gold terms mapped | 6 of 6 (100.0%) |
| | extracted terms with no gold equivalent | 4 of 11 |
| | gold terms split over several extracted terms | 1 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (4)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| PARK-HILL-06 | covered | C15 (PARK-HILL-04) | SHOULD | MUST | stronger |
| PARK-CURB-01 | covered | C17 (PARK-CURB-01) | MUST | MAY ONLY | weaker |
| PARK-CURB-02 | covered | C18 (PARK-CURB-02) | MUST | MUST NOT | same |
| PARK-CURB-03 | covered | C19 (PARK-CURB-03) | MUST | MUST NOT | same |

## Force differences (2)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| PARK-HILL-06 | C15 (PARK-HILL-04) | ADVICE | INSTRUCTION |
| PARK-CURB-01 | C17 (PARK-CURB-01) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (10)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| PARK-GEN-01 | C23 (PARK-LOC-01) | where permitted | (none) |
| PARK-GEN-06 | C10 (PARK-MOVE-10) | look carefully | when safe |
| PARK-PAR-05 | C7 (PARK-MOVE-07) | if needed | (none) |
| PARK-CURB-02 | C18 (PARK-CURB-02) | a limited time | (none) |
| PARK-CURB-04 | C20 (PARK-CURB-04) | usually | an exception to the usual requirement applies |
| PARK-PROH-13 | C37 (PARK-LOC-15) | specifically permitted | an emergency |
| PARK-NOSTP-01 | C42 (PARK-STOP-03) | not enough space | (none) |
| PARK-NOSTP-02 | C45 (PARK-STOP-06) | enough room | (none) |
| PARK-EMER-07 | C49 (PARK-ROAD-04) | emergency; not enough space; safely stay away | less safe |
| PARK-EMER-14 | C53 (PARK-ROAD-08) | when it is safer to do so | high winds; if that would be safer |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| PARKER | DRIVER |
| BICYCLE LANE | (no gold equivalent) |
| BLIND SPOT | (no gold equivalent) |
| CROSSWALK | CROSSWALK |
| LIMIT LINE | (no gold equivalent) |
| SAFETY ZONE | SAFETY ZONE |
| PARALLEL PARKING | PARALLEL PARK |
| INTERSECTION | INTERSECTION |
| ROUNDABOUT | ROUNDABOUT |
| LOCAL AUTHORITY | (no gold equivalent) |

Gold terms split over several extracted terms: DRIVER ← DRIVER, PARKER
