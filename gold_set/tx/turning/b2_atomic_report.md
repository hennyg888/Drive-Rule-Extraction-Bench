# Atomic check (stage 2): gold_set/tx/turning/b1_format.json

Judge: anthropic/claude-opus-5-5 · run folder: `runs\20261128-174754-check-atomic-turning-b2` (requests, responses, findings.jsonl, triage.csv) · 66 rules checked, 0 failed calls · $1.1675

**47 findings** (2 major, 45 minor) in 36 rules.

**Proposed triage:** each finding has a **Proposed triage** line under its fix, following `allow_list.md`, `error_set.md` and the a0–a3 and b0 triages. All 4 proposed fixes have been applied to `b2_atomic.json`, which started as an exact copy of `b1_format.json`: 4 rules changed, in their notes only (SIGN-01, SIGN-09, USER-09, COND-01), with no statement, evidence or vocabulary changes. Rule ids are unchanged. Stage 1 on `b2_atomic.json` passes all 8 checks with no format errors (66 rules, 10 vocab terms).
- 4 findings are proposed for a fix, all in notes: S2-010 (SIGN-01), S2-016 (SIGN-09), S2-044 (USER-09) and S2-045 (COND-01). No statement, evidence or vocabulary entry changes.
- 43 findings are proposed as not an error or rejected. Most re-raise an earlier triage without new evidence.
- Both major findings are rejected. S2-009 re-raises b0 m2 (SIG-11 split from SIG-06, as 6.4 is split into SIG-01, SIG-02 and SIG-03). S2-013 re-raises S2-024 (a2) and S3-007 (SIGN-08's REQUIREMENT).

## TURN-SIG-01: Right turn on steady red

> WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection, the DRIVER MAY turn right, UNLESS turning is prohibited by law.

### S2-001. Exception says 'turning' instead of 'turning right on red'

*wording* · minor · medium confidence

The exception reads "turning is prohibited by law". The handbook ties the prohibition to this particular manoeuvre. 6.4: "You may turn right unless prohibited by law." 16.138: "…unless specifically prohibited to turn" (right on red). Read alone, the rule's wording could mean any ban on turning, or only a general ban on right turns at that spot. It does not clearly cover a ban on turning right on red specifically, such as a 'No Turn on Red' sign.

- Fix: Set unless to "turning right on a red light is prohibited by law". Statement: "WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection, the DRIVER MAY turn right, UNLESS turning right on a red light is prohibited by law."
- **Proposed triage: not an error, no change.** The UNLESS follows the action it limits, as in 6.4's "You may turn right unless prohibited by law", so "turning" is the right turn on red that the rule permits.

## TURN-SIG-02: Left turn on red between one-way streets

> WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection AND both the street being left and the street being entered are one-way, the DRIVER MAY turn left, UNLESS turning is prohibited by law.

### S2-002. Exception wording is broader than the handbook's

*wording* · minor · low confidence

The exception reads "turning is prohibited by law". In 6.4 the qualifier attaches to the left turn itself: "You may also turn left if both streets are one way, unless prohibited by law." The rule's wording could be read as needing a ban on all turning, or on turning in general, before the exception applies. The handbook means a ban on this left turn on red.

- Fix: Set unless to "a left turn on red is prohibited by law". Statement: "WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection AND both the street being left and the street being entered are one-way, the DRIVER MAY turn left, UNLESS a left turn on red is prohibited by law."
- **Proposed triage: not an error, no change.** Same as S2-001: "turning" is the left turn on red that the rule permits (6.4: "You may also turn left if both streets are one way, unless prohibited by law").

## TURN-SIG-03: Yield when turning on red

> WHEN turning on a steady red light, the DRIVER MUST YIELD the RIGHT-OF-WAY to all PEDESTRIANS and other traffic lawfully using the intersection.

### S2-003. Note relies on a penalty table that is not cited

*citation* · minor · medium confidence

The note says "Table 14 fines a failure to yield to another vehicle that causes bodily injury ($500 to $2,000; $1,000 to $4,000 for serious bodily injury)". Table 14 is not among the rule's evidence, and the only cited block, 6.4, says nothing about penalties: 6.4: "…You must yield to all pedestrians and other traffic lawfully using the intersection." A checker cannot verify the note from the citations. The note also mixes in penalty information while the `penalty` field is empty. That is defensible, since the fine depends on a further condition (bodily injury) and does not cover pedestrians, but the source is untraceable.

- Fix: Either add the Table 14 row id that states the failure-to-yield fine to `evidence` and keep the note, or remove the Table 14 sentence so the note reads "". If the table row is cited, also say in the note why `penalty` is left empty, for example: "The Table 14 fine applies only when failing to yield to a vehicle causes bodily injury, so it is not recorded as this rule's penalty."
- **Proposed triage: rejected, no change.** This would undo S2-004 (a2): where part of what a rule covers has no stated penalty, the penalty stays empty and the note gives the fine. Something mentioned only in a note needs no citation (allow list, Citations).

## TURN-SIG-06: Flashing yellow left-turn arrow

> WHEN turning left on a flashing yellow arrow, the DRIVER MUST YIELD the RIGHT-OF-WAY to ONCOMING TRAFFIC.

### S2-004. Penalty taken from a general failure-to-yield table, not stated for this rule

*penalty* · minor · low confidence

The instructions allow `penalty` only "when the handbook states one for this rule". Block 6.16 ("A flashing yellow arrow allows a driver to turn left, but the driver must yield the right-of-way to oncoming traffic.") states no penalty. The penalty comes from Table 14 on another page (5.2: "Penalties for Failure to Yield Right-of-Way"). That table covers any "traffic offense of which failure to yield the right-of-way to another vehicle is an element" (5.4) and applies only when bodily injury results. Linking it to this rule is the extractor's inference. The note says where the penalty comes from but does not say it is an inference. It also cites three penalty blocks as evidence for a rule whose substance rests only on 6.16.

- Fix: Either set `penalty` to "" and `evidence` to ["6.16"], or keep the penalty and change `note` to: "The permission to turn left on a flashing yellow arrow is TURN-SIG-11. The same duty for any left turn is TURN-LT-04. The penalty is inferred from the general Table 14 (5.2, 5.4, 5.5) for failure to yield to another vehicle causing bodily injury; 6.16 itself states no penalty."
- **Proposed triage: rejected, no change.** Re-raises a0 M4: the Table 14 penalty applies to the rules whose duty is yielding to another vehicle, and the note names its source (S2-008, S2-050 (a2)).

## TURN-SIG-08: Protected left on green arrow

> WHEN a "Protected Left on Green Arrow" sign is posted AND the DRIVER faces the signal showing a green arrow, the DRIVER MAY proceed safely into the intersection and turn left.

### S2-005. Caution advice in the same block is not mentioned

*note* · minor · medium confidence

The cited block also says 6.140: "Vehicles turning at a protected light should use caution." This is a separate ADVICE rule that qualifies the permission. The rule's note mentions only that oncoming traffic must stop. A checker reading the note would not know the block also gives this advice, or that it should be extracted as its own rule.

- Fix: Set note to: "The handbook explains that oncoming traffic must stop during the protected turn. The same block advises that vehicles turning at a protected light should use caution; that is a separate ADVICE rule."
- **Proposed triage: rejected, no change.** SIG-09 records the caution advice, and a note need not point to every rule from the same block (allow list, Notes: S2-013 (a2), the same finding on SIG-08).

### S2-006. Direction of the green arrow is not stated

*clarity* · minor · low confidence

The condition reads "the DRIVER faces the signal showing a green arrow" and does not say which arrow. The sign 6.140-f1 reads "PROTECTED LEFT ON GREEN ARROW" and the text says "While turning left, you are protected…", so the arrow meant is a left-turn green arrow. As written, a model could apply the rule to any green arrow, for example a right-turn arrow.

- Fix: Set when to: "a \"Protected Left on Green Arrow\" sign is posted AND the DRIVER faces the signal showing a green left-turn arrow", and update statement to match.
- **Proposed triage: not an error, no change.** The action "turn left" and the sign "Protected Left on Green Arrow" already fix which arrow is meant (allow list, Conditions and actor: a direction the rule's words already fix).

## TURN-SIG-10: Left turn signal sign

> WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown.

### S2-007. Regulatory status rests on block 6.52, which the note names but the rule does not cite

*citation* · minor · medium confidence

The REQUIREMENT force depends on the sign being regulatory. The note says this follows from "a vertical rectangle (6.52)", but 6.52 is not in `evidence`. The cited block 6.115 does not settle the point either: it introduces a table of "examples of common regulatory and warning signs", so 6.150 could be either kind. As cited, the rule's strength is not fully supported.

- Fix: Add "6.52" to evidence: ["6.150", "6.150-f1", "6.115", "6.52"]. Keep the note's explanation that the prohibition is inferred from 6.150's permissive wording, "A green signal will indicate when you may turn left", together with the sign's regulatory status.
- **Proposed triage: not an error, no change.** The rules whose force rests on a regulatory sign cite 6.115 and name the sign as regulatory, as in the Texas overtaking gold set (its GEN-08 and LOC-05); none cites the sign-shape table. 6.52 itself says only that vertical rectangles are "Generally for regulatory signs", so citing it would not settle the point either. In SIG-10 it is mentioned only in the note (allow list, Citations).

### S2-008. "a green signal for the left turn" is ambiguous and not marked as vague

*vague terms* · minor · medium confidence

6.150 says only "A green signal will indicate when you may turn left." The rule's exception, "a green signal for the left turn is shown", does not say whether a green arrow is required or whether a circular green also allows the turn. A driving model cannot tell which indication lifts the prohibition. The phrase is not listed in vague_terms.

- Fix: Add to vague_terms: {"term": "a green signal for the left turn", "explanation": "does not say whether a green arrow or a circular green is meant"}. Also add to the note that the handbook does not specify the form of the green signal.
- **Proposed triage: not an error, no change.** Which signal shows the left turn is a fact about the intersection, not a judgement left to the driver (allow list, Vague terms: S2-002 (a2)). The wording follows 6.150's "A green signal will indicate when you may turn left".

## TURN-SIG-11: Left turn on a flashing yellow arrow

> WHEN facing a flashing yellow arrow, the DRIVER MAY turn left.

### S2-009. Permission is split from the yield condition it depends on

*completeness* · major · medium confidence

Block 6.16 grants the permission and its condition in one sentence: "A flashing yellow arrow allows a driver to turn left, but the driver must yield the right-of-way to oncoming traffic." The rule keeps only the permission: "WHEN facing a flashing yellow arrow, the DRIVER MAY turn left." It moves the yield duty to another rule (TURN-SIG-06) through the note. The instructions say "do not split one rule into pieces" and to make each rule stand on its own. A driving model reading only this rule would take it as an unqualified permission to turn left across oncoming traffic. The yield requirement is what turns a protected-looking arrow into a permissive turn, so leaving it out changes what the driver may do.

- Fix: Put the yield condition into the permission. Set when: "facing a flashing yellow arrow"; action: "turn left only after yielding the right-of-way to oncoming traffic"; statement: "WHEN facing a flashing yellow arrow, the DRIVER MAY turn left only after yielding the right-of-way to oncoming traffic." Alternatively, use modal "MAY ONLY" with when: "facing a flashing yellow arrow AND the DRIVER has yielded the right-of-way to oncoming traffic". Change the note to: "Block 6.16 also states the yield duty as a requirement (\"must yield\"); see TURN-SIG-06."
- **Proposed triage: rejected, no change.** Re-raises b0 m2, decided this round. 6.16 gives a permission and a duty in two clauses ("allows … but … must yield"), as 6.4 does; 6.4 is split into SIG-01, SIG-02 (MAY) and SIG-03 (MUST YIELD), and the same finding on SIG-01 and SIG-02 was resolved with a link to the duty (allow list, Conditions and actor: S2-001, S2-003 (a2)). SIG-11's note already points to SIG-06. The SIG-07 form fits 6.21, where yielding is the condition of the permission ("after yielding", a0 M3).

## TURN-SIGN-01: One-way sign: turn with the arrow

> WHEN turning at an intersection where a one-way sign is posted, the DRIVER MUST turn only in the direction indicated by the arrow on the sign.

### S2-010. Note does not explain how the force was derived

*note* · minor · medium confidence

The rule-specific block is worded as a plain command: 6.118: "…do so only in the direction indicated by the arrow." On its own that is INSTRUCTION wording. The REQUIREMENT force comes from the general statement 6.115: "Drivers must obey all regulatory signs in the same manner as traffic laws." The note says only "Regulatory sign." A checker cannot tell from it that the stronger wording was inferred from 6.115, or that the two passages word the rule differently. The instructions ask the note to say when a rule is inferred from two places and to record when the stronger wording was chosen.

- Fix: note: "6.118 words this as a plain command ('do so only in the direction indicated by the arrow'); force is REQUIREMENT because 6.115 states drivers must obey all regulatory signs, and the ONE WAY sign appears in that regulatory sign table."
- **Proposed triage: fix, in a changed form.** SIGN-01's note becomes: "6.118 words this as a plain command. The sign is a regulatory sign, and regulatory signs must be obeyed as traffic laws (6.115), so the rule is recorded as a requirement." SIG-10's and SIGN-08's notes give the same explanation; an inference not stated in the note is a confirmed error type (error set, Notes).

## TURN-SIGN-05: Dual left-turn lanes: second lane has a choice

> WHEN a sign shows two lanes permitted to turn left, a left arrow marked "Only" over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the next lane, the DRIVER MAY either turn left or go straight.

### S2-011. Commas inside the WHEN condition break the grammar's clause boundary

*grammar* · minor · medium confidence

In the grammar, a comma marks the end of the CONDITION: "WHEN" CONDITION "," "the" ACTOR. This rule's `when` holds an internal comma, in "a sign shows two lanes permitted to turn left, a left arrow marked \"Only\" over the left lane and left-and-straight arrows over the next lane". A reader or parser can take that comma as the end of the condition. The sign description is also a run-on list rather than FACTs joined by AND. The meaning matches 6.121: "…two lanes of traffic are permitted to turn left… traffic in the other lane has a choice", and the image shows LEFT ONLY over the left lane and a left/straight arrow over the right lane.

- Fix: Set `when` to: "a sign shows a left arrow marked \"Only\" over the left lane AND left-and-straight arrows over the next lane AND the DRIVER is in the next lane". Rebuild `statement` from the fields: "WHEN a sign shows a left arrow marked \"Only\" over the left lane AND left-and-straight arrows over the next lane AND the DRIVER is in the next lane, the DRIVER MAY either turn left or go straight."
- **Proposed triage: rejected, no change.** Re-raises a0 G3: sign descriptions in a condition are set off with commas (SIGN-02 to SIGN-05). The statement is built from its fields, which show where the condition ends.

## TURN-SIGN-07: No turning across double white lines

> WHEN a "Do Not Cross Double White Line" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double white lines.

### S2-012. Inconsistent naming of the line marking within the rule

*clarity* · minor · low confidence

The condition says "the pavement is marked with double solid white lines", but the action says "turn across the double white lines". The definite article points back to the marking in the condition, yet the sign branch of the condition ("a \"Do Not Cross Double White Line\" sign is posted") never introduces any lines. A reader of the sign-only branch could also take "double white lines" to include a double line with a broken side. The handbook's prohibition is about solid lines: 6.211: "Crossing is prohibited where there is a pavement marking of double solid white lines."

- Fix: Use the same phrase throughout. when: "a \"Do Not Cross Double White Line\" sign is posted OR the pavement is marked with double solid white lines"; action: "turn across the double solid white lines"; statement: "WHEN a \"Do Not Cross Double White Line\" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double solid white lines."
- **Proposed triage: not an error, no change.** "The double white lines" are the ones the sign or marking shows, and the action keeps 6.139's words (allow list, Writing and grammar: S2-022 (a2), the same finding).

## TURN-SIGN-08: Shared left-turn lane: no through or passing use

> WHEN a road has a SHARED LEFT-TURN LANE, the DRIVER MUST NOT use the SHARED LEFT-TURN LANE for passing or as a through-traffic lane.

### S2-013. Requirement from the sign is applied to every shared left-turn lane

*strength* · major · medium confidence

The rule is a MUST NOT for any road that "has a SHARED LEFT-TURN LANE". Every cited text says "should": 6.149: "…should never be used for passing or moving through traffic" and 6.195: "The center lane should never be used for passing or as a through-traffic lane." The note bases the upgrade to REQUIREMENT on the CENTER LANE ONLY sign being regulatory (6.115: "Drivers must obey all regulatory signs…"). That reasoning only covers places where the sign is posted. The 6.195 passage is about lanes marked only with pavement markings (diagram 6.194), and there the handbook's wording is advice. As written, the rule turns that advice into an obligation for every shared left-turn lane, whether or not a sign is present.

- Fix: Split the rule into two. (1) REQUIREMENT, evidence ["6.149", "6.149-f1", "6.115"]: when "a CENTER LANE ONLY sign is posted for a SHARED LEFT-TURN LANE", action "use the SHARED LEFT-TURN LANE for passing or as a through-traffic lane", statement "WHEN a CENTER LANE ONLY sign is posted for a SHARED LEFT-TURN LANE, the DRIVER MUST NOT use the SHARED LEFT-TURN LANE for passing or as a through-traffic lane." (2) ADVICE, modal SHOULD NOT, evidence ["6.195", "6.194", "6.194-c"]: statement "WHEN a road has a SHARED LEFT-TURN LANE marked by pavement markings, the DRIVER SHOULD NOT use the SHARED LEFT-TURN LANE for passing or as a through-traffic lane." Alternatively, keep one rule but make it ADVICE / SHOULD NOT throughout.
- **Proposed triage: rejected, no change.** Re-raises S2-024 (a2) and S3-007 with the same argument and no new evidence (allow list, Strength). SIGN-08 matches the Texas overtaking gold set's LOC-05, which records the same blocks as a REQUIREMENT.

### S2-014. The sign's regulatory status is not shown in the cited blocks

*citation* · minor · low confidence

The note asserts "The CENTER LANE ONLY sign is regulatory". However, 6.115 introduces a table of "common regulatory and warning signs", and nothing in 6.149 says which of the two kinds this sign is. The upgrade to REQUIREMENT therefore depends on a classification the cited blocks do not state.

- Fix: Add to the note: "The handbook places this sign in a table of regulatory and warning signs without labelling it; it is treated as regulatory because of its white rectangular regulatory form." Alternatively, cite a block that explicitly classifies the sign as regulatory, if one exists.
- **Proposed triage: not an error, no change.** Same as S2-007: the sign is named as regulatory and 6.115 is cited, as in the Texas overtaking gold set's LOC-05.

## TURN-SIGN-09: When to enter the shared left-turn lane

> WHEN intending to turn left from a road with a SHARED LEFT-TURN LANE, the DRIVER SHOULD enter the SHARED LEFT-TURN LANE only at a point where the vehicle will have time to slow down or stop to make a safe left turn.

### S2-015. Sign image cited although the note says it does not show the rule

*citation* · minor · low confidence

The rule cites "6.149-f1", the CENTER LANE ONLY sign. Its own note says "where to enter the lane is the handbook's advice, which the sign does not show". The image therefore does not support where to enter the lane. The supporting words are in the text cell of 6.149: "The only time a vehicle should enter the center lane is at a point where the vehicle will have time to slow down or stop…". The instructions say to cite a figure only when its image supports the rule.

- Fix: Remove "6.149-f1" from evidence, leaving ["6.149", "6.193", "6.194", "6.194-c"]. Alternatively, keep it and change the note to say the sign is cited only to identify the lane.
- **Proposed triage: not an error, no change.** The sign identifies the SHARED LEFT-TURN LANE named in the condition, which is why it was cited under S2-026 (a2), as on SIGN-08. The note says only that the sign does not show where to enter the lane.

### S2-016. Note overstates the match between the two passages

*note* · minor · medium confidence

The note says the rule is "Stated in two places with the same wording". The two passages differ slightly. 6.149 ends "…to make a safe left turn." and 6.193 ends "…in order to make a safe left turn maneuver." The meaning and strength are the same ("should" in both), so only the note's claim is inaccurate.

- Fix: Change the note's first sentence to: "Stated in two places (6.149 and 6.193) with nearly identical wording, both as 'should'."
- **Proposed triage: fix, in a changed form.** The note's first sentence becomes "Stated in two places with nearly the same wording." 6.149 ends "to make a safe left turn" and 6.193 "in order to make a safe left turn maneuver".

## TURN-SIGN-10: T-intersection arrow sign

> WHEN approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow, the DRIVER MUST turn left or right and be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary.

### S2-017. Two distinct duties bundled into one rule

*rule structure* · minor · low confidence

The action "turn left or right and be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary" joins two duties. 6.90 states the first as a requirement ("must turn left or right") and the second as a separate plain command ("Be prepared to yield the right-of-way at the intersection if necessary"). They differ in kind and in how they can be checked: the turn is a manoeuvre the model can observe, while readiness to yield is conditional and vague. Bundling them means the REQUIREMENT force, the MUST modal and the penalty attach equally to the vague "if necessary" part, and the rule's two parts cannot be checked separately.

- Fix: Split into two rules. TURN-SIGN-10 (REQUIREMENT, MUST): "WHEN approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow, the DRIVER MUST turn left or right.", evidence ["6.90","6.90-f1","6.266","6.267"]. A new rule (INSTRUCTION, MUST): "WHEN approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow, the DRIVER MUST be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary.", with vague term "if necessary" and evidence ["6.90","6.90-f1"].
- **Proposed triage: rejected, no change.** Re-raises a0 P1 and S2-027 (a2): both duties are requirements by 6.266 (allow list, Writing and grammar).

### S2-018. Penalty omits that the offense is a misdemeanor

*penalty* · minor · medium confidence

6.267 says: "The offense is a misdemeanor punishable by a fine of $1 to $200. Fines double in a construction or maintenance work zone when workers are present…". The penalty field reads "A fine of $1 to $200, doubled in a work zone with workers present." It drops the misdemeanor classification and shortens "construction or maintenance work zone" to "work zone".

- Fix: Set penalty to: "A misdemeanor with a fine of $1 to $200, doubled in a construction or maintenance work zone when workers are present."
- **Proposed triage: rejected, no change.** The penalty is a few words and the offence class is not added (allow list, Penalties: S2-028 (a2), the same finding). The wording matches the Texas overtaking gold set's SIGN-02.

## TURN-SIGN-11: Watch for turn-lane markings and signs

> WHEN preparing to turn, the DRIVER MUST watch for pavement markings and signs that permit turning right or left from or into two or more traffic lanes or that give other special turning or lane information.

### S2-019. Condition "preparing to turn" is inferred but not noted

*note* · minor · medium confidence

The cited blocks give no situation for the instruction. 7.86 says only "Watch for pavement markings and signs that:", followed by 7.87 and 7.88. The condition "preparing to turn" is inferred from the section heading "Turning > Other Turning Procedures". That is a reasonable reading, but the `note` is empty, so a checker cannot see that the trigger is not in the handbook text.

- Fix: Set note to: "The handbook gives no explicit condition; 'preparing to turn' is inferred from the section heading 'Turning > Other Turning Procedures' under which 7.86–7.88 appear."
- **Proposed triage: not an error, no change.** The condition comes from the heading above 7.86, "Other Turning Procedures" under "Turning". A condition taken from a heading needs no note, as in the Texas overtaking gold set; the turning steps are framed the same way (S2-038 (a2)).

## TURN-SIGN-12: Stop and yield at a T intersection

> WHEN approaching a T intersection on the street that ends there, the DRIVER MUST stop and YIELD the RIGHT-OF-WAY to vehicles on the through street.

### S2-020. Note relies on block 6.90, which is not cited

*citation* · minor · medium confidence

The note links this right-of-way rule to the turning topic by saying "a driver on the street that ends must turn left or right (6.90)". Block 6.90 is not in `evidence`. The cited blocks do not say this: 5.23 only says "you must stop and yield the right-of-way to vehicles on the through street", and the figure 5.24 shows no turn arrow. The link between this rule and turning is therefore not supported by the rule's citations.

- Fix: Add "6.90" to `evidence`, so it reads ["5.23", "5.24", "6.90", "5.2", "5.4", "5.5"]. Alternatively, remove the claim about 6.90 from the note.
- **Proposed triage: rejected, no change.** Re-raises S2-031 (a2): something mentioned only in a note needs no citation, and SIGN-10 cites 6.90.

### S2-021. Group code SIGN does not fit a rule with no sign

*numbering* · minor · low confidence

The rule is in group "SIGN", but no sign appears in it. Block 5.23 is a general right-of-way rule for T-intersections, from the "Right-of-Way at Intersections" section, and the figure 5.24 shows only vehicles. The note itself says the warning sign is covered separately by TURN-SIGN-10. Filing this rule under SIGN misdescribes it.

- Fix: Move the rule to a right-of-way or intersection group, for example "ROW", and renumber it, e.g. id "TURN-ROW-NN", group "ROW".
- **Proposed triage: rejected, no change.** Group choice is not an error (allow list, Organisation: S2-030 (a2) and S3-004, on the same rule).

## TURN-SIGN-13: Crossover sign

> WHEN a "Crossover" sign marks a place on a divided highway, the DRIVER MAY cross over to the other side of the divided highway there.

### S2-022. Arrow direction is in the note but not in the rule

*completeness* · minor · low confidence

The sign in 6.145-f1 shows "CROSSOVER" with a left-pointing arrow, which shows the side of the road where the crossover is. The rule mentions the arrow only in its note ("The sign shows a left arrow.") and ends with "cross over … there", which does not say where "there" is relative to the sign. The text in 6.145 says only "This sign marks a place where you may cross over…", so the arrow is the only place the location is shown. A driving model reading only the statement would not know which way the crossover lies.

- Fix: Either add the arrow to the condition, e.g. when: "a \"Crossover\" sign with an arrow marks a place on a divided highway", action: "cross over to the other side of the divided highway at the place the arrow points to". Or extend the note: "The sign's arrow (left in the handbook image) points toward the crossover."
- **Proposed triage: rejected, no change.** Re-raises S2-032 (a2): the note gives the arrow (allow list, Conditions and actor).

## TURN-PROC-01: Decide early; no last-minute turns

> WHEN approaching a turning point, the DRIVER MUST decide on the turn before reaching the turning point, and not make a last-minute turn.

### S2-023. A prohibition is folded into a MUST action

*grammar* · minor · medium confidence

The handbook block has two commands. 7.58 says: "Decide before you get to the turning point. Never make a last minute turn; it is dangerous." The second, "Never…", is a prohibition and maps to MUST NOT. The rule uses the modal MUST and puts the prohibition inside the action as "and not make a last-minute turn". The `modal` field therefore does not show that half of the rule is a MUST NOT. A program that reads the modal would treat the whole rule as a positive obligation. The meaning is still recoverable from the text, so this is a format and clarity problem.

- Fix: Split the rule into two entries, both citing 7.57 and 7.58. First: modal "MUST", action "decide on the turn before reaching the turning point", statement "WHEN approaching a turning point, the DRIVER MUST decide on the turn before reaching the turning point." Second: modal "MUST NOT", action "make a last-minute turn", statement "WHEN approaching a turning point, the DRIVER MUST NOT make a last-minute turn." Keep the vague term "last-minute" and the note on the second entry.
- **Proposed triage: rejected, no change.** The positive-first, negated-last pattern (allow list, Writing and grammar: S2-033 (a2), the same rule).

## TURN-PROC-03: Get into the proper lane early

> WHEN preparing to turn, the DRIVER MUST move into the proper lane as soon as possible.

### S2-024. Speed-dependent timing and half-block fallback in the same block are not captured or noted

*completeness* · minor · low confidence

Block 7.60 qualifies the rule's own instruction. It says "The faster the traffic is moving, the sooner you should move into the proper lane" and "If you cannot get into the proper lane within one-half block before turning, do not turn, and continue straight ahead." The rule keeps only the first sentence, "move into the proper lane as soon as possible", and its `note` is empty. A checker cannot tell whether these qualifications were left out on purpose. A driving model reading only this rule gets no guidance on how "as soon as possible" relates to traffic speed or to the half-block limit. These sentences are best written as separate rules (one ADVICE, one INSTRUCTION), but this rule should point to them.

- Fix: Set note to: "Block 7.60 also advises moving into the proper lane sooner the faster traffic is moving (separate ADVICE rule), and instructs not to turn and to continue straight ahead if the proper lane cannot be reached within one-half block before the turn (separate INSTRUCTION rule)." Make sure both companion rules exist and cite 7.60.
- **Proposed triage: rejected, no change.** PROC-04 and PROC-05 record 7.60's other sentences, and a note need not point to every rule from the same block (allow list, Notes: S2-034 (a2), the same rule).

## TURN-PROC-05: Cannot reach proper lane: go straight

> WHEN preparing to turn AND the DRIVER cannot get into the proper lane within one-half block before the turn, the DRIVER MUST continue straight ahead, and not make the turn.

### S2-025. "one-half block" not listed as a vague term

*vague terms* · minor · medium confidence

The statement keeps the handbook's distance "within one-half block before the turn" (7.60: "If you cannot get into the proper lane within one-half block before turning, do not turn…"). A block is not a fixed length: it varies with the street grid and is undefined on rural roads. This means the driving model gets no measurable distance. Only "proper lane" is listed in vague_terms.

- Fix: Add to vague_terms: {"term": "one-half block", "explanation": "block length varies; no distance in metres or feet given"}.
- **Proposed triage: rejected, no change.** A measure the handbook gives, with its unit, is not vague (allow list, Vague terms: S2-036 (a2), the same finding).

## TURN-PROC-07: Slow down at least 100 feet from the corner

> WHEN approaching a corner to turn right or left, the DRIVER MUST slow down at least 100 feet from the corner, to a reasonable turning speed before making the turn.

### S2-026. General slow-down step is narrowed to turns at a corner

*scope* · minor · low confidence

Block 7.62 is one of the general "seven steps in making a safe turn" (7.57). It says: "Slow down to a reasonable turning speed prior to making the turn." It applies to any turn. The 100-foot distance comes only from the right-turn and left-turn steps, 7.67/7.74: "…slow down at least 100 feet from the corner." Because the rule is merged under the condition "approaching a corner to turn right or left", the general duty to reach a reasonable turning speed now covers only turns at a corner. The merged action, "slow down at least 100 feet from the corner, to a reasonable turning speed", can also be read as requiring the reasonable speed to be reached by the 100-foot point, which neither source says.

- Fix: Split into two rules. (1) when: "about to make a turn"; action: "slow down to a reasonable turning speed before making the turn"; evidence: ["7.57","7.62"]. (2) when: "approaching a corner to turn right or left"; action: "begin to slow down at least 100 feet from the corner"; evidence: ["7.67","7.74"].
- **Proposed triage: rejected, no change.** The turning steps describe a turn at an intersection (7.61), so the corner covers 7.62's slow-down (allow list, Conditions and actor: S2-038 (a2)). The merged wording was set under S2-037 (a2).

## TURN-PROC-08: No braking or clutch during the turn

> WHEN making a turn, the DRIVER MUST NOT use the brake or clutch.

### S2-027. "making a turn" can be read to forbid braking on the approach

*ambiguity* · minor · medium confidence

The condition "WHEN making a turn" can be read as the whole turning procedure, including the approach. The same handbook block tells the driver to slow down before the turn: 7.62: "Slow down to a reasonable turning speed prior to making the turn. Don’t use the brake or clutch while turning." The ban covers only the turn itself ("while turning"), after the driver has already slowed. A model reading only this rule could conclude it must not brake when approaching or preparing to turn, which contradicts the first sentence of the cited block.

- Fix: Set when: "in the act of turning, after slowing to turning speed before the turn". The statement then reads: "WHEN in the act of turning, after slowing to turning speed before the turn, the DRIVER MUST NOT use the brake or clutch." Add a note: "7.62 first requires slowing to a reasonable turning speed before the turn (a separate rule); the prohibition applies only while turning."
- **Proposed triage: not an error, no change.** "Making a turn" is 7.62's "while turning", chosen under S2-039 (a2), and PROC-07 records the slow-down before the turn. PROC-09 and PROC-11 use the same condition.

## TURN-IND-01: Signal at least 100 feet before turning

> WHEN about to make a turn, the DRIVER MUST signal the direction of the turn continuously for at least 100 feet before turning.

### S2-028. Introductory block 7.57 cited though it states no part of the rule

*citation* · minor · medium confidence

7.57 says only: "Refer to the diagrams showing the correct method of making right and left turns. There are seven steps in making a safe turn." It says nothing about signalling or the 100-foot distance. The rule's content comes from 7.3/7.5 ("Always signal when you are going to: … Make a turn"), 7.13 ("Signal continuously for at least 100 feet before turning…"), 7.61, 7.67 and 7.74. The instructions say to cite only material directly relevant to the rule.

- Fix: Remove "7.57" from evidence: ["7.3", "7.5", "7.13", "7.61", "7.67", "7.74"].
- **Proposed triage: rejected, no change.** 7.57 introduces the list item 7.61 and is cited with it (error set, Citations: X2).

### S2-029. Hand-signal qualification from a cited block is not mentioned

*note* · minor · low confidence

7.61 qualifies the signalling step: "If using a hand signal, hold the signal until you are close enough to the intersection for others to know your intention. Do not hold the signal while making the turn; you need both hands on the wheel." The rule says "signal … continuously for at least 100 feet before turning" with no qualification. A reader could take this to require holding a hand signal right up to and into the turn, which 7.61 forbids. The note does not flag this, and does not say whether it is covered by a separate rule.

- Fix: Add to the note: "7.61 adds that a hand signal is held only until close enough to the intersection for others to know the intention, and not while making the turn; this is captured as a separate rule." Make sure such a separate rule exists.
- **Proposed triage: rejected, no change.** IND-05 records 7.61's hand-signal sentences, and a note need not point to every rule from the same block (allow list, Notes).

## TURN-IND-03: Visible, timely signals

> WHEN signaling a turn, the DRIVER MUST make sure the signal can be easily seen by others and give it in plenty of time.

### S2-030. Vague-term explanation refers to a '100-foot rule' that is not in the rule or its citation

*vague terms* · minor · medium confidence

The explanation for "in plenty of time" reads "no time given beyond the 100-foot rule". The only cited block, 7.11, says nothing about 100 feet: "Always make sure your signals can be easily seen by others, and signal in plenty of time." The rule's statement and note do not mention it either. A reader of this rule alone cannot tell what the 100-foot rule is or how it bounds "plenty of time". The reference is not supported by the rule's citations.

- Fix: Change the explanation to: {"term": "in plenty of time", "explanation": "no time or distance given"}. If the 100-foot minimum is meant to apply, cite the block that states it and add a note, e.g. "Another rule sets a minimum signalling distance of 100 feet; 'plenty of time' is a general standard beyond that."
- **Proposed triage: rejected, no change.** Re-raises S2-041 (a2): the 100-foot minimum is TURN-IND-01's rule, and something mentioned only in a vague-term explanation needs no citation (allow list, Vague terms).

## TURN-IND-05: Holding a hand signal

> WHEN using a hand signal for a turn, the DRIVER MUST hold the signal until close enough to the intersection for others to know the intention, and not hold it while making the turn.

### S2-031. A prohibition is folded into a MUST rule

*grammar* · minor · medium confidence

The action "hold the signal until close enough to the intersection for others to know the intention, and not hold it while making the turn" puts two directives under one MUST. The second is a plain prohibition in the handbook, 7.61: "Do not hold the signal while making the turn", so it should use MUST NOT. Hiding "not" inside a MUST action makes the rule harder to parse and compare. These are also two separate actions in different phases (approaching the intersection, then making the turn).

- Fix: Split into two rules. TURN-IND-05: when "using a hand signal for a turn", modal MUST, action "hold the signal until close enough to the intersection for others to know the intention"; statement "WHEN using a hand signal for a turn, the DRIVER MUST hold the signal until close enough to the intersection for others to know the intention." New rule: when "using a hand signal for a turn AND making the turn", modal MUST NOT, action "hold the signal"; statement "WHEN using a hand signal for a turn AND making the turn, the DRIVER MUST NOT hold the signal." with the note "Reason given: both hands are needed on the wheel." Both rules cite 7.61.
- **Proposed triage: rejected, no change.** The positive-first, negated-last pattern, with both phrases about holding a hand signal for the same turn (allow list, Writing and grammar: S2-042 (a2), the same rule).

### S2-032. Introductory block 7.57 cited without supporting the rule

*citation* · minor · medium confidence

7.57 only reads: "Refer to the diagrams showing the correct method of making right and left turns. There are seven steps in making a safe turn." It says nothing about hand signals. All of the rule's content comes from 7.61.

- Fix: Change evidence to ["7.61"].
- **Proposed triage: rejected, no change.** Same as S2-028.

## TURN-IND-08: Signal the right turn out of a roundabout

> WHEN exiting a roundabout, the DRIVER MUST make a right turn out of the circle using the turn signal.

### S2-033. Rule says "roundabout" where the handbook says "modern roundabout"

*vocabulary* · minor · low confidence

The cited section is about the modern roundabout: 10.92 says "To drive in a modern roundabout, follow these simple steps: … make a right turn to exit the roundabout." The rule's "WHEN exiting a roundabout" is a lowercase, undefined term. A driving model could apply it to any traffic circle or rotary, and the blocks shown do not cover those. The rule's meaning is unchanged for the case the handbook covers, so this is a clarity issue.

- Fix: Change `when` to "exiting a modern roundabout (single-lane or multi-lane)" and update `statement` to match. Alternatively, add a vocabulary entry ROUNDABOUT ("A circular intersection where traffic travels counterclockwise around a central island and yields to traffic already in the circle", evidence ["10.92", "10.94"]) and write ROUNDABOUT in the rule.
- **Proposed triage: not an error, no change.** The cited blocks say "roundabout" (10.92 "exit the roundabout", 10.94, 10.96), and the handbook's roundabout section covers only modern roundabouts.

## TURN-RT-03: Keep close to the right edge

> WHEN making a right turn, the DRIVER MUST keep as close as possible to the right edge of the road, without swinging wide across the cross street.

### S2-034. Diagram clause is vaguer than what the diagram shows

*clarity* · minor · medium confidence

The action ends with "without swinging wide across the cross street", and the vague-term entry says "swinging wide" has "no distance or lane limit given". But figure 7.71 ("Incorrect right turn") shows a specific error: a path that crosses the dashed centre line of the cross street and ends in the far lane, instead of entering the nearest lane. The rule's note says this, but the statement does not. A model reading only the statement does not learn which lane to end in. The vague-term explanation also contradicts the note, which names the lane limit the diagram shows.

- Fix: Set action to: "keep as close as possible to the right edge of the road, and not swing out across the centre line of the cross street". Update the statement to match. Drop the "swinging wide" vague-term entry, or change its explanation to "diagram shows only the centre line of the cross street as the limit".
- **Proposed triage: rejected, no change.** The action and the vague term were set under S2-047 and S2-048 (a2). The handbook text gives no lane limit, and the note says what the diagram shows.

## TURN-LT-01: Move into the center lane

> WHEN preparing to turn left from a two-way street, the DRIVER MUST signal for a lane change well ahead of the turning point and, when it is safe, move into the center lane.

### S2-035. 'Two-way street' condition rests only on a reading of the diagram

*condition* · minor · low confidence

The rule limits itself to "preparing to turn left from a two-way street". Block 7.73 has no such limit: 7.73: "Well ahead of the turning point, signal for a lane change. When it is safe, move into the center lane." The two-way restriction comes only from how the unlabeled diagram 7.78 is read. The diagram's lane markings do not clearly show whether the street is two-way. The note mentions the diagram but does not say plainly that the condition is inferred from it.

- Fix: Add to the note: "The text (7.73) does not name the type of street; the 'two-way street' condition is inferred from diagram 7.78, which shows a car moving from the right lane into the lane next to the center line before turning left." If the diagram cannot be read as a two-way street, change `when` to "preparing to turn left".
- **Proposed triage: rejected, no change.** The condition was set under S3-006, and the note already says "The left-turn steps are shown on a two-way street (diagram 7.78)."

## TURN-LT-04: Yield to oncoming traffic

> WHEN turning left, the DRIVER MUST YIELD the RIGHT-OF-WAY to ONCOMING TRAFFIC.

### S2-036. Timing "before turning" left out of the action

*completeness* · minor · medium confidence

The handbook says when the yield must happen. 6.24: "you must yield the right-of-way to all traffic that is approaching from the opposite direction before turning." 7.75 places the yield within the turning procedure, after "Look in all directions before starting to turn." The rule's action, "YIELD the RIGHT-OF-WAY to ONCOMING TRAFFIC", does not say the yield comes before starting the turn. A model could read it as applying only once the turn is under way.

- Fix: Set action to "YIELD the RIGHT-OF-WAY to ONCOMING TRAFFIC before starting the turn". The statement becomes: "WHEN turning left, the DRIVER MUST YIELD the RIGHT-OF-WAY to ONCOMING TRAFFIC before starting the turn."
- **Proposed triage: not an error, no change.** YIELD means allowing the other traffic to proceed first (16.183), so the yield comes before the DRIVER crosses its path. 5.18 and 7.75 do not say "before turning"; SIG-05 keeps 6.24's words.

### S2-037. ONCOMING TRAFFIC definition has no evidence although the handbook uses the term

*vocabulary* · minor · low confidence

The vocabulary entry for ONCOMING TRAFFIC has empty evidence, as if the extractor made the term up. The handbook uses the phrase itself: 6.16: "the driver must yield the right-of-way to oncoming traffic". The meaning is given in 6.24: "all traffic that is approaching from the opposite direction". The entry's added clause "including vehicles coming straight through the intersection" comes from 5.18.

- Fix: Change the definition to "All traffic approaching from the opposite direction, including vehicles coming straight through the intersection." Set its evidence to ["6.24", "6.16", "5.18"].
- **Proposed triage: not an error, no change.** The handbook does not define oncoming traffic: 6.24, 6.16 and 5.18 state rules that use or describe it. A definition cites only a block that defines the term; otherwise its evidence is empty (error set, Vocabulary: a0 V2, X1).

## TURN-LT-07: Left turn from a one-way onto a two-way street

> WHEN turning left from a one-way street onto a two-way street, the DRIVER SHOULD turn from the left lane into the right lane moving in the same direction.

### S2-038. "Moving in the same direction" does not say same as what

*ambiguity* · minor · medium confidence

The action reads "turn from the left lane into the right lane moving in the same direction". It copies 7.80 ("…into the right lane, moving in the same direction") but drops the comma, and the statement never says what the direction is compared with. A driving model could read it as the direction of the one-way street it is leaving, which is wrong after a left turn. The diagram in 7.81 shows the car ending in the lane of the two-way street that carries traffic in its new direction of travel; the westbound lane is the right-hand lane for that direction. Only the note gives this meaning; the statement does not.

- Fix: action: "turn from the left lane of the one-way street into the right-hand lane of the two-way street for traffic moving in the driver's new direction of travel"; statement: "WHEN turning left from a one-way street onto a two-way street, the DRIVER SHOULD turn from the left lane of the one-way street into the right-hand lane of the two-way street for traffic moving in the driver's new direction of travel."
- **Proposed triage: not an error, no change.** The action keeps 7.80's words, and the note says the turn ends in the lane of the two-way street that carries traffic in the new direction, which was checked against the diagram under S2-054 (a2).

## TURN-USER-01: Second look for motorcycles

> WHEN about to turn at an intersection, the DRIVER MUST take a second look for a MOTORCYCLE before turning.

### S2-039. Crash statistic 10.143 cited as evidence for the instruction

*citation* · minor · medium confidence

The rule's only source is 10.156: "…always take a second look for a motorcycle before turning at an intersection, particularly when making left turns." The other cited block, 10.143, states no rule: "The most common crash between cars and motorcycles is at an intersection when the driver of a car is making a left turn in front of a motorcycle." It is a statistic that explains why the rule exists. The instructions say to cite only materials directly relevant to the rule. A reason the handbook gives belongs in `note`, which already mentions it.

- Fix: Change evidence to ["10.156"]. Keep the note, reworded: "The handbook adds 'particularly when making left turns' (10.156). Elsewhere it gives as background that the most common car-motorcycle crash is a car turning left in front of a motorcycle (10.143)."
- **Proposed triage: not an error, no change.** 10.143 is the left-turn crash behind 10.156's "particularly when making left turns", the reason the note gives.

## TURN-USER-03: Do not trust a motorcycle's turn signal

> WHEN a MOTORCYCLE shows a flashing turn signal, the DRIVER MUST wait to be sure the MOTORCYCLE is going to turn before proceeding.

### S2-040. Condition does not limit the rule to a motorcycle whose turn the driver's movement depends on

*condition* · minor · medium confidence

The rule fires whenever "a MOTORCYCLE shows a flashing turn signal" and tells the DRIVER to wait "before proceeding". It does not say which motorcycle or which manoeuvre. Read literally, a model would hold back for any signalling motorcycle anywhere, including one ahead in the same lane or one moving away. In the handbook the sentence sits right after advice about crossing the path of approaching motorcycles. 10.158: "Be careful when making left turns across lanes of approaching traffic. Look carefully in all directions for approaching motorcyclists. Don't be fooled by a flashing turn signal… Wait to be sure the motorcycle is going to turn before you proceed." The waiting applies to a motorcycle approaching or crossing the driver's intended path, where the driver's decision to go relies on the motorcycle turning. The leftover vagueness about what "proceeding" covers is not flagged either.

- Fix: when: "an approaching MOTORCYCLE shows a flashing turn signal AND the DRIVER intends to turn or enter its path relying on the MOTORCYCLE turning"; action: "wait to be sure the MOTORCYCLE is going to turn before proceeding"; statement: "WHEN an approaching MOTORCYCLE shows a flashing turn signal AND the DRIVER intends to turn or enter its path relying on the MOTORCYCLE turning, the DRIVER MUST wait to be sure the MOTORCYCLE is going to turn before proceeding." Add a note: "Context in 10.158 is left turns across approaching traffic; the sentence itself is general."
- **Proposed triage: rejected, no change.** Re-raises S2-059 (a2), which took the condition from 10.158's own words and dropped a condition on the DRIVER's intent that the handbook does not state.

## TURN-USER-04: Merge with bicycle traffic before turning right

> WHEN preparing to turn right AND a CYCLIST is traveling in the same direction, the DRIVER SHOULD slow down and merge with the bicycle traffic before turning.

### S2-041. Introductory sentence cited as evidence

*citation* · minor · medium confidence

The rule cites 10.186, which only introduces a list: 10.186: "Be on the lookout for cyclists on the road, especially at intersections. The most common car-bicycle crashes caused by a motorist are:". It states a general lookout duty, not the rule to slow down and merge before a right turn. The rule is fully supported by 10.179 ("A motorist should merge with bicycle traffic when preparing for a right turn"), 10.188 ("The motorist should slow down and merge with the bicycle traffic for a safe right turn") and the figure 10.190 with its caption 10.190-c.

- Fix: Change evidence to ["10.179", "10.188", "10.190", "10.190-c"].
- **Proposed triage: rejected, no change.** 10.186 is the lead-in to the crash list that 10.188 belongs to, added under b0 m1 (error set, Citations: X2).

## TURN-USER-05: Do not cut across a bicycle's path

> WHEN turning right AND a CYCLIST is traveling in the same direction, the DRIVER MUST NOT turn directly across the path of the CYCLIST.

### S2-042. Citation 10.186 does not support the prohibition

*citation* · minor · low confidence

10.186 is a general lead-in: "Be on the lookout for cyclists on the road, especially at intersections. The most common car-bicycle crashes caused by a motorist are:". It does not say anything about cutting across a cyclist's path when turning right. The supporting material is 10.179 ("Avoid turning directly across the path of bicycle traffic"), 10.188 ("A motorist turns right across the path of the bicycle"), and the figure 10.191 with its caption 10.191-c ("do not cut across the path of a bicycle"). Its lookout advice is a separate rule. Citing it here is loose, though it does introduce the list that 10.188 belongs to.

- Fix: Remove "10.186" from evidence, giving ["10.179", "10.188", "10.191", "10.191-c"]. Alternatively, keep it and add to the note: "10.186 is cited only as the lead-in to the crash list containing 10.188."
- **Proposed triage: rejected, no change.** Same as S2-041.

## TURN-USER-07: Do not pass a right-turning truck on the right

> WHEN there is a possibility that a truck ahead might make a right turn, the DRIVER MUST NOT pass the truck on the right.

### S2-043. Large-truck scope is only in the note, not the statement

*scope* · minor · medium confidence

The statement says "a truck ahead". The handbook section is "Share the Road with Trucks (Large trucks and truck-tractor combinations) > Right Turns". The reason it gives also applies to large vehicles: 10.123: "Trucks make wide, right turns and sometimes leave an open space to the right just before the turn." The note says that 'Truck' means a large truck or truck-tractor combination, but a model reading only the statement could apply the rule to any truck, such as a pickup. The rule should state its own scope.

- Fix: Set when to "there is a possibility that a large truck or truck-tractor combination ahead might make a right turn". Set statement to "WHEN there is a possibility that a large truck or truck-tractor combination ahead might make a right turn, the DRIVER MUST NOT pass the truck on the right."
- **Proposed triage: rejected, no change.** Re-raises S2-065 (a2), which put the section heading's "Large trucks and truck-tractor combinations" in the note.

## TURN-USER-09: Cyclist's path for a left turn

> WHEN changing lanes to make a left turn, the CYCLIST SHOULD follow the same path any other vehicle would take traveling in the same direction.

### S2-044. Note omits that the 'should' sentence may apply more broadly than left turns

*note* · minor · low confidence

In 10.178 the sentence "The bicyclists should follow the same path any other vehicle would take traveling in the same direction" comes after two examples: "One-way, multi-lane streets are one example of this. Another instance is when the bicyclist is changing lanes to make a left turn." It can be read as applying only to the left-turn case, or to every case where a bicyclist leaves the right lane. The rule limits it to "changing lanes to make a left turn", which fits the turning topic, but its note is empty and does not flag this second reading.

- Fix: Set note to: "In 10.178 the 'should follow the same path' sentence follows two examples (one-way multi-lane streets and changing lanes to turn left). It may apply to both; only the left-turn case is in scope here. The same block also says bicyclists are not restricted to the right lane."
- **Proposed triage: fix, in a changed form.** USER-09's note, now empty, becomes: "In 10.178 the advice follows two examples of a bicyclist leaving the right lane: one-way, multi-lane streets and changing lanes to make a left turn. It is read as applying to the left turn; it could also be read as applying to both." This is how USER-02's note gives its reading of 10.158 (S2-057 (a2)).

## TURN-COND-01: Winter: slow before turns

> WHEN approaching a turn while driving in winter, the DRIVER SHOULD take precautions and start slowing down before reaching the turn.

### S2-045. Note does not say the rule merges two separate table rows

*note* · minor · medium confidence

The rule joins two separate tips from different rows of the table. 10.83 ("Watch for danger spots ahead") says "Take precautions when approaching turns." 10.84 ("Get a feel for the road") says "Start slowing down before you come to a turn." The instructions ask the note to flag a rule inferred from two places. The note only says "From the winter driving safety tips table", so a checker cannot tell which part comes from which block.

- Fix: Set note to: "Combined from two rows of the winter driving tips table, introduced as precautions 'you should follow' (10.77): 'Take precautions when approaching turns' (10.83) and 'Start slowing down before you come to a turn' (10.84). The tips are worded as commands, but the introduction frames them as 'should'. 'Turn' here may mean a bend in the road rather than a turn the driver makes."
- **Proposed triage: fix, in a changed form.** COND-01's note becomes: "Combined from two rows of the winter driving safety tips table (10.83, 10.84), introduced as precautions 'you should follow' (10.77). 'Turn' here may mean a bend in the road rather than a turn the driver makes." A note says when a rule is combined from two places, as PROC-07's and USER-08's do.

### S2-046. Command wording versus 'should' introduction is not recorded

*strength* · minor · low confidence

Both tips are plain commands (10.83: "Take precautions…"; 10.84: "Start slowing down…"), which the instructions class as INSTRUCTION. The introduction (10.77: "precautions you should follow") points to ADVICE. ADVICE is a defensible choice. However, the rule does not record the conflicting wording, and the instructions say to record the stronger wording when two passages word the same rule differently.

- Fix: Keep ADVICE/SHOULD, and add to the note that the tips are worded as commands but framed by 10.77 as 'should'. Alternatively, use INSTRUCTION/MUST and note that the introduction softens the tips to 'should'.
- **Proposed triage: not an error, no change.** The note already gives 10.77's "you should follow", the lead-in that makes the table's tips advice. The rows are tips under that lead-in, not a second wording of the same rule.

### S2-047. 'in winter' is vague but not listed

*vague terms* · minor · low confidence

The condition "while driving in winter" leaves open whether the rule applies during the whole season or only in winter road conditions such as snow or ice. The blocks speak of hazards like ice on bridges and snow in shady areas (10.83), which points to conditions rather than the calendar. The phrase is not listed in vague_terms.

- Fix: Add to vague_terms: {"term": "in winter", "explanation": "does not say whether the season or snowy/icy conditions are meant"}.
- **Proposed triage: not an error, no change.** "During winter" is 10.77's own scope (S2-068 (a2)); a season is not a judgement left to the driver.

## No findings (30 rules)

TURN-SIG-04, TURN-SIG-05, TURN-SIG-07, TURN-SIG-09, TURN-SIGN-02, TURN-SIGN-03, TURN-SIGN-04, TURN-SIGN-06, TURN-PROC-02, TURN-PROC-04, TURN-PROC-06, TURN-PROC-09, TURN-PROC-10, TURN-PROC-11, TURN-IND-02, TURN-IND-04, TURN-IND-06, TURN-IND-07, TURN-IND-09, TURN-IND-10, TURN-RT-01, TURN-RT-02, TURN-LT-02, TURN-LT-03, TURN-LT-05, TURN-LT-06, TURN-LT-08, TURN-USER-02, TURN-USER-06, TURN-USER-08
