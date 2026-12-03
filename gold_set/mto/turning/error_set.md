# Error set: confirmed error types

Kinds of error that were confirmed and fixed at triage while building the turning gold set (steps a0–a3, b0–b3 and the final check c0; the frozen set is `gold_set.json`, 98 rules). Examples give the step and finding id: a0 = `a0_freeform_report.md` (M = major; V, C, G, S, N, D = minor), a1 = `a1_format_report.txt`, S2 = `a2_atomic_report.md`, S3 = `a3_aggregate_report.md`; the b steps and c0 use the same naming. Rule ids are as they were at that step.

The overtaking and parking `error_set.md` list the same kinds of error for those topics.

The companion list of reported errors that were rejected is `allow_list.md`.

## Faithfulness: the rule says something the handbook does not

- **A "may have to" made into a duty.**
  - a0 M5: GEN-30's "more quickly in heavier traffic" moved to the note (as parking a0 M7).
- **An advice clause folded into a MUST.**
  - a0 M5: GEN-06's "the sharper the turn, the slower you should go" moved to the note.
- **Part of a handbook sentence or qualifier left out.**
  - a2 S2-003 ("the correct signal"), S2-011 ("if necessary"), S2-068 ("in your direction"), S2-140 ("slowly and smoothly"), S2-145 ("to let you turn").
  - b2 S2-007 ("to the right side of the road to stop"), S2-016 ("paths/trails"), S2-026 ("approaching from behind"), S2-076 ("your view").
- **A word broadened beyond the source.**
  - a2 S2-002: "other road users" for 5.9's "other drivers". It now says "other DRIVERS".
- **An order of steps the handbook does not give.**
  - b2 S2-034 (major), S2-050: "then" placed the signal or yield after the stop in RT-10 and LT-16.

## Strength (force and modal)

- **A stated penalty with INSTRUCTION force.**
  - a0 M3: GEN-02, RT-01, LT-01 are now REQUIREMENT.
- **A force that does not allow its modal.**
  - a0 M4: SIGN-05 had REQUIREMENT with MAY ONLY; it was merged into SIGN-04.
- **A plain command recorded as advice.**
  - a0 M6: LT-09 ("Make sure"), USER-01 ("Watch").
- **"Not to be used" recorded below REQUIREMENT,** against the overtaking gold set's PASS-LOC-05.
  - a0 M6: LTL-05.
- **The stronger of two wordings not recorded.**
  - a2 S2-024: GEN-15 is now REQUIREMENT from 21.10's "where you must stop".
  - b0 M1: LT-16 is now REQUIREMENT from 19.11's "must come to a complete stop first".
- **MAY ONLY on a condition that includes the situation itself.** It forbids the action in every other situation (task.md: "allowed when the condition holds, and not otherwise").
  - a2 S2-061, S2-082, S2-103 (major): MAY ONLY on RT-09 ("facing a red light") forbade right turns on green, and on SIG-07 it forbade left turns on the arrow. They now use MAY.
- **A restriction lost when MAY ONLY became MAY.** Put it into an existing companion MUST rule.
  - b0 M1 (major): the complete stop before a turn on red now sits in RT-10 and LT-16.

## Grammar and wording

- **An action inside the exception.** Add a companion rule for the exception case (parking a0 M5).
  - a0 M2: GEN-14, RT-07, SIG-06; companions GEN-26, RT-14, SIG-12.
- **An UNLESS on a combined rule that also excuses its checks.** Put the exception inside the part it belongs to.
  - c0 M1 (major): LT-02's sign exception excused its look-around and blind-spot checks; it now reads "or the lane that signs or pavement markings indicate".
- **A lowercase vocabulary term where its defined meaning is intended** (stage 1 check 8).
  - a0 V4: "drivers", "crosswalk", "U-turn".
- **Sign appearance written into the condition.** Name the sign by its meaning, and put its appearance in the note.
  - a0 G1: SIGN-01, SIGN-03, UT-03.
- **A condition that repeats the action.**
  - a0 G2: GEN-17 "WHEN stopped … MUST come to a complete stop".
- **A non-fact or ungrammatical wording in a condition.**
  - a0 G4: "especially when turning left", "WHEN before making a U-TURN", "the DRIVER is the first vehicle".
- **A referent that is unclear.**
  - a2 S2-053, S2-148, b2 S2-015 ("the intersection" with no antecedent); a2 S2-018, S2-035 ("the turn"); a2 S2-054 ("it").
- **A title that does not match the statement.**
  - a2 S2-006, S2-119; b0 m3; b2 S2-051.

## Conditions and actor

- **A condition broader than the source's context.** The source limits the duty to intersections.
  - a2 S2-070 (major): LT-03, and RT-06 with it.
  - a2 S2-032, S2-076, S2-148; b0 m1 (LT-04, from the 6.34 intersection list).
- **The turning context missing from a condition taken from a turn task.**
  - a2 S2-034, S2-107; b2 S2-012, S2-013.
- **An actor or signal not tied to the driver it addresses.**
  - a2 S2-074 ("DRIVER of either vehicle"), S2-099 (the light facing the DRIVER), S2-101 and S2-108 ("DRIVER turning left").
- **A sibling rule missing the exception its pair has.**
  - b3 S3-007, S3-008: RT-02, LT-02 and RT-07 got RT-01's and LT-01's sign and marking exception.

