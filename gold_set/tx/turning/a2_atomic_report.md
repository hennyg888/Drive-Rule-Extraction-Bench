# Atomic check (stage 2): gold_set/tx/turning/a1_format.json

Judge: anthropic/claude-opus-5-5 · run folder: `runs\20261128-165727-check-atomic-turning-a2` (requests, responses, findings.jsonl, triage.csv) · 64 rules checked, 0 failed calls · $1.2753

**70 findings** (5 major, 65 minor) in 42 rules.

**Proposed triage:** each finding has a **Proposed triage** line under its fix. The decisions follow the rulings from the a0 and a1 triages, and the rulings of the finished Texas overtaking gold set where they bear on the same kind of finding. All proposed fixes, with X1 and X2 below, have been applied to `a2_atomic.json`, which started as an exact copy of `a1_format.json`: 40 rules changed, 1 rule added (TURN-IND-10) and 3 vocabulary entries changed (DRIVER, ONCOMING TRAFFIC, CYCLIST), with every touched statement rebuilt from its fields. Stage 1 on `a2_atomic.json` passes all 8 checks with no format errors (65 rules, 10 vocab terms).
- 50 findings are proposed for a fix (some partly or in a changed form), and 20 are proposed as not an error or rejected.
- Three a0 decisions are reopened, each with the reason given under its finding:
  - DRIVER's definition (a0 M2): S2-017, with S2-020, 021, 023, 053, 060 and 064 fixed under it (2 of them major). DRIVER becomes "A person driving a motor vehicle on the road.".
  - SIG-03's penalty (a0 M4): no penalty where part of what the rule covers has none; the note gives the fine (S2-004).
  - SIG-10's MAY ONLY wording (a0 G1): replaced by REQUIREMENT / MUST NOT, from the regulatory sign (S2-015).
- 4 findings re-raise other a0 rulings and are rejected: S2-027 (P1), S2-030 (M7.1), S2-042 (M1), S2-070 (S1).
- Two fixes outside the findings, for the same consistency:
  - **X1.** CYCLIST becomes "A person riding a bicycle.", a self-made definition with empty evidence: 16.14 defines a bicycle, not a cyclist. This reopens a0 V2.
  - **X2.** 7.57 ("There are seven steps in making a safe turn.") introduces the list of steps 7.58–7.64. It is cited just before the first item from the list on every rule that cites one: PROC-01 to PROC-05, PROC-07 to PROC-11, IND-01 and IND-05. The right-turn, left-turn and bicycle lists are introduced only by headings and are unchanged.
- One rule is added: TURN-IND-10, split from IND-09 (S2-046). It goes at the end of its group, so no ids change.
- Some fixes apply beyond the rule named: rule ids in notes get their topic in all five notes that have them (S2-007); the Table 14 caption 5.2 is cited on the four rules that keep that penalty (S2-050); the penalty's source goes in the notes of SIG-05, SIG-06 and SIGN-12 (S2-008).
- Three figures were viewed enlarged: 7.84 shows two left-turn paths, one into each lane (S2-056 rejected); 7.81 matches LT-07's note (S2-054 rejected); 7.71's incorrect path crosses the dashed line in the middle of the cross street (S2-047 fixed).

## TURN-SIG-01: Right turn on steady red

> WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection, the DRIVER MAY turn right, UNLESS turning is prohibited by law.

### S2-001. Yield duty attached to the right-on-red permission is left out

*completeness* · major · medium confidence

The rule grants "the DRIVER MAY turn right" on a steady red after stopping. The same block attaches a duty to this permission: 6.4: "…You may turn right unless prohibited by law. … You must yield to all pedestrians and other traffic lawfully using the intersection." The rule does not mention yielding, and the note does not point to a separate rule that covers it. A model reading only this rule could treat the turn as allowed as soon as it has stopped, even with pedestrians or cross traffic in the intersection.

- Fix: Add the yield duty as its own REQUIREMENT rule citing 6.4: "WHEN turning right OR left on a steady red light, the DRIVER MUST yield to all pedestrians and other traffic lawfully using the intersection." Add to this rule's note: "6.4 also requires yielding to all pedestrians and other traffic lawfully using the intersection; see the separate yield rule."
- **Proposed triage: fix, in a changed form.** No new rule: TURN-SIG-03 already states 6.4's duty to yield when turning on red. SIG-01's note points to it: "The duty to yield when turning on red is TURN-SIG-03."

### S2-002. Exception "prohibited by law" is not tied to anything the model can observe

*clarity* · minor · low confidence

The unless clause "turning is prohibited by law" does not say how the prohibition is shown. The glossary block cited by the rule words it as "unless specifically prohibited to turn" (16.138), which suggests a posted prohibition. The rule neither marks the phrase as vague nor explains in the note how a driver would recognise it.

- Fix: Add a vague term entry: {"term": "prohibited by law", "explanation": "does not say how the prohibition is indicated (e.g. a sign)"}. Alternatively, explain in the note that the glossary (16.138) words it as "specifically prohibited".
- **Proposed triage: not an error, no change.** Whether a turn is prohibited by law is a fact about the place, not a judgement left to the driver. The note already gives the glossary's "unless specifically prohibited" (16.138).

## TURN-SIG-02: Left turn on red between one-way streets

> WHEN facing a steady red light AND having stopped before entering the crosswalk or intersection AND both the street being left and the street being entered are one-way, the DRIVER MAY turn left, UNLESS turning is prohibited by law.

### S2-003. Yield requirement from the same block omitted from the permission

*missing condition* · major · medium confidence

Block 6.4 attaches a duty to yield to the turn on red: "You may also turn left if both streets are one way, unless prohibited by law. You must yield to all pedestrians and other traffic lawfully using the intersection." The rule says only that the DRIVER "MAY turn left" after stopping. It does not mention yielding, and the note does not refer to any separate rule that covers it. A driving model reading only this rule could treat the left turn on red as allowed even when pedestrians or other traffic are lawfully using the intersection.

- Fix: Make yielding part of the permission. Set when to: "facing a steady red light AND having stopped before entering the crosswalk or intersection AND both the street being left and the street being entered are one-way AND having yielded to all pedestrians and other traffic lawfully using the intersection". Alternatively, keep the rule as it is and set note to: "Block 6.4 also requires yielding to all pedestrians and other traffic lawfully using the intersection; see the separate REQUIREMENT rule."
- **Proposed triage: fix, in a changed form.** Same as S2-001: SIG-02's note reads "The duty to yield when turning on red is TURN-SIG-03."

## TURN-SIG-03: Yield when turning on red

> WHEN turning on a steady red light, the DRIVER MUST YIELD the RIGHT-OF-WAY to all PEDESTRIANS and other traffic lawfully using the intersection.

### S2-004. Penalty and citations taken from a general table not stated for this rule

*penalty* · minor · medium confidence

The `penalty` field and the citations 5.4 and 5.5 come from the Right-of-Way chapter's penalty table. 5.4 covers "…failure to yield the right-of-way to another vehicle is an element and causes bodily injury…", and 5.5 covers "Driver causes serious bodily injury to another." Neither row is stated for turning on a red light. The rule's own source, 6.4 ("You must yield to all pedestrians and other traffic lawfully using the intersection"), gives no penalty. The instructions say to fill `penalty` "only when the handbook states one for this rule." These rows cover only part of the rule (vehicles, and only when injury results), and the rule's note already admits they do not cover pedestrians. Attaching them presents a conditional, general penalty as this rule's penalty. Citing 5.4 and 5.5 as evidence also cites blocks that do not support the obligation itself.

- Fix: Set "penalty": "" and "evidence": ["6.4"]. Change the note to: "A general penalty table in the Right-of-Way chapter (5.4, 5.5) fines failure to yield to another vehicle that causes bodily injury; it is not stated specifically for turning on red."
- **Proposed triage: fix, in a changed form.** SIG-03 also covers yielding to PEDESTRIANS, and Table 14 fines only a failure to yield to another vehicle. Where part of what a rule covers has no stated penalty, the penalty stays empty and the note gives the fine, as in the Texas overtaking gold set. SIG-03's penalty becomes "", 5.4 and 5.5 leave its evidence, and the note reads: "Table 14 fines a failure to yield to another vehicle that causes bodily injury ($500 to $2,000; $1,000 to $4,000 for serious bodily injury); it does not cover pedestrians." This reopens a0 M4 for SIG-03 only; SIG-05, SIG-06, LT-04 and SIGN-12 keep the penalty.

## TURN-SIG-05: Left turn on green: yield to opposing traffic

> WHEN turning left on a steady green light, the DRIVER MUST YIELD the RIGHT-OF-WAY to ONCOMING TRAFFIC before turning.

### S2-005. Condition adds 'steady', which the handbook does not say

*faithfulness* · minor · medium confidence

The rule's condition reads "turning left on a steady green light". The cited block says only 6.24: "You can turn left on a green light. However, you must yield…". Adding "steady" narrows the rule and implies a contrast with flashing green that these blocks do not draw.

- Fix: Set when to "turning left on a green light" and the statement to "WHEN turning left on a green light, the DRIVER MUST YIELD the RIGHT-OF-WAY to ONCOMING TRAFFIC before turning."
- **Proposed triage: fix as proposed.** 6.24 says "a green light"; "steady" is not in the block.

