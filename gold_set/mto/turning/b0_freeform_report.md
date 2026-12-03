# Freeform error check: `gold_set/mto/turning/a3_aggregate.json`

Source: `corpus/mto` · Prompt: `prompts/formal-rules` (system.md, task.md, schema.json) · Topic: turning

Quotations from the handbook are given as `id`: "text", and some are trimmed with "…".

**What was checked**

- Each of the 100 rules was read against the text of its cited blocks. That includes every block round a added: `29.266`–`29.270`, `29.284`, `29.286`, `29.32`, `7.21`, `7.22`, `9.54`, `9.55`, `9.57`, `9.58`, `21.10`, `21.12`, `9.19`, `6.34`, `9.32`, `16.31` and `22.96`.
- The rule set was read as a whole for conflicts and gaps caused by round a's fixes:
  - a2 S2-061, S2-082, S2-103: MAY ONLY became MAY in RT-09, LT-15 and SIG-07;
  - a2 S2-070, S2-053, S2-076, S2-148: conditions limited to intersections;
  - a3 S3-008: yielding penalties;
  - a0 M8.1: the merged intersection and three-point-turn approach rules.
- Round a's conventions were checked across the whole set:
  - conditions limited to intersections where the cited text is;
  - the penalty for failing to yield the right-of-way on the "must yield" rules;
  - no MAY ONLY left that restricts the whole condition (none remain);
  - DRIVER, BIKE LANE and TWO-WAY LEFT-TURN LANE used in capitals where the defined meaning is meant.
- Past triages were applied: this scope's a0–a3 reports, the parking and overtaking `allow_list.md` and `error_set.md`, and the reviewer's principles (add as few rules as possible; one concept stated in two places is one rule, at the stronger wording).
- The stage-1 format check passes on the input (a3).

**Result:** 100 rules and 15 vocabulary terms. 1 major and 3 minor findings. Round a's other fixes are consistent with each other, and no settled finding needed to be raised again.

**Triage:** every finding was triaged, and fixes were applied to `b0_freeform.json`, which started as an exact copy of `a3_aggregate.json`. Each decision is recorded under its finding.
- No rules were added, removed or renumbered: 100 rules and 15 vocabulary terms.
- The stage-1 format check passes with no errors.

Severity: **Major** means the rule says something the handbook does not, misstates its strength, contradicts another rule, or breaks the grammar or vocabulary contract. **Minor** covers citation, wording, vague-term, consistency or note issues.

---

## Major

### M1. Since a2 S2-061 and S2-082, no rule requires the complete stop before a turn on a red light (TURN-RT-09, TURN-RT-10, TURN-LT-15, TURN-LT-16)
a2 turned RT-09 and LT-15 from MAY ONLY into MAY, because MAY ONLY on a condition that includes "facing a red light" forbade turns on a green. That was right, but MAY only says the turn is allowed when the conditions hold. It no longer says the turn is *not* allowed without the stop. The handbook states that restriction, for the left turn as a "must":
- `19.11`: "Unless a sign tells you not to, you may turn right on a red light **only after** coming to a complete stop and waiting until the way is clear. You may also turn left on a red light if you are moving from a one-way road onto a one-way road, but you **must** come to a complete stop first and wait until the way is clear."
- `9.12`: "…you may make a right turn facing a red light **as long as** you first come to a complete stop and wait until the way is clear."

Today that restriction is only in the notes of RT-09 and LT-15. No rule in the set tells the driver to stop before turning on red. The general stop-at-a-red-light rule is outside this topic, and GEN-15 says only where to stop.
- Fix, without new rules: put the stop and wait into the companion rules that already cover turning on red.
  - **RT-10**: "WHEN turning right while facing a red light, the DRIVER MUST come to a complete stop first and wait until the way is clear, then signal the turn and yield to PEDESTRIANS and others using the road." Add `19.11` to its evidence, and "the way is clear" as a vague term. It stays INSTRUCTION ("only after" restricts, but neither block says "must" for the right turn).
  - **LT-16**: "WHEN turning left on a red light from a one-way road onto a one-way road, the DRIVER MUST come to a complete stop first and wait until the way is clear, then yield to PEDESTRIANS and traffic." Force REQUIREMENT (19.11 "must"); add `19.11` to its evidence, and "the way is clear" as a vague term. The note says 9.38 words the stop as a condition of the permission.
  - RT-09's and LT-15's notes keep the "only after" wording and point to RT-10 and LT-16.
