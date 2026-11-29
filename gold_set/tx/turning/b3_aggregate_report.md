# Aggregate check (stage 3): gold_set/tx/turning/b2_atomic.json

Judge: anthropic/claude-opus-5-5 · run folder: `runs\20261128-175456-check-aggregate-turning-b3` (request, response, findings.jsonl, triage.csv) · 66 rules, whole corpus · $0.858

**8 findings** (2 major, 6 minor): 4 coverage, 3 conflict, 1 other.

**Proposed triage:** each finding has a **Proposed triage** line under its fix, following `allow_list.md`, `error_set.md` and the a0–a3, b0 and b2 triages. S2 ids are from the a2 or b2 report and S3 ids from the a3 report where marked; unmarked S3 ids are this report's. The proposed fix has been applied to `b3_aggregate.json`, which started as an exact copy of `b2_atomic.json`: 2 rules changed, in their notes only (SIG-10, SIG-11), with no statement, evidence or vocabulary changes. Rule ids are unchanged. Stage 1 on `b3_aggregate.json` passes all 8 checks with no format errors (66 rules, 10 vocab terms).
- 1 finding is proposed for a fix, in notes only: S3-006, the conflict between SIG-10 and SIG-11 (added in b0 m2). No rule is added, and no statement, evidence or vocabulary entry changes.
- 7 findings are proposed as rejected. All re-raise earlier triages: S3-001 to S3-004 (scope, a0 and a3), S3-005 (SIGN-08's strength), S3-007 (a0 M4) and S3-008 (SIG-03's penalty).
- Both major findings (S3-001, S3-002) re-raise scope rulings of a0 and a3.

## Coverage

### S3-001. Duty to give pedestrians the right-of-way on a green light is not tied to turns

*missing rule* · major · medium confidence · rules: TURN-SIG-04, TURN-SIG-07

TURN-SIG-04 allows a turn on a steady green light "WHEN … it is safe to do so" but carries no duty toward pedestrians. The handbook states that duty separately. 5.87: "Drivers must give the right-of-way to pedestrians:". 5.89: "If the pedestrian has a WALK signal or". 5.90: "If there is not a pedestrian control signal, give the pedestrian the right-of-way on a green light." 5.91: "If the light changes after the pedestrian has entered the crosswalk, still give the pedestrian the right-of-way." On a green light, a turning vehicle is what crosses the parallel crosswalk, so this is the main yield duty for turns on green. No rule states it. TURN-SIG-07 also only assumes yielding as a condition and never requires it.

- Fix: Add a rule TURN-SIG-12. Title: "Yield to pedestrians when turning on green". force REQUIREMENT, modal MUST, actor DRIVER. when: "turning on a green light AND a PEDESTRIAN has a WALK signal, or there is no pedestrian control signal, or the PEDESTRIAN entered the crosswalk before the light changed". action: "YIELD the RIGHT-OF-WAY to the PEDESTRIAN". unless: "". Evidence: 5.87, 5.89, 5.90, 5.91, 6.18. Add a note saying the passage is general and applies to turning drivers crossing the crosswalk.
- **Proposed triage: rejected, no change.** Re-raises S3-001 (a3): pedestrians' right-of-way at crosswalks (5.87–5.91) applies whatever the driver is heading for (allow list, Scope). SIG-07's yielding is the condition of its permission (a0 M3; allow list, Strength).

### S3-002. Warning signs that forbid sudden or sharp turns are not captured

*missing rule* · major · medium confidence · rules: TURN-COND-01

The set includes winter advice about turns (TURN-COND-01) but leaves out sign-based rules about turning manoeuvres. 6.76 (slippery when wet sign): "Slow down on wet road. Do not suddenly turn, speed up, or stop." 6.86 (Loose Gravel): "Do not apply brakes suddenly or make sharp turns." 6.96 (Watch for Ice on Bridge): "Drivers should slow down, avoid applying brakes suddenly, or making sharp or sudden movements." Disobeying a warning sign is a violation (6.266, 6.267), which is the same basis the set uses for TURN-SIGN-10.