### S2-006. ONCOMING TRAFFIC is limited to vehicles; the handbook says all traffic

*vocabulary* · minor · medium confidence

The handbook requires yielding to 6.24: "all traffic that is approaching from the opposite direction". The vocabulary defines ONCOMING TRAFFIC as "Vehicles approaching from the opposite direction". That definition may leave out oncoming cyclists or other road users the handbook's "all traffic" covers, which narrows who the driver must yield to.

- Fix: Redefine ONCOMING TRAFFIC as "All traffic (vehicles and other road users) approaching from the opposite direction, including those coming straight through the intersection." Alternatively, write the action as "YIELD the RIGHT-OF-WAY to all traffic approaching from the opposite direction before turning".
- **Proposed triage: fix, in a changed form.** ONCOMING TRAFFIC becomes "Traffic approaching from the opposite direction, including vehicles coming straight through the intersection.", in the handbook's word "traffic" (6.24, 6.16). The a0 V4 definition said "Vehicles", which narrowed 6.24's "all traffic".

### S2-007. Note refers to a rule by a malformed id

*format* · minor · medium confidence

The note says "The same duty for any left turn is LT-04." Rule ids must follow TOPIC-GROUP-NN, for example TURN-XXX-04. "LT-04" does not match that format, so a checker cannot find the rule it means.

- Fix: Replace "LT-04" with the full id of the general left-turn yield rule, for example "TURN-LT-04".
- **Proposed triage: fix as proposed.** Every short rule id in a note gets its topic: the notes of SIG-05, SIG-06, LT-04, SIGN-10 and SIGN-12 (also S2-009, S2-029, S2-049).

### S2-008. Penalty comes from a general right-of-way table and depends on injury

*penalty* · minor · low confidence

The penalty is taken from 5.4: "Driver commits any traffic offense of which failure to yield the right-of-way… causes bodily injury" and from 5.5. These rows are general right-of-way penalties, not stated for left turns on green. They also apply only when injury results. Row 5.5, shown alone, says only "Driver causes serious bodily injury to another" and does not mention yielding. The penalty text is acceptable, but the note does not say it was drawn from a general table.

- Fix: Add to the note: "Penalty is from the general failure-to-yield penalty table (5.4, 5.5) and applies only when the failure to yield causes bodily or serious bodily injury."
- **Proposed triage: fix, in a changed form.** SIG-05's note adds: "The penalty is that of Table 14 for failure to yield (5.2, 5.4, 5.5)." The same sentence goes on SIG-06 (S2-010) and SIGN-12. The penalty text already says that the fines apply only when the failure to yield causes injury.

## TURN-SIG-06: Flashing yellow left-turn arrow

> WHEN turning left on a flashing yellow arrow, the DRIVER MUST YIELD the RIGHT-OF-WAY to ONCOMING TRAFFIC.

### S2-009. Note cross-references a rule by an incomplete id

*note* · minor · medium confidence

The note says "The same duty for any left turn is LT-04." Rule ids must have the form TOPIC-GROUP-NN, such as TURN-SIG-06. "LT-04" leaves out the topic, so a checker cannot reliably find the rule it points to.

- Fix: Change the note to: "The flashing yellow arrow permits the left turn; the obligation is to yield to oncoming traffic. The same duty for any left turn is stated in TURN-LT-04." Use the full id of the actual rule.
- **Proposed triage: fix as proposed.** Same as S2-007.

### S2-010. Penalty comes from a general right-of-way table, not from this rule

*penalty* · minor · low confidence

The penalty is taken from 5.4 and 5.5 on the Right-of-Way page. 5.4: "Driver commits any traffic offense of which failure to yield the right-of-way … causes bodily injury…" These rows give general penalties for any failure to yield that causes injury. The flashing-yellow-arrow passage (6.16) states no penalty. Attaching the penalty is defensible, but the rule does not say where it comes from, so it reads as if 6.16 stated it.

- Fix: Add to the note: "Penalty taken from the general failure-to-yield penalty table in Chapter 4 (5.4, 5.5); it applies only when the failure to yield causes bodily injury."
- **Proposed triage: fix, in a changed form.** Same as S2-008.

## TURN-SIG-07: Green arrow with red light

> WHEN a green arrow is displayed at the same time as a red light AND the DRIVER has given the RIGHT-OF-WAY to other vehicles and PEDESTRIANS, the DRIVER MAY proceed carefully in the direction of the arrow.

### S2-011. Note claims a prohibition the MAY modal does not express

*modal/note consistency* · minor · medium confidence

The note says "Permission to proceed in the arrow's direction only after yielding; proceeding before yielding is not permitted." That is the meaning of MAY ONLY ("allowed when the condition holds, and not otherwise"). The rule uses plain MAY, which grants permission when the condition holds but says nothing about the case where the driver has not yet yielded. The handbook's wording, 6.21: "…can proceed carefully in the direction of the arrow after yielding the right-of-way…", makes yielding a precondition of the permission. So either the modal should carry that meaning, or the note should not assert a prohibition the rule does not encode.

- Fix: Set "modal": "MAY ONLY" and make the statement: "WHEN a green arrow is displayed at the same time as a red light AND the DRIVER has given the RIGHT-OF-WAY to other vehicles and PEDESTRIANS, the DRIVER MAY ONLY proceed carefully in the direction of the arrow." Keep the note as it is. Alternatively, keep MAY and change the note to: "Handbook grants permission to proceed after yielding (6.21)."
- **Proposed triage: fix, with the second alternative.** 6.21 has no "only", so the modal stays MAY. The note becomes: "6.21 grants the permission 'after yielding the right-of-way to other vehicles and pedestrians'."

## TURN-SIG-08: Protected left on green arrow

> WHEN a "Protected Left on Green Arrow" sign is posted AND the DRIVER faces the signal showing a green arrow, the DRIVER MAY proceed safely into the intersection and turn left.

### S2-012. Glossary block 16.121 cited but not used by the rule

*citation* · minor · medium confidence

The rule cites 16.121, the glossary entry: "protected left turn – left turn made on a left-turn, green arrow, or delayed green light while oncoming traffic is stopped". The rule never uses the term "protected left turn" and does not rely on this definition. Its content comes entirely from 6.140 and its sign image 6.140-f1. The instructions say to cite only materials directly relevant to the rule.

- Fix: Remove "16.121" from evidence, so evidence is ["6.140", "6.140-f1"]. Alternatively, keep it only if a PROTECTED LEFT TURN vocabulary term is introduced and used in the rule.
- **Proposed triage: fix as proposed.** 16.121 defines PROTECTED LEFT TURN, which SIG-08 does not use; the vocabulary entry (used by SIG-09) cites it.

### S2-013. Caution advice from the same block is not noted

*note* · minor · low confidence

Block 6.140 ends with "Vehicles turning at a protected light should use caution." The rule's note mentions only that oncoming traffic must stop. A reader of this rule alone could take the protected turn as needing no further care. The caution line is a separate ADVICE rule, but the note should point to it, as the example does for related rules in the same block.

- Fix: Change note to: "The handbook explains that oncoming traffic must stop during the protected turn. The same block advises that vehicles turning at a protected light should use caution; that is a separate ADVICE rule."
- **Proposed triage: not an error, no change.** 6.140's caution advice is TURN-SIG-09. A note need not point to every rule from the same block.

## TURN-SIG-10: Left turn signal sign

> WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MAY ONLY turn left on a green signal for the left turn.

### S2-014. Note adds a claim the cited block does not make

*note* · minor · medium confidence

The note says "other movements are not restricted." The cited block 6.150 says only: "A green signal will indicate when you may turn left." It says nothing about through or right-turn movements. The note therefore asserts something its citations do not support, and a checker could take it as handbook content.

- Fix: Change the note to: "The sign is a regulatory sign (white rectangle). The block says a green signal indicates when you may turn left; this is read as left turns being allowed only on the green signal."
- **Proposed triage: fixed under S2-015**, which replaces SIG-10's MAY ONLY and its note.

### S2-015. Regulatory sign recorded as PERMISSION rather than REQUIREMENT

*strength* · minor · low confidence

The sign in 6.150-f1 is a black-on-white rectangular regulatory sign, listed under "Regulatory and Warning Signs". The extractor's force table puts "a regulatory sign" under REQUIREMENT. The rule uses PERMISSION / MAY ONLY, taken from the word "may" in 6.150. MAY ONLY gives the same behaviour, so the practical meaning is close. Still, the force under-records that the sign itself is regulatory, and leaving the wording unmentioned could make the rule look weaker than a binding restriction.

- Fix: Either keep PERMISSION / MAY ONLY and add to the note: "Handbook wording is 'may', but the sign is regulatory." Or recast the rule as force REQUIREMENT, modal MUST NOT, action "turn left", unless "a green signal for the left turn is shown".
- **Proposed triage: fix, in the second form.** The sign is a black-on-white vertical rectangle ([6.150-f1](../../../handbooks/tx/images/p037-15.png)), the shape the handbook gives for regulatory signs (6.52: "Vertical Rectangle: Generally for regulatory signs."), and 6.115 says drivers must obey regulatory signs in the same manner as traffic laws. SIG-10 becomes REQUIREMENT / MUST NOT: "WHEN a "Left Turn Signal" sign is posted at the intersection, the DRIVER MUST NOT turn left, UNLESS a green signal for the left turn is shown." 6.115 is added to the evidence, as on SIGN-01 and SIGN-08. Note: "6.150 says a green signal 'will indicate when you may turn left'. The sign is a regulatory sign, a vertical rectangle (6.52), and regulatory signs must be obeyed as traffic laws (6.115), so the rule is recorded as a requirement." This replaces the MAY ONLY wording set in a0 G1. Medium confidence: 6.52 says "generally".