## Conflicts between rules

- **A general rule with no exception, contradicting a specific rule.** Add the exception to the general rule, and link the rules in the notes (parking a0 M3).
  - a0 M7 (major): GEN-28 (corresponding lane) vs RT-07 (blocked right lane).
- **A permission that, read alone, allows what another rule forbids.**
  - a3 S3-007 (major): SIG-01's green-light left turn vs LT-03 (wait for oncoming traffic). Fixed with a note link.
- **Two MAY ONLY rules that forbid each other's permission.**
  - a0 G7: RT-09 vs LT-15. a0 handled it with notes; it was fixed at a2 S2-061 and S2-082.

## Granularity and duplicates

- **The same rule at two strengths, as two rules.** Merge them and keep the stronger wording (reviewer principle).
  - a0 M4: SIGN-05 (21.14, "may move only") into SIGN-04 (18.34, "must").
- **A rule wholly contained in another.**
  - b3 S3-009: LTL-05 (no passing) merged into LTL-06 (left turns only).

## Vocabulary and terminology

- **A shared term defined differently from the other gold sets, and narrower than its uses.**
  - a0 M1 (major): DRIVER was "…who is making, or preparing to make, a turn". That left out the driver behind a turning truck (RT-13, LT-17).
- **A definition that contradicts a rule using it.**
  - a0 V1: CYCLIST "on the road" vs RT-04's cyclists on sidewalks and trails.
- **A definition that builds in usage.** Define the thing itself (overtaking a0 V2).
  - a0 V2, V3: BLIND SPOT, THREE-POINT TURN, TWO-WAY LEFT-TURN LANE.
- **A definition with a qualifier its evidence does not support.**
  - a2 S2-131: U-TURN "on the same road".
- **A key handbook term left lowercase and undefined.**
  - a2 S2-059: BIKE LANE (6.40), as parking a2 S2-014 did for BIKE BOX.

## Citations

- **A list item cited without the line that introduces it.**
  - a0 C1, applied to every rule: 6.34, 9.32, 22.96, 16.31, 9.19.
- **A cited block that the statement does not use, or that belongs to another situation.**
  - a0 C2 (29.284 on UT-12), a0 C3 (28.27/28.28 on UT-02).
- **A supporting block not cited.**
  - a2 S2-023 (21.10, 21.12), a3 S3-006 (9.58), b2 S2-082 (9.85), b3 S3-007 (9.9).

## Penalties

- **A table penalty on one rule but missing on others that state the same offence.**
  - a3 S3-008: RT-06, LT-03 ("Failing to yield the right-of-way"); b0 m2: SIG-02, GEN-27.

## Vague terms

- **A vague word kept in the statement but not listed.** As in overtaking and parking, this is the most common error.
  - a0 ("Vague terms not listed": eleven rules).
  - a2 S2-001, S2-025, S2-027, S2-029, S2-036, S2-045, S2-050, S2-057, S2-058, S2-066, S2-080, S2-097, S2-128, S2-135.
  - b2 S2-001, S2-081.
- **A vague-term entry narrower than the phrase.**
  - a2 S2-092 ("sure the way is clear"), b2 S2-024.
- **A term listed as vague that the handbook does define.**
  - b3 S3-010: "the proper lane" (9.3).

## Notes

- **A note that changes the handbook's strength.**
  - a0 N1: GEN-17's "may move forward" for a command.
  - a0 N2: "advice" for "try not to".
  - a2 S2-014: "should not coast" for "do not coast".
  - b2 S2-002: "should move only when it is safe" for 5.11's command.
- **A note that claims exceptions the statement does not have.**
  - a0 M7: GEN-28.
- **The stronger of two wordings recorded without saying so.**
  - a2 S2-085 (LT-15), b2 S2-003 (GEN-04).
- **A note that points to another rule set** instead of recording the derivation.
  - a2 S2-077: LT-08's "Same wording as PASS-USER-06".
- **A missing link to a related rule.**
  - a0 N3; a2 S2-062, S2-083, S2-095, S2-100, S2-102, S2-133, S2-141.

## Coverage: rules the set left out

- **The three-point-turn approach.** It was fixed by widening the intersection-approach rules, not by new rules.
  - a0 M8.1.
- **Resuming speed after a three-point turn.**
  - a0 M8.2 (29.284, 29.286).
- **Entering a road from a driveway.**
  - a0 M8.3 (7.22).
- **Exiting a roundabout.**
  - a0 M8.4 (9.54, 9.55, 9.57), a3 S3-006 (9.58).

## Scope: rules a driving model cannot act on

- **A rule that prescribes a human body technique.**
  - a0 S1: hand-over-hand steering, one-finger or palm steering, the grip on the wheel, both hands on the wheel, manual gear shifting (old GEN-08 to GEN-12).
  - c0 X1: hand and arm signals (old GEN-03).
- **A human-only step inside a kept rule.** Move it to the note, and keep the rule (parking c0 X6).
  - a0 S1: GEN-15's clutch step.
- **A rule a driving model cannot carry out.**
  - a0 S2: eye contact (old GEN-23).

## Consistency with the overtaking gold set

- **A matched rule worded differently from the verified gold wording.** Adopt the gold wording (plan: reuse across scopes).
  - a0 D1: LT-08 now reads as PASS-USER-06.