- Fix: Add a rule TURN-COND-02. force INSTRUCTION, modal MUST NOT, actor DRIVER. when: "a slippery-when-wet warning sign is posted AND the road is wet, OR a LOOSE GRAVEL warning sign is posted". action: "turn suddenly or make sharp turns". penalty: "A fine of $1 to $200, doubled in a work zone with workers present." Evidence: 6.76, 6.76-f1, 6.86, 6.86-f1, 6.266, 6.267. Add a separate ADVICE rule (SHOULD NOT make sharp or sudden movements) for the ice-on-bridge sign, citing 6.96 and 6.96-f1.
- **Proposed triage: rejected, no change.** Re-raises a0 M7.6 and S3-005 (a3): "turn" in 6.76, 6.86 and 6.96 means steering, not a turn at an intersection or elsewhere (allow list, Scope).

### S3-003. Stop-line position for turns on red is not used

*missing condition* · minor · medium confidence · rules: TURN-SIG-01, TURN-SIG-02

TURN-SIG-01 and TURN-SIG-02 require "having stopped before entering the crosswalk or intersection". However, 6.206 says: "Where these lines are present, you are required to stop behind the stop line". The glossary 16.138, already cited, says right turn on red is made "after stopping behind the intersection guides". Where a stop line exists, the rules state the wrong stopping point.

- Fix: Change the when field of both rules to: "facing a steady red light AND having stopped behind the white stop line, or before the crosswalk or intersection where there is no stop line". Add 6.206 (and 6.203) to the evidence.
- **Proposed triage: rejected, no change.** Re-raises S3-002 (a3), the same finding: stopping behind a stop line (6.206) is a general stopping rule (allow list, Scope). SIG-01 and SIG-02 keep 6.4's own words, and a stop line is before the crosswalk or intersection.

### S3-004. Turning onto a road from a driveway or private road is not covered

*missing rule* · minor · low confidence · rules: no rule

5.21 says: "When entering or crossing a road, street, or highway from a private road, alley, building, or driveway, you must stop prior to the sidewalk and yield the right-of-way to all approaching vehicles and pedestrians." Entering a road from a driveway is normally a right or left turn "elsewhere" than an intersection, which the topic explicitly includes. This is a boundary case, since the passage does not use the word turn.

- Fix: Add a rule TURN-GEN-01. force REQUIREMENT, modal MUST, actor DRIVER. when: "turning onto a road, street, or highway from a private road, alley, building, or driveway". action: "stop prior to the sidewalk and YIELD the RIGHT-OF-WAY to all approaching vehicles and PEDESTRIANS". Evidence: 5.21. Add the Table 14 penalty (5.2, 5.4, 5.5).
- **Proposed triage: rejected, no change.** Re-raises a0 M7.4 and S3-004 (a3): 5.21 covers entering or crossing a road from a driveway or alley, going straight across as well (allow list, Scope).

## Conflicts

### S3-005. Same 'should' wording on the same sign is recorded at two different strengths

*inconsistent strength* · minor · medium confidence · rules: TURN-SIGN-08, TURN-SIGN-09

Block 6.149 says the center lane "should never be used for passing or moving through traffic" and that a vehicle "should" enter it only where it has time to slow down. 6.195 repeats "should never". TURN-SIGN-08 raises the first sentence to REQUIREMENT/MUST NOT because the sign is regulatory. TURN-SIGN-09 keeps the second sentence, from the same block and the same sign, as ADVICE/SHOULD. The task says to keep the handbook's strength. The handbook wording here is advice, and the sign image shows only arrows and "ONLY".

- Fix: Make the two rules consistent. The preferred fix is to record TURN-SIGN-08 as force ADVICE, modal SHOULD NOT, and note that the sign is regulatory (6.115). Otherwise, if the regulatory-sign argument is kept, give the same reasoning explicitly for both rules.
- **Proposed triage: rejected, no change.** Re-raises S2-024 (a2), S3-007 (a3) and S2-013 (b2) with no new evidence (allow list, Strength). SIGN-09's note already gives the reasoning for both rules: the sign shows what the lane is for, not where to enter it.