## TURN-SIGN-04: Dual left-turn lanes: left lane must turn

> WHEN a sign shows two lanes permitted to turn left, a left arrow marked ONLY over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the left lane, the DRIVER MUST turn left.

### S2-016. Sign legend 'ONLY' written in CAPITALS like a defined term

*vocabulary* · minor · medium confidence

The `when` field reads "a left arrow marked ONLY over the left lane". The instructions reserve CAPITALS for vocabulary terms and grammar keywords. ONLY is neither, and it sits next to the keyword pattern "MAY ONLY", so a reader or parser could take it as a term or keyword. In 6.121-f1 it is simply the word printed on the sign.

- Fix: Quote the sign's legend instead: "a sign shows two lanes permitted to turn left, a left arrow marked \"only\" over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the left lane". Update `statement` to match.
- **Proposed triage: fix, in a changed form.** The sign's word is written like a sign name, in quotes and title case, as a0 M7.2 did for "Crossover": 'a left arrow marked "Only" over the left lane'. The same in SIGN-05 (S2-019).

### S2-017. DRIVER's definition narrows who the lane obligation binds

*vocabulary* · minor · medium confidence

DRIVER is defined as "The person operating a motor vehicle who is making, or preparing to make, a turn." The handbook's obligation in 6.121, "The traffic in the left lane must turn left", binds all traffic in that lane, including a driver who would rather go straight. Under the vocabulary definition, a driver in the left lane who does not intend to turn is not a DRIVER, so the rule would not reach the very case it exists to cover. The rule also becomes partly circular: a person already turning must turn.

- Fix: Broaden the DRIVER definition to "The person operating a motor vehicle." Alternatively, use an actor that does not depend on turning intent, e.g. "DRIVER of any vehicle in the left lane", and add a note that the obligation applies to all traffic in that lane.
- **Proposed triage: fix, in a changed form.** This reopens a0 M2. New evidence: the judge raised the definition in seven rules, three of them not named in a0 M2 (SIGN-04, SIGN-06, LT-06). In SIGN-04 and SIGN-06, a driver in that lane who means to go straight is not a DRIVER, so the rules do not reach the drivers 6.121 ("The traffic in the left lane must turn left") and 6.151 ("Vehicles driving in the right lane must turn right") bind. DRIVER becomes "A person driving a motor vehicle on the road.", with empty evidence, the definition used in the Texas overtaking gold set. Each rule's condition already says when the DRIVER is turning. This also settles S2-020, S2-021, S2-023, S2-053, S2-060 and S2-064.

## TURN-SIGN-05: Dual left-turn lanes: second lane has a choice

> WHEN a sign shows two lanes permitted to turn left, a left arrow marked ONLY over the left lane and left-and-straight arrows over the next lane, AND the DRIVER is in the other lane, the DRIVER MAY either turn left or go straight.

### S2-018. Inconsistent lane reference: "the other lane" vs "the next lane"

*clarity* · minor · medium confidence

The condition first describes "left-and-straight arrows over the next lane" and then says "the DRIVER is in the other lane". The rule must stand on its own, and "the other lane" only means the second lane by back-reference to the handbook's wording (6.121: "traffic in the other lane has a choice"). A reader has to infer which lane is meant.

- Fix: when: "a sign shows two lanes permitted to turn left, with a left arrow marked \"ONLY\" over the left lane and left-and-straight arrows over the lane to its right, AND the DRIVER is in the lane to the right of the left lane"; update statement accordingly.
- **Proposed triage: fix, in a changed form.** "the other lane" becomes "the next lane", the words the condition already uses: "…AND the DRIVER is in the next lane".

### S2-019. ONLY written in capitals but is not a vocabulary term or keyword

*vocabulary* · minor · medium confidence

In "a left arrow marked ONLY over the left lane", ONLY is in CAPITALS. It is sign text, not a defined term, and it collides with the modal keyword MAY ONLY. This invites misreading as a grammar keyword.

- Fix: Quote the sign text instead: 'a left arrow marked "ONLY"' or 'a left arrow with the word only', and keep the capitals out of the rule wording.
- **Proposed triage: fixed with S2-016.**

### S2-020. DRIVER definition presumes a turn, but this rule allows going straight

*vocabulary* · minor · low confidence

DRIVER is defined as "the person operating a motor vehicle who is making, or preparing to make, a turn". This rule's actor may choose to "go straight", so the defined meaning does not fit a driver who does not turn.

- Fix: Broaden the DRIVER definition to "The person operating a motor vehicle." Alternatively, use a qualified actor such as "DRIVER approaching the intersection".
- **Proposed triage: fixed under S2-017** (a0 M2 reopened).

## TURN-SIGN-06: Right lane must turn right

> WHEN driving in the right lane where a "Right Lane Must Turn Right" sign is posted, the DRIVER MUST turn right at the next intersection, UNLESS the sign indicates a different turning point.

### S2-021. DRIVER definition limits the rule to drivers already turning

*vocabulary* · minor · medium confidence

The vocabulary defines DRIVER as "The person operating a motor vehicle who is making, or preparing to make, a turn." This rule is aimed at any vehicle in the right lane, including one whose driver means to go straight. 6.151 says: "Vehicles driving in the right lane must turn right at the next intersection…". Read literally, the rule then applies only to drivers already turning, which is circular. A driver who wants to continue straight could read it as not covering them.

- Fix: Broaden the vocabulary entry: {"term": "DRIVER", "definition": "The person operating a motor vehicle.", "evidence": []}. Alternatively, keep the current entry and write this rule's actor as "DRIVER of any vehicle", with a note that the rule applies to every vehicle in the right lane, whatever the driver intends.
- **Proposed triage: fixed under S2-017** (a0 M2 reopened).

## TURN-SIGN-07: No turning across double white lines

> WHEN a "Do Not Cross Double White Line" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double white lines.

### S2-022. Sign condition is not tied to the location of the double white lines

*clarity* · minor · low confidence

The condition "a \"Do Not Cross Double White Line\" sign is posted" does not say where the sign must be relative to the driver, nor that the lines must be present. Yet the action refers to "the double white lines". Block 6.139 pairs the sign with the instruction "Drivers should not change lanes or turn across the double white lines", meaning the lines the sign governs. As written, a model could read the first branch as applying wherever such a sign is posted, even if no double white line lies across the turning path.

- Fix: Set when to: "a \"Do Not Cross Double White Line\" sign is posted at double white lines on the DRIVER's turning path OR the pavement is marked with double solid white lines on the DRIVER's turning path". Update the statement to match.
- **Proposed triage: not an error, no change.** The action names "the double white lines", so the rule applies only where there are such lines to turn across. Low confidence.

## TURN-SIGN-08: Shared left-turn lane: no through or passing use

> WHEN a road has a SHARED LEFT-TURN LANE, the DRIVER MUST NOT use the SHARED LEFT-TURN LANE for passing or as a through-traffic lane.

### S2-023. Actor DRIVER is defined as a turning driver, but the rule targets drivers who are not turning

*vocabulary* · major · medium confidence

The vocabulary defines DRIVER as "The person operating a motor vehicle who is making, or preparing to make, a turn." This rule forbids using the lane "for passing or as a through-traffic lane". A driver doing either is, by definition, not making or preparing a turn. Read strictly, the actor excludes exactly the drivers the prohibition is meant for. The handbook addresses every vehicle on the road: 6.149: "The center lane is only used for vehicles turning left, and should never be used for passing or moving through traffic."

- Fix: Use an actor that covers any driver on the road, for example "DRIVER of any vehicle on a road with a SHARED LEFT-TURN LANE". Alternatively, define a general term such as MOTORIST ("any person driving a motor vehicle") and set actor to "MOTORIST". The statement then reads: "WHEN a road has a SHARED LEFT-TURN LANE, the MOTORIST MUST NOT use the SHARED LEFT-TURN LANE for passing or as a through-traffic lane."
- **Proposed triage: fixed under S2-017** (a0 M2 reopened).

### S2-024. Requirement strength rests on the sign, but the condition also covers lanes marked only by pavement markings

*strength* · minor · low confidence

Both text passages use advisory wording. 6.149: "should never be used for passing or moving through traffic". 6.195: "The center lane should never be used for passing or as a through-traffic lane." The note upgrades the rule to REQUIREMENT because the CENTER LANE ONLY sign is regulatory (6.115: "Drivers must obey all regulatory signs…"). However, the condition "a road has a SHARED LEFT-TURN LANE" also covers lanes shown only by pavement markings (6.194, 6.195). For those lanes the handbook's wording is "should never". Note also that 6.115 introduces a table of "regulatory and warning signs", so the blocks shown do not explicitly classify this sign as regulatory. The note does disclose the reasoning.

