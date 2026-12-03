# Aggregate check (stage 3): gold_set\mto\turning\a2_atomic.json

Judge: openrouter/claude-opus-5.5 · run folder: `runs\20261202-003749-check-aggregate-turning-a3` (request, response, findings.jsonl, triage.csv) · 100 rules, whole corpus · $0.9493

**8 findings** (4 major, 4 minor): 6 coverage, 1 conflict, 1 other.

**Triage:** every finding has a Triage line below it. Fixes were applied to `a3_aggregate.json`, which started as an exact copy of `a2_atomic.json`.
- **Counts:** 3 fixed (S3-008 partly), 5 rejected. Of the 4 major findings, 3 were rejected as settled at a0 S1 and 1 (S3-007) was fixed by a note.
- No rules were added, removed or renumbered: 100 rules and 15 vocabulary terms. The stage-1 format check passes with no errors.

## Coverage

### S3-001. Steering technique for turns (hand-over-hand, no one-finger or palm steering) is not stated

*missing rule* · major · high confidence · rules: TURN-GEN-21

9.5 states: "For a sharp turn, turn the steering wheel with one hand and cross the other hand over it… This is called 'hand over hand steering.' When you have completed the turn, relax your grip… Do not turn the steering wheel with one finger or the flat palm of your hand." No rule states hand-over-hand steering for sharp turns or the ban on one-finger or palm steering. TURN-GEN-21 cites 9.5 only for its last sentence about increasing speed.

- Fix: Add TURN-GEN-28 (INSTRUCTION, MUST): "WHEN making a sharp turn, the DRIVER MUST use hand-over-hand steering and, after completing the turn, let the wheel slip or feed it through the hands back to the straight-ahead position." Vague term: "sharp turn" (no angle given). Evidence: ["9.5"]. Add TURN-GEN-29 (INSTRUCTION, MUST NOT): "WHEN turning, the DRIVER MUST NOT turn the steering wheel with one finger or the flat palm of the hand." Evidence: ["9.5"].

**Triage:** Rejected, as proposed (settled at a0 S1).

### S3-002. Using both hands on the wheel throughout the turn is not covered

*missing rule* · major · high confidence · rules: no rule

29.46: "Use both hands to turn the steering wheel throughout the turn… An exception to this is if you have a disability that prevents you from using both hands." The set takes many other road-test steps from section 29.17 (Left and right turns) but leaves this one out, together with its exception.

- Fix: Add TURN-GEN-30 (INSTRUCTION, MUST): "WHEN making a left or right turn, the DRIVER MUST use both hands to turn the steering wheel throughout the turn, UNLESS the DRIVER has a disability that prevents using both hands." Evidence: ["29.46"].

**Triage:** Rejected, as proposed (settled at a0 S1).

### S3-003. No shifting gears during a turn (manual transmission) is not covered

*missing rule* · major · high confidence · rules: no rule

29.48: "In a vehicle with manual transmission, do not shift gears during the turn. If you need to, you may shift gears immediately after the vehicle is moving but before it is well into the turn. You may also shift gears in an intersection wider than four lanes if not doing so would slow down other traffic." No rule states this prohibition or its two exceptions.

- Fix: Add TURN-GEN-31 (INSTRUCTION, MUST NOT): "WHEN turning in a vehicle with manual transmission, the DRIVER MUST NOT shift gears during the turn, UNLESS the vehicle has just started moving and is not yet well into the turn OR the intersection is wider than four lanes and not shifting would slow down other traffic." Vague term: "well into the turn". Evidence: ["29.48"].

**Triage:** Rejected, as proposed (settled at a0 S1).

### S3-004. Exemption for turning drivers from the 'blocked intersection' rule is not captured

*missing exception* · minor · medium confidence · rules: no rule

7.8: "When you approach an intersection on a main road, and the intersection is blocked with traffic, stop before entering the intersection and wait until the traffic ahead moves on. This does not apply if you are turning left or right." The handbook states this exception specifically for turning drivers, and the set does not record it. The case is on the boundary of the topic.

- Fix: Add TURN-GEN-32 (INSTRUCTION, MUST): "WHEN approaching an intersection on a main road AND the intersection is blocked with traffic, the DRIVER MUST stop before entering the intersection and wait until the traffic ahead moves on, UNLESS the DRIVER is turning left or right." Evidence: ["7.8"].

