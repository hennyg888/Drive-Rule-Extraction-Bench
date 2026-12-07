# Field agreement: ca_turning_full-corpus_2026_12_02

Stage 3 of the candidate check pipeline: how far the fields of the extracted rules agree with the gold rules they were matched to in stage 2. Form-level and secondary: averaged over matched gold rules only, so read it next to coverage.

| | |
|---|---|
| Extraction | `extraction_outputs/meta/muse-glimmer-30b/reasoning-high/ca_turning_full-corpus_2026_12_02.json` |
| Extractor | meta / muse-glimmer-30b / reasoning-high |
| Handbook · topic · modality | ca · turning · full-corpus |
| Gold set | `gold_set/ca/turning/gold_set.json` |
| Matched gold rules | 32 of 85 (19 covered, 13 partial), 36 gold–extracted pairs |
| Checked | 2026-12-07T14:51:54 |

## Summary

| Field | Metric | Value |
|---|---|---:|
| modal | exact | 91.7% |
| | same polarity (positive vs NOT) | 97.2% |
| | same strength (MUST > SHOULD > MAY) | 94.4% |
| | stronger · weaker · not a valid modal | 1 · 1 · 0 |
| | differing pairs that stage 2 judged covered · partial | 0 · 3 |
| force | exact | 69.4% |
| actor | same actor family (roles such as PASSER count as their DRIVER) | 100.0% |
| | same head term (after vocabulary mapping) | 100.0% |
| | whole actor | 100.0% |
| evidence | block precision · recall · Jaccard | 100.0% · 43.6% · 43.6% |
| | section precision · recall · Jaccard | 100.0% · 81.8% · 81.8% |
| | cited ids not in the corpus | 0 |
| vague terms | gold terms found (recall) · extracted terms in gold (precision) | 0.0% · n/a |
| penalty | gold penalties kept | 0 of 0 |
| | penalties added (none in gold) | 0 |
| vocabulary | gold terms mapped | 6 of 19 (31.6%) |
| | extracted terms with no gold equivalent | 10 of 16 |
| | gold terms split over several extracted terms | 0 |

Modal is compared as written. Where stage 2 judged the pair `covered`, a different modal is usually a rewording with the same meaning ("MUST NOT … UNLESS x" for "MUST … when x", or MAY ONLY for MUST NOT otherwise); where stage 2 judged it `partial` on strength, it is a real strength error.

## Modal differences (3)

| Gold rule | Stage 2 | Extracted rule | Gold modal | Extracted modal | Strength |
|---|---|---|---|---|---|
| TURN-RT-07 | partial (exception) | C10 (TURN-RIGHT-10) | MUST | MUST NOT | same |
| TURN-CTL-02 | partial (strength) | C18 (TURN-LEFT-04) | MUST | MAY | weaker |
| TURN-SIGNL-03 | partial (condition) | C26 (TURN-LEFT-12) | MAY | MUST | stronger |

## Force differences (11)

| Gold rule | Extracted rule | Gold force | Extracted force |
|---|---|---|---|
| TURN-SIG-01 | C36 (TURN-GEN-01) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-02 | C1 (TURN-RIGHT-01) | INSTRUCTION | REQUIREMENT |
| TURN-SIG-02 | C15 (TURN-LEFT-01) | INSTRUCTION | REQUIREMENT |
| TURN-LT-02 | C17 (TURN-LEFT-03) | INSTRUCTION | REQUIREMENT |
| TURN-CTL-02 | C18 (TURN-LEFT-04) | INSTRUCTION | PERMISSION |
| TURN-CTL-06 | C19 (TURN-LEFT-05) | INSTRUCTION | REQUIREMENT |
| TURN-SIGNL-03 | C26 (TURN-LEFT-12) | PERMISSION | REQUIREMENT |
| TURN-UT-07 | C33 (TURN-U-05) | INSTRUCTION | REQUIREMENT |
| TURN-UT-10 | C34 (TURN-U-06) | INSTRUCTION | REQUIREMENT |
| TURN-UT-12 | C35 (TURN-U-07) | INSTRUCTION | REQUIREMENT |
| TURN-YLD-02 | C27 (TURN-LEFT-13) | INSTRUCTION | REQUIREMENT |

## Actor differences (head term) (0)

None.

## Evidence with no cited block in common (0)

None.

## Gold vague terms not found (11)

| Gold rule | Extracted rules | Gold terms not found | Extracted terms |
|---|---|---|---|
| TURN-SIG-02 | C1 (TURN-RIGHT-01), C15 (TURN-LEFT-01) | about 100 feet | (none) |
| TURN-RT-01 | C2 (TURN-RIGHT-02) | close to | (none) |
| TURN-RT-06 | C8 (TURN-RIGHT-08) | when it is safe | (none) |
| TURN-LT-01 | C16 (TURN-LEFT-02) | close to | (none) |
| TURN-LT-05 | C22 (TURN-LEFT-08) | when it is safe | (none) |
| TURN-LT-06 | C23 (TURN-LEFT-09) | too soon | (none) |
| TURN-LT-07 | C24 (TURN-LEFT-10) | safe to start the turn | (none) |
| TURN-SIGNL-01 | C11 (TURN-RIGHT-11) | it is safe | (none) |
| TURN-SIGNL-03 | C25 (TURN-LEFT-11), C26 (TURN-LEFT-12) | it is safe | (none) |
| TURN-UT-03 | C31 (TURN-U-03) | residential district | (none) |
| TURN-YLD-02 | C27 (TURN-LEFT-13) | close enough to be dangerous | (none) |

## Gold penalties not kept (0)

None.

## Vocabulary mapping (from stage 2)

| Extracted term | Gold term |
|---|---|
| RIGHT TURN | (no gold equivalent) |
| LEFT TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| LIMIT LINE | LIMIT LINE |
| NO TURN ON RED SIGN | (no gold equivalent) |
| RED ARROW | (no gold equivalent) |
| GREEN ARROW | (no gold equivalent) |
| ONE-WAY STREET | (no gold equivalent) |
| TWO-WAY STREET | (no gold equivalent) |
| CENTER LEFT TURN LANE | CENTER LEFT TURN LANE |
| DESIGNATED RIGHT TURN LANE | (no gold equivalent) |
| DEDICATED RIGHT TURN LANE | DEDICATED RIGHT TURN LANE |
| BUSINESS DISTRICT | BUSINESS DISTRICT |
| RESIDENTIAL DISTRICT | (no gold equivalent) |
| DIVIDED HIGHWAY | (no gold equivalent) |
| PUBLIC TRANSIT BUS LANE | PUBLIC TRANSIT BUS LANE |