- Fix: Either add the sign to the condition ("WHEN a road has a SHARED LEFT-TURN LANE marked by a CENTER LANE ONLY sign") and keep MUST NOT, with a separate ADVICE/SHOULD NOT rule citing 6.195 and 6.194 for marked lanes; or record the whole rule as ADVICE with modal SHOULD NOT, and note that a regulatory sign may make it mandatory.
- **Proposed triage: not an error, no change.** The note gives the reason for the strength: the lane is the one the regulatory sign marks (6.149, 6.149-f1, 6.115). Low confidence: the handbook does not say that pavement markings alone must be obeyed, and where only markings show the lane its wording is "should never" (6.195). The alternative is the split the finding suggests: REQUIREMENT where the sign is posted, and an ADVICE rule for a lane marked only on the pavement.

## TURN-SIGN-09: When to enter the shared left-turn lane

> WHEN intending to turn left from a road with a SHARED LEFT-TURN LANE, the DRIVER SHOULD enter the SHARED LEFT-TURN LANE only at a point where the vehicle will have time to slow down or stop to make a safe left turn.

### S2-025. Vague word "safe" not listed in vague_terms

*vague terms* · minor · medium confidence

The statement says the driver should enter the lane where there is time to slow down or stop "to make a safe left turn". The word "safe" sets no measurable standard: it does not say what makes a left turn safe. Only "have time to slow down or stop" is listed in vague_terms. The handbook's own wording carries the same vagueness, in 6.149: "…time to slow down or stop to make a safe left turn".

- Fix: Add to vague_terms: {"term": "safe left turn", "explanation": "no criterion given for what makes the turn safe"}.
- **Proposed triage: fix, in a changed form.** Add {"term": "safe left turn", "explanation": "no criteria given"}.

### S2-026. Sign image 6.149-f1 not cited

*citation* · minor · low confidence

Block 6.149 is a table row whose text explains the CENTER LANE / ONLY two-way left-turn sign shown in figure 6.149-f1. The sign identifies the SHARED LEFT-TURN LANE the rule refers to, and it is a cue the driving model can recognize. The rule cites the row 6.149 but not the image inside it, while it does cite the pavement-marking figure 6.194.

- Fix: Change evidence to ["6.149", "6.149-f1", "6.193", "6.194", "6.194-c"].
- **Proposed triage: fix as proposed.** The sign in the same table row identifies the lane, as on SIGN-08.

## TURN-SIGN-10: T-intersection arrow sign

> WHEN approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow, the DRIVER MUST turn left or right and be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary.

### S2-027. Two separate duties are merged into one rule

*rule splitting* · minor · medium confidence

The action "turn left or right and be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary" joins two different duties from 6.90. The first is a firm requirement: "…must turn left or right." The second is a hedged command: "Be prepared to yield the right-of-way at the intersection if necessary." Putting them in one rule makes the conditional yielding read with the same force as the mandatory turn. A checker also cannot tell which duty was broken.

- Fix: Split into two rules. (1) TURN-SIGN-10: force REQUIREMENT, when "approaching a T intersection marked by a yellow sign with a double-headed horizontal arrow", DRIVER MUST "turn left or right". (2) A new rule: force INSTRUCTION, same condition, DRIVER MUST "be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary", with vague term "if necessary". Both cite 6.90 and 6.90-f1. Both can keep the 6.266/6.267 penalty.
- **Proposed triage: rejected, no change.** This re-raises a0 P1: both duties hold in the same situation, and the warning-sign violation (6.266) makes the whole instruction a requirement.

### S2-028. Penalty omits the misdemeanor classification

*penalty* · minor · medium confidence

6.267 says: "The offense is a misdemeanor punishable by a fine of $1 to $200. Fines double in a construction or maintenance work zone when workers are present…" The penalty field gives only the fine. It leaves out that the offense is a misdemeanor, and it shortens "construction or maintenance work zone" to "work zone".

- Fix: penalty: "Misdemeanor; fine of $1 to $200, doubled in a construction or maintenance work zone when workers are present."
- **Proposed triage: not an error, no change.** task.md asks for the penalty "in a few words"; the fine and its doubling are the penalty.

### S2-029. Note refers to another rule by a non-standard id

*note* · minor · low confidence

The note says "SIGN-12 states the duty to stop and yield at a T intersection." The ids in this rule set use the form TOPIC-GROUP-NN, such as TURN-SIGN-10, so "SIGN-12" is an incomplete reference.

- Fix: Write the full id, e.g. "TURN-SIGN-12 states the duty to stop and yield at a T intersection."
- **Proposed triage: fix as proposed.** Same as S2-007.

## TURN-SIGN-12: Stop and yield at a T intersection

> WHEN approaching a T intersection on the street that ends there, the DRIVER MUST stop and YIELD the RIGHT-OF-WAY to vehicles on the through street.

### S2-030. Right-of-way rule filed under the SIGN group

*numbering* · minor · medium confidence

The rule is numbered TURN-SIGN-12, but nothing in it involves a sign. The cited text is a right-of-way rule from the T-Intersection section of the Right-of-Way chapter. 5.23: "When approaching an intersection of a through street traveling from a street that ends at the intersection, you must stop and yield the right-of-way…". No sign is mentioned and figure 5.24 shows none. Filing it under SIGN misclassifies the rule, and the note's pointer to the warning-sign rule (SIGN-10) seems to be the only reason for the grouping.

- Fix: Move the rule to a right-of-way or intersection group (for example TURN-ROW-nn or TURN-INT-nn) and renumber it. In the note, drop the cross-reference to SIGN-10 or keep it only as a pointer.
- **Proposed triage: rejected, no change.** This re-raises a0 M7.1, which placed the rule at the end of SIGN, next to SIGN-10. The group does not change what the rule says, and a new group would renumber SIGN-13.

### S2-031. Note relies on block 6.90, which is not cited

*citation* · minor · low confidence

The rule's link to turning rests on the note's claim that "a driver on the street that ends must turn left or right (6.90)". Block 6.90 is not in `evidence`, and none of the cited blocks (5.23, 5.24, 5.4, 5.5) say that a turn is required. As cited, the rule has no support for its connection to the turning topic.

- Fix: Add "6.90" to `evidence` if that block states that the driver must turn. Otherwise remove that claim from the note.
- **Proposed triage: not an error, no change.** Something mentioned only in a note needs no citation; 6.90 is cited by TURN-SIGN-10, which the note points to. The rule itself rests on 5.23.

## TURN-SIGN-13: Crossover sign

> WHEN a "Crossover" sign marks a place on a divided highway, the DRIVER MAY cross over to the other side of the divided highway there.

### S2-032. Arrow direction shown on the sign is left out of the rule

*completeness* · minor · medium confidence

The sign image 6.145-f1 shows "CROSSOVER" with a left-pointing arrow, which shows the direction of the crossover. The rule only says the DRIVER "MAY cross over to the other side of the divided highway there". The arrow appears only in the note ("The sign shows a left arrow"), so a model reading the statement learns neither which way the crossover lies nor that the arrow tells it. 6.145 itself says only: "This sign marks a place where you may cross over to the other side of the divided highway."

- Fix: Change action to: "cross over to the other side of the divided highway there, in the direction shown by the sign's arrow". Update the statement to match. Note that the arrow is shown only in the image 6.145-f1.
- **Proposed triage: not an error, no change.** On a divided highway the other side is on the driver's left, which is what the arrow shows; the note gives it.

## TURN-PROC-01: Decide early; no last-minute turns

> WHEN approaching a turning point, the DRIVER MUST decide on the turn before reaching the turning point rather than making a last-minute turn.

### S2-033. The explicit "never" prohibition is softened into a "rather than" clause

*form* · minor · medium confidence

Block 7.58 contains two commands: "Decide before you get to the turning point" and "Never make a last minute turn; it is dangerous." The rule keeps only the first as its obligation and tucks the second into "rather than making a last-minute turn". This reads as a comparison, not as the absolute prohibition the handbook states. A driving model could take it to mean only that it must decide early, not that it must not make a last-minute turn even when it failed to decide in time (for example, by abandoning the turn instead).

- Fix: Set "action" to "decide on the turn before reaching the turning point, and never make a last-minute turn". The statement then reads: "WHEN approaching a turning point, the DRIVER MUST decide on the turn before reaching the turning point, and never make a last-minute turn." Alternatively, split it into two rules. The first is "WHEN approaching a turning point, the DRIVER MUST decide on the turn before reaching the turning point." The second is "WHEN approaching a turning point, the DRIVER MUST NOT make a last-minute turn." Both are INSTRUCTION and cite 7.58.
- **Proposed triage: fix, in a changed form.** The a0 M1 pattern, positive phrase first and negated phrase last: "…the DRIVER MUST decide on the turn before reaching the turning point, and not make a last-minute turn."

## TURN-PROC-03: Get into the proper lane early

> WHEN preparing to turn, the DRIVER MUST move into the proper lane as soon as possible.

### S2-034. Note omits the related rules stated in the same block

*note* · minor · medium confidence

Block 7.60 says more than this rule captures: "…The faster the traffic is moving, the sooner you should move into the proper lane. If you cannot get into the proper lane within one-half block before turning, do not turn, and continue straight ahead." The first sentence is ADVICE that qualifies "as soon as possible". The second is a separate INSTRUCTION with a concrete limit of one-half block. The rule's `note` is empty, so a checker cannot see that these parts of the block were handled as separate rules. The vague-term explanation "no distance given" also leaves out the handbook's own guidance that faster traffic means moving over sooner. This does not change what the rule requires.

