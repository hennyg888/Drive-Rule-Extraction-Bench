# Atomic check (stage 2): gold_set/tx/parking/b1_format.json

Judge: anthropic/claude-opus-5-5 · run folder: `runs\20261128-184740-check-atomic-parking-b2` (requests, responses, findings.jsonl, triage.csv) · 33 rules checked, 0 failed calls · $0.8767

Skipped 28 rules already checked: identical to a rule in `gold_set/tx/parking/a1_format.json` (ignoring id and number), with the same vocabulary entries. PARK-GEN-01, PARK-GEN-04, PARK-NPSS-09, PARK-NPSS-10, PARK-NP-01, PARK-NP-02, PARK-NP-03, PARK-NP-04, PARK-HWY-05, PARK-DIS-05, PARK-PAR-01, PARK-PAR-03, PARK-PAR-04, PARK-PAR-07, PARK-HILL-01, PARK-HILL-02, PARK-HILL-03, PARK-HILL-04, PARK-LEAVE-02, PARK-LEAVE-03, PARK-ENF-01, PARK-ENF-02, PARK-BRK-01, PARK-BRK-03, PARK-BRK-04, PARK-CO-01, PARK-CO-02, PARK-CO-03

**46 findings** (9 major, 37 minor) in 25 rules.

**Proposed triage:** each finding has a **Proposed triage** line at its end. The decisions follow the a0–a3 triages and `allow_list.md`. Where the same kind of finding came up in the finished Texas overtaking and turning gold sets, their rulings are followed. The triage was accepted as proposed, including the one judgement call (S2-038). All proposed fixes have been applied to `b2_atomic.json`, which started as an exact copy of `b1_format.json`: 3 rules changed (GEN-02, BIKE-01, BIKE-02), no statement changed, and the vocabulary is unchanged. Stage 1 on `b2_atomic.json` passes all 8 checks with no format errors (61 rules, 9 vocab terms).
- 3 findings are proposed for a fix: S2-002 (GEN-02's evidence), S2-044 (BIKE-01's vague term) and S2-045 (BIKE-02's evidence). All three are local. No statement changes, no rule is added or removed, and the vocabulary is unchanged.
- 43 are proposed as not an error or rejected. All but 3 (S2-013, S2-032, S2-042) re-raise an a0–a3 decision without new evidence.
- Of the 9 major findings, 1 is proposed for a fix: S2-045. BIKE-02's exception comes from 8.12, which it does not cite.
- The other 8 major findings are proposed for rejection:
  - S2-005, S2-007, S2-011, S2-014 and S2-017 re-raise the NPSS ruling on the heading's "Do Not", which the user kept at a2.
  - S2-027 and S2-029 re-raise S2-044 (a2): HWY-02 to HWY-04 say "parked", as 8.25's lead-in does.
  - S2-038 re-raises S3-008 (a3): PAR-08 keeps 16.109's "from the curb". This is the one judgement call. The alternative is a separate INSTRUCTION rule for 8.49's limit from the curb or edge of the road.
- If the triage is accepted, b2 fixes 1 major error, and the fixes are local (§A4).

## PARK-GEN-02: Unattended vehicle: set the brake

> WHEN leaving the vehicle unattended, the DRIVER MUST NOT permit the vehicle to STAND without setting the brake.

### S2-001. Illegality of an idling car is extended to every unattended vehicle

*strength* · minor · medium confidence

The rule is labelled REQUIREMENT ("Stated as illegal") and applies to any unattended vehicle. The illegal wording, however, covers only an idling car. 8.42: "It is illegal for any driver to permit their car to stand idling unattended without … setting the brake". For an unattended car that is not idling, the only support is the plain command in 8.1: "When you leave your vehicle, turn the motor off, set the parking brake and remove the key." That is an INSTRUCTION. The MUST NOT modal is still allowed, but a checker would read the rule as saying the handbook makes it illegal to leave any vehicle without the brake set. The note admits this is a reading ("the brake duty is read as applying whether or not the engine is running") but still calls the whole rule illegal.

- Fix: Keep the merged rule, but change the note to: "8.42 makes it illegal to permit a car to stand idling unattended without setting the brake. 8.1 gives the same duty, as a plain command (INSTRUCTION), for any vehicle the driver leaves ('set the parking brake'). The stronger REQUIREMENT wording is recorded; strictly, it is stated only for an idling car. The remote-starter exception in 8.43 does not cover the brake." Alternatively, split the rule in two: (a) REQUIREMENT: "WHEN leaving the vehicle unattended AND the engine is running, the DRIVER MUST NOT permit the vehicle to STAND without setting the brake." citing 8.42; (b) INSTRUCTION: "WHEN leaving the vehicle, the DRIVER MUST set the parking brake." citing 8.1.
- **Proposed triage: rejected, no change.** Same as S2-001 (a2), which re-raised a0 M3. 8.42 lists what a driver must do before leaving a car standing idling unattended, starting with turning off the engine, so "idling" is the car's state as the driver leaves it. GEN-02's note gives this reading.

### S2-002. 8.43 cited although it adds nothing to the brake duty

*citation* · minor · low confidence

8.43 sets out an exception only to "the requirements regarding turning off the engine, locking the ignition, and removing the key". It says nothing about the brake, and the note confirms the exception does not apply to it. The instructions say to cite only materials directly relevant to the rule, so 8.43 does not support this rule. It belongs to PARK-GEN-03, the engine, ignition and key rule.

- Fix: Change evidence to ["8.1", "8.42"]. Keep the remark in the note that the remote-starter exception in 8.43 does not cover the brake.
- **Proposed triage: fix.** As in S2-059 (a2), a block is not cited on a rule when another rule states it: 8.43's exception is PARK-GEN-03's UNLESS clause. Evidence becomes ["8.1", "8.42"]. The note keeps its remark that 8.43 does not cover the brake, since something mentioned only in a note needs no citation. Low confidence.

## PARK-GEN-03: Unattended vehicle: engine off, ignition locked, key removed

> WHEN leaving the vehicle unattended, the DRIVER MUST NOT permit the vehicle to STAND idling without turning off the engine, locking the ignition and removing the key from the ignition, UNLESS the engine was started with a remote starter or other similar device that remotely starts the engine without the key in the ignition.

### S2-003. 8.1 is a broader instruction without the remote-start exception

*citation* · minor · medium confidence

The rule cites 8.1 as support for the same rule. 8.1 says: "When you leave your vehicle, turn the motor off, set the parking brake and remove the key." That is a plain command that applies whenever the driver leaves the vehicle, idling or not, and it has no remote-starter exception. This rule covers only the vehicle being left to "STAND idling", and its UNLESS clause, taken from 8.43, exempts remote-started engines. The note calls 8.42 the stronger wording of the same rule, but the two passages differ in scope and in exceptions. Citing 8.1 here suggests the handbook's general instruction also carries the remote-start exception, which it does not.

- Fix: Remove 8.1 from evidence and capture it as its own INSTRUCTION rule: "WHEN leaving the vehicle, the DRIVER MUST turn the motor off, set the parking brake and remove the key." Change the note to: "8.1 gives a broader plain command without the remote-start exception; it is recorded separately."
- **Proposed triage: rejected, no change.** This re-raises a0 M3, which removed the 8.1 rule (GEN-01) as the same duty at a lower strength and cited 8.1 on the requirements. GEN-03's note says what 8.1 says, as a plain command, and that the requirement of 8.42 is recorded (S2-005, a2).

### S2-004. "unattended" not listed as vague

*vague terms* · minor · low confidence

The handbook (8.42: "stand idling unattended") does not say what counts as unattended. It could mean the driver is out of the vehicle, out of sight, or some distance away. The rule uses "leaving the vehicle unattended" but lists only "similar device" in vague_terms.

- Fix: Add to vague_terms: {"term": "unattended", "explanation": "does not say how far away or for how long the driver must be for the vehicle to count as unattended"}.
- **Proposed triage: rejected, no change.** Same as S2-006 (a2): whether anyone is with the vehicle is a fact, not a judgement left to the driver.

## PARK-NPSS-01: No double parking

> WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.

### S2-005. Force rests on an uncited heading; the cited text is 'should not'

*strength* · major · medium confidence

The rule uses force INSTRUCTION with MUST NOT. The only cited wording of the prohibition is 8.3: "you should not park, stop, or allow a vehicle to stand idling", which is ADVICE wording. The note justifies the stronger force by the section heading 'Do Not Park, Stop, or Stand a Vehicle'. That heading is not among the cited blocks, so the rule's strength is not supported by its citations. A heading is also a weak basis for overriding the explicit 'should not' of the operative sentence.

- Fix: Either set force to ADVICE and modal to SHOULD NOT, giving the statement "WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER SHOULD NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like." Or, to keep INSTRUCTION, add the heading block's id to evidence and keep the note explaining that the heading's stronger wording was recorded.
- **Proposed triage: rejected, no change.** This re-raises the a0 ruling, which the user kept after S2-007, S2-012 and S2-021 (a2, all major) raised it. The heading "Do Not Park, Stop, or Stand a Vehicle" words the list as a plain command, the stronger wording is recorded (task.md), and the note says so. Headings are not cited (a0 C1).

### S2-006. Exception extended to STOP beyond what 8.12 says

*faithfulness* · minor · low confidence

8.12 says only that "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." It does not exempt such a halt from the prohibition on stopping. The vocabulary defines STOP as a halt "even momentarily", so a stop to obey a signal is a STOP. The rule's UNLESS clause nonetheless lifts the ban on STOP as well. The note discloses this reading, but it is an inference the cited block does not state. The clause is also redundant for PARK and STAND, whose vocabulary definitions already exclude such stops.

- Fix: Keep the note's disclosure, and reword it to make the inference explicit: "8.12 states only that such a stop is not parking or standing; applying the exception to STOP is an inference, made because otherwise halting in traffic beside parked vehicles would be forbidden." Alternatively, limit the exception to what 8.12 says and note that the STOP case is not addressed.
- **Proposed triage: not an error, no change.** Same as S2-009 (a2): the note already says that 8.12 names parking and standing, and that the exception is read as covering a stop (a0 G1).

## PARK-NPSS-02: Not on a sidewalk or crosswalk

> WHEN on a sidewalk or CROSSWALK, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.

### S2-007. Force rests on an uncited heading, while the cited intro says "should not"

*strength* · major · medium confidence

The only cited wording of strength is 8.3: "In the following situations, you should not park, stop, or allow a vehicle to stand idling:". That is ADVICE wording, which calls for SHOULD NOT. The rule instead records INSTRUCTION / MUST NOT. The note justifies this by the section heading 'Do Not Park, Stop, or Stand a Vehicle', but that heading is not in `evidence`, so the stronger force has no cited support. It is also doubtful that a section title counts as a second passage stating the same rule, which is what the 'record the stronger wording' clause covers.

- Fix: Preferred: set force "ADVICE" and modal "SHOULD NOT". The statement becomes: "WHEN on a sidewalk or CROSSWALK, the DRIVER SHOULD NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like." Revise the note to say the heading reads 'Do Not…' but the list itself is introduced with 'should not'. Alternatively, if the heading is to decide the force, add the heading block's id to `evidence` and keep the note explaining the choice.
- **Proposed triage: rejected, no change.** Same as S2-005.

### S2-008. Exception extended to STOP beyond what 8.12 says

*faithfulness* · minor · low confidence

8.12 says only that "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." It does not exempt stopping. The rule's UNLESS clause applies to all three actions, including STOP, which the vocabulary defines as a halt "even momentarily". The note admits this is the extractor's own reading. For PARK and STAND the clause is redundant, because both vocabulary definitions already exclude such stops. So the exception's only real effect is the unsupported extension to STOP. That is a sensible reading, but it goes beyond the cited text.

- Fix: Keep the UNLESS clause, but rewrite the note to state clearly: "8.12 exempts temporary stops to obey signs or signals only from parking and standing; applying the exception to STOP is an inference not stated in the handbook." Alternatively, drop the UNLESS clause and rely on the PARK and STAND definitions.
- **Proposed triage: not an error, no change.** Same as S2-006.

## PARK-NPSS-03: Not within an intersection

> WHEN within an intersection, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.

### S2-009. Heading used for the stronger wording is not cited

*citation* · minor · medium confidence

The rule takes INSTRUCTION / MUST NOT from the section heading "Do Not Park, Stop, or Stand a Vehicle". The note says so. However, the evidence lists only 8.3, 8.6 and 8.12. The only cited text that states the rule's strength is 8.3: "…you should not park, stop, or allow a vehicle to stand idling", which is ADVICE wording. Without the heading block among the citations, nothing cited supports the chosen force.

- Fix: Add the id of the section heading block "Do Not Park, Stop, or Stand a Vehicle" (page 8) to `evidence`. If the heading is not accepted as a statement of the rule, set force to ADVICE and modal to SHOULD NOT, and change the statement to: "WHEN within an intersection, the DRIVER SHOULD NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like."
- **Proposed triage: rejected, no change.** Same as S2-015 (a2): headings are not cited (a0 C1), and the force rests on the heading (S2-005).

### S2-010. "temporarily" is not listed as a vague term

*vague terms* · minor · medium confidence

The exception reads "stopping temporarily to obey signs, signals or the like". The source, 8.12, says "Temporarily stopping…" but gives no limit on how long such a stop may last. A driving model cannot tell how long a halt inside an intersection still counts as exempt. Only "or the like" is listed in vague_terms.

- Fix: Add to vague_terms: {"term": "temporarily", "explanation": "no maximum duration given"}.
- **Proposed triage: rejected, no change.** Same as S2-014 (a2): how long the stop lasts is set by the sign, signal or the like, not left to the driver. "or the like" is listed (a0 G1).

## PARK-NPSS-04: Not at a safety zone

> WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.

### S2-011. Strength rests on an uncited section heading over the body's "should not"

*strength* · major · low confidence

The only cited text giving the strength is 8.3: "In the following situations, you should not park, stop, or allow a vehicle to stand idling:". That is ADVICE wording (SHOULD NOT). The rule instead uses force INSTRUCTION and MUST NOT, based on the section heading "Do Not Park, Stop, or Stand a Vehicle". The heading is not among the cited evidence. It is also a title rather than a passage stating the rule, so treating it as a second, stronger wording of the same rule is doubtful. As cited, the evidence supports only SHOULD NOT.

- Fix: Either set force "ADVICE" and modal "SHOULD NOT" (statement: "..., the DRIVER SHOULD NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS ..."), or cite the heading block id alongside 8.3 so the stronger wording is backed by evidence, keeping the note.
- **Proposed triage: rejected, no change.** Same as S2-005.

### S2-012. Exception extended to STOP, which 8.12 does not cover

*faithfulness* · minor · medium confidence

8.12 says only: "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." It does not exempt stopping. The rule's UNLESS clause applies the exemption to all three actions, including STOP, which the vocabulary defines as a halt "even momentarily". The vocabulary definitions of PARK and STAND already exclude temporary stops, so for those two actions the UNLESS is redundant. Its only effect is to exempt STOP, and the cited text does not say that. The note admits this is a reading, but the statement presents it as the handbook's rule.

- Fix: Keep the exception but make the note explicit: "8.12 exempts temporary stops to obey signs or signals only from parking and standing; extending it to STOP is an inference, made because a ban on stopping for a signal beside a safety zone would be unworkable." Alternatively, drop the UNLESS clause and rely on the PARK and STAND definitions, noting that the cited blocks give no stated exception for STOP.
- **Proposed triage: not an error, no change.** Same as S2-006.

### S2-013. Condition has no subject

*clarity* · minor · low confidence

The condition "between a safety zone and the adjacent curb OR within 30 feet of a place on the curb…" does not say what must be in that position. A driving model cannot tell whether it refers to the vehicle or to something else.

- Fix: when: "the vehicle is between a safety zone and the adjacent curb OR the vehicle is within 30 feet of a place on the curb immediately opposite the end of a safety zone", and update the statement to match.
- **Proposed triage: not an error, no change.** The condition keeps 8.7's words. Like the other conditions of the list ("on a sidewalk or CROSSWALK", "within an intersection"), it gives the vehicle's place, and the action names the vehicle. Low confidence.

## PARK-NPSS-05: Not alongside an excavation or obstruction

> WHEN alongside or opposite any street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.

### S2-014. Advice wording turned into an INSTRUCTION using the section heading

*strength* · major · medium confidence

The only rule text states the rule as advice: 8.3: "In the following situations, you should not park, stop, or allow a vehicle to stand idling:". The list item 8.8 adds no stronger wording. The rule's "MUST NOT" rests only on the section heading "Do Not Park, Stop, or Stand a Vehicle". A heading is not a second passage stating the rule, so the 'record the stronger wording' clause does not apply. The handbook's own strength for this rule is ADVICE.

- Fix: Set force to "ADVICE" and modal to "SHOULD NOT". Statement: "WHEN alongside or opposite any street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER SHOULD NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like." Note: "The list is introduced with 'you should not' (8.3); the section heading reads 'Do Not Park, Stop, or Stand a Vehicle'."
- **Proposed triage: rejected, no change.** Same as S2-005.

### S2-015. Exception extended to STOP beyond what 8.12 says

*faithfulness* · minor · medium confidence

8.12 says: "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." It excludes such stops only from parking and standing. The rule's UNLESS clause also exempts STOP, which is defined as "To bring the vehicle to a halt, even momentarily." That exemption for STOP is an inference, not the handbook's wording. The exception is also redundant for PARK and STAND, because their vocabulary definitions already exclude these stops. The note admits the reading but does not resolve the mismatch.

- Fix: Keep the exception and make the note state plainly: "8.12 excludes temporary stops to obey signs or signals only from parking and standing; applying it to STOP is an inference, needed because STOP covers even momentary halts." Alternatively, narrow STOP's definition so it excludes stops to obey signs and signals.
- **Proposed triage: not an error, no change.** Same as S2-006.

### S2-016. Defined terms written in lowercase in the condition

*vocabulary* · minor · medium confidence

The when clause says "stopping, standing or parking there would obstruct traffic" in lowercase. The action uses the defined terms PARK, STOP and STAND for the same acts. This is inconsistent and leaves unclear whether the condition uses the defined meanings.

- Fix: when: "alongside or opposite any street excavation or obstruction AND to STOP, STAND or PARK there would obstruct traffic". Update the statement to match.
- **Proposed triage: rejected, no change.** Same as S2-019 (a2), following the a1 ruling: other forms of the verbs stay lowercase, and the condition keeps 8.8's words.

## PARK-NPSS-06: Not on a bridge, elevated structure or in a tunnel

> WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER MUST NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.

### S2-017. The handbook's 'should not' is raised to MUST NOT on the strength of a section heading

*strength* · major · medium confidence

The only passage that words this rule is the list's lead-in, 8.3: "In the following situations, you should not park, stop, or allow a vehicle to stand idling:", followed by 8.9: "On a bridge or other elevated structure on a highway or within a highway tunnel". "Should not" is ADVICE wording, which allows only SHOULD / SHOULD NOT. The rule instead records force INSTRUCTION with modal MUST NOT. Its justification is the section heading 'Do Not Park, Stop, or Stand a Vehicle'. A heading is a title over the list, not a second passage stating the rule. The 'record the stronger wording' clause covers two passages that word the same rule differently, and the cited blocks contain no such second passage. The rule therefore turns advice into an obligation, which the instructions forbid: 'Do not turn advice into an obligation'.

- Fix: Set force to "ADVICE" and modal to "SHOULD NOT". The statement becomes: "WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER SHOULD NOT PARK, STOP or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like." Change the note to say: "8.3 introduces the list with 'you should not'; the section heading reads 'Do Not Park, Stop, or Stand a Vehicle', but the rule's own wording is advisory. The exception is from 8.12, which says such a stop is not parking or standing; it is read as covering a stop as well."
- **Proposed triage: rejected, no change.** Same as S2-005.

## PARK-NPSS-08: Sign prohibits stopping

> WHEN at any place where an official sign prohibits stopping, the DRIVER MUST NOT STOP, PARK or allow the vehicle to STAND idling, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.

### S2-018. PARK and STAND are given the same unsupported definition

*vocabulary* · minor · medium confidence

The rule forbids the driver to "STOP, PARK or allow the vehicle to STAND idling", so it relies on PARK and STAND meaning different things. Their vocabulary entries are nearly identical: PARK is "To leave a vehicle halted, occupied or not…" and STAND is "To keep a vehicle halted, occupied or not…". Neither says how parking differs from standing. Both cite 8.12, but that block only says what is excluded: 8.12: "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." The core meanings, including "occupied or not", are not supported by the cited block.

- Fix: Keep only the exclusion as handbook-sourced and mark the rest as self-defined. For example: PARK: "To leave a vehicle halted for longer than needed to load or unload (self-defined); temporarily stopping to obey signs or signals is not parking (8.12)." STAND: "To keep a halted vehicle in place, typically occupied (self-defined); temporarily stopping to obey signs or signals is not standing (8.12)." Alternatively, cite the handbook block that actually defines these terms, if there is one.
- **Proposed triage: rejected, no change.** This re-raises a0 M2, S2-039 and S2-041 (a2). 8.12 is the one block that says what parking and standing are, by saying what they leave out, and "occupied or not" is the handbook's own wording (8.14, 8.22). The handbook does not say how parking differs from standing, so no difference is invented.

### S2-019. "temporarily" in the exception is not listed as vague

*vague terms* · minor · low confidence

The exception reads "UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like". The handbook gives no duration for "temporarily" (8.12), so it leaves the length of an allowed stop open. Only "or the like" is listed in vague_terms.

- Fix: Add to vague_terms: {"term": "temporarily", "explanation": "no duration given"}.
- **Proposed triage: rejected, no change.** Same as S2-010.

## PARK-NPS-02: 15 feet from a fire hydrant

> WHEN within 15 feet of a fire hydrant, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.

### S2-020. PARK and STAND are defined identically, with evidence that supports only the exclusion

*vocabulary* · minor · low confidence

The rule uses both PARK and STAND as alternatives ("PARK the vehicle or allow it to STAND idling"). Their vocabulary definitions are practically the same: PARK is "To leave a vehicle halted, occupied or not…" and STAND is "To keep a vehicle halted, occupied or not…". So the vocabulary gives the two terms no distinct meaning. The only cited evidence, 8.12: "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing.", supports only the exclusion clause. It does not support the "leave/keep a vehicle halted, occupied or not" part of either definition. The rule's meaning does not change, but a reader cannot tell what STAND adds over PARK.

- Fix: Mark the definitions as partly self-defined and say how the terms differ, for example: STAND: "To keep a vehicle halted, occupied or not, without leaving it, other than temporarily stopping to obey signs, signals or the like"; PARK: "To leave a vehicle halted, occupied or not, for longer than needed to obey signs, signals or the like." Alternatively, add a note that the handbook does not distinguish the two terms beyond 8.12.
- **Proposed triage: rejected, no change.** Same as S2-018.

## PARK-NPS-04: 30 feet before a roadside signal or sign

> WHEN within 30 feet upon the approach to any flashing signal, STOP sign, yield sign or other traffic control signal located at the side of a road, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not.

### S2-021. "STOP sign" uses the defined verb STOP for a sign

*vocabulary* · minor · high confidence

The vocabulary defines STOP as "To bring the vehicle to a halt, even momentarily." That is an action. The rule writes "STOP sign" in capitals, which reads as that defined term, but here it names a traffic sign. The handbook writes the phrase in lowercase, 8.18: "…any flashing signal, stop sign, yield sign…". The rule also leaves "yield sign" in lowercase, so the capitals are inconsistent and could mislead a reader about which term is meant.

- Fix: Write "stop sign" in lowercase. when: "within 30 feet upon the approach to any flashing signal, stop sign, yield sign or other traffic control signal located at the side of a road"; update the statement to match.
- **Proposed triage: rejected, no change.** Same as S2-033 (a2) and S3-007 (a3), following the a1 ruling. The sign is named for the act that STOP defines, as in the Texas turning gold set's "no-U-TURN sign".

## PARK-NPS-06: Sign prohibits parking or standing

> WHEN at any place where an official sign prohibits parking or standing, the DRIVER MUST NOT PARK or STAND the vehicle, whether occupied or not.

### S2-022. PARK and STAND are defined identically and not supported by 8.12

*vocabulary* · minor · medium confidence

The rule depends on PARK and STAND, but the vocabulary defines them almost word for word the same: PARK is "To leave a vehicle halted, occupied or not…" and STAND is "To keep a vehicle halted, occupied or not…". As defined, "PARK or STAND" cannot be told apart. The only evidence cited for either term is 8.12: "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." That block gives only an exclusion. It does not say what parking or standing is, and it does not include the "occupied or not" wording, which comes from 8.14. The rule also repeats "whether occupied or not" in its action, which is redundant given these definitions.

- Fix: Make the definitions distinct, or say in the note that the handbook does not separate them, for example STAND: "To keep a vehicle halted, with or without its engine idling, other than temporarily stopping to obey signs, signals or the like." Cite 8.12 only for the exclusion. Drop "whether occupied or not" from either the definitions or the action so it is not stated twice.
- **Proposed triage: rejected, no change.** Same as S2-018. "whether occupied or not" is 8.14's wording, and repeating a definition's words is harmless (S2-031, a2).

### S2-023. Handbook's 'stand idling' generalised to any standing

*faithfulness* · minor · low confidence

8.14 says "do not park or allow a vehicle to stand idling". The rule's action "PARK or STAND the vehicle" drops "idling" and the "allow" wording. The note explains that the sign bans standing generally, so the change is a reasoned one. It is still an interpretation rather than the handbook's own wording, and the note could state that more plainly.

- Fix: Keep the action, but reword the note: "8.14 says 'do not park or allow a vehicle to stand idling'; because the condition is a sign prohibiting parking or standing, the prohibition is recorded for any standing, not only idling."
- **Proposed triage: not an error, no change.** The note already says this (S2-037, a2): "8.14 says 'allow a vehicle to stand idling'; the sign prohibits standing, and the sign's ban is recorded."

### S2-024. Lowercase 'parking or standing' beside the defined PARK/STAND

*vocabulary* · minor · low confidence

The condition reads "an official sign prohibits parking or standing" in lowercase, while the action uses the defined terms PARK and STAND. The lowercase phrase looks like the vocabulary terms but is not marked as them. A reader may wonder whether the sign's "standing" means the same as STAND.

- Fix: when: "at any place where an official sign prohibits PARKING or STANDING", or add a note that the condition quotes the handbook's sign wording, which has the meaning of PARK/STAND.
- **Proposed triage: rejected, no change.** Same as S2-038 (a2): the condition keeps 8.20's words, and other forms of the verbs stay lowercase (a1).

## PARK-HWY-01: Park off the road outside business or residential districts

> WHEN on a HIGHWAY outside a business or residential district AND it is possible to PARK off the road, the DRIVER MUST NOT PARK or leave the vehicle to STAND idling on the paved part of the HIGHWAY.

### S2-025. PARK and STAND are defined identically, so 'PARK or … STAND' has no distinct meaning

*vocabulary* · minor · medium confidence

The rule prohibits two acts: "PARK or leave the vehicle to STAND idling". In the vocabulary, PARK is defined as "To leave a vehicle halted, occupied or not, other than temporarily stopping…" and STAND as "To keep a vehicle halted, occupied or not, other than temporarily stopping…". These definitions are effectively the same, so the vocabulary gives no way to tell the two acts apart. The cited evidence 8.12 also does not support either definition. It says only: "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." That defines what is excluded from both terms, not what each term means. Because the terms are not anchored to handbook definitions, the rule's scope rests on self-made, overlapping definitions.

- Fix: If the handbook's glossary defines 'park' and 'stand', cite those glossary blocks and copy their distinct definitions. Otherwise, mark both definitions as self-defined, keep 8.12 only as a note on the exclusion, and separate the terms. For example: PARK – 'To leave a vehicle halted, occupied or not, other than temporarily to obey signs, signals or the like, or to load or unload'. STAND – 'To keep a vehicle halted, occupied or not, other than temporarily to obey signs, signals or the like, or to take on or let off passengers'.
- **Proposed triage: rejected, no change.** Same as S2-018.

### S2-026. 'business or residential district' is a key condition left undefined and not flagged as vague

*vague_terms* · minor · low confidence

Whether the rule applies at all depends on "outside a business or residential district". The phrase is not a vocabulary term and is not listed in vague_terms. Block 8.25 uses it without defining it: "…any highway outside of a business or residential district…". A driving model cannot tell where such a district ends.

- Fix: Add a vague_terms entry: {"term": "business or residential district", "explanation": "boundaries of the district not defined"}. Alternatively, if the handbook defines it elsewhere, add a vocabulary entry citing that definition and write the term in CAPITALS.
- **Proposed triage: rejected, no change.** Same as S2-047 (a2): whether a place is in a business or residential district is a fact about the place. Low confidence.

## PARK-HWY-02: On the pavement: leave room to pass

> WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road, the DRIVER MUST leave plenty of room for others to pass.

### S2-027. Standing idling on the pavement is left out of the condition

*incompleteness* · major · medium confidence

The rule only applies "WHEN the vehicle is parked on the paved part of a HIGHWAY…". The cited lead-in covers more than parking. 8.25 reads: "Never park or leave a vehicle to stand idling on the paved part of any highway outside of a business or residential district when you can park off the road. If you cannot park off the road:". The list item 8.26, "Leave plenty of room for others to pass", therefore also applies when a vehicle is left standing idling there. As written, the rule would not tell the model to leave room when it stops with the engine running on the paved part of a rural highway.

- Fix: when: "the vehicle is parked or left standing idling on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road"; statement: "WHEN the vehicle is parked or left standing idling on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road, the DRIVER MUST leave plenty of room for others to pass."
- **Proposed triage: rejected, no change.** This re-raises S2-044 (a2, major) with no new evidence. The list's lead-in is "If you cannot park off the road:" (8.25), which names parking only, and the rule keeps its word.

### S2-028. "business or residential district" is a key condition but is neither defined nor flagged

*vocabulary* · minor · low confidence

Whether the rule applies depends on being "outside a business or residential district". The phrase is not in the vocabulary, and nothing in the cited blocks (8.25, 8.26) defines it, so a driving model cannot tell from this rule where the district boundary lies. The extractor's instructions require such a key term either to be a defined vocabulary term or, if the handbook leaves it open, to be listed in vague_terms.

- Fix: If the handbook defines "business district" and "residential district" elsewhere, add BUSINESS DISTRICT and RESIDENTIAL DISTRICT to the vocabulary with that evidence and write them in CAPITALS in the rule. Otherwise add to vague_terms: {"term": "business or residential district", "explanation": "extent of the district not defined in the cited text"}.
- **Proposed triage: rejected, no change.** Same as S2-026.

## PARK-HWY-03: On the pavement: visible for 200 feet

> WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road, the DRIVER MUST make sure the vehicle can be seen for at least 200 feet from each direction.

### S2-029. Standing idling is dropped from the condition

*scope* · major · medium confidence

The handbook's condition covers parking or standing. 8.25 says: "Never park or leave a vehicle to stand idling on the paved part of any highway outside of a business or residential district when you can park off the road. If you cannot park off the road:". The visibility requirement in 8.27 is one of the steps listed under that sentence, so it applies to a vehicle left standing idling as well as to a parked one. The rule's condition says only "the vehicle is parked on the paved part of a HIGHWAY". A driving model would therefore not apply the 200-foot visibility requirement when it stops and stands idling on the pavement.

- Fix: when: "the vehicle is parked or left standing idling on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road"; statement: "WHEN the vehicle is parked or left standing idling on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road, the DRIVER MUST make sure the vehicle can be seen for at least 200 feet from each direction."
- **Proposed triage: rejected, no change.** Same as S2-027.

## PARK-HWY-04: On the pavement at night: lights on

> WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road AND it is night, the DRIVER MUST use the parking lights or leave the headlights on dim.

### S2-030. Idling standing vehicles left out of the condition

*scope* · minor · medium confidence

Block 8.25 covers both parking and standing: "Never park or leave a vehicle to stand idling on the paved part of any highway outside of a business or residential district… If you cannot park off the road:". The lights rule in 8.28 ("If at night, use your parking lights or leave your headlights on dim") applies to both cases. The rule's condition says only "the vehicle is parked on the paved part of a HIGHWAY", so it leaves out a vehicle left standing idling on the pavement at night.

- Fix: Set when to: "the vehicle is parked or left standing idling on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road AND it is night", and update the statement to match.
- **Proposed triage: rejected, no change.** Same as S2-027.

## PARK-DIS-01: Disabled parking space

> WHEN at a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK, STOP or STAND the vehicle in the space, UNLESS the vehicle has a disabled license plate or a state-issued disabled parking windshield identification card.

### S2-031. Stated penalty is left out of the penalty field

*penalty* · minor · high confidence

The `penalty` field is "", but a cited block states a penalty for this rule. 8.31: "Illegally parking in a space reserved for individuals with disabilities is a misdemeanor punishable by a fine of $500 to $750 for the first offense… up to $1,250 for five or more offenses. Additional offenses also include community service." The instructions say to fill `penalty` whenever the handbook states one. Here it appears only in the note.

- Fix: Set "penalty": "Misdemeanor: $500–$750 fine for a first offense, rising to $1,250 for five or more offenses; community service for additional offenses." Remove the penalty sentence from the note.
- **Proposed triage: rejected, no change.** This re-raises a0 P1, S2-050 (a2) and S3-009 (a3). 8.31 states the fine for parking, but the rule also bans stopping and standing, so the penalty stays empty and the note gives the fine.

### S2-032. Wording of the card exception does not match either source

*faithfulness* · minor · medium confidence

The exception says "a state-issued disabled parking windshield identification card". 8.33 says "state issued removable windshield identification card". 6.122 says "windshield identification card". Neither block says "disabled parking" windshield card. The rule also drops 8.33's word "removable". The rule's phrase is a paraphrase that neither block uses.

- Fix: Change "unless" to "the vehicle has a disabled license plate or a state-issued removable windshield identification card" and update the statement to match.
- **Proposed triage: rejected, no change.** "disabled parking windshield identification card" is the handbook's name for the card (8.34, 8.37, 8.38). DIS-02 and DIS-03 use it too, so the three rules name the same card. The rule keeps 8.33's "state issued"; "removable" describes the card and does not change which card counts. Low confidence.

### S2-033. Stop/stand prohibition stated as statewide while the note says it is only municipal

*note/consistency* · minor · low confidence

The rule says the DRIVER MUST NOT "STOP or STAND" in the space everywhere. The note says "8.38 says that certain municipalities also prohibit stopping or standing in the space (PARK-DIS-02)". That reading makes stopping and standing a local matter, which conflicts with this rule unless 8.31 and 6.122 are taken as a general ban. The rule leaves this unresolved. The blocks shown (8.31, 6.122) do support a general ban on park, stand and stop. Even so, the note itself raises a two-way reading that the rule does not explain.

- Fix: Add to the note: "8.31 and 6.122 prohibit parking, stopping and standing generally; 8.33 (Texas law) states only the parking prohibition with the plate/card exception; 8.38 refers to municipal prohibitions on stopping or standing, so the scope of the stop/stand ban may vary."
- **Proposed triage: rejected, no change.** This re-raises a0 N2. DIS-01's note points to PARK-DIS-02, whose note says that 8.31 already makes stopping or standing in the space a violation and that the handbook does not say how the two fit together. DIS-01 keeps 8.31's ban, which the sign (6.122) also states.

## PARK-DIS-02: Municipal ban on stopping or standing in disabled spaces

> WHEN at a DISABLED PARKING SPACE in a municipality that prohibits stopping or standing there, the DRIVER MUST NOT STOP or STAND the vehicle in the space, UNLESS a disabled parking windshield identification card is visible OR the vehicle has a disabled license plate.

### S2-034. Unspecified municipalities not flagged as vague

*vague terms* · minor · medium confidence

The handbook does not say which municipalities impose this ban. 8.38 says only: "Certain municipalities also prohibit stopping or standing in a disabled parking space…". The rule turns this into the condition "in a municipality that prohibits stopping or standing there". A driving model cannot tell from the road scene when that condition holds, and the handbook gives no list or sign to identify those places. Yet `vague_terms` is empty, so the open point is not recorded.

- Fix: Add to vague_terms: {"term": "in a municipality that prohibits stopping or standing there", "explanation": "handbook says only 'certain municipalities'; which ones is not stated"}.
- **Proposed triage: rejected, no change.** This re-raises a0 VT2 and S2-051 (a2): which municipality the space is in is a fact about the place.

## PARK-PAR-05: Within 18 inches of the curb

> WHEN PARALLEL PARKING on a roadway that allows two-way traffic, the DRIVER MUST PARK with the vehicle's right-hand wheels within 18 inches of the right-hand curb or edge of the roadway.

### S2-035. Rule narrowed to PARALLEL PARKING though the block applies to parking on any two-way roadway

*condition* · minor · low confidence

The rule's condition is "PARALLEL PARKING on a roadway that allows two-way traffic". The cited block itself does not mention parallel parking: 8.48: "On a roadway that allows two-way traffic, the driver must park with the vehicle‛s right-hand wheels within 18 inches of the right-hand curb…". The parallel-parking scope comes only from the section heading "Parallel Parking". In practice the two readings largely coincide, since wheels within 18 inches of the curb means curbside parallel parking. Still, the rule reads as if the text states the restriction, and the note does not say the scope was inferred from the heading.

- Fix: Add to the note: "The block itself says only 'on a roadway that allows two-way traffic'; restriction to PARALLEL PARKING is inferred from the section heading 'Parallel Parking'."
- **Proposed triage: rejected, no change.** Same as S3-008 (a3): PAR-05's condition comes from the heading "Parallel Parking" above 8.48. The Texas overtaking gold set rules that what is taken from the heading above a cited block rests on that heading.

### S2-036. PARK definition's "occupied or not" is not supported by its cited block

*vocabulary* · minor · medium confidence

The vocabulary defines PARK as "To leave a vehicle halted, occupied or not, other than temporarily stopping to obey signs, signals or the like" and cites 8.12 as evidence. Block 8.12 says only: "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." Nothing in it supports "occupied or not" or "leave a vehicle halted". The definition as used in this rule is therefore only partly supported by its citation.

- Fix: Either cite the handbook block that defines parking, or reduce the definition to what 8.12 supports, e.g. "To stop a vehicle and leave it standing, other than temporarily stopping to obey signs, signals or the like." Also add a vocabulary note that the rest of the definition is the extractor's own.
- **Proposed triage: rejected, no change.** Same as S2-018.

## PARK-PAR-06: About six inches from the curb

> WHEN PARALLEL PARKING, the DRIVER SHOULD end up about six inches from the curb.

### S2-037. Approximate distance 'about six inches' is not listed as vague

*vague terms* · minor · low confidence

The action says "end up about six inches from the curb", but `vague_terms` is empty. The figure comes from the handbook (8.49: "You should be about six inches from the curb."), but "about" leaves the allowed deviation open. The model is not told how close to six inches it must be; the only hard limit it can use is the 18-inch maximum stated elsewhere.

- Fix: Add to vague_terms: {"term": "about six inches", "explanation": "approximate; tolerance around six inches not given"}.
- **Proposed triage: rejected, no change.** This re-raises a0 VT1 and S2-060 (a2). A measure the handbook gives, with its unit, is not vague (task.md).

## PARK-PAR-08: 6 to 18 inches from the curb

> WHEN PARALLEL PARKING, the DRIVER MUST PARK the vehicle 6 to 18 inches from the curb.

### S2-038. Rule drops "or edge of the road" from the 18-inch limit

*completeness* · major · medium confidence

The rule cites 8.49 for its 18-inch limit, but 8.49 says: "Do not park more than 18 inches from the curb or edge of the road." The rule's action, "PARK the vehicle 6 to 18 inches from the curb", mentions only the curb. A driving model parallel parking on a road with no curb would find no distance limit in this rule, although the cited block gives one. The note mentions the edge of the road, but the statement does not. The 6-inch minimum comes only from 16.109, which speaks of the curb, so the two sources cannot simply be merged.

- Fix: Change the action to "PARK the vehicle 6 to 18 inches from the curb, and in any case not more than 18 inches from the curb or edge of the road". Alternatively, keep this rule for the curb (citing 16.109) and add a separate INSTRUCTION rule citing 8.49: "WHEN PARALLEL PARKING, the DRIVER MUST NOT PARK the vehicle more than 18 inches from the curb or edge of the road."
- **Proposed triage: rejected, no change.** This re-raises S3-008 (a3) and the narrowing of S2-063 (a2). Only 16.109 gives the 6-inch minimum, and only from the curb. PAR-08's note gives 8.49's "curb or edge of the road", and PAR-05 states the limit from the edge of a roadway that allows two-way traffic (8.48). What stays only in the note is 8.49's limit from the edge of a one-way road. Each proposed fix costs more than that gap:
  - The first gives the edge of a one-way road the REQUIREMENT force that only 16.109 (the curb) and 8.48 (a two-way roadway) support: the stronger of two passages applied beyond the situation it covers (a0 M4).
  - The second, a separate INSTRUCTION rule for 8.49, states the 18-inch limit from the curb twice, at two strengths (a0 M3).
  - Medium confidence. The second fix is the alternative.

## PARK-LEAVE-01: Leaving a space: check all mirrors

> WHEN leaving any parking space, the DRIVER MUST check all mirrors to make sure nothing is obstructing the vehicle's path.

### S2-039. Pedestrians and children dropped from the action

*completeness* · minor · medium confidence

8.58 says to check all mirrors "to make sure nothing is obstructing your vehicle's path, especially pedestrians or children." The rule's action ends at "nothing is obstructing the vehicle's path". The handbook's emphasis on pedestrians and children appears only in the note, so a model reading the action alone loses what it should look for most.

- Fix: action: "check all mirrors to make sure nothing, especially pedestrians or children, is obstructing the vehicle's path"; statement: "WHEN leaving any parking space, the DRIVER MUST check all mirrors to make sure nothing, especially pedestrians or children, is obstructing the vehicle's path."
- **Proposed triage: rejected, no change.** This re-raises a0 G3 and S2-069 (a2). Emphasis stays in the note, as in the Texas overtaking gold set.

### S2-040. Figure and caption cited for a mirror-check rule they do not support

*citation* · minor · medium confidence

8.59 shows a vehicle backing out with children behind it, and 8.59-c says "Watch for children in residential areas". Neither mentions mirrors or applies to every parking space. They support a separate advice about watching for children in residential areas, not this rule. The note's wording also attributes this to 'the figure caption' while citing both.

- Fix: Set evidence to ["8.58"]. Either drop the mention of the caption from the note or move 8.59/8.59-c to a separate rule about watching for children when leaving a space in residential areas.
- **Proposed triage: rejected, no change.** Same as S2-069 (a2): figure 8.59 and its caption (8.59-c) show the situation the rule covers, children behind a car leaving a space. The note names the caption, which is 8.59-c.

## PARK-BRK-02: Breakdown: warning lights

> WHEN the vehicle has broken down on a HIGHWAY, the DRIVER MUST turn on the emergency warning lights, or the taillights if there are no warning lights, and at night also turn on the lights inside the car.

### S2-041. Night instruction to use taillights as well as warning lights is dropped

*faithfulness* · minor · medium confidence

Block 10.53 says: "At night, in addition to your taillights and warning lights, turn the lights on inside of the car." At night, then, both taillights and warning lights are expected to be on. The rule's action, "turn on the emergency warning lights, or the taillights if there are no warning lights", keeps the taillights only as a fallback. A model could therefore leave the taillights off at night when the vehicle has warning lights.

- Fix: Set action to: "turn on the emergency warning lights, or the taillights if there are no warning lights, and at night turn on both the taillights and the warning lights and also the lights inside the car". Update statement to match.
- **Proposed triage: rejected, no change.** Same as S2-077 (a2): 10.53's third sentence adds the lights inside the car "in addition to" the lights already named. It does not change the first two sentences' choice of warning lights or taillights. Low confidence.

### S2-042. Two situations (any time vs. at night) merged into one rule

*structure* · minor · low confidence

The instructions say to "Keep apart rules that apply to different situations". The rule packs an every-time duty (warning lights, or taillights as fallback) and a night-only duty (interior lights, plus taillights and warning lights) into one action joined by "and at night also". This hides a condition inside the action instead of the WHEN clause.

- Fix: Split into two rules, both citing 10.53. Rule 1: "WHEN the vehicle has broken down on a HIGHWAY, the DRIVER MUST turn on the emergency warning lights, or the taillights if there are no warning lights." Rule 2: "WHEN the vehicle has broken down on a HIGHWAY AND it is night, the DRIVER MUST turn on the taillights, the warning lights and the lights inside the car."
- **Proposed triage: rejected, no change.** 10.53 is one list item stating one rule, and the night lights are added "in addition to" the others. task.md says to keep apart rules that apply to different situations, "but do not split one rule into pieces". BRK-01, BRK-03 and BRK-04 also keep one list item each. Low confidence.

## PARK-BIKE-01: Bicycle parking on a sidewalk

> WHEN the bicycle does not impede the normal and reasonable movement of pedestrian or other traffic on the sidewalk, the CYCLIST MAY STOP, STAND or PARK the bicycle on a sidewalk.

### S2-043. Actor CYCLIST (a person riding) does not fit someone parking a bicycle

*actor* · minor · medium confidence

Block 8.29 gives the permission to anyone: "A person may stop, stand, or park a bicycle on a sidewalk…". The rule's actor is CYCLIST, which the vocabulary defines as "A person riding a bicycle." A person who has stopped, stood or parked a bicycle on a sidewalk is usually no longer riding it. Read strictly, the defined term does not cover the situation the rule describes. The handbook's wider "A person" is also narrowed.

- Fix: Change actor to "person in charge of a bicycle" (or define a term such as BICYCLE OPERATOR as "a person riding or in charge of a bicycle"). The statement then reads: "WHEN the bicycle does not impede the normal and reasonable movement of pedestrian or other traffic on the sidewalk, the person in charge of a bicycle MAY STOP, STAND or PARK the bicycle on a sidewalk."
- **Proposed triage: rejected, no change.** Same as S2-082 (a2): the person who stops, stands or parks the bicycle is the one who has been riding it.

### S2-044. Vague term entry leaves out the key vague word "impede"

*vague terms* · minor · low confidence

The vague-term entry lists only "normal and reasonable movement", but its own explanation is "what counts as impeding is not defined". The judgement left to the driver is whether the bicycle "does not impede" that movement. That wording is in the statement but is not captured as its own term.

- Fix: Replace the entry with {"term": "does not impede the normal and reasonable movement", "explanation": "no clearance or position given for what counts as impeding pedestrians or other traffic"}.
- **Proposed triage: fix, in a changed form.** The explanation is about "impeding", a word outside the entry's term, and task.md asks for the words left open. The entry becomes {"term": "impede the normal and reasonable movement", "explanation": "what counts as impeding, or as normal and reasonable movement, is not defined"}. The statement is unchanged.

## PARK-BIKE-02: Bicycle: move off the street to stop or park

> WHEN about to STOP or PARK the bicycle, or make repairs to it, the CYCLIST MUST move off the street, UNLESS the CYCLIST is stopping temporarily to obey signs, signals or the like.

### S2-045. UNLESS exception rests on 8.12, which is not cited

*citation* · major · high confidence

The rule cites only 14.46: "Move off the street to stop, park, or make repairs to your bicycle." That block states no exception. The clause "UNLESS the CYCLIST is stopping temporarily to obey signs, signals or the like" comes from 8.12: "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." The note admits this, and the vague-term explanation quotes 8.12 too, yet 8.12 is missing from `evidence`. As cited, the exception is not supported, and it changes when the rule applies. 8.12 also only exempts such stops from "parking or standing", not from stopping. Applying it to STOP is the extractor's inference; the note records this, but the citations do not.

- Fix: Set evidence to ["14.46", "8.12"]. Keep the note's explanation that 8.12 is read as also covering a STOP, since 14.46 would otherwise require leaving the street at every signal.
- **Proposed triage: fix.** S2-085 (a2) took the exception from 8.12 but left 8.12 out of the evidence. The NPSS rules with the same exception cite it. Evidence becomes ["14.46", "8.12"]. The note already says that 8.12 is read as covering a stop as well.

### S2-046. PARK definition adds 'occupied or not', which 8.12 does not support

*vocabulary* · minor · medium confidence

The PARK vocabulary entry reads "To leave a vehicle halted, occupied or not, other than temporarily stopping…" and cites only 8.12. 8.12 says only that "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." It says nothing about whether the vehicle is occupied. That part of the definition is not supported by its citation. It also matters for this rule, because a cyclist who stays on the bicycle would still count as parking under the definition.

- Fix: Either cite the block that defines parking as leaving a vehicle occupied or not, or shorten the definition to: "To leave a vehicle halted, other than temporarily stopping to obey signs, signals or the like."
- **Proposed triage: rejected, no change.** Same as S2-018. "occupied or not" is the handbook's own wording for parking (8.14, 8.22).

## No findings (8 rules)

PARK-GEN-05, PARK-NPSS-07, PARK-NPS-01, PARK-NPS-03, PARK-NPS-05, PARK-DIS-03, PARK-DIS-04, PARK-PAR-02
