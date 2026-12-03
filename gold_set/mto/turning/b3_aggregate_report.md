# Aggregate check (stage 3): gold_set\mto\turning\b2_atomic.json

Judge: openrouter/claude-opus-5.5 · run folder: `runs\20261202-005552-check-aggregate-turning-b3` (request, response, findings.jsonl, triage.csv) · 100 rules, whole corpus · $0.9563

**11 findings** (3 major, 8 minor): 6 coverage, 3 conflict, 2 other.

**Triage:** every finding has a Triage line below it. Fixes were applied to `b3_aggregate.json`, which started as an exact copy of `b2_atomic.json`.
- **Counts:** 4 fixed, 7 rejected. All 3 major findings were rejected as settled at a0 S1, so this check led to no major fix.
- LTL-05 was merged into LTL-06, which was renumbered **LTL-05**. No note named either id. After the fixes there are 99 rules and 15 vocabulary terms, and the stage-1 format check passes with no errors.

## Coverage

### S3-001. Hand-over-hand steering for sharp turns is not stated as a rule

*missing rule* · major · high confidence · rules: TURN-GEN-21

9.5: "For a sharp turn, turn the steering wheel with one hand and cross the other hand over it… This is called 'hand over hand steering.'… Do not turn the steering wheel with one finger or the flat palm of your hand." TURN-GEN-21 cites 9.5 only for the gradual speed increase. No rule states the steering method or the prohibition on one-finger or flat-palm steering.

- Fix: Add TURN-GEN-28 (INSTRUCTION, MUST): "WHEN making a sharp turn, the DRIVER MUST use hand-over-hand steering and, after completing the turn, let the wheel slip or feed it through the hands back to the straight-ahead position." Evidence ["9.5"]. Add TURN-GEN-29 (INSTRUCTION, MUST NOT): "WHEN turning, the DRIVER MUST NOT turn the steering wheel with one finger or the flat palm of the hand." Evidence ["9.5"].

**Triage:** Rejected: re-raises a settled triage (a0 S1, a3 S3-001: steering technique is a human body technique, out of scope).

### S3-002. Both hands on the wheel during the turn is not covered

*missing rule* · major · high confidence · rules: no rule

29.46: "Use both hands to turn the steering wheel throughout the turn… An exception to this is if you have a disability that prevents you from using both hands." No rule states this.

- Fix: Add TURN-GEN-30 (INSTRUCTION, MUST): "WHEN making a left or right turn, the DRIVER MUST use both hands to turn the steering wheel throughout the turn, UNLESS the DRIVER has a disability that prevents using both hands." Evidence ["29.46"].

**Triage:** Rejected: settled at a0 S1 and a3 S3-002.

### S3-003. No gear shifting during the turn (manual transmission) is not covered

*missing rule* · major · high confidence · rules: no rule

29.48: "In a vehicle with manual transmission, do not shift gears during the turn. If you need to, you may shift gears immediately after the vehicle is moving but before it is well into the turn. You may also shift gears in an intersection wider than four lanes if not doing so would slow down other traffic." No rule states the prohibition or its two exceptions.

- Fix: Add TURN-GEN-31 (INSTRUCTION, MUST NOT): actor "DRIVER of a manual-transmission vehicle", when "making a turn", action "shift gears during the turn", unless "the vehicle has just started moving and is not yet well into the turn OR the intersection is wider than four lanes and not shifting would slow down other traffic". Evidence ["29.48"].

**Triage:** Rejected: settled at a0 S1 and a3 S3-003.

### S3-004. Advice on turn speed is left in notes and not made into rules

*missing rule* · minor · medium confidence · rules: TURN-GEN-21, TURN-GEN-06

Two pieces of advice appear only in notes. 14.48: "It's essential that the vehicle's speed be maintained at a safe level and that turns be made gently" on a slippery road. 9.4: "the sharper the turn, the slower you should go." Neither is a rule of its own.

- Fix: Add two ADVICE rules. First: "WHEN on a slippery road, the DRIVER SHOULD make turns gently." Evidence ["14.48"]. Second: "WHEN about to make a sharper turn, the DRIVER SHOULD go slower." Evidence ["9.4"].

**Triage:** Rejected: settled at a0 M5 and M8.5, and a3 S3-005 (reviewer chose notes only).

### S3-005. Eye contact when right-of-way is in doubt during a turn is missing

*missing rule* · minor · medium confidence · rules: no rule

29.44: "If there is any doubt about the right-of-way, try to make eye contact with nearby drivers or pedestrians." No rule states this.

- Fix: Add an ADVICE rule: "WHEN about to turn at an intersection AND there is doubt about the RIGHT-OF-WAY, the DRIVER SHOULD try to make eye contact with nearby drivers or PEDESTRIANS." Evidence ["29.44"].

**Triage:** Rejected: settled at a0 S2 (eye contact removed: a driving model cannot make eye contact).

### S3-006. Turning exception to the blocked-intersection rule is not captured

*missing rule* · minor · low confidence · rules: no rule