- Fix: Set `note` to: "Block 7.60 also advises moving into the proper lane sooner the faster traffic is moving (separate ADVICE rule), and instructs not to turn but to continue straight ahead if the proper lane cannot be reached within one-half block before the turn (separate INSTRUCTION rule)." Change the vague-term explanation for "as soon as possible" to: "no distance given; handbook only says sooner in faster traffic".
- **Proposed triage: not an error, no change.** The other sentences of 7.60 are TURN-PROC-04 and TURN-PROC-05. A note need not point to every rule from the same block.

## TURN-PROC-04: Faster traffic: change lanes sooner

> WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving.

### S2-035. The block's 'as soon as possible' command is weakened to comparative advice

*strength* · minor · low confidence

Block 7.60 opens with a plain command: 7.60: "Move into the proper lane as soon as possible." It then refines it as advice: "The faster the traffic is moving, the sooner you should move into the proper lane." The rule keeps only the softer comparative sentence ("SHOULD move into the proper lane sooner the faster the traffic is moving"). It does not mention the INSTRUCTION-level duty to move over as soon as possible, and its note does not say how the two sentences relate. If no other rule captures the command, a driving model reading this rule alone would treat early lane positioning as optional, and only as speed-dependent advice. The instructions say that when the same rule is worded at two strengths, the stronger wording is recorded and the note says so.

- Fix: Check whether a separate INSTRUCTION rule exists for 7.60's first sentence. If it does, set note to: "Elaborates the INSTRUCTION in the same block to move into the proper lane as soon as possible; this sentence is worded as advice ('should')." If it does not, add that rule: force INSTRUCTION, modal MUST, statement "WHEN preparing to turn, the DRIVER MUST move into the proper lane as soon as possible.", vague_terms ["proper lane", "as soon as possible"], evidence ["7.60"].
- **Proposed triage: not an error, no change.** TURN-PROC-03 records 7.60's command to move into the proper lane as soon as possible.

## TURN-PROC-05: Cannot reach proper lane: go straight

> WHEN preparing to turn AND the DRIVER cannot get into the proper lane within one-half block before the turn, the DRIVER MUST continue straight ahead, and not make the turn.

### S2-036. "one-half block" is not listed as a vague term

*vague terms* · minor · medium confidence

The rule keeps the handbook's distance "within one-half block before the turn" (7.60: "If you cannot get into the proper lane within one-half block before turning…"). A block has no fixed length, so this is not a measured distance like "30 metres". The driving model cannot tell how far before the turn the lane change must be done. Only "proper lane" is listed in vague_terms.

- Fix: Add to vague_terms: {"term": "within one-half block before the turn", "explanation": "block length varies; no distance in metres given"}.
- **Proposed triage: not an error, no change.** task.md: numbers the handbook gives are not vague; keep their units. "one-half block" is the handbook's own measure. Low confidence.

## TURN-PROC-07: Slow down at least 100 feet from the corner

> WHEN approaching a corner to turn right or left, the DRIVER MUST slow down beginning at least 100 feet from the corner, to a reasonable turning speed before making the turn.

### S2-037. "beginning at least 100 feet" reads more into the handbook than it says

*faithfulness* · minor · medium confidence

Both cited procedure blocks say only to slow down at least 100 feet from the corner. 7.67: "…slow down at least 100 feet from the corner." 7.74: "…slow down at least 100 feet from the corner." The rule says "slow down beginning at least 100 feet from the corner". The handbook wording leaves open whether 100 feet is where slowing starts. The rule settles that question without saying so in the note.

- Fix: Set action to "slow down at least 100 feet from the corner, to a reasonable turning speed before making the turn" and update statement to match. Alternatively, keep "beginning" and add to note: "The handbook says 'slow down at least 100 feet from the corner'; read here as starting to slow at that distance."
- **Proposed triage: fix as proposed** (the first form: "beginning" is dropped).

### S2-038. General slow-down step from 7.62 is narrowed to corner turns

*scope* · minor · low confidence

7.62 states a general turning step that is not limited to corners: "Slow down to a reasonable turning speed prior to making the turn." The rule merges it with the corner-specific 100-foot steps under the condition "approaching a corner to turn right or left". As written, the reasonable-turning-speed requirement does not cover other turns, such as U-turns or turns into driveways, unless another rule states it.

- Fix: Make sure 7.62 also stands as its own rule: "WHEN about to make a turn, the DRIVER MUST slow down to a reasonable turning speed before making the turn." Then limit this rule to the 100-foot step (evidence 7.67, 7.74), or note that 7.62 applies to all turns.
- **Proposed triage: not an error, no change.** The turning steps that include 7.62 describe a turn at an intersection (7.61: "close enough to the intersection"), which is PROC-07's corner. Low confidence.

## TURN-PROC-08: No braking or clutch during the turn

> WHEN in the middle of a turn, the DRIVER MUST NOT use the brake or clutch.

### S2-039. "In the middle of a turn" narrows the handbook's "while turning"

*fidelity* · minor · medium confidence

The handbook says 7.62: "Don't use the brake or clutch while turning." That covers the whole turn. The rule's condition, "in the middle of a turn", can be read as only the midpoint of the turn. A model could then conclude that braking or using the clutch is allowed at the start or end of the turn, which the handbook does not say.

- Fix: Set when to "making a turn" and statement to "WHEN making a turn, the DRIVER MUST NOT use the brake or clutch."
- **Proposed triage: fix as proposed.**

## TURN-IND-01: Signal at least 100 feet before turning

> WHEN about to make a turn, the DRIVER MUST signal continuously for at least 100 feet before turning.

### S2-040. Direction of the signal is not stated

*completeness* · minor · medium confidence

The action says only "signal continuously for at least 100 feet before turning". It does not say which signal to give. The cited turning steps are specific: 7.61: "Give the proper turn signal…"; 7.67: "Use your right turn signal…"; 7.74: "Use the left turn signal…". A driving model reading only this rule is not told that the signal must match the direction of the turn, even though three of the cited blocks say so.

- Fix: Change action to "signal continuously in the direction of the turn for at least 100 feet before turning". The statement becomes: "WHEN about to make a turn, the DRIVER MUST signal continuously in the direction of the turn for at least 100 feet before turning."
- **Proposed triage: fix, in a changed form.** Action: "signal the direction of the turn continuously for at least 100 feet before turning", from 7.61's "proper turn signal" and 7.67, 7.74. Medium confidence: "signal" before a turn can already be read as the turn's own signal.

## TURN-IND-03: Visible, timely signals

> WHEN signaling a turn, the DRIVER MUST make sure the signal can be easily seen by others and give it in plenty of time.

### S2-041. Vague-term explanation relies on a '100-foot rule' not in the cited block

*vague_terms* · minor · medium confidence

The explanation for "in plenty of time" reads "no time given beyond the 100-foot rule". The only cited block, 7.11, mentions no distance: "Always make sure your signals can be easily seen by others, and signal in plenty of time." A reader of this rule and its evidence cannot check the 100-foot reference. It also hints at a quantitative requirement that the rule neither states nor cites.

- Fix: Change the explanation to: {"term": "in plenty of time", "explanation": "no time or distance given"}. If the handbook gives a minimum signalling distance elsewhere, cite that block and mention it in the note, e.g. "See the separate rule on the minimum signalling distance."
- **Proposed triage: not an error, no change.** The 100-foot minimum is TURN-IND-01's rule. Something mentioned only in a vague-term explanation needs no citation.

## TURN-IND-05: Holding a hand signal

> WHEN using a hand signal for a turn, the DRIVER MUST hold the signal until close enough to the intersection for others to know the intention, and not hold it while making the turn.

### S2-042. A MUST NOT prohibition is folded into a MUST rule

*grammar/modal* · minor · medium confidence

The block gives two separate commands: 7.61: "hold the signal until you are close enough to the intersection for others to know your intention" and "Do not hold the signal while making the turn; you need both hands on the wheel." The rule puts both into one action under modal MUST: "MUST hold the signal until close enough … and not hold it while making the turn". The negated half sits inside a MUST action, so the `modal` field does not show that part of the rule is a prohibition. A program reading the modal will miss it. The grammar expects one modal per rule.

- Fix: Split into two rules, both citing 7.61. TURN-IND-05: modal "MUST", when "using a hand signal for a turn", action "hold the signal until close enough to the intersection for others to know the intention", statement "WHEN using a hand signal for a turn, the DRIVER MUST hold the signal until close enough to the intersection for others to know the intention.", vague_terms [{"term": "close enough", "explanation": "no distance given"}]. TURN-IND-06: modal "MUST NOT", when "making a turn", action "hold a hand signal", statement "WHEN making a turn, the DRIVER MUST NOT hold a hand signal.", note "Reason given: both hands are needed on the wheel."
- **Proposed triage: rejected, no change.** The a0 M1 pattern: a positive and a negated phrase for the same situation in one MUST action, positive first and negated last.

## TURN-IND-07: Working signal lights at night

> WHEN signaling a turn during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly.

### S2-043. Condition ties the light check to the moment of signaling

*condition* · minor · medium confidence

