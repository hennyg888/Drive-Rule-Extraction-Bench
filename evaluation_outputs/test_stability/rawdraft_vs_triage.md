# Raw drafts vs gold sets: stage 2 judge against the triage records

**Question.** The 9 raw Opus drafts (`gold_set/*/*/00_raw_rules.json`, the same files as the Opus full-corpus
extractions) were turned into the gold sets by triaged fixes. Does stage 2's semantic match flag the
differences in meaning the triage records show, and leave alone what triage left unchanged or changed only in wording?

**Method** (free, no model calls; run 2026-12-08):

1. `rawdraft_vs_triage.py` parses every `*_report.md` of each gold set into findings (severity, category,
   Triage decision, rule ids named or filed under), and joins them to stage 2's label for each gold rule in
   `evaluation_outputs/anthropic/claude-opus-5.5/<hb>_<topic>_full-corpus_*/2_match.json`. Per-rule output:
   `rawdraft_vs_triage.json`.
2. Every judge flag with no attributed fix was read by hand, along with a sample of "fixed major finding,
   judge says covered" rules.
3. For every `covered` gold rule matched by a single draft rule whose statement differs, the modals were compared
   automatically, and each modal change was then judged by hand.

Caveat: findings are attributed to gold rules by rule id. Ids shift (renumbering, added rules that reuse ids),
and set-wide findings name many rules, so the automatic attribution is approximate. That is why steps 2 and 3
were checked by hand.

## Results

643 gold rules. The judge labels 502 `covered`, 80 `partial` and 61 `missing` for the raw drafts.

### Every judge flag is a real change from draft to gold (141 of 141)

| Judge flag (partial or missing) | Rules |
|---|---:|
| Gold rule added during construction (not in the draft) | 66 |
| Draft rule changed by a recorded, fixed finding | 67 |
| No fix attributed by the script | 8 |

The 8 unattributed flags were all checked by hand, and each is a real change in meaning. Each was fixed by a
finding filed under another id, or is a new rule that reuses a draft id. Examples:
- CA PARK-EMER-01: gold adds "UNLESS the vehicle is on a freeway";
- MTO PARK-PAR-02: the one-way exception gains "AND no signs say otherwise";
- TX PARK-BIKE-01: draft MAY ONLY, gold MAY;
- TX TURN-COND-01: "on snow or ice" widened to "driving in winter";
- MTO PASS-SIGN-05: a new hazard-marker rule at an id the draft used for something else.

No `partial` label is on a rule whose matched draft text is identical to the gold rule (0 of 80).

### Unchanged rules are left alone

- 265 gold rules are word for word the draft rule matched to them; the judge labels all 265 `covered`.
- 179 draft rules had no fix attributed. The judge labels 171 `covered`, and the other 8 are the real
  changes above.
- 39 draft rules had findings that triage rejected or ignored (allow-list cases) and no fix. The judge labels 35
  `covered`, and the other 4 are among the 8 real changes above.

### Wording-only fixes are not flagged, with a few misses on meaning

232 gold rules are matched one-to-one by a draft rule with different wording and labelled `covered`. Most
recorded fixes behind them do not change meaning: vocabulary capitals, the grammar of a combined
positive/negative action, force labels, notes, citations, weaker wording moved to a note. 19 of the 232 change
the modal. By hand:

- **Same meaning (15):** "MUST NOT X" ↔ "MUST avoid X", or "MAY ONLY X when c" ↔ "MUST NOT X unless c", e.g.
  TX PASS-GEN-06, CA PARK-CURB-01, CA TURN-CTL-01. Equivalent rewordings, correctly `covered`.
- **Real strength changes the judge missed (4):** MTO TURN-RT-09, TURN-LT-15 and TURN-SIG-07 (draft MAY ONLY,
  gold MAY), and TX TURN-USER-09 (MAY → SHOULD). By the judge's own instructions (MAY and MAY ONLY differ),
  each should have been `partial`.

From the sample of "fixed major finding, judge covered": most majors were not meaning changes (set-wide
vocabulary or grammar findings, or findings naming many rules), and a few were fixed on an intermediate
version, so the draft was already right (e.g. CA PASS-GEN-05's MUST → SHOULD was already SHOULD in the
draft). One more arguable miss: MTO TURN-LT-03, where the draft applies to every left turn and gold to left
turns at an intersection. The draft rule is broader and still gives the gold behaviour in the gold situation.

## Summary

- **Flags are precise:** all 141 flagged gold rules correspond to real changes from draft to gold (66 added
  rules, 75 changed ones); no flag is on unchanged text.
- **Non-changes are respected:** all 265 identical rules and the allow-list cases with no fix are `covered`.
- **Misses are few and of one kind:** at least 4 real strength changes (MAY ONLY → MAY, MAY → SHOULD) were
  labelled `covered`, out of the 232 reworded `covered` rules, plus one arguable case where the draft's
  condition is broader. Coverage for the raw drafts is therefore slightly overstated, by at most a few
  half-points per gold set.