7.8: "When you approach an intersection on a main road, and the intersection is blocked with traffic, stop before entering the intersection… This does not apply if you are turning left or right." The turning exception is not reflected in any rule. This is at the boundary of the topic.

- Fix: Add a rule with a note: "WHEN approaching an intersection on a main road AND the intersection is blocked with traffic, the DRIVER MUST stop before entering the intersection and wait until traffic ahead moves on, UNLESS the DRIVER is turning left or right." Evidence ["7.8"].

**Triage:** Rejected: settled at a0 M8.8 and a3 S3-004.

## Conflicts

### S3-007. Right turn must end in the right-hand lane versus the corresponding lane

*contradiction* · minor · medium confidence · rules: TURN-RT-07, TURN-GEN-22, TURN-SIGN-04

TURN-RT-07 says "turn into the right-hand lane of the road being entered". TURN-GEN-22 says turn into "the lane… that corresponds to the lane turned from". Where lane signs (18.34) allow a right turn from a second lane, a DRIVER in that lane cannot follow both rules.

- Fix: Add to TURN-RT-07's unless: "OR the DRIVER is turning from a lane other than the right-hand lane as permitted by lane-use signs or markings, in which case TURN-GEN-22 applies."

**Triage:** Fixed, without a new rule: RT-07's exception becomes "that lane is blocked by parked vehicles or cannot be used for other reasons OR signs or pavement markings indicate otherwise", matching RT-01's exception (9.9); its note adds "Where signs or markings allow a right turn from another lane, the DRIVER ends in the corresponding lane (TURN-GEN-22)." Add `9.9` to its evidence.

### S3-008. Lane-preparation rules lack the sign and marking exception

*inconsistent exceptions* · minor · medium confidence · rules: TURN-RT-02, TURN-LT-02, TURN-SIGN-04

TURN-RT-01 and TURN-LT-01 carry "UNLESS signs or pavement markings indicate otherwise" (9.9, 9.14). TURN-RT-02 and TURN-LT-02 require moving into the far right or far left lane with no exception. This clashes with TURN-SIGN-04 where lane signs designate other turning lanes.

- Fix: Add unless "signs or pavement markings indicate otherwise" to TURN-RT-02 and TURN-LT-02, and cite 9.9 and 9.14 respectively.

**Triage:** Fixed as proposed: RT-02 and LT-02 get "UNLESS signs or pavement markings indicate otherwise", citing `9.9` and `9.14`, as RT-01 and LT-01 already do.

### S3-009. Two-way left-turn lane prohibitions overlap

*duplicate* · minor · medium confidence · rules: TURN-LTL-05, TURN-LTL-06

TURN-LTL-05 ("MUST NOT use that lane for passing") is wholly contained in TURN-LTL-06 ("MUST NOT use that lane for anything other than left turns"). Both apply to the same lane.

- Fix: Merge them into TURN-LTL-06 with evidence ["9.36","18.37","18.37-c"], and note that 9.36 names passing explicitly. Alternatively, cross-reference the two rules in their notes.

**Triage:** Fixed by merging, following the reviewer's principles (fewer rules; one concept stated in two places is one rule). LTL-05 is removed and folded into LTL-06 (renumbered LTL-05): "WHEN on a road with a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT use that lane for anything other than left turns." REQUIREMENT; evidence `9.36`, `18.37`, `18.37-c`; note "9.36 names passing explicitly ('These left-turn lanes are not to be used for passing'); the 18.37 sign, above the road or on the ground, shows two opposing curved left arrows." No rule's note names either id.

## Other

### S3-010. "The proper lane" is listed as vague though the handbook specifies it

*vague term misclassified* · minor · medium confidence · rules: TURN-SIG-03

The vague-term explanation says it "does not say which lane is proper for each movement". But 9.3 states: "the far right lane for a right turn or the far left lane in your direction for a left turn".

- Fix: Remove the vague term. Add a note referencing TURN-RT-02, TURN-LT-02 and 9.3, or replace "from the proper lane" with the explicit lanes.

**Triage:** Fixed, reopening a2 S2-097 on new evidence: 9.3 does say which lane is proper for a turn. Remove the vague term; the note says "The proper lane for a turn is given in 9.3: the far right lane for a right turn (TURN-RT-02), the far left lane in the DRIVER's direction for a left turn (TURN-LT-02)."

### S3-011. DRIVER defined as motor-vehicle driver while the handbook treats cyclists as drivers

*inconsistent terms* · minor · low confidence · rules: TURN-RT-05, TURN-LT-07

DRIVER is self-defined as "A person driving a motor vehicle". The handbook says 6.10: "Drivers, including cyclists…" and 2.71 says bicycles are vehicles with similar responsibilities. Turning rules such as yielding to pedestrians would then exclude cyclists. The definition is narrower than the handbook's usage.

- Fix: Redefine DRIVER as "A person operating a vehicle on the road, including a cyclist where the handbook so states" with evidence ["6.10","2.71"]. Alternatively, add a note on which rules also apply to CYCLISTS.

**Triage:** Rejected: settled at a0 M1 (DRIVER follows the overtaking and parking gold sets). Cyclist rules use CYCLIST.