The rule says "WHEN signaling a turn during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly." The handbook does not link the check to the moment of signaling. 7.12: "Hand and arm signals are usually difficult to see during non-daylight hours, so it is important to make sure your signal lights are working properly." The advice is general: make sure the lights work, because hand and arm signals are hard to see in the dark. A driver cannot sensibly check the lights while signaling a turn. The handbook also does not limit the advice to turn signals. Framing the condition as the act of signaling misplaces when the driver should act.

- Fix: Set when: "driving during non-daylight hours". Set action: "make sure the turn signal lights are working properly". Statement: "WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the turn signal lights are working properly." Add to note: "The handbook states this for signaling in general; it is limited here to turn signals for the turning topic."
- **Proposed triage: fix, in a changed form.** when: "driving during non-daylight hours". The action keeps the handbook's "signal lights": "WHEN driving during non-daylight hours, the DRIVER SHOULD make sure the signal lights are working properly." The note is unchanged.

## TURN-IND-08: Signal the right turn out of a roundabout

> WHEN exiting a roundabout, the DRIVER MUST make a right turn out of the circle using the turn signal.

### S2-044. Signal requirement from the single-lane paragraph is applied to every roundabout

*scope* · major · medium confidence

The rule's condition is "exiting a roundabout", so it applies to every roundabout. The only cited block that mentions the turn signal is limited to single-lane roundabouts: 10.94: "Single-lane roundabout: … Make a right turn by using your turn signal when exiting the circle." The general block 10.92 says only "…and then make a right turn to exit the roundabout" and does not mention signalling. The cited blocks therefore support the signal requirement only for single-lane roundabouts. For any other roundabout, the requirement is not supported by its citations.

- Fix: Restrict the condition: when = "exiting a single-lane roundabout"; statement = "WHEN exiting a single-lane roundabout, the DRIVER MUST make a right turn out of the circle using the turn signal." Alternatively, keep the general wording only if a block stating the signal requirement for other roundabouts is cited. Either way, add a note: "Signal requirement stated in the single-lane roundabout paragraph (10.94); 10.92 states the right-turn exit without mentioning a signal."
- **Proposed triage: fix, in a changed form.** The rule holds for every roundabout: 10.96 says multi-lane roundabouts "Go through the same steps as a single-lane roundabout". 10.96 is added to the evidence, and the note says: "10.94 gives the turn signal for a single-lane roundabout; 10.96 applies the same steps to multi-lane roundabouts."

### S2-045. Which turn signal to use is left implicit

*clarity* · minor · low confidence

The action "using the turn signal" does not say which signal. A driving model reading only this rule may not know that the right-turn signal is meant. The handbook (10.94) ties the signal to the right turn: "Make a right turn by using your turn signal".

- Fix: action = "make a right turn out of the circle, signalling the right turn with the turn signal"; update the statement to match.
- **Proposed triage: not an error, no change.** The action says the turn is a right turn, so the turn signal is the one for that turn.

## TURN-IND-09: Cyclist turn signals

> WHEN about to turn, the CYCLIST MUST signal a right turn with the left arm pointing up or the right arm pointing horizontally, and signal a left turn with the left arm pointing horizontally.

### S2-046. One condition covers two direction-specific signals, so the action reads as doing both

*clarity* · minor · medium confidence

The rule's condition is "about to turn", with no direction. The action then joins two signals with "and": "signal a right turn with the left arm pointing up or the right arm pointing horizontally, and signal a left turn with the left arm pointing horizontally". Read literally, a cyclist about to turn must give both the right-turn and the left-turn signal. The handbook ties each signal to its own direction. 14.12: "Using either their left arm pointing up or their right arm pointed horizontally to signal a right turn." 14.13: "Using their left arm pointed horizontally to signal a left turn." A model reading only this rule has to work out which signal applies to which turn. The rule is still faithful in substance.

- Fix: Split the rule into two, one per turn direction, each still citing 14.11.

TURN-IND-09: when "about to turn right"; action "signal the turn with the left arm pointing up or the right arm pointing horizontally"; statement "WHEN about to turn right, the CYCLIST MUST signal the turn with the left arm pointing up or the right arm pointing horizontally."; evidence ["14.11", "14.12"].

TURN-IND-10: when "about to turn left"; action "signal the turn with the left arm pointing horizontally"; statement "WHEN about to turn left, the CYCLIST MUST signal the turn with the left arm pointing horizontally."; evidence ["14.11", "14.13"].

Alternatively, keep one rule with the condition "about to turn right OR about to turn left" and the action "signal a right turn with … and a left turn with …", which makes clear that each signal goes with its own turn.

- **Proposed triage: fix, in the first form.** The two signals hold in different situations, a right turn and a left turn, so they are split. IND-09 keeps the right turn: "WHEN about to turn right, the CYCLIST MUST signal the turn with the left arm pointing up or the right arm pointing horizontally.", evidence 14.11, 14.12. **TURN-IND-10**, added at the end of IND, holds the left turn: "WHEN about to turn left, the CYCLIST MUST signal the turn with the left arm pointing horizontally.", evidence 14.11, 14.13. Both stay REQUIREMENT (14.11: "Bicyclists must signal a turn").

## TURN-RT-03: Keep close to the right edge

> WHEN making a right turn, the DRIVER MUST keep as close as possible to the right edge of the road, without swinging wide into the far lanes.

### S2-047. 'far lanes' misdescribes what the diagram shows

*faithfulness* · minor · medium confidence

The action adds "without swinging wide into the far lanes", based on figure 7.71 (caption 7.71-c: "Incorrect right turn"). In the diagram, the incorrect path swings out across the dashed centre line of the cross street into the upper half, which is the side for opposing traffic, before drifting back. The correct path stays in the near (lower) lane. "the far lanes" does not say whether it means far lanes going the same way or the opposing side. A driving model could read it either way. The note also says the path "ends in a far lane", but the drawn path crosses the centre line rather than simply ending in a far same-direction lane.

- Fix: Change the action to: "keep as close as possible to the right edge of the road, without swinging wide across the cross street". Change the note to: "The 'without swinging wide' part rests on figure 7.71, captioned 'Incorrect right turn', which shows a path that swings out across the centre line of the cross street instead of turning into the nearest lane."
- **Proposed triage: fix, with a changed note.** Viewed enlarged, the figure shows the incorrect path swinging out across the dashed line in the middle of the cross street, as the finding says. Action: "keep as close as possible to the right edge of the road, without swinging wide across the cross street". Note: "The 'without swinging wide' part rests on the diagram 7.71, captioned 'Incorrect right turn', which shows a path that swings out across the dashed line in the middle of the cross street instead of turning into the nearest lane."

### S2-048. 'swinging wide' is vague but not listed

*vague terms* · minor · medium confidence

The diagram-based phrase "without swinging wide" leaves open how far out a turn may go before it counts as swinging wide. The handbook gives no measure, only a drawing. The phrase is in the statement but missing from vague_terms; only "as close as possible" is listed.

- Fix: Add to vague_terms: {"term": "swinging wide", "explanation": "no distance or lane limit given; shown only by a diagram"}.
- **Proposed triage: fix as proposed.**

## TURN-LT-04: Yield to oncoming traffic

> WHEN turning left, the DRIVER MUST YIELD the RIGHT-OF-WAY to ONCOMING TRAFFIC.

### S2-049. Note cites rule ids in a non-standard form

*note* · minor · medium confidence

The note says "SIG-05 and SIG-06 state the same duty on a steady green light and a flashing yellow arrow." These are not full ids in the required TOPIC-GROUP-NN form (for example TURN-SIG-05), so a checker cannot tell which rules are meant. The same blocks, 6.24 and 6.16, are already cited by this rule. This makes the overlap between the rules hard to trace.

- Fix: Write the full rule ids in the note, e.g. "TURN-SIG-05 and TURN-SIG-06 state the same duty on a steady green light (6.24) and a flashing yellow arrow (6.16)." Alternatively, drop the cross-reference.
- **Proposed triage: fix as proposed.** Same as S2-007.

### S2-050. Note refers to a 'Table 14' not identified in the cited blocks

*note* · minor · low confidence

The note says "The penalties are the general ones for failure to yield in Table 14." The cited rows 5.4 and 5.5 do not show any table number. Row 5.5 ("Driver causes serious bodily injury to another") also does not mention failure to yield on its own, so reading it as a failure-to-yield penalty depends on the table context. That dependence should be stated rather than given as an unverifiable table name.

- Fix: Change the note to: "The penalties are the general failure-to-yield penalties from the right-of-way chapter's penalty table (rows 5.4 and 5.5); row 5.5 continues row 5.4's failure-to-yield offence."
- **Proposed triage: fix, in a changed form.** The table's caption 5.2 ("Table 14: Penalties for Failure to Yield Right-of-Way") is cited just before 5.4 on the four rules that keep this penalty (SIG-05, SIG-06, LT-04, SIGN-12; SIG-03 loses it under S2-004). It names the table and ties row 5.5 to failure to yield; task.md lists table captions as citable blocks. The note keeps "Table 14".

## TURN-LT-05: Complete the left turn right of the center line

> WHEN completing a left turn, the DRIVER SHOULD turn to the right of the center line of the road being entered, into the lane in which it will interfere the least with other traffic.

### S2-051. Unclear pronoun "it" in the action

*clarity* · minor · medium confidence

The action says "into the lane in which it will interfere the least with other traffic". "It" has no clear antecedent: it could be read as the center line or the road being entered rather than the driver's vehicle. The handbook says the driver: 7.76: "…by entering the lane in which you will interfere the least with other traffic."

