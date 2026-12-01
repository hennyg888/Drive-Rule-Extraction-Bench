# Atomic check (stage 2): gold_set/ca/parking/a1_format.json

Judge: anthropic/claude-opus-5-5 · run folder: `runs\20261130-221720-check-atomic-parking-a2` (requests, responses, findings.jsonl, triage.csv) · 61 rules checked, 0 failed calls · $1.2625

**72 findings** (9 major, 63 minor) in 44 rules.

**Proposed triage:** each finding has a **Proposed triage** line after its fix. The decisions follow the a0 and a1 triages, task.md, and, where the same kind of finding came up, the rulings of the finished CA overtaking gold set (`gold_set/ca/overtaking/allow_list.md`, `error_set.md`). The triage was accepted as proposed, including the judgement calls listed below. All proposed fixes have been applied to `a2_atomic.json`, which started as an exact copy of `a1_format.json`: 31 rules changed and 1 added (HILL-06), with every touched statement rebuilt from its fields. Stage 1 on `a2_atomic.json` passes all 8 checks with no format errors (62 rules, 6 vocab terms).
- 42 findings are proposed for a fix, some in a changed form, most often as a note in place of a rewrite. 30 are proposed as not an error or rejected. Many of the rejections re-raise an a0 or a1 decision without new evidence, or need a rule the atomic judge cannot see.
- Of the 9 major findings, 7 are proposed for a fix:
  - S2-004 (note only, judgement call) and S2-046 (note only);
  - S2-015 (PAR-03 cites the neighbouring steps), S2-021 (HILL-02's manual-transmission alternative), S2-027 (CURB-02's limited time), S2-031 (CURB-04 keeps "usually") and S2-064 (EMER-09's condition).
- The other 2 are proposed for rejection: S2-038 (CURB-05 holds the stopping ban, a0 M6) and S2-068 (EMER-12's inferred exception, a0 M8).
- Judgement calls:
  - S2-004: GEN-03 keeps MUST for pulling away from the curb. The alternative is the judge's split, with SHOULD for pulling away.
  - S2-031: "usually" goes into CURB-04's statement.
  - S2-043: the EV charging blocks are dropped from PROH-07.
  - S2-024: a new ADVICE rule for the curb touch.
- One rule is added: **HILL-06** (S2-024). No rule is removed, and no id changes.
- Some fixes apply beyond the rule named:
  - S2-003 gives every fact its own subject in GEN-01, GEN-04 and EMER-03.
  - S2-052's vague term also goes to NOSTP-01.
- No vocabulary entry changes.

## PARK-GEN-01: Bicycle lane use only for parking, entering or turning

> WHEN a bicycle lane runs alongside the DRIVER's lane, the DRIVER MUST NOT drive in the bicycle lane, UNLESS the DRIVER is about to park where permitted OR is entering or leaving the road OR is turning within 200 feet of an INTERSECTION.

### S2-001. Added condition narrows the prohibition to lanes next to the driver's lane

*faithfulness* · minor · medium confidence

The rule's when clause, "a bicycle lane runs alongside the DRIVER's lane", is not in the handbook. 10.72 says only: "It is illegal to drive in a bicycle lane unless you are:". The prohibition applies to any bicycle lane, but the added condition makes it depend on the lane's position relative to the driver's lane. That could exclude cases such as a bicycle lane across a turn path or one reached when entering the road.

- Fix: when: "there is a bicycle lane on the road"; statement: "WHEN there is a bicycle lane on the road, the DRIVER MUST NOT drive in the bicycle lane, UNLESS the DRIVER is parking where permitted OR the DRIVER is entering or leaving the road OR the DRIVER is turning within 200 feet of an INTERSECTION."
- **Proposed triage: fix as proposed.** "runs alongside the DRIVER's lane" is a condition phrase no cited block supports (CA overtaking a2 S2-062). The condition becomes "there is a bicycle lane on the road".

### S2-002. "about to park" changes the handbook's "Parking" exception

*faithfulness* · minor · medium confidence

10.73 lists the exception as "Parking (where permitted)." The rule says "the DRIVER is about to park where permitted". This adds a timing element the handbook does not state, and it leaves unclear whether pulling out of a parked position, or the parked state itself, is covered.

- Fix: Replace "is about to park where permitted" with "is parking where permitted".
- **Proposed triage: fix as proposed.** 10.73 says "Parking (where permitted)"; the exception becomes "the DRIVER is parking where permitted" (CA overtaking b2 S2-056: a trigger reworded away from the handbook's).

### S2-003. Exception facts lack a subject

*grammar* · minor · medium confidence

In the unless clause, "OR is entering or leaving the road OR is turning within 200 feet…", the second and third facts have no subject. The grammar requires EXCEPTION := FACT {OR FACT}, so each FACT should stand on its own.

- Fix: unless: "the DRIVER is parking where permitted OR the DRIVER is entering or leaving the road OR the DRIVER is turning within 200 feet of an INTERSECTION".
- **Proposed triage: fix as proposed.** Each fact gets its own subject. The same is done where a fact has a verb but no subject: GEN-04 (S2-006) and EMER-03 ("AND the DRIVER cannot get completely off the road").

## PARK-GEN-03: Signal before pulling to or away from the curb

> WHEN about to pull next to the curb or away from the curb, the DRIVER MUST signal.

### S2-004. MUST for pulling away from the curb rests on an unverifiable cross-reference

*strength* · major · medium confidence

The rule raises the whole statement to MUST, including "away from the curb". For pulling toward the curb, the stronger wording has support: 9.28 says "Always signal when you … stop", and 11.16 says "Activate the turn signal before pulling up to the curb". For pulling away, the only general statement in the cited blocks is advice: 9.33 "You should signal:" with 9.37 "Before pulling next to the curb or away from the curb." The note treats 11.19 as a plain command to signal when pulling away. But 11.19 only says "Repeat steps 1 and 2 to pull away from the curb", inside a straight-line backing exercise (11.14 "To back up in a straight line:"). None of the cited blocks shows that the signal step is step 1 or 2. As cited, MUST for pulling away is not supported, and the handbook's direct wording for that case is SHOULD.

- Fix: Split into two rules. (1) INSTRUCTION, MUST: when "about to pull next to the curb", "the DRIVER MUST signal", evidence ["9.28","9.33","9.37","11.16"], with a note that 9.33/9.37 say 'should' and that 9.28 and 11.16 give the plain command. (2) ADVICE, SHOULD: "WHEN about to pull away from the curb, the DRIVER SHOULD signal.", evidence ["9.33","9.37"]. Upgrade (2) to MUST only if the block listing steps 1–2 is shown to contain the signal step; in that case cite that block as well.
- **Proposed triage: fix, in a changed form: the note only; MUST stays.** a0 M7.1 recorded the stronger wording for both cases. The straight-line backing list's items are not numbered in the text, but its first two are the traffic check (11.15) and the signal (11.16), so 11.19's "Repeat steps 1 and 2 to pull away from the curb" includes signalling. The note now says so (with S2-005). Judgement call: the judge's split (MUST for pulling next to the curb, SHOULD for pulling away, from 9.33/9.37) is also defensible.

### S2-005. Backing-exercise citations are presented as a general driving rule

*citation* · minor · low confidence

11.14, 11.16 and 11.19 are steps of a straight-line backing practice procedure (11.14 "To back up in a straight line:"; 11.19 "Practice until you can keep the vehicle straight"). The note does not say that this plain command comes from a practice exercise rather than a general instruction. 11.14 adds only that context, and 11.19's relevance depends on steps that are not cited.

- Fix: Add to the note: "11.16 is a step in the straight-line backing procedure (11.14); its plain command is used as the stronger wording for pulling up to the curb." Drop 11.19 unless the step it refers to is cited.
- **Proposed triage: fix, in a changed form.** The note says the plain commands come from the straight-line backing steps (11.14), and how 11.19 refers to the signal step (S2-004). 11.19 stays cited.

## PARK-GEN-04: Check blind spots when parking or leaving a space

> WHEN about to leave a parking space OR PARALLEL PARK OR pull out from the curb, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows, turning only the head and not the whole body or the steering wheel.

### S2-006. Condition facts are fragments that depend on 'about to'

*grammar* · minor · medium confidence

The condition reads "about to leave a parking space OR PARALLEL PARK OR pull out from the curb". Only the first fact carries "about to". Taken alone, "PARALLEL PARK" and "pull out from the curb" are bare verbs, not facts. A strict reader could take them as describing the manoeuvre while it is under way, not before it. The handbook says the check comes before each action. 15.25: "Check your blind spots before you:" and 15.30–15.32: "Leave a parking space." / "Parallel park." / "Pull out from the curb."

- Fix: when: "the DRIVER is about to leave a parking space OR the DRIVER is about to PARALLEL PARK OR the DRIVER is about to pull out from the curb"; update the statement to match.
- **Proposed triage: fix as proposed.** "the DRIVER is about to leave a parking space OR the DRIVER is about to PARALLEL PARK OR the DRIVER is about to pull out from the curb".

### S2-007. 'blind spots' is a key term left undefined

*vocabulary* · minor · low confidence

The action depends on "check the blind spots", but blind spots is neither written in CAPITALS nor defined in the vocabulary. The rule itself describes how to check them (15.25: "look over your right and left shoulders out of your side windows"). It does not say which areas around the vehicle are meant, and a driving model needs to know which zones to clear.

- Fix: Add a vocabulary entry BLIND SPOT, citing the handbook block that defines it if there is one, for example "An area around the vehicle that the DRIVER cannot see in the mirrors." Then write "check the BLIND SPOTS" in the action and statement.
- **Proposed triage: rejected.** The rule says how to check the blind spots (15.25), and the finished CA overtaking gold set writes "check blind spots" in lowercase with no entry (PASS-PROC-01). task.md: "Only generate self-defined key terms as necessary."

## PARK-GEN-05: Check traffic behind when pulling in or out

> WHEN stopping to pull into a parking space OR pulling up to or away from the curb, the DRIVER MUST check traffic behind using the rearview mirror, the side mirrors and turning the head.

### S2-008. The handbook's "often" is dropped from the action

*faithfulness* · minor · medium confidence

Block 15.37 says: "Check traffic behind you often by using your rearview mirror, side mirrors, and turning your head when you:". The rule's action reads "check traffic behind using the rearview mirror, the side mirrors and turning the head" and leaves out "often". That changes a repeated check into what reads as a single check. "Often" is also a vague word that should then be listed in vague_terms. The force (INSTRUCTION, a plain command) and the modal (MUST) are correct.

- Fix: Set action to "check traffic behind often using the rearview mirror, the side mirrors and turning the head". Set statement to "WHEN stopping to pull into a parking space OR pulling up to or away from the curb, the DRIVER MUST check traffic behind often using the rearview mirror, the side mirrors and turning the head." Add to vague_terms: {"term": "often", "explanation": "no frequency or timing given"}.
- **Proposed triage: rejected.** 15.37's "often … when you:" introduces the occasions of the check; the rule's condition is one of them, so "often" adds nothing to it.

## PARK-GEN-06: Look before opening the door after parking

> WHEN the vehicle is parked AND the DRIVER is about to open the door or exit, the DRIVER MUST look carefully for passing vehicles, bicycles and motorcycles and exit only when safe.

### S2-009. Blind-spot check cited but missing from the action

*completeness* · minor · medium confidence

The rule cites 15.25 and 15.33 and its note says it "Combines 11.12 with the blind-spot check before opening the door (15.33)". Those blocks say 15.25: "To check your blind spots, look over your right and left shoulders out of your side windows… Check your blind spots before you:" and 15.33: "Open your car door." The action only says "look carefully for passing vehicles, bicycles and motorcycles". It never asks the driver to check blind spots by looking over the shoulders. Two cited blocks therefore support nothing the rule states, and the specific check the handbook gives is lost.

- Fix: Set action to: "check the blind spots by looking over the right and left shoulders, look carefully for passing vehicles, bicycles and motorcycles, and exit only when safe". Update the statement to match.
- **Proposed triage: fix as proposed.** The action becomes "check the blind spots by looking over the right and left shoulders, look carefully for passing vehicles, bicycles and motorcycles, and exit only when safe". The note also cites 15.25 for the blind-spot check.

### S2-010. "look carefully" not listed as a vague term

*vague terms* · minor · low confidence

The action keeps the handbook's words "look carefully" (11.12: "look carefully for passing vehicles, bicycles, and motorcycles"). The handbook does not say how, where or for how long to look, so the phrase leaves this to the driver's judgement. Only "when safe" is listed in vague_terms.

- Fix: Add to vague_terms: {"term": "look carefully", "explanation": "no method, direction or duration of looking given"}.
- **Proposed triage: fix as proposed.** The finished CA overtaking gold set lists "carefully" as a vague term (PASS-USER-15). Added: "look carefully", "no method, direction or duration of looking given".

## PARK-GEN-08: No children or animals in a hot vehicle

> WHEN the parked vehicle is hot, the DRIVER MUST NOT leave children or animals in the vehicle, even with a window slightly open.

### S2-011. Condition adds 'parked' to the handbook's 'hot vehicle'

*faithfulness* · minor · low confidence

The rule's condition is "the parked vehicle is hot", but the prohibition in 16.33 is about any hot vehicle: "It is dangerous and illegal to leave children or animals in a hot vehicle." The word "parked" comes from the next sentence, which gives the reason ("The temperature inside a parked vehicle can rise rapidly when it is sitting in the sun"). It is not part of the condition. In practice a vehicle with children left in it is almost always parked, so the meaning hardly changes, but the condition no longer matches the handbook's wording.

- Fix: when: "the vehicle is hot"; statement: "WHEN the vehicle is hot, the DRIVER MUST NOT leave children or animals in the vehicle, even with a window slightly open."
- **Proposed triage: rejected.** Low confidence, and the meaning is the same: a vehicle with children left in it is parked. The a0 G2 wording stays (CA overtaking allow_list, "Low confidence or too minor").

## PARK-PAR-01: Choose a long enough space and signal

> WHEN about to PARALLEL PARK, the DRIVER MUST choose a space at least three feet longer than the vehicle and turn on the signal to show the plan to park.

### S2-012. Two steps with different timing are merged into one rule

*rule structure* · minor · medium confidence

The handbook gives two separate actions at different moments. 11.4 says: "Look for a space at least three feet longer than your vehicle. When you find a space, turn on your signal…". The rule puts both under one condition, "about to PARALLEL PARK". That drops the handbook's trigger for signalling ("When you find a space"). It also lets a checker treat the space-size requirement and the signalling requirement as one unit, so failing either fails both.

- Fix: Split into two rules, both citing 11.3 and 11.4. PARK-PAR-01: when "about to PARALLEL PARK", action "look for a space at least three feet longer than the vehicle"; statement "WHEN about to PARALLEL PARK, the DRIVER MUST look for a space at least three feet longer than the vehicle." PARK-PAR-02: when "about to PARALLEL PARK AND the DRIVER has found a space", action "turn on the signal to show the plan to park"; statement "WHEN about to PARALLEL PARK AND the DRIVER has found a space, the DRIVER MUST turn on the signal to show the plan to park." Renumber the later PAR rules to follow.
- **Proposed triage: fix, in a changed form: no split.** 11.4 is one step at one strength. The action keeps the handbook's wording and trigger: "look for a space at least three feet longer than the vehicle and, once a space is found, turn on the signal to show the plan to park". No renumbering.

## PARK-PAR-02: Pull up alongside the front vehicle

> WHEN about to PARALLEL PARK AND a space has been found, the DRIVER MUST pull up alongside the vehicle in front of the space leaving about two feet between the vehicles, stop once the rear bumper is aligned with the front of the space, and keep the signal on.

### S2-013. Figure 11.6 likely illustrates finding a space, not pulling alongside

*citation* · minor · medium confidence

The rule cites figure 11.6 and the note says "Diagram 11.6 shows the vehicle stopped alongside the car ahead of the space." The figure has no caption, and its alt text is "Find a parallel parking space". That points to the find-a-space step rather than step 2 (11.5: "Pull up alongside the vehicle in front of the space…"). The image does not clearly show the two-foot gap or the rear bumper aligned with the front of the space. The note also calls it a "Diagram", a label the handbook does not give it, and so overstates what the figure supports.

- Fix: Remove "11.6" from evidence, leaving ["11.3", "11.5"], and set note to "". If the figure is kept, write the note as: "Figure 11.6 (alt text 'Find a parallel parking space', no caption) shows the vehicle beside the parked car ahead of the space; it does not show the two-foot gap or the bumper alignment."
- **Proposed triage: rejected.** Figure [11.6](../../../handbooks/ca/images/Find_a_Space-edited.png) was viewed again: it shows the blue car stopped alongside the parked car ahead of the space, which is all the note claims. task.md itself uses the word "diagram".

### S2-014. "keep the signal on" refers to a signal the rule never establishes

*clarity* · minor · medium confidence

The action says "keep the signal on", which assumes a turn signal was switched on in an earlier step. This rule does not say so and does not say which signal. The instructions require each rule to stand on its own. The handbook's "Keep your signal on" (11.5) depends on the preceding step, which is not part of this rule.

- Fix: Change the action to: "pull up alongside the vehicle in front of the space leaving about two feet between the vehicles, stop once the rear bumper is aligned with the front of the space, and keep the turn signal toward the space on". Update the statement to match, and add the note: "'Keep your signal on' assumes the turn signal was switched on when the space was found (previous step)."
- **Proposed triage: fix, in a changed form: the note only.** Note: "The signal is the one turned on when the space was found (PARK-PAR-01)." CA overtaking allows a note to name another rule (a0 N1).

## PARK-PAR-03: Check blind spots before backing in

> WHEN stopped alongside the vehicle in front of the space to PARALLEL PARK, the DRIVER MUST look in the rearview mirror and over the shoulder for approaching vehicles and pedestrians before backing.

### S2-015. Timing condition and 'before backing' are not supported by the cited blocks

*citation* · major · medium confidence

The rule's situation, "stopped alongside the vehicle in front of the space to PARALLEL PARK", and the timing "before backing" do not appear in either cited block. 11.3 only defines parallel parking and introduces the steps: "Parallel parking is when you park in line with the road and other parked vehicles. To parallel park:". 11.7 says only: "3. Check your blind spots. Look in your rearview mirror and over your shoulder for approaching vehicles and pedestrians." Neither block mentions stopping alongside the vehicle in front or backing up. These details probably come from the neighbouring steps (step 2 and step 4), but those blocks are not cited. As written, the rule's trigger rests on uncited material.

- Fix: Add the ids of the blocks for the adjacent steps that state stopping alongside the vehicle in front of the space and backing into it. Also add a note: "Timing inferred from the step order: step 3 (11.7) follows stopping alongside the vehicle ahead and comes before backing in." If those blocks cannot be cited, rewrite the condition from what 11.3 and 11.7 support: when: "about to PARALLEL PARK, as step 3 of the parallel-parking procedure"; action: "look in the rearview mirror and over the shoulder for approaching vehicles and pedestrians".
- **Proposed triage: fix as proposed.** The condition and "before backing" come from steps 2 and 4. `11.5` and `11.8` are cited (evidence 11.3, 11.5, 11.7, 11.8), with the note: "Step 3 (11.7) comes after stopping alongside the vehicle ahead (11.5) and before backing in (11.8)." (CA overtaking a2 S2-046: a supporting block not cited.)

### S2-016. Awkward phrase 'the space to PARALLEL PARK'

*wording* · minor · medium confidence

"the vehicle in front of the space to PARALLEL PARK" puts the verb term PARALLEL PARK where the space is meant. It is unclear whether this names the space the driver intends to park in.

- Fix: Reword the condition as "stopped alongside the vehicle in front of the space in which the DRIVER intends to PARALLEL PARK" and update the statement to match.
- **Proposed triage: fix as proposed.** "stopped alongside the vehicle in front of the space in which the DRIVER intends to PARALLEL PARK".

## PARK-PAR-04: Back in at about 45 degrees

> WHEN backing into a space to PARALLEL PARK, the DRIVER MUST turn the steering wheel to back into the space at about a 45-degree angle.

### S2-017. Approximate angle 'about a 45-degree angle' not listed as vague

*vague terms* · minor · medium confidence

The action says "at about a 45-degree angle". The word "about" leaves open how far the angle may differ from 45 degrees, so the driving model cannot tell what counts as compliant. 11.8: "…back into the space at about a 45-degree angle." Yet `vague_terms` is empty.

- Fix: Set vague_terms to [{"term": "about a 45-degree angle", "explanation": "no tolerance given around 45 degrees"}].
- **Proposed triage: rejected.** Re-raises a0 VT1. task.md: "Numbers the handbook gives … are not vague; keep their units."

### S2-018. Note misnames and under-describes the cited figure

*note* · minor · medium confidence

The note says "Diagram 11.9 shows the 45-degree angle." Block 11.9 is a figure with no caption calling it a diagram; its alt text is "Parallel Parking: Checking Blind Spots". The note also does not say what the image shows: the car angled into the space at a marked 45° between two parked cars.

- Fix: Change note to: "Figure 11.9 (alt 'Parallel Parking: Checking Blind Spots') shows the car angled backward into the space between two parked cars, with a 45° angle marked. This is step 4 of the parallel parking steps introduced in 11.3."
- **Proposed triage: rejected.** The note's claim is right: [11.9](../../../handbooks/ca/images/Check_Blind_Spots-edited.png) shows the 45-degree angle. task.md uses the word "diagram".

## PARK-PAR-05: Straighten out within 18 inches of the curb

> WHEN backing into a space to PARALLEL PARK AND the rear wheel is within 18 inches of the curb, the DRIVER MUST turn the steering wheel away from the curb and straighten out, pulling forward and backward if needed.

### S2-019. Rule drops the handbook's 'begin' timing for the turn

*faithfulness* · minor · medium confidence

11.10 says: "Begin turning the steering wheel away from the curb when your rear wheel is within 18 inches of the curb." The 18-inch point marks when the driver should start turning. The rule's action, "turn the steering wheel away from the curb and straighten out", loses that. A model could read it as turning only once the wheel is already somewhere inside 18 inches, instead of starting the turn as the wheel reaches that distance.

- Fix: Set action to: "begin turning the steering wheel away from the curb and straighten out, pulling forward and backward if needed". Set statement to: "WHEN backing into a space to PARALLEL PARK AND the rear wheel is within 18 inches of the curb, the DRIVER MUST begin turning the steering wheel away from the curb and straighten out, pulling forward and backward if needed."
- **Proposed triage: fix as proposed.** 11.10: "Begin turning the steering wheel away from the curb when…". The action becomes "begin turning the steering wheel away from the curb and straighten out, pulling forward and backward if needed".

## PARK-PAR-06: Secure the vehicle after parking

> WHEN the DRIVER has finished the steps to PARALLEL PARK, the DRIVER MUST turn off the vehicle and set the parking brake.

### S2-020. Introductory line of the parallel-parking list is not cited

*citation* · minor · medium confidence

The rule's condition, "the DRIVER has finished the steps to PARALLEL PARK", comes from the list that 11.12 belongs to. That list is introduced by 11.3: "Parallel parking is when you park in line with the road and other parked vehicles. To parallel park:". Block 11.12 alone ("Turn off your vehicle and set the parking brake…") does not say it is the last step of a parallel-parking procedure. The instructions say a rule drawing on "a list and the line that introduces it" should cite both.

- Fix: Change evidence to ["11.3", "11.12"].
- **Proposed triage: fix as proposed.** The condition comes from the procedure 11.3 introduces (CA overtaking a0 C2). Evidence: 11.3, 11.12.

## PARK-HILL-02: Sloping driveway

> WHEN parking on a sloping driveway, the DRIVER MUST turn the wheels so the vehicle will not roll into the street, leave it in park and set the parking brake.

### S2-021. Manual-transmission alternative from 11.22 is dropped

*completeness* · major · medium confidence

The rule cites 11.22, which says: "Remember to set the parking brake and leave the vehicle in park, or in gear for manual transmission." The rule only says "leave it in park". This drops the alternative the cited block gives. A vehicle with a manual transmission has no park position, so for its driver the rule as written cannot be followed and gives the wrong instruction. Because the rule cites 11.22 and relies on it, it should carry that block's alternative.

- Fix: action: "turn the wheels so the vehicle will not roll into the street, leave the vehicle in park (or in gear for a manual transmission) and set the parking brake"; statement: "WHEN parking on a sloping driveway, the DRIVER MUST turn the wheels so the vehicle will not roll into the street, leave the vehicle in park (or in gear for a manual transmission) and set the parking brake." Add to the note: "The manual-transmission alternative comes from 11.22."
- **Proposed triage: fix, in a changed form, without brackets.** The action becomes "turn the wheels so the vehicle will not roll into the street, leave the vehicle in park, or in gear for a manual transmission, and set the parking brake". The note adds: "The manual-transmission alternative is from 11.22."

## PARK-HILL-03: Downhill: wheels toward the curb

> WHEN parking headed downhill, the DRIVER MUST turn the front wheels into the curb or right toward the side of the road.

### S2-022. The 'or' reads as a free choice rather than curb vs. no-curb cases

*clarity* · minor · medium confidence

The action says "turn the front wheels into the curb or right toward the side of the road". A driving model could read the 'or' as a free choice between the two. The cited figure separates the cases: 11.21 shows "Downhill: turn the wheels toward the curb" and, for a road with no curb, "No Curb: turn the wheels toward the shoulder of the road." The two alternatives therefore depend on whether there is a curb. The rule keeps 11.24's wording but does not resolve this, and the note does not flag it.

- Fix: Keep the wording and add to the note: "The two alternatives appear to depend on whether a curb is present: figure 11.21 shows wheels turned toward the curb when there is a curb, and toward the shoulder when there is no curb." Alternatively, add the condition explicitly: when "parking headed downhill AND there is a curb", action "turn the front wheels into the curb".
- **Proposed triage: fix, in the note form.** HILL-03's note: "Figure 11.21 shows the wheels turned toward the curb; with no curb, it shows them turned toward the shoulder (PARK-HILL-05). 11.24's 'or' is read as these two cases." The wording stays 11.24's.

### S2-023. The note calls figure 11.21 a 'Diagram'

*note* · minor · medium confidence

The note says "Diagram 11.21 shows the wheels turned toward the curb." 11.21 is a figure id with no caption, not a handbook diagram number, so a reader could take '11.21' for a diagram label. The note also leaves out the figure's no-curb case, which bears on the 'or' in the action.

- Fix: Change the note to: "Figure 11.21 (uncaptioned image) shows a car parked downhill with its front wheels turned toward the curb; its text reads 'Downhill: turn the wheels toward the curb' and 'No Curb: turn the wheels toward the shoulder of the road.'"
- **Proposed triage: rejected for the naming (task.md uses "diagram"). The no-curb case goes into the note under S2-022.**

## PARK-HILL-04: Uphill with curb: wheels away from the curb

> WHEN parking headed uphill AND there is a curb, the DRIVER MUST turn the front wheels away from the curb (left, toward the center of the road) and let the vehicle roll back a few inches so the wheel gently touches the curb.

### S2-024. Advisory 'should gently touch the curb' is turned into a MUST

*strength* · minor · medium confidence

In 11.25 the handbook gives a plain command for turning the wheels and rolling back: "Turn your front wheels away from the curb … and let your vehicle roll back a few inches." The touching of the curb, however, is worded as advice: "The wheel should gently touch the curb." The rule folds this into the MUST action ("…so the wheel gently touches the curb"). That gives the advisory part obligation strength, against the instruction to keep the handbook's strength.

- Fix: Make the MUST rule cover only the command: action "turn the front wheels away from the curb (left, toward the center of the road) and let the vehicle roll back a few inches". Add a note: "The handbook adds, as advice, that the wheel should gently touch the curb." Alternatively, put the curb contact in a separate ADVICE rule with modal SHOULD.
- **Proposed triage: fix, in a changed form: a new ADVICE rule, as PAR-07 holds 11.10's "should" (a0 M7.2).** HILL-04's action ends at "…let the vehicle roll back a few inches". New **HILL-06**, "Uphill with curb: wheel gently touching the curb", ADVICE / SHOULD: "WHEN parking headed uphill AND there is a curb, the DRIVER SHOULD let the front wheel gently touch the curb." Evidence 11.22, 11.25, 11.21. The notes link the two rules.

## PARK-CURB-01: White curb: passenger pick-up and drop-off only

> WHEN stopped at a white painted curb, the DRIVER MUST NOT stop longer than needed to pick up or drop off passengers.

### S2-025. 'longer than needed' is a vague limit not listed in vague_terms

*vague terms* · minor · medium confidence

The action "stop longer than needed to pick up or drop off passengers" gives no time limit, and 11.30: "Stop only long enough to pick up or drop off passengers" gives none either. How long is 'needed' is left to the driver's judgement. The instructions require each such phrase to be listed, but `vague_terms` is empty.

- Fix: Set vague_terms to [{"term": "longer than needed to pick up or drop off passengers", "explanation": "no time limit given"}].
- **Proposed triage: fix, in a changed form (with S2-026).** CURB-01 keeps 11.30's own words: "WHEN stopping at a white painted curb, the DRIVER MUST stop only long enough to pick up or drop off passengers." Vague term: "only long enough to pick up or drop off passengers", "no time limit given". This matches CURB-02 (S2-027) and CURB-03.

### S2-026. Condition and action both use 'stop', which reads circularly

*clarity* · minor · low confidence

The rule reads "WHEN stopped at a white painted curb, the DRIVER MUST NOT stop longer than needed…". The condition already assumes the vehicle is stopped, and the action then limits the stop. This is awkward, and it could be read as applying only once the vehicle is already stationary. The handbook's command, 11.30: "Stop only long enough…", covers the decision to stop there as well.

- Fix: when: "stopping at a white painted curb"; action: "remain stopped longer than needed to pick up or drop off passengers"; statement: "WHEN stopping at a white painted curb, the DRIVER MUST NOT remain stopped longer than needed to pick up or drop off passengers."
- **Proposed triage: fix, in a changed form: see S2-025.**

## PARK-CURB-02: Green curb: limited-time parking

> WHEN parked at a green painted curb, the DRIVER MUST NOT park longer than the time limit posted on signs or painted on the curb.

### S2-027. Rule assumes a posted limit, but the handbook says it only 'may be' posted

*faithfulness* · major · medium confidence

The handbook's command is that a green curb allows parking only for a limited time. Where the limit is shown is optional: 11.31: "Green: Park for a limited time. The time limit may be posted on signs or painted on the curb." The rule's action, "park longer than the time limit posted on signs or painted on the curb", ties the duty to a posted or painted limit. A model reading only this rule would find no restriction at a green curb with no visible limit. The core instruction to park only for a limited time is lost, and its vagueness (no duration given when nothing is posted) is not recorded.

- Fix: when: "parking at a green painted curb"; action: "park only for a limited time, keeping to any time limit posted on signs or painted on the curb"; statement: "WHEN parking at a green painted curb, the DRIVER MUST park only for a limited time, keeping to any time limit posted on signs or painted on the curb."; modal: MUST; vague_terms: [{"term": "a limited time", "explanation": "no duration given when no limit is posted or painted"}].
- **Proposed triage: fix as proposed.** 11.31 says the limit only "may be" posted. "WHEN parking at a green painted curb, the DRIVER MUST park only for a limited time, keeping to any time limit posted on signs or painted on the curb." Vague term: "a limited time", "no duration given when no limit is posted or painted".

### S2-028. Condition 'parked' and action 'park' are circular

*wording* · minor · medium confidence

The statement reads "WHEN parked at a green painted curb, the DRIVER MUST NOT park longer than…". The condition already assumes the vehicle is parked, and the action prohibits parking. The situation is better framed as the act of parking at the curb.

- Fix: Use "WHEN parking at a green painted curb" (or "WHEN the vehicle is at a green painted curb") as the condition, with the action rewritten as in the previous finding.
- **Proposed triage: fixed with S2-027.**

## PARK-CURB-03: Yellow curb: loading only, within posted time

> WHEN stopped at a yellow painted curb, the DRIVER MUST use the curb only to load and unload passengers and freight, and not stop longer than the time posted.

### S2-029. "only" is added to the yellow-curb loading use

*faithfulness* · minor · medium confidence

The rule says the DRIVER "MUST use the curb only to load and unload passengers and freight". Block 11.32 says only "Yellow: Load and unload passengers and freight." This describes what the curb is for, but it never says "only" and does not forbid other uses. Reading it as an exclusive restriction is a reasonable inference, but the note presents it as the curb's stated use without flagging the inference.

- Fix: Add to note: "'only' is inferred from 11.32 listing loading and unloading as the yellow curb's use; the handbook does not say 'only' explicitly." Alternatively drop "only" and state the time limit as the operative rule.
- **Proposed triage: fix, the note form.** CURB-03's note adds: "'only' is read from 11.32 giving loading and unloading as the yellow curb's use; 11.32 does not say 'only'." (CA overtaking a0 K2: an inference not stated in the note.)

### S2-030. A prohibition is folded into a MUST action

*grammar* · minor · medium confidence

The action "use the curb only to load and unload … and not stop longer than the time posted" puts a negative command (11.32: "Do not stop longer than the time posted") inside a MUST rule. The grammar gives each rule a single modal, and this prohibition maps naturally to MUST NOT. Mixing the two makes the rule harder to check mechanically.

- Fix: Split into two rules. (1) Use rule: when "stopped at a yellow painted curb", modal MUST, action "use the curb only to load and unload passengers and freight". (2) Time-limit rule: when "stopped at a yellow painted curb to load or unload passengers or freight", modal MUST NOT, action "stop longer than the time posted", statement "WHEN stopped at a yellow painted curb to load or unload passengers or freight, the DRIVER MUST NOT stop longer than the time posted."
- **Proposed triage: rejected.** CA overtaking allow_list: "A positive and a negated phrase in one MUST action, written positive first and negated last" (a0 M5 chose this form).

## PARK-CURB-04: Yellow curb: stay with a noncommercial vehicle

> WHEN stopped at a yellow painted curb, the DRIVER of a noncommercial vehicle MUST stay with the vehicle.

### S2-031. Handbook's hedge "usually" is dropped, turning a qualified requirement into an absolute one

*vague terms / fidelity* · major · high confidence

11.32 says: "If you drive a noncommercial vehicle, you are usually required to stay with your vehicle." The statement says the DRIVER "MUST stay with the vehicle" with no qualifier and an empty `unless`. A driving model reading only the statement would treat staying as mandatory in every case. The note admits the hedge, but the instructions require the handbook's own vague words to stay in the rule and be listed in `vague_terms`. `vague_terms` is empty.

- Fix: action: "usually stay with the vehicle"; statement: "WHEN stopped at a yellow painted curb, the DRIVER of a noncommercial vehicle MUST usually stay with the vehicle."; vague_terms: [{"term": "usually", "explanation": "the handbook does not say when staying with the vehicle is not required"}]. Keep the note.
- **Proposed triage: fix as proposed.** task.md: "Keep the handbook's own words in the rule." The action becomes "usually stay with the vehicle", with the vague term "usually" ("the handbook does not say when staying with the vehicle is not required"). The note stays. This reverses a0's "Checked and found correct" item, on the judge's reading of task.md.

### S2-032. Condition omits that yellow curbs are for loading and unloading

*completeness* · minor · low confidence

11.32 frames the yellow curb as a place to "Load and unload passengers and freight." The duty to stay with the vehicle sits in that context. The condition "stopped at a yellow painted curb" leaves this purpose out.

- Fix: when: "stopped at a yellow painted curb to load or unload passengers or freight"; update the statement to match.
- **Proposed triage: rejected.** Low confidence. CURB-03 already says the yellow curb is only for loading and unloading.

## PARK-CURB-05: Red curb: no stopping

> WHEN at a red painted curb, the DRIVER MUST NOT stop, UNLESS the DRIVER is driving a bus AND the red zone is marked for buses only.

### S2-033. Red-curb prohibition recorded as INSTRUCTION rather than REQUIREMENT

*strength* · minor · low confidence

11.33 states "Red: No stopping, standing, or parking." This is not a plain driving command such as "do" or "watch". It is the meaning of a regulatory curb marking, and the force table puts regulatory markings and "not allowed" wording under REQUIREMENT. The modal MUST NOT stays the same, but the force label understates the legal nature of the rule.

- Fix: Set "force": "REQUIREMENT" and keep "modal": "MUST NOT".
- **Proposed triage: rejected.** Re-raises a0 M4, which considered this reading of "No stopping, standing, or parking". No new evidence: the handbook does not call curb colors regulatory.

### S2-034. Exception says "red zone" while the condition says "red painted curb"

*clarity* · minor · medium confidence

The condition reads "at a red painted curb", but the exception reads "the red zone is marked for buses only". This copies the handbook's wording in 11.33: "Buses may stop at a red zone marked for buses only". Using two names for the same curb in one rule invites misreading. It is also unclear what "marked for buses only" means; 11.29 shows a BUS sign next to the red curb.

- Fix: Set "unless" to "the DRIVER is driving a bus AND the red painted curb is marked for buses only" and update the statement to match. Optionally add to the note: "Diagram 11.29 shows the marking as a BUS sign beside the red curb."
- **Proposed triage: rejected.** "red zone marked for buses only" is 11.33's own wording for the same curb, and CURB-05's note already says 11.29 shows a red curb at a BUS sign (CA overtaking allow_list: two names for the same thing).

## PARK-CURB-06: Blue curb: disabled parking only

> WHEN at a blue painted curb OR a space marked with the disabled person parking sign, the DRIVER MUST NOT park there, UNLESS the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate.

### S2-035. Disabled-sign condition is not supported by the cited text

*unsupported condition* · minor · medium confidence

The condition adds "OR a space marked with the disabled person parking sign". The only support is the image in 11.36 (alt "Disabled Person Parking"), which has no text. No cited block says that a space marked with this sign carries the blue-curb restriction. 11.34 speaks only of the "Blue" curb. The note says the sign is "the disabled person parking symbol", but it does not say that the sign-marked condition rests on the image alone.

- Fix: Add to the note: "The sign-marked space condition rests only on the image in 11.36, shown beside the Blue curb item; no text extends the rule to sign-marked spaces." Alternatively, drop the sign from the condition and keep 11.36 only as an illustration: when = "at a blue painted curb".
- **Proposed triage: fix, the note form.** CURB-06's note adds: "The sign-marked space rests on figure 11.36, shown with the Blue curb item; 11.34's text names only the blue curb."

### S2-036. Exception uses a lowercase 'or' with unclear grouping

*grammar* · minor · medium confidence

The unless field reads "the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate". It mixes a lowercase "or" with the keyword AND, so the grouping is unclear. It could be read as (disabled) OR (driving a disabled person AND placard), which would let a disabled driver without a placard park. The grammar joins FACTs with capital AND/OR, and the intended reading needs the placard requirement to apply to both cases.

- Fix: Rewrite unless as: "the vehicle has a special placard or special license plate AND (the DRIVER is a disabled person OR the DRIVER is driving a disabled person)". Update the statement to match. Add a note that the placard requirement applies to both cases.
- **Proposed triage: rejected.** CA overtaking allow_list: the parts of one case are joined by a lowercase "or" inside one fact, and facts by the keyword AND. So the placard applies to both cases.

### S2-037. Force labelled INSTRUCTION though the handbook gives no command

*strength* · minor · low confidence

11.34 is descriptive: "Blue: Parking for a disabled person or someone driving a disabled person…". It contains no plain command such as "do" or "don't", so INSTRUCTION does not fit. The restriction comes from a regulatory curb marking, and 11.28 says "Painted colored curbs have special parking rules". By the force table, that is REQUIREMENT. The modal MUST NOT stays the same.

- Fix: Set force to "REQUIREMENT" and keep modal "MUST NOT". Add to the note that the prohibition is inferred from a regulatory curb designation rather than from command wording.
- **Proposed triage: rejected.** Re-raises a0 M5 (CURB-06's force, medium confidence). No new evidence.

## PARK-CURB-07: Red curb: no standing or parking

> WHEN at a red painted curb, the DRIVER MUST NOT stand or park.

### S2-038. Stopping is left out of the red-curb prohibition

*completeness* · major · medium confidence

11.33 reads: "Red: No stopping, standing, or parking." The rule says only "MUST NOT stand or park". The note sends stopping to PARK-CURB-05 because the bus exception concerns stopping. But the stopping ban applies to every driver; only "Buses may stop at a red zone marked for buses only" is an exception to it. A driving model reading this rule alone could conclude that a car may stop at a red curb. This also breaks the instruction not to split one rule into pieces.

- Fix: Make this rule cover stopping, with the bus exception attached: when: "at a red painted curb"; action: "stop, stand or park"; unless: "the DRIVER is driving a bus AND only stops AND the red zone is marked for buses only"; statement: "WHEN at a red painted curb, the DRIVER MUST NOT stop, stand or park, UNLESS the DRIVER is driving a bus AND only stops AND the red zone is marked for buses only." Then fold PARK-CURB-05 into this rule. If the split is kept instead, PARK-CURB-05 must state the general stopping ban for all drivers.
- **Proposed triage: rejected.** CURB-05 holds the stopping ban for every driver, with the bus exception (a0 M6). The atomic judge sees one rule at a time. CA overtaking allow_list: splits the reviewer accepted are not merged back.

### S2-039. Stand and park are key terms but are not defined

*vocabulary* · minor · low confidence

The handbook treats stopping, standing and parking as three separate acts (11.33: "No stopping, standing, or parking"). The rule writes "stand or park" in lowercase with no vocabulary entries. That leaves open what counts as standing rather than stopping, which is the very distinction this rule relies on to exclude stopping.

- Fix: Add vocabulary entries, for example STAND ("Halting the vehicle temporarily, with or without the DRIVER in it, other than briefly to obey traffic") and PARK. Cite the handbook's definitions if it has them; otherwise leave evidence empty. Write the action as "STAND or PARK".
- **Proposed triage: rejected.** Re-raises a0 M3: the handbook defines none of stop, stand and park.

## PARK-PROH-01: No-parking sign

> WHEN a no-parking sign is posted, the DRIVER MUST NOT park or leave the vehicle there.

### S2-040. Area covered by the no-parking sign is left open but not listed as vague

*vague terms* · minor · low confidence

The rule says "WHEN a no-parking sign is posted, the DRIVER MUST NOT park or leave the vehicle there." The word "there" does not say how far the sign's restriction extends: which side of the road, or how far before or after the sign. The handbook leaves this open too (11.41: "Where a NO PARKING sign is posted."). That is acceptable, but the instructions require such judgement words to be listed in `vague_terms`, and the list is empty. A driving model gets no signal that the restricted zone is undefined.

- Fix: Change `when` to "a NO PARKING sign is posted at a location" and `action` to "park or leave the vehicle at that location". Set `vague_terms` to [{"term": "at that location", "explanation": "extent of the area covered by the sign not given"}].
- **Proposed triage: rejected.** Low confidence. The rule keeps 11.41's "where … posted", and the fix would bring back the capitalized sign legend (a0 M2).

## PARK-PROH-03: Not on a sidewalk or in front of a driveway

> WHEN on a sidewalk OR partially blocking a sidewalk OR in front of a driveway, the DRIVER MUST NOT park or leave the vehicle.

### S2-041. Condition does not say that the vehicle is the thing on or blocking the sidewalk

*clarity* · minor · medium confidence

The condition "on a sidewalk OR partially blocking a sidewalk OR in front of a driveway" has no subject. Because the actor is the DRIVER, a reader could take it to mean the driver is standing on a sidewalk, not that the vehicle's parking position is there. The handbook ties the location to the vehicle: 11.40: "Never park or leave your vehicle:" and 11.43: "On a sidewalk, partially blocking a sidewalk, or in front of a driveway." The rule is not meant to stand on its own in this unclear way.

- Fix: when: "the vehicle would be on a sidewalk OR partially blocking a sidewalk OR in front of a driveway"; statement: "WHEN the vehicle would be on a sidewalk OR partially blocking a sidewalk OR in front of a driveway, the DRIVER MUST NOT park or leave the vehicle."
- **Proposed triage: rejected.** The condition names where the vehicle is parked, as in every PROH rule (11.40's "Never park or leave your vehicle:" followed by the place). Its meaning is clear.

## PARK-PROH-06: Not in the crosshatched area by a disabled space

> WHEN in the crosshatched (diagonal lines) area next to a designated disabled parking space, the DRIVER MUST NOT park or leave the vehicle.

### S2-042. Condition places the driver, not the vehicle, in the crosshatched area

*clarity* · minor · low confidence

The rule says "WHEN in the crosshatched (diagonal lines) area next to a designated disabled parking space, the DRIVER MUST NOT park or leave the vehicle." Read literally, the condition is that the DRIVER is in the area, which is awkward and circular. The handbook prohibits placing the vehicle there: 11.40: "Never park or leave your vehicle:" with 11.46: "In the crosshatched (diagonal lines) area next to a designated disabled parking space." The prohibited location belongs in the action, not as a condition on where the driver already is.

- Fix: when: "there is a crosshatched (diagonal lines) area next to a designated disabled parking space"; action: "park or leave the vehicle in that crosshatched area"; statement: "WHEN there is a crosshatched (diagonal lines) area next to a designated disabled parking space, the DRIVER MUST NOT park or leave the vehicle in that crosshatched area."
- **Proposed triage: rejected, as S2-041.**

## PARK-PROH-07: Zero-emission vehicle spaces

> WHEN at a space designated for parking or fueling zero-emission vehicles, the DRIVER MUST NOT park or leave the vehicle there, UNLESS the DRIVER is driving a zero-emission vehicle.

### S2-043. EV-charging blocks cited as support for the zero-emission-space prohibition

*citation* · minor · medium confidence

The prohibition comes entirely from 11.40 ("Never park or leave your vehicle:") and 11.47 ("In a space designated for parking or fueling zero-emission vehicles, unless you are driving a zero-emission vehicle"). 11.59 ("Local authorities can reserve parking spaces on public streets for electric vehicle charging.") states no rule for drivers; it describes a power of local authorities. 11.60 is the EV sign shown under the separate 'Electric Vehicles' heading. The note links these blocks to this rule by saying EV charging spaces are "marked with an EV sign". That treats electric-vehicle charging spaces as the same thing as spaces designated for zero-emission vehicles. The blocks shown do not equate the two: some electric vehicles, such as plug-in hybrids, are not zero-emission. A driving model could take the EV sign as the trigger for this rule, which the cited text does not say.

- Fix: Set evidence to ["11.40", "11.47"]. Change note to: "REQUIREMENT: listed under the heading 'Illegal Parking'; 11.40 words it as a plain command ('Never')." If the EV sign is kept for context, say in the note that the handbook does not state that the EV sign marks zero-emission-only spaces.
- **Proposed triage: fix as proposed.** New evidence: 11.59 is about spaces for electric vehicle charging, and the handbook does not say they are the zero-emission spaces of 11.47. `11.59` and `11.60` are removed, with the note's sentence about them. This reverses a0's "Checked and found correct" item.

### S2-044. 'zero-emission vehicle' is a key term but is not defined

*vocabulary* · minor · low confidence

Both the condition and the exception depend on 'zero-emission vehicle' ("a space designated for parking or fueling zero-emission vehicles … UNLESS the DRIVER is driving a zero-emission vehicle"). The term is neither in CAPITALS with a vocabulary entry nor listed as vague. A model cannot tell whether a hybrid or plug-in hybrid qualifies.

- Fix: Add 'zero-emission vehicle' to vague_terms with the explanation "handbook does not say which vehicles qualify (e.g. plug-in hybrids)". Alternatively, add a vocabulary term ZERO-EMISSION VEHICLE, but only if the handbook defines it elsewhere.
- **Proposed triage: rejected.** Whether a vehicle is zero-emission is a fact about the vehicle, not a judgement the handbook leaves to the driver. Low confidence.

## PARK-PROH-08: Not in a tunnel or on a bridge

> WHEN in a tunnel or on a bridge, the DRIVER MUST NOT park or leave the vehicle, UNLESS parking is permitted by signs.

### S2-045. Exception names only parking, not leaving the vehicle

*faithfulness* · minor · low confidence

The handbook's exception applies to the whole prohibition. 11.40 reads "Never park or leave your vehicle:" and 11.48 continues "In a tunnel or on a bridge, unless permitted by signs." The rule's `unless` is "parking is permitted by signs", which covers only parking. Read literally, a sign permitting a vehicle to be left (for example, standing) on a bridge would not lift the ban on leaving it. The handbook does not draw that distinction.

- Fix: Set unless to "signs permit it". The statement then reads: "WHEN in a tunnel or on a bridge, the DRIVER MUST NOT park or leave the vehicle, UNLESS signs permit it."
- **Proposed triage: fix as proposed.** 11.48: "unless permitted by signs". The exception becomes "signs permit it", which covers parking and leaving the vehicle.

## PARK-PROH-10: Not near a crosswalk

> WHEN within 20 feet of a marked or unmarked CROSSWALK where no curb extension is present OR within 15 feet of a CROSSWALK where a curb extension is present, the DRIVER MUST NOT park or leave the vehicle.

### S2-046. Rule narrows the 20-foot limit with a condition not in the text

*faithfulness* · major · low confidence

The rule's condition reads "within 20 feet of a marked or unmarked CROSSWALK where no curb extension is present". 11.50 says only "Within 20 feet of an unmarked or marked crosswalk, or within 15 feet of a crosswalk where a curb extension is present." The text never says the 20-foot limit stops applying where there is a curb extension. Adding "where no curb extension is present" changes what the rule allows: at a crosswalk with a curb extension, a driver 15–20 feet away may park under the rule, but not under a literal reading of the text. The note does disclose this reading, and it is plausible, but the statement presents an inference as if the handbook said it. That inference is now part of the ground truth.

- Fix: Either keep the handbook's wording: when "within 20 feet of a marked or unmarked CROSSWALK OR within 15 feet of a CROSSWALK where a curb extension is present", with a note that the 15-foot clause is ambiguous and is probably meant to replace the 20-foot limit where a curb extension exists. Or keep the current reading, but change the note to say clearly that "where no curb extension is present" is inferred and is not in 11.50.
- **Proposed triage: fix, in a changed form: the note only.** a0 G1's reading stays. The note now ends: "…so it is read as replacing 20 feet where a curb extension is present. 'where no curb extension is present' is that reading, not 11.50's words."

### S2-047. "curb extension" is neither defined nor listed as a vague term

*vocabulary* · minor · low confidence

Which distance applies depends on whether "a curb extension is present". The rule leaves this term undefined, and none of the cited blocks define it. A driving model would have to recognise a curb extension (a bulb-out) to pick between 15 and 20 feet. The term is not in the vocabulary and is not listed in vague_terms.

- Fix: Add a self-defined vocabulary entry with empty evidence: CURB EXTENSION – "A section of sidewalk or curb that extends into the parking lane at a crossing, narrowing the roadway (bulb-out)." Write it in CAPITALS in the rule. Or add a note that the handbook does not define the term.
- **Proposed triage: rejected.** Low confidence. A curb extension is a physical feature, not a judgement.

## PARK-PROH-12: No double parking

> WHEN next to a vehicle already parked at the curb, the DRIVER MUST NOT double park or leave the vehicle double parked.

### S2-048. Condition defines double parking with an unsupported and imprecise phrase

*condition / vocabulary* · minor · medium confidence

The handbook says only 11.40: "Never park or leave your vehicle:" … 11.52: "Double parked." It gives no situation or definition. The rule adds the condition "next to a vehicle already parked at the curb", which the cited blocks do not support; the note admits this. The phrase is also imprecise. "Next to" does not say on which side, so it could cover ordinary side-by-side parking in a lot or bay. "At the curb" leaves out roads without a curb and vehicles that are stopped rather than parked. The action still uses the undefined lowercase term "double park", so the rule partly defines itself. A key term the driving model must recognise is left loosely defined inside a condition rather than in the vocabulary.

- Fix: Add a self-defined vocabulary entry: {"term": "DOUBLE PARK", "definition": "To park or stop a vehicle on the roadway side of a vehicle already stopped or parked at the edge or curb of the road.", "evidence": []}. Then rewrite the rule with when: "on any road", action: "DOUBLE PARK or leave the vehicle DOUBLE PARKED", statement: "WHEN on any road, the DRIVER MUST NOT DOUBLE PARK or leave the vehicle DOUBLE PARKED." Keep the note saying the handbook does not define the term.
- **Proposed triage: rejected.** Re-raises a0 N3. The action names the act in the handbook's words, and the note says the condition is the usual meaning of double parking.

## PARK-PROH-13: Not on the wrong side of the street or on a freeway

> WHEN on the wrong side of the street OR on a freeway, the DRIVER MUST NOT park or leave the vehicle, UNLESS there is an emergency OR a law enforcement officer requires a stop OR a stop is specifically permitted.

### S2-049. "wrong side of the street" is left undefined and not listed as vague

*vague terms* · minor · low confidence

The condition "on the wrong side of the street" is copied from 11.53: "On the wrong side of the street or on a freeway, except:". The cited blocks never say what the wrong side is. It is usually understood as facing against the flow of traffic, but on one-way streets and divided roads that is not obvious to a driving model. The phrase is neither a defined term nor listed in `vague_terms`.

- Fix: Add to vague_terms: {"term": "wrong side of the street", "explanation": "not defined; presumably facing against the direction of traffic"}. Alternatively, add a note saying the handbook does not define the phrase.
- **Proposed triage: rejected.** Low confidence. 11.53's wording is kept.

## PARK-PROH-14: Emergency parking only

> WHEN an emergency-parking-only sign is posted, the DRIVER MUST NOT park there, UNLESS there is an emergency.

### S2-050. The area covered by the sign is not stated or flagged as vague

*vague terms* · minor · medium confidence

The action "park there" leaves open where the ban applies. The figure 12.89 shows only the sign "EMERGENCY PARKING ONLY". It does not say how far the restriction extends, for example which side of the road or what length of curb. The rule neither names the area nor lists "there" in vague_terms. A driving model cannot tell where parking is restricted.

- Fix: Set action to "park in the area the sign applies to". The statement becomes: "WHEN an emergency-parking-only sign is posted, the DRIVER MUST NOT park in the area the sign applies to, UNLESS there is an emergency." Add a vague_terms entry: {"term": "the area the sign applies to", "explanation": "extent of the signed area not given"}.
- **Proposed triage: rejected, as S2-040.** The sign applies where it is posted.

## PARK-NOSTP-01: Do not stop in or block an intersection

> WHEN there is not enough space to completely cross an INTERSECTION before the traffic signal light turns red, the DRIVER MUST NOT stop in or block the INTERSECTION.

### S2-051. Definition block 12.94 cited as evidence for the rule

*citation* · minor · medium confidence

The rule cites 12.94, but that block only defines an intersection and gives general advice about looking and yielding: 12.94: "An intersection is any place where one road meets another road. … Here are some right-of-way rules at intersections:". It says nothing about stopping in or blocking an intersection. The whole prohibition, including its condition, is in 12.100: "It is against the law to stop or block an intersection where there is not enough space to completely cross before the traffic signal light turns red." 12.94 already supports the INTERSECTION vocabulary entry, so citing it here adds a block that is not directly relevant to this rule.

- Fix: Change evidence to ["12.100"].
- **Proposed triage: rejected.** 12.94 is the line that introduces the list holding 12.100 (a0 C1). CA overtaking allow_list: the lead-in stays cited with each list item.

## PARK-NOSTP-02: Never stop on railroad tracks

> WHEN at a railroad crossing, the DRIVER MUST NOT stop on the tracks or begin crossing without enough room to completely cross the tracks.

### S2-052. Vague phrase "enough room" is not listed in vague_terms

*vague terms* · minor · high confidence

The action says "begin crossing without enough room to completely cross the tracks". The handbook gives no measure of how much room is enough (13.172: "…do not begin proceeding if you do not have enough room to completely cross the tracks"). The driving model has to judge whether there is space beyond the tracks, so this is a judgement left to the driver and should be flagged. vague_terms is empty.

- Fix: Set vague_terms to [{"term": "enough room", "explanation": "no clearance distance given beyond the tracks; depends on vehicle length and traffic ahead"}].
- **Proposed triage: fix as proposed.** Added: "enough room", "no clearance distance given beyond the tracks". NOSTP-01's "not enough space" is the same kind of phrase and gets "no distance given".

### S2-053. Two distinct prohibitions merged into one rule

*granularity* · minor · low confidence

13.172 states two separate commands: "Never stop on the railroad tracks" and "Wait and do not begin proceeding if you do not have enough room to completely cross the tracks." They apply in different situations. The first applies whenever the vehicle is on the tracks. The second applies before entering a crossing when traffic beyond it leaves no room. Joining them with "or" under a single condition hides that the second has its own trigger, and it drops the positive instruction to "Wait". The title "Never stop on railroad tracks" also covers only the first half.

- Fix: Split into two rules. PARK-NOSTP-02: when "on railroad tracks", the DRIVER MUST NOT "stop"; evidence ["13.166", "13.172"]. PARK-NOSTP-03: when "approaching a railroad crossing AND there is not enough room beyond the tracks to completely cross them", the DRIVER MUST "wait and not begin crossing"; evidence ["13.166", "13.172"]; vague term "enough room". Alternatively, keep one rule but retitle it to cover both parts.
- **Proposed triage: fix, in a changed form: retitled only.** a0 kept 13.172's two sentences in one rule (same block, same strength). Title: "Never stop on the tracks or start crossing without room".

## PARK-NOSTP-03: Do not stop in the middle of a crosswalk

> WHEN stopping at a CROSSWALK, the DRIVER MUST NOT stop in the middle of the CROSSWALK.

### S2-054. "in the middle of" is not listed as a vague term

*vague terms* · minor · low confidence

The rule keeps the handbook's phrase "stop in the middle of the CROSSWALK" but `vague_terms` is empty. The source, 12.140: "Do not stop in the middle of a crosswalk…", does not say whether this means only the centre of the crosswalk or any position that blocks it, such as the front of the vehicle over the lines. A driving model could read the rule as allowing a stop partly inside the crosswalk. The handbook's stated reason (a blind pedestrian forced "into traffic outside of the crosswalk") suggests any blocking position is meant, but the rule does not say so.

- Fix: Add to vague_terms: {"term": "in the middle of the CROSSWALK", "explanation": "does not say whether stopping partly over the crosswalk counts"}. Optionally add to the note: "Read as stopping with the vehicle on or across the crosswalk, given the reason stated."
- **Proposed triage: rejected.** Low confidence. 12.140's wording is kept, and the note gives the reason.

## PARK-NOSTP-05: Do not stop when merging

> WHEN entering a highway from an on-ramp, the DRIVER MUST NOT stop, UNLESS it is absolutely necessary.

### S2-055. "from an on-ramp" is not supported by the cited blocks

*citation* · minor · medium confidence

The condition reads "entering a highway from an on-ramp", but the cited blocks only say 10.161: "When you enter a highway, you will need to:" and 10.164: "Merge into highway traffic when safe to do so. Do not stop unless absolutely necessary." Neither block mentions an on-ramp. That detail is not supported by the citations, and it narrows the situation the handbook describes.

- Fix: Set when to "entering a highway" and statement to "WHEN entering a highway, the DRIVER MUST NOT stop, UNLESS it is absolutely necessary." If another block in the same list mentions the on-ramp, cite that block instead.
- **Proposed triage: fix as proposed.** "WHEN entering a highway, …" (10.161).

### S2-056. Rule is about stopping while merging into traffic, not about stopping or parking a vehicle

*scope* · minor · low confidence

The topic is parking, stopping and standing a vehicle, and where each is not allowed. Block 10.164 is a merging instruction from 'Merging And Exiting > Merging': do not halt in the merge lane while joining traffic. It is not about where a vehicle may be stopped or parked. Keeping it in the parking set is defensible, but a checker should know which kind of stop is meant.

- Fix: Add a note: "Source is a merging instruction (10.164); 'stop' here means halting while merging into highway traffic, not stopping or parking at the roadside." Alternatively, move the rule to a merging topic.
- **Proposed triage: rejected.** Low confidence. The scope was settled at a0 M9.2.

## PARK-NOSTP-06: Do-not-block-intersection sign

> WHEN a do-not-block-INTERSECTION sign is posted, the DRIVER MUST NOT stop in or block the INTERSECTION.

### S2-057. Hybrid sign term mixes lowercase and a CAPITALS vocabulary term

*vocabulary* · minor · medium confidence

The condition reads "a do-not-block-INTERSECTION sign is posted". This hyphenated hybrid embeds the vocabulary term INTERSECTION inside a sign name. It is neither the sign's own legend nor a defined term. The sign in 12.89 reads "DO NOT BLOCK INTERSECTION", and naming it by its legend is clearer for a model recognising the sign. The condition also does not say where the sign is posted. "the INTERSECTION" in the action therefore has no clear referent.

- Fix: when: "a DO NOT BLOCK INTERSECTION sign is posted at an INTERSECTION"; statement: "WHEN a DO NOT BLOCK INTERSECTION sign is posted at an INTERSECTION, the DRIVER MUST NOT stop in or block the INTERSECTION."
- **Proposed triage: fix, in a changed form.** The sign name stays as triaged at a1 (a legend in capitals fails check 7, and CA overtaking a3 S3-001 names signs by meaning). The condition becomes "a do-not-block-INTERSECTION sign is posted at an INTERSECTION", so "the INTERSECTION" has a referent.

### S2-058. Action adds 'stop in' beyond the sign's wording without a note

*faithfulness* · minor · low confidence

The sign in 12.89 says only "DO NOT BLOCK INTERSECTION". The rule's action is "stop in or block the INTERSECTION", which adds stopping as a separate prohibited act. This is a reasonable reading, since a stopped vehicle blocks the intersection, and it is what makes the rule relevant to stopping. However, it is an interpretation of an image-only rule, and the note does not flag it.

- Fix: Add to note: "The sign itself says only 'Do not block intersection'; 'stop in' is read from it because a vehicle stopped in the intersection blocks it."
- **Proposed triage: fix as proposed.** NOSTP-06's note adds: "The sign says only DO NOT BLOCK INTERSECTION; 'stop in' is read from it because a vehicle stopped in the intersection blocks it."

## PARK-EMER-03: Stop where visible from behind

> WHEN the DRIVER needs to stop because of vehicle trouble AND cannot get completely off the road, the DRIVER MUST stop where people can see the DRIVER and the vehicle from behind.

### S2-059. Visibility requirement not listed as a vague term

*vague terms* · minor · medium confidence

The action "stop where people can see the DRIVER and the vehicle from behind" leaves a judgement to the driver. 9.63 says only "stop where people can see you and your vehicle from behind": it gives no sight distance, and does not say whether this means avoiding curves and hill crests. The rule's `vague_terms` list is nonetheless empty, so a driving model is not told that this is a judgement call.

- Fix: Set vague_terms to [{"term": "where people can see the DRIVER and the vehicle from behind", "explanation": "no sight distance or location criteria given"}].
- **Proposed triage: fix as proposed.** Added: "where people can see the DRIVER and the vehicle from behind", "no sight distance given".

## PARK-EMER-06: Stopping on a freeway: completely off the pavement

> WHEN the DRIVER must stop on a freeway, the DRIVER MUST park completely off the pavement.

### S2-060. Lowercase modal "must" inside the WHEN condition

*grammar* · minor · medium confidence

The condition reads "the DRIVER must stop on a freeway". MUST is a reserved modal keyword in the grammar, so a lowercase "must" inside the WHEN clause is easy to misparse or misread as a second obligation. The handbook phrase 11.57: "If you must stop on a freeway…" describes a situation the driver is in (they need to stop), not a duty to stop.

- Fix: when: "the DRIVER needs to stop on a freeway"; statement: "WHEN the DRIVER needs to stop on a freeway, the DRIVER MUST park completely off the pavement."
- **Proposed triage: fix as proposed.** "WHEN the DRIVER needs to stop on a freeway, …", as in EMER-01 to EMER-04.

### S2-061. Instruction to stay in the locked vehicle is neither in the rule nor in the note

*completeness* · minor · low confidence

The same sentence in 11.57 continues: "…park completely off the pavement and stay in your vehicle with the doors locked until help arrives." This is a second instruction for the same situation. The rule leaves it out, and its note mentions only the four-hour removal, so a checker cannot tell whether the instruction was captured in another rule or dropped.

- Fix: Add to the note: "11.57 also instructs the DRIVER to stay in the vehicle with the doors locked until help arrives; this is a separate INSTRUCTION rule (WHEN the DRIVER has stopped on a freeway, the DRIVER MUST stay in the vehicle with the doors locked until help arrives)." Make sure that rule exists.
- **Proposed triage: fix, the note form.** EMER-06's note adds: "11.57's instruction to stay in the vehicle with the doors locked until help arrives is PARK-EMER-07."

## PARK-EMER-08: Exit and re-enter on the right side

> WHEN the vehicle is disabled on a freeway AND the DRIVER must get out, the DRIVER MUST exit and get back in on the right side, away from traffic, and return to the vehicle as soon as possible.

### S2-062. Two separate list items merged into one rule

*rule splitting* · minor · medium confidence

The rule joins two separate instructions from different list items. 17.44 says: "Exit on the right side so you are away from traffic if you must get out of the vehicle." 17.46 says: "Return to your vehicle as soon as you can. Get back into the vehicle from the right side (away from traffic)." Exiting on the right, getting back in on the right, and returning promptly are distinct actions in distinct steps. Bundling them into one action makes each harder to check, and the title covers only the exit/re-enter part.

- Fix: Split into two rules. PARK-EMER-08: "WHEN the vehicle is disabled on a freeway AND the DRIVER needs to get out of the vehicle, the DRIVER MUST exit on the right side, away from traffic." (evidence 17.42, 17.44). PARK-EMER-09: "WHEN the vehicle is disabled on a freeway AND the DRIVER has got out of the vehicle, the DRIVER MUST return to the vehicle as soon as the DRIVER can and get back in from the right side, away from traffic." (evidence 17.42, 17.46), with vague term "as soon as the DRIVER can".
- **Proposed triage: rejected.** One situation at one strength; the action gives the steps in the handbook's order.

### S2-063. Handbook wording "as soon as you can" paraphrased

*wording* · minor · low confidence

The rule writes "as soon as possible", but 17.46 says "Return to your vehicle as soon as you can." The instructions ask the extractor to keep the handbook's own vague words. In the condition, the lowercase "the DRIVER must get out" also echoes the modal keyword MUST, which can mislead a reader.

- Fix: Use "return to the vehicle as soon as the DRIVER can" and list that phrase as the vague term. Rephrase the condition as "the DRIVER needs to get out of the vehicle".
- **Proposed triage: fix as proposed.** The action ends "…and return to the vehicle as soon as the DRIVER can", with that vague term in place of "as soon as possible". The condition becomes "the DRIVER needs to get out of the vehicle".

## PARK-EMER-09: Emergency flashers on a disabled freeway vehicle

> WHEN the vehicle is disabled on the freeway shoulder, the DRIVER MAY use the emergency flashers at the DRIVER's discretion.

### S2-064. Shoulder location not supported by the cited blocks

*unsupported condition* · major · medium confidence

The condition reads "the vehicle is disabled on the freeway shoulder". The cited intro block says only 17.42: "If your vehicle stops working on the freeway:", and 17.48 does not mention a shoulder. Neither cited block supports the shoulder restriction. It narrows the rule so that it no longer covers a vehicle that stops working in a freeway lane.

- Fix: Set when to "the vehicle stops working on the freeway" and update the statement to match. If the shoulder detail comes from another list item, cite that block and say in the note why the restriction applies.
- **Proposed triage: fix as proposed.** "WHEN the vehicle stops working on the freeway, …" (17.42).

### S2-065. "at the DRIVER's discretion" repeats MAY and is a vague phrase that is not listed

*vague terms* · minor · medium confidence

The action "use the emergency flashers at the DRIVER's discretion" restates the permission that MAY already gives. It also leaves open when flashers should be used. The handbook hints at that only in 17.48: "…help other vehicles see you at night and in different weather conditions". The phrase is not listed in vague_terms.

- Fix: Set action to "use the emergency flashers", giving the statement "WHEN the vehicle stops working on the freeway, the DRIVER MAY use the emergency flashers." Alternatively, keep the phrase and add the vague term {"term":"at the DRIVER's discretion","explanation":"no criteria given for when to use flashers"}.
- **Proposed triage: rejected.** "at your discretion" (17.48) is the wording that makes the rule a PERMISSION, and the note gives the handbook's reasons for using them.

## PARK-EMER-10: Stopping for law enforcement

> WHEN stopped by a law enforcement officer, the DRIVER MUST turn on the right turn signal, move completely onto the right shoulder even if in the carpool or high-occupancy vehicle lane, and stop in a well-lit area when possible.

### S2-066. Condition says the driver is already stopped, but the actions are for pulling over

*condition* · minor · medium confidence

The rule's condition is "WHEN stopped by a law enforcement officer". This reads as if the vehicle has already come to a stop. The actions, however, only make sense while pulling over: 11.69 says "Turn on your right turn signal to acknowledge that you see the officer", and 11.70 says "Move completely onto the right shoulder… Stop in a well-lit area when possible." So the situation is the moment an officer signals the driver to pull over, not after the stop. A driving model could take the trigger to be the vehicle being stationary, and then never apply the rule.

- Fix: when: "a law enforcement officer signals the DRIVER to pull over"; statement: "WHEN a law enforcement officer signals the DRIVER to pull over, the DRIVER MUST turn on the right turn signal, move completely onto the right shoulder even if in the carpool or high-occupancy vehicle lane, and stop in a well-lit area when possible."
- **Proposed triage: fix as proposed.** "WHEN a law enforcement officer signals the DRIVER to pull over, …".

### S2-067. Reason for the turn signal is left out of the note

*note* · minor · medium confidence

Block 11.69 gives a reason for signalling: "to acknowledge that you see the officer". The instructions say `note` should record a reason the handbook gives, but the rule's note is empty.

- Fix: note: "The handbook says the right turn signal is used to acknowledge that the driver sees the officer (11.69)."
- **Proposed triage: fix as proposed.** task.md: a note gives "a reason the handbook gives".

## PARK-EMER-12: Stay in the vehicle after stopping for vehicle trouble

> WHEN the DRIVER has stopped because of vehicle trouble, the DRIVER MUST stay in the vehicle until help arrives, UNLESS the vehicle is on a freeway.

### S2-068. Freeway exception is not supported by the cited blocks

*unsupported exception* · major · high confidence

The rule adds "UNLESS the vehicle is on a freeway", but neither cited block mentions freeways. 9.60: "If you need to stop because of vehicle trouble:" and 9.65: "Call for emergency roadside assistance and stay in your vehicle until help arrives." The note admits the exception "is inferred, so that this rule does not contradict PARK-EMER-07". Avoiding a clash with another rule is not a reason to add an exception the cited text does not state. As written, the rule exempts every freeway breakdown from the instruction to stay in the vehicle, and the cited blocks do not support that.

- Fix: Set unless to "" and statement to "WHEN the DRIVER has stopped because of vehicle trouble, the DRIVER MUST stay in the vehicle until help arrives." If a freeway exception is stated elsewhere, cite that block. Otherwise drop the exception and record any apparent conflict with PARK-EMER-07 in the note.
- **Proposed triage: rejected.** Re-raises a0 M8. The exception is inferred so that the rule does not contradict PARK-EMER-07 on a freeway, and the note says so. CA overtaking b3 S3-005 added such an exception, inferred and stated in the note. The atomic judge cannot see EMER-07.

### S2-069. Instruction to call for roadside assistance is left out of the action

*completeness* · minor · medium confidence

9.65 gives one combined instruction: "Call for emergency roadside assistance and stay in your vehicle until help arrives." The rule's action keeps only the second half, and the call step appears only in the note. That leaves the handbook's command half-captured. Staying "until help arrives" also assumes help has been called.

- Fix: Set action to "call for emergency roadside assistance and stay in the vehicle until help arrives". Update the statement to match: "WHEN the DRIVER has stopped because of vehicle trouble, the DRIVER MUST call for emergency roadside assistance and stay in the vehicle until help arrives." Then remove the call step from the note.
- **Proposed triage: rejected.** a0 M8 kept the call for assistance in the note: the rule is about staying with the stopped vehicle.

## PARK-EMER-13: Flashers and wait after pulling off in fog

> WHEN the DRIVER has pulled off the road because the fog is too thick to drive safely, the DRIVER MUST activate the emergency flashers and wait for conditions to improve.

### S2-070. "wait for conditions to improve" is vague but not listed

*vague terms* · minor · medium confidence

The action "wait for conditions to improve" never says when the driver may move on. The handbook gives no visibility threshold or other test either: 15.145: "…wait for conditions to improve." Under the extractor's instructions, a judgement left to the driver should appear in `vague_terms`. Only "too thick to drive safely" is listed.

- Fix: Add to vague_terms: {"term": "wait for conditions to improve", "explanation": "no criterion given for when conditions have improved enough to resume driving"}.
- **Proposed triage: fix as proposed.** Added: "wait for conditions to improve", "no criterion given for when conditions have improved".

## PARK-EMER-14: Pulling over in high winds

> WHEN driving in high winds, the DRIVER SHOULD consider pulling over and waiting for the storm to pass.

### S2-071. "the storm" has no antecedent in the rule's condition

*clarity* · minor · medium confidence

The condition is "driving in high winds", but the action says "waiting for the storm to pass". No storm is mentioned anywhere in the rule, so the reader cannot tell what must pass before driving resumes. The handbook ties the two together: 15.129 opens with "When driving in high winds:" and 15.134 says "…wait for the storm to pass." In that context, the storm is the high-wind event.

- Fix: action: "consider pulling over and waiting for the high winds to pass"; statement: "WHEN driving in high winds, the DRIVER SHOULD consider pulling over and waiting for the high winds to pass."
- **Proposed triage: fix, the note form.** "the storm" is 15.134's word. The note adds: "15.134's 'the storm' is the high winds of 15.129."

### S2-072. Added hedge "consider" is neither the handbook's wording nor listed as vague

*vague terms* · minor · medium confidence

15.134 says "Be proactive. It may be safer to pull over and wait for the storm to pass." The rule wraps the action in "consider", which stacks a second hedge on top of the SHOULD modal. The rule also never states the condition the handbook implies, that pulling over is the safer choice. The rule gives the model no criterion for when to actually pull over, and this open judgement is not recorded in vague_terms.

- Fix: action: "pull over and wait for the high winds to pass when it is safer to do so"; add to vague_terms: {"term": "when it is safer to do so", "explanation": "no criterion given for when stopping is safer than continuing"}.
- **Proposed triage: fix as proposed.** 15.134 says only that it "may be safer". The action becomes "pull over and wait for the storm to pass when it is safer to do so", with the vague term "when it is safer to do so" ("no criterion given for when stopping is safer than continuing").

## No findings (17 rules)

PARK-GEN-02, PARK-GEN-07, PARK-PAR-07, PARK-HILL-01, PARK-HILL-05, PARK-PROH-02, PARK-PROH-04, PARK-PROH-05, PARK-PROH-09, PARK-PROH-11, PARK-NOSTP-04, PARK-EMER-01, PARK-EMER-02, PARK-EMER-04, PARK-EMER-05, PARK-EMER-07, PARK-EMER-11