### S3-006. Left Turn Signal rule forbids a turn that the flashing yellow arrow rule allows

*overlapping conditions* · minor · low confidence · rules: TURN-SIG-10, TURN-SIG-11

TURN-SIG-10 says: "the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown". TURN-SIG-11 says: "WHEN facing a flashing yellow arrow, the DRIVER MAY turn left." At an intersection with a LEFT TURN SIGNAL sign that shows a flashing yellow arrow, one rule forbids the turn and the other allows it. 6.150 only says "A green signal will indicate when you may turn left". The MUST NOT is the extractor's inference.

- Fix: Add to TURN-SIG-10's unless: "OR a flashing yellow arrow is shown". Alternatively, lower TURN-SIG-10 to a permission (MAY turn left when the green signal is shown) and add a note on how it relates to TURN-SIG-11.
- **Proposed triage: fix, in a changed form: notes only.** The two rules rest on different blocks (6.150 names only a green signal; 6.16 allows a left turn on a flashing yellow arrow), and the handbook does not say which applies where the sign is posted. Adding the flashing yellow arrow to SIG-10's exception would state what 6.150 does not. As in the Texas overtaking gold set, two rules that pull different ways, where the handbook does not say which applies, are linked by notes in both rules. SIG-10's note adds: "6.150 names only a green signal. A flashing yellow arrow permits a left turn (TURN-SIG-11); the handbook does not say which applies where this sign is posted." SIG-11's note adds: "Where a "Left Turn Signal" sign is posted, TURN-SIG-10 allows the left turn only on a green signal; the handbook does not say which applies there."

### S3-007. Duty to yield to oncoming traffic is stated three times with overlapping evidence

*duplicate* · minor · medium confidence · rules: TURN-LT-04, TURN-SIG-05, TURN-SIG-06

TURN-LT-04 ("WHEN turning left … MUST YIELD the RIGHT-OF-WAY to ONCOMING TRAFFIC") cites 6.24 and 6.16. Those blocks are the entire basis of TURN-SIG-05 and TURN-SIG-06, which state the same duty with the same penalty. The general rule already includes both signal-specific rules, so the same handbook statements are counted three times.

- Fix: Remove 6.24 and 6.16 from TURN-LT-04's evidence and keep it on 5.18, 5.19 and 7.75. Alternatively, merge TURN-SIG-05 and TURN-SIG-06 into TURN-LT-04 and keep the signal context in its note.
- **Proposed triage: rejected, no change.** Re-raises a0 M4 and a0 C3: LT-04 cites 6.24 and 6.16 because their "must yield" is the stronger wording it records; SIG-05 and SIG-06 name the signal, with notes pointing to LT-04.

## Other

### S3-008. Failure-to-yield penalty applied unevenly

*inconsistent penalty* · minor · medium confidence · rules: TURN-SIG-03, TURN-SIG-05, TURN-SIG-06, TURN-LT-04, TURN-SIGN-12

TURN-SIG-03 requires yielding to "all PEDESTRIANS and other traffic" but leaves penalty empty. Its note says Table 14 "does not cover pedestrians". But the same rule also covers yielding to other vehicles, which is exactly what 5.4 penalises: "failure to yield the right-of-way to another vehicle … causes bodily injury". The other yield rules in the set carry this penalty.

- Fix: Set TURN-SIG-03's penalty to "A fine of $500 to $2,000 if failure to yield to another vehicle causes bodily injury; $1,000 to $4,000 if it causes serious bodily injury (not stated for pedestrians)." Add 5.2, 5.4 and 5.5 to its evidence.
- **Proposed triage: rejected, no change.** Re-raises S2-004 (a2) and S3-008 (a3): where part of what a rule covers has no stated penalty, the penalty stays empty and the note gives the fine (allow list, Penalties).