- **Triage: fixed as proposed.**
  - RT-10 now reads "WHEN turning right while facing a red light, the DRIVER MUST come to a complete stop first and wait until the way is clear, then signal the turn and yield to PEDESTRIANS and others using the road." It stays INSTRUCTION, and its evidence is `9.12`, `19.11`.
  - LT-16 now reads "WHEN turning left on a red light from a one-way road onto a one-way road, the DRIVER MUST come to a complete stop first and wait until the way is clear, then yield to PEDESTRIANS and traffic." It is now REQUIREMENT, and its evidence is `9.38`, `19.11`.
  - Both list "the way is clear" as a vague term. RT-09's and LT-15's notes now point to RT-10 and LT-16 for the stop.

---

## Minor

### m1. LT-04 is not limited to intersections, although its source is (TURN-LT-04)
"WHEN turning left AND bicycles are oncoming, the DRIVER MUST stop and wait…". `6.36` is an item in the list introduced by `6.34`: "Intersections – To avoid collisions with bicyclists at intersections, remember the following:". a2 S2-070 limited LT-03 to intersections on the same grounds, and LT-07 was limited for 9.18.
- Fix: when "turning left at an intersection AND bicycles are oncoming".
- **Triage: fixed as proposed.**

### m2. The failing-to-yield penalty is on RT-06 and LT-03 but not on the other "must yield" rules (TURN-SIG-02, TURN-GEN-27)
a3 S3-008 gave RT-06 and LT-03 the penalty "Three demerit points for failing to yield the right-of-way." (`22.116`), because their source says "you must yield the right-of-way" and the table names that offence. Two more rules rest on the same wording:
- **SIG-02**, `19.3`: "When turning left or right you **must yield the right-of-way** to pedestrians crossing the intersection."
- **GEN-27**, `7.22`: "When entering a road from a private road or driveway, you **must yield** to vehicles on the road and pedestrians on the sidewalk." It is one of the rules listed after `7.14` ("Here are some rules about when you must yield the right-of-way").

RT-10 and LT-16 ("yield to pedestrians and others") are plain commands with no "right-of-way", so they are left out here.
- Fix: give SIG-02 and GEN-27 the same penalty, add `22.96` and `22.116` to their evidence, and add the note "Penalty from the table of offences entry 'Failing to yield the right-of-way'."
- **Triage: fixed as proposed.** SIG-02 and GEN-27 now carry the penalty, cite `22.96` and `22.116`, and say in their notes where it comes from.

### m3. RT-02's title and second half still say "right-hand lane" after a2 S2-049 (TURN-RT-02)
The action now says "move into the **far right lane** when the way is clear, or keep as far to the right of the road as possible if the **right-hand lane** is not marked". The title is still "Move into the right-hand lane". The second half follows `9.10` ("If the right-hand lane is not marked…"), which is fine, but the title should match the main duty.
- Fix: title "Move into the far right lane".
- **Triage: fixed as proposed.**

---

## Checked and found correct
- No MAY ONLY remains. SIG-07's restriction ("only when the way is clear") is still enforced by LT-03 (wait for approaching traffic) and SIG-02 (yield to crossing pedestrians), which its notes point to.
- The merged approach rules (GEN-08, GEN-09, GEN-10, GEN-26) read correctly for both the intersection turn and the three-point turn, and their notes say where 29.266–29.270 differ.
- GEN-22, RT-07 and RT-14 now agree on the blocked right lane, and their notes link each other.
- The yellow-arrow rules (SIG-05, SIG-06, SIG-12) share one condition ("the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow") and point to each other.
- Every vocabulary term is used, every CAPS term has an entry, and every rule id named in a note exists.
- **Stopping condition (plan §A4):** this check found 1 major error, and its fix is local (two existing rules reworded, no new rules, no vocabulary change).