- Fix: Set action to: "turn to the right of the center line of the road being entered, into the lane in which the DRIVER will interfere the least with other traffic". Update statement to match: "WHEN completing a left turn, the DRIVER SHOULD turn to the right of the center line of the road being entered, into the lane in which the DRIVER will interfere the least with other traffic."
- **Proposed triage: fix as proposed.**

## TURN-LT-06: Lane change after a left turn

> WHEN the left turn has been completed, the DRIVER MAY signal and change lanes if necessary.

### S2-052. Condition refers to "the left turn" as if already introduced

*clarity* · minor · low confidence

The condition "the left turn has been completed" uses a definite article for a turn the rule never introduces, and does not say who completed it. The instructions require each rule to stand on its own. Block 7.77 says "Once you have completed your left turn…", which is the driver's own turn.

- Fix: when: "the DRIVER has completed a left turn"; statement: "WHEN the DRIVER has completed a left turn, the DRIVER MAY signal and change lanes if necessary."
- **Proposed triage: fix as proposed.**

### S2-053. DRIVER definition does not cover a driver who has finished turning

*vocabulary* · minor · low confidence

DRIVER is defined as the person "who is making, or preparing to make, a turn". This rule applies only after the turn "has been completed", so under a strict reading of the definition the actor is no longer a DRIVER.

- Fix: Broaden the vocabulary entry. DRIVER: "The person operating a motor vehicle."
- **Proposed triage: fixed under S2-017** (a0 M2 reopened).

## TURN-LT-07: Left turn from a one-way onto a two-way street

> WHEN turning left from a one-way street onto a two-way street, the DRIVER SHOULD turn from the left lane into the right lane moving in the same direction.

### S2-054. Ambiguous target lane: "the right lane moving in the same direction"

*clarity* · minor · low confidence

The action copies the handbook wording almost verbatim. 7.80 says: "…turn from the left lane into the right lane, moving in the same direction." The rule drops the comma: "turn from the left lane into the right lane moving in the same direction". It never says what "the same direction" is the same as. A driving model could read "the right lane" as the rightmost lane of the whole two-way street. In 7.81 that is the lane for the opposite direction. The diagram 7.81 shows the vehicle ending in the lane that carries traffic in its new direction of travel. The note explains this, but the statement itself remains open to the wrong reading.

- Fix: Set action to: "turn from the left lane of the one-way street into the right-hand lane of the lanes carrying traffic in the DRIVER's new direction of travel". Update the statement to match: "WHEN turning left from a one-way street onto a two-way street, the DRIVER SHOULD turn from the left lane of the one-way street into the right-hand lane of the lanes carrying traffic in the DRIVER's new direction of travel."
- **Proposed triage: not an error, no change.** The rule reads "the right lane moving in the same direction", and the note says what the diagram shows: the turn ends in the lane carrying traffic in the new direction ([7.81](../../../handbooks/tx/images/p046-03.png), checked enlarged).

## TURN-LT-08: Left turn from a two-way onto a one-way street

> WHEN turning left from a two-way street onto a one-way street, the DRIVER MUST enter the street in the lane in which it will interfere the least with other traffic.

### S2-055. Pronoun "it" has no clear referent

*wording* · minor · medium confidence

The action reads "enter the street in the lane in which it will interfere the least with other traffic". The actor is the DRIVER, so "it" has no clear antecedent; it could mean the driver, the vehicle or the street. The handbook says "you": 7.83: "enter the street in the lane in which you will interfere the least with other traffic."

- Fix: Set action to "enter the one-way street in the lane in which the DRIVER will interfere the least with other traffic". Set statement to "WHEN turning left from a two-way street onto a one-way street, the DRIVER MUST enter the one-way street in the lane in which the DRIVER will interfere the least with other traffic."
- **Proposed triage: fix as proposed.**

### S2-056. Note may misdescribe the diagram

*note* · minor · low confidence

The note says "The diagram shows paths into either lane of the one-way street." In figure 7.84, one dashed path appears to curve left into a lane of the westbound one-way street. The other appears to run straight ahead into the cross street, not into a second lane. If so, the note overstates what the figure shows about the choice of lane.

- Fix: Re-check figure 7.84 and describe it as drawn. If it shows one left-turn path, use: "The diagram shows a vehicle on a two-way street turning left into a lane of a one-way street; it does not say which lane to choose."
- **Proposed triage: not an error, no change.** Viewed enlarged, [7.84](../../../handbooks/tx/images/p047-01.png) shows two left-turn paths, one into each lane of the one-way street, and a third path straight ahead. The note is right.

## TURN-USER-02: Look for motorcycles when turning left across traffic

> WHEN making a left turn across lanes of approaching traffic, the DRIVER MUST look carefully in all directions for approaching MOTORCYCLES.

### S2-057. Note does not say the left-turn condition is inferred from the preceding sentence

*note* · minor · medium confidence

In 10.158, the look instruction is a sentence of its own: "Look carefully in all directions for approaching motorcyclists." The rule limits it to left turns ("WHEN making a left turn across lanes of approaching traffic") only because it follows "Be careful when making left turns across lanes of approaching traffic." That reading is reasonable, but it is an inference from where the sentence sits, and the note does not say so. The instructions ask that wording which could be read two ways be flagged in `note`. The current note mentions only the separate "be careful" advice.

- Fix: Set note to: "The look instruction in 10.158 directly follows 'Be careful when making left turns across lanes of approaching traffic'. It is read as applying to that situation, although it could also be read as general advice about motorcyclists. The same block also advises being careful in this situation (ADVICE)."
- **Proposed triage: fix, in a changed form.** Note: "In 10.158 the instruction to look follows 'Be careful when making left turns across lanes of approaching traffic', and is read as applying to that situation; it could also be read as general. The same block also advises being careful in this situation."

## TURN-USER-03: Do not trust a motorcycle's turn signal

> WHEN a MOTORCYCLE shows a flashing turn signal AND the DRIVER intends to proceed in a way that depends on the MOTORCYCLE turning, the DRIVER MUST wait to be sure the MOTORCYCLE is going to turn before proceeding.

### S2-058. Vague wait criterion not listed in vague_terms

*vague terms* · minor · medium confidence

The action "wait to be sure the MOTORCYCLE is going to turn before proceeding" leaves the judgement to the driver. The handbook gives no cue for when a driver can be sure (10.158: "Wait to be sure the motorcycle is going to turn before you proceed."). Yet `vague_terms` is empty.

- Fix: Set vague_terms to [{"term": "to be sure the MOTORCYCLE is going to turn", "explanation": "no cue given for when the turn is certain (e.g., lean, slowing, wheel direction)"}].
- **Proposed triage: fix, in a changed form.** Add {"term": "to be sure the MOTORCYCLE is going to turn", "explanation": "no cue given for when the turn is certain"}.

### S2-059. Added condition is unsupported paraphrase and itself vague

*faithfulness* · minor · medium confidence

The condition "the DRIVER intends to proceed in a way that depends on the MOTORCYCLE turning" does not appear in 10.158. The block only says "Don't be fooled by a flashing turn signal… Wait to be sure the motorcycle is going to turn before you proceed." The paraphrase is a reasonable reading, but it is the extractor's interpretation, which the note does not say. It is also open-ended: it does not say what kinds of manoeuvre depend on the motorcycle turning, and it is not listed as vague.

- Fix: Keep the condition close to the handbook: when = "a MOTORCYCLE shows a flashing turn signal". Alternatively, keep the current condition, list "in a way that depends on the MOTORCYCLE turning" in vague_terms with the explanation "manoeuvres affected not specified", and add to note: "Condition on the driver's intent is inferred; the handbook says only 'before you proceed'."
- **Proposed triage: fix as proposed** (the first form). when: "a MOTORCYCLE shows a flashing turn signal", as in 10.158.

### S2-060. DRIVER definition narrows the rule to drivers who are turning

*vocabulary* · minor · low confidence

DRIVER is defined as "The person operating a motor vehicle who is making, or preparing to make, a turn." The advice in 10.158 ("Wait to be sure the motorcycle is going to turn before you proceed") applies to any driver about to proceed: for example, one pulling out across the motorcycle's path, or going straight. Under the vocabulary, this rule silently excludes such drivers.

- Fix: Use an actor that is not tied to turning, e.g. actor "DRIVER of any vehicle" with a general definition. Alternatively, add a note: "The handbook's advice applies to any driver about to proceed, not only one who is turning."
- **Proposed triage: fixed under S2-017** (a0 M2 reopened).

## TURN-USER-04: Merge with bicycle traffic before turning right

> WHEN preparing to turn right AND a CYCLIST is traveling in the same direction, the DRIVER SHOULD slow down and merge with the bicycle traffic before turning.

### S2-061. Vague merge instruction not listed in vague_terms

*vague terms* · minor · medium confidence

`vague_terms` is empty, but the action "slow down and merge with the bicycle traffic before turning" leaves the manoeuvre open. It gives no speed or amount for "slow down". It also does not say where or when to merge: behind the CYCLIST, into the bike lane or to the right edge, or how far before the turn. The handbook uses the same open wording, in 10.179: "A motorist should merge with bicycle traffic when preparing for a right turn" and in 10.188: "…should slow down and merge with the bicycle traffic…". The instructions require such judgement words to be flagged so the driving model knows the detail is left to the driver.