**Triage:** Rejected, as proposed (settled at a0 M8.8).

### S3-005. Gentle turns on slippery roads appear only in a note

*missing rule* · minor · medium confidence · rules: TURN-GEN-21

14.48: "To avoid a skid on a slippery road… It's essential that the vehicle's speed be maintained at a safe level and that turns be made gently." TURN-GEN-21 mentions this only in its note, and does not cite 14.48 in its evidence.

- Fix: Add TURN-GEN-33 (ADVICE, SHOULD): "WHEN turning on a slippery road, the DRIVER SHOULD make the turn gently at a reduced speed." Vague terms: "gently", "reduced speed". Evidence: ["14.48"]. Remove the 14.48 sentence from TURN-GEN-21's note.

**Triage:** Rejected, as proposed (settled at a0 M8.5).

### S3-006. Exit from the left lane of a roundabout: watching for circulating vehicles is missing

*missing rule* · minor · medium confidence · rules: TURN-RBT-01, TURN-RBT-04

9.58: "Left lane exit: If exiting from the left lane, watch out for vehicles on the right that continue to circulate around the roundabout." The set has rules for the other roundabout exit steps (9.54, 9.55, 9.57) but not this one. The positive instruction in 9.43, "Use the left lane to turn left or to go straight", is also stated only as a prohibition (RBT-01).

- Fix: Add TURN-RBT-05 (INSTRUCTION, MUST): "WHEN exiting a multi-lane roundabout from the left lane, the DRIVER MUST watch out for vehicles on the right that continue to circulate around the roundabout." Evidence: ["9.58"].

**Triage:** Fixed as proposed, without a new rule. RBT-04 now reads "WHEN exiting a multi-lane roundabout, the DRIVER MUST stay to the left if the DRIVER entered from the left lane, or stay to the right if the DRIVER entered from the right lane, and watch for vehicles on the right that continue to circulate when exiting from the left lane." Its evidence is `9.55`, `9.58`. The 9.43 point was ignored.

## Conflicts

### S3-007. Green-light permission conditions a left turn only on vehicles already in the intersection

*inconsistent conditions* · major · medium confidence · rules: TURN-SIG-01, TURN-LT-03, TURN-SIG-07

TURN-SIG-01 lets the driver turn left on a green light "having yielded to vehicles and PEDESTRIANS already in the intersection". TURN-LT-03 requires the driver turning left to "wait for approaching traffic to pass or turn", and TURN-SIG-07 allows a left turn on green only when "the way is clear of traffic and PEDESTRIANS". Read alone, SIG-01 allows a left turn across oncoming traffic that has not yet entered the intersection. That contradicts 7.20 ("If you are turning left, you must wait for approaching traffic to pass or turn") and 19.25.

- Fix: Add to TURN-SIG-01's note: "A left turn on a green light also requires waiting for approaching traffic to pass or turn (TURN-LT-03)." Alternatively, add to its `when`: "AND, for a left turn, approaching traffic has passed or turned", citing 7.20.

**Triage:** Fixed as proposed: SIG-01's note now ends "A left turn on a green light also requires waiting for approaching traffic to pass or turn (TURN-LT-03)."

## Other

### S3-008. Penalties from the table of offences are applied inconsistently

*missing penalty* · minor · medium confidence · rules: TURN-RT-06, TURN-LT-03, TURN-SIGN-04

TURN-GEN-05 records "Three demerit points for failing to yield the right-of-way" (22.116). TURN-RT-06 and TURN-LT-03 state the same yielding duty from the same block 7.20, but their penalty is "". TURN-SIGN-04 covers a regulatory sign but leaves out 22.138: "Failing to obey signs" (two points).

- Fix: Set the penalty of TURN-RT-06 and TURN-LT-03 to "Three demerit points for failing to yield the right-of-way." and add 22.116 to their evidence. Set the penalty of TURN-SIGN-04 to "Two demerit points for failing to obey signs." and add 22.138 to its evidence.

**Triage:** Fixed partly, as proposed. RT-06 and LT-03 now have the penalty "Three demerit points for failing to yield the right-of-way.", cite `22.96` and `22.116`, and say in their notes where the penalty comes from. The SIGN-04 part was rejected (overtaking a0 C6).