- Fix: Set vague_terms to [{"term": "slow down", "explanation": "no speed or amount given"}, {"term": "merge with the bicycle traffic", "explanation": "position (behind the cyclist, bike lane or road edge) and distance before the turn not given"}].
- **Proposed triage: fix as proposed.** Both entries are added: neither how much to slow down nor where to merge is given.

## TURN-USER-06: Watch for oncoming cyclists when turning left

> WHEN turning left at an intersection, the DRIVER MUST look out for oncoming CYCLISTS.

### S2-062. Condition narrowed to intersections, though the cited left-turn crash is not

*scope* · minor · medium confidence

The rule applies only "WHEN turning left at an intersection". The cited crash pattern is not limited to intersections: 10.187 says "A motorist turns left in front of oncoming bicycle traffic. Oncoming bicycle traffic is often overlooked or its speed misjudged." The general instruction in 10.186, "Be on the lookout for cyclists on the road, especially at intersections", applies everywhere, not only at intersections. Limiting the rule to intersections drops left turns into driveways, alleys and parking lots, where the same hazard exists.

- Fix: when: "turning left across the path of oncoming traffic"; statement: "WHEN turning left across the path of oncoming traffic, the DRIVER MUST look out for oncoming CYCLISTS." Add to the note: "The handbook stresses intersections in particular (10.186), but the left-turn crash it describes (10.187) is not limited to them."
- **Proposed triage: fix, in a changed form.** when: "turning left", as in 10.187. 10.186's "especially at intersections" is emphasis and stays in the note (S2-063).

### S2-063. Note does not say the rule is inferred by combining two blocks

*note* · minor · medium confidence

Neither block states this rule as written. 10.186 gives a general lookout instruction for cyclists, and 10.187 lists a common crash type. The left-turn instruction comes from joining the two. The instructions ask the note to flag "a rule inferred from two places". The current note paraphrases both blocks but does not say the left-turn obligation is an inference.

- Fix: Begin the note with: "Inferred: the general instruction in 10.186 to look out for cyclists is applied to the left-turn crash type listed in 10.187; the handbook does not state a left-turn-specific command."
- **Proposed triage: fix, in a changed form.** Note: "Inferred from two blocks: 10.186's instruction to be on the lookout for cyclists, especially at intersections, is applied to a crash it lists (10.187): a motorist turning left in front of oncoming bicycle traffic, which is often overlooked or its speed misjudged."

## TURN-USER-07: Do not pass a right-turning truck on the right

> WHEN there is a possibility that a truck ahead might make a right turn, the DRIVER MUST NOT pass the truck on the right.

### S2-064. DRIVER as defined is the turning driver, but this rule's actor is the driver behind the truck

*vocabulary* · major · high confidence

The vocabulary defines DRIVER as "The person operating a motor vehicle who is making, or preparing to make, a turn." The rule is addressed to a different driver: the one following a truck that might turn right. Block 10.123 says "don't pass a truck on the right if there is a possibility the truck might make a right turn." That driver is passing, not turning. Read with the defined meaning, the rule would bind only drivers who are themselves turning. That misstates who the prohibition applies to.

- Fix: Use an actor that fits this rule, for example "DRIVER of a vehicle following the truck". Alternatively, add a general term such as MOTORIST ("any person operating a motor vehicle", evidence []) and set actor to "MOTORIST". Then the statement reads: "WHEN there is a possibility that a truck ahead might make a right turn, the MOTORIST MUST NOT pass the truck on the right."
- **Proposed triage: fixed under S2-017** (a0 M2 reopened).

### S2-065. "truck" is not limited to the large trucks the handbook section covers

*scope* · minor · medium confidence

The cited block sits under the section "Share the Road with Trucks (Large trucks and truck-tractor combinations) > Right Turns". The rule says only "a truck", which could be read as any truck, including small pickups. Those are not the wide-turning vehicles the passage means.

- Fix: Write "a large truck or truck-tractor combination ahead" in `when` and `action`, or add a note that "truck" means large trucks and truck-tractor combinations, per the section heading.
- **Proposed triage: fix, with the note.** The note adds: "'Truck' means a large truck or truck-tractor combination, as the section heading says."

## TURN-USER-08: Cyclist preparing a left turn

> WHEN preparing for a left turn at an intersection or onto a private road or driveway, the CYCLIST MAY leave the right side of the road, change lanes and take the full lane.

### S2-066. Note does not mention 10.178's advice on following a vehicle's path

*note* · minor · medium confidence

Block 10.178 is cited, and it contains a separate ADVICE: "The bicyclists should follow the same path any other vehicle would take traveling in the same direction." The rule does not capture this advice, and the note does not say it was left out or handled elsewhere. The note also lists the motorist-chapter sources as "(10.178, 10.182)" but the evidence also cites 10.180, the block that introduces the list. A checker cannot tell why 10.178 is cited in full or where its 'should' advice went.

- Fix: Change the note to: "Combined from the motorist chapter (10.178; 10.180 with item 10.182) and the bicycle chapter (14.15 with item 14.17), which both list a left turn as an exception to riding near the right edge. 10.178 also advises that the cyclist should follow the same path any other vehicle would take; that is a separate ADVICE rule."
- **Proposed triage: fix, in a changed form.** Note: "Combined from the motorist chapter (10.178, and 10.180 with its item 10.182) and the bicycle chapter (14.15 with its item 14.17), which both list this exception to riding near the right edge. 10.178's advice to follow the same path as any other vehicle is TURN-USER-09."

### S2-067. The rule drops the setting of the keep-right duty it is an exception to

*completeness* · minor · low confidence

Both sources state the left-turn permission as an exception to a specific duty. 14.15: "A person operating a bicycle who is moving slower than the other traffic … shall ride as near as possible to the right curb or edge of the road unless: … preparing for a left turn". 10.180: "required to ride as far to the right in the lane as possible only when the lane can be shared safely … there are certain conditions that allow a bicyclist to take the full lane." The rule reads as a free-standing permission and does not say it lifts the keep-right requirement. The rule's meaning is still broadly right, but a reader loses that context.

- Fix: Add to the note: "This is an exception to the requirement (14.15, 10.180) that a cyclist moving slower than other traffic ride as near as possible to the right curb or edge of the road."
- **Proposed triage: not an error, no change.** The note already says that the permission is an exception to riding near the right edge.

## TURN-COND-01: Winter: slow before turns

> WHEN approaching a turn on snow or ice, the DRIVER SHOULD take precautions and start slowing down before reaching the turn.

### S2-068. Winter condition narrowed to 'on snow or ice'

*condition* · minor · medium confidence

The rule applies only "approaching a turn on snow or ice". The cited blocks frame these tips as winter precautions: 10.77: "Here are a few precautions you should follow during winter." Block 10.83 even warns of ice on bridges "when the rest of the pavement is clear". The handbook advises taking precautions and slowing before turns in winter generally, not only once snow or ice is already on the road. A driver on pavement that looks clear in winter, where black ice is possible, would wrongly be left out.

- Fix: when: "approaching a turn during winter driving conditions"; statement: "WHEN approaching a turn during winter driving conditions, the DRIVER SHOULD take precautions and start slowing down before reaching the turn." Add "winter driving conditions" to vague_terms with the explanation "no specific road state given".
- **Proposed triage: fix, in a changed form.** when: "approaching a turn while driving in winter", from 10.77's "during winter". No vague term: winter is not a judgement.

### S2-069. 'before reaching the turn' is vague but not listed

*vague terms* · minor · medium confidence

The action says to "start slowing down before reaching the turn" but gives no distance or speed. The handbook (10.84: "Start slowing down before you come to a turn") leaves this to the driver's judgement. Only "take precautions" is listed in vague_terms.

- Fix: Add to vague_terms: {"term": "start slowing down before reaching the turn", "explanation": "no distance or target speed given"}.
- **Proposed triage: fix as proposed.** "start slowing down" gives no distance or speed, like "slow down" in USER-04 (S2-061).

### S2-070. 'turn' is ambiguous between a bend in the road and a turning manoeuvre

*ambiguity* · minor · low confidence

The note admits that "'Turn' here may mean a bend in the road rather than a turn the driver makes", yet the rule still writes plain "turn". The DRIVER vocabulary entry is "preparing to make, a turn", which implies a manoeuvre. A driving model reading only the statement cannot tell whether the rule covers curves. The handbook's "approaching turns" (10.83) most naturally covers both.

- Fix: when: "approaching a turn or a bend in the road during winter driving conditions"; keep the note explaining that the handbook's "turns" covers both senses.
- **Proposed triage: rejected, no change.** This re-raises a0 S1 (kept, with the note). Adding "or a bend in the road" would bring bends into the turning scope.

## No findings (22 rules)

TURN-SIG-04, TURN-SIG-09, TURN-SIGN-01, TURN-SIGN-02, TURN-SIGN-03, TURN-SIGN-11, TURN-PROC-02, TURN-PROC-06, TURN-PROC-09, TURN-PROC-10, TURN-PROC-11, TURN-IND-02, TURN-IND-04, TURN-IND-06, TURN-RT-01, TURN-RT-02, TURN-LT-01, TURN-LT-02, TURN-LT-03, TURN-USER-01, TURN-USER-05, TURN-USER-09
