# Atomic check (stage 2): gold_set\mto\turning\a1_format.json

Judge: openrouter/claude-opus-5.5 · run folder: `runs\20261202-002135-check-atomic-turning-a2` (requests, responses, findings.jsonl, triage.csv) · 100 rules checked, 0 failed calls · $2.3072

**148 findings** (7 major, 141 minor) in 82 rules.

**Triage:** every finding has a Triage line below it. Fixes were applied to `a2_atomic.json`, which started as an exact copy of `a1_format.json`. Decisions follow this scope's a0 triage, the overtaking and parking `allow_list.md` and `error_set.md`, and the reviewer's two principles from a0 (add as few rules as possible; one concept stated in two places is one rule, at the stronger wording).
- **Counts:** 79 fixed, 55 rejected, 14 ignored.
  - Of the 7 major findings, 4 were fixed: S2-061, S2-082 and S2-103 (MAY ONLY on RT-09, LT-15 and SIG-07 became MAY, reopening a0 G7 on new evidence; the a0 G7 notes were replaced) and S2-070 (LT-03, and RT-06 with it, limited to intersections). 3 were rejected: S2-010 and S2-040 (settled at a0 M8.1) and S2-030 (GEN-19 kept at a0 S5).
- **No rules were added, removed or renumbered.** Every split the judge suggested was rejected or turned into a rewording or a note.
- **Vocabulary:** BIKE LANE was added (S2-059; "A lane reserved for cyclists, typically marked by a solid white line.", evidence `6.40`), and "on the same road" was dropped from U-TURN (S2-131). There are now 15 terms.
- **Force changed:** GEN-15 became REQUIREMENT (S2-024; 21.10 "where you must stop" recorded, `21.10` and `21.12` cited).
- After the fixes there are 100 rules. The stage-1 format check passes with no errors, every rule id named in a note exists, and no condition mixes AND and OR.

## TURN-GEN-01: Check around before turning

> WHEN about to turn a corner or turn around, the DRIVER MUST check the mirrors and over the shoulder to make sure the way is clear and there is enough space to complete the move safely.

### S2-001. Vague word "safely" not listed in vague_terms

*vague terms* · minor · medium confidence

The statement ends "…enough space to complete the move safely." The word "safely" leaves open what counts as a safe completion: no margin, speed or gap is given. It comes from 9.1: "…you have enough space to complete the move safely." The rule lists "enough space" and "the way is clear" as vague terms but not "safely".

- Fix: Add to vague_terms: {"term": "safely", "explanation": "no criterion given for a safe completion of the move"}.

**Triage:** Fixed as proposed: add the vague term "safely".

## TURN-GEN-02: Signal well before turning

> WHEN intending to turn, the DRIVER MUST signal well before the turn and make sure other road users can see the signal.

### S2-002. "Other drivers" broadened to "other road users"

*faithfulness* · minor · medium confidence

The rule's action says "make sure other road users can see the signal". The only block that states this visibility duty says drivers: 5.9: "Give the correct signal well before taking the action and make sure other drivers can see it." "Road users" also takes in pedestrians and cyclists. That may be a sensible reading, but the cited blocks do not say it.

- Fix: Change action to "signal well before the turn and make sure other drivers can see the signal". Update the statement to match: "WHEN intending to turn, the DRIVER MUST signal well before the turn and make sure other drivers can see the signal."

**Triage:** Fixed, differently: write "make sure other DRIVERS can see the signal". DRIVER is now defined (a0 M1), so the handbook's word can be used without the lowercase problem that led to "road users" in a0 G3.

### S2-003. "Correct" signal requirement dropped

*completeness* · minor · medium confidence

5.9 says "Give the correct signal well before taking the action". The rule says only "signal", so it no longer says the signal must match the direction of the turn.

- Fix: Change action to "give the correct turn signal well before the turn and make sure other drivers can see it". Update the statement to match.

**Triage:** Fixed as proposed: "give the correct signal well before the turn".

## TURN-GEN-03: Hand signals for turns

> WHEN intending to turn AND the turn signals are not working, the DRIVER MUST use hand and arm signals: for a left turn the left arm extended straight out, for a right turn the left arm extended out and bent up at a right angle.

### S2-004. Caption citation adds nothing to the rule

*citation* · minor · medium confidence

The rule cites "5.7-c", the caption "Diagram 2-8". The caption is only a label; its words give none of the rule's content. The arm positions come from the image in "5.7" and the instruction from "5.10": "If your turn signals and brake lights are not working, use hand and arm signals." The instructions say to cite a caption only when its words are directly relevant to the rule.

- Fix: Change evidence to ["5.10", "5.7"]. The note can still refer to Diagram 2-8 by name.

**Triage:** Rejected: settled at a0 C4 (the caption citation is harmless; ignored).

## TURN-GEN-04: Signalling does not give right-of-way

> WHEN having signalled a turn, the DRIVER MUST make sure the way is clear before turning.

### S2-005. 5.11 supports a different condition than the rule states

*citation* · minor · low confidence

5.11 says "After signalling, move only when it is safe to do so." That is a "safe to move" test, while the rule's action is "make sure the way is clear before turning". The duty to check that the way is clear comes from 7.25 ("You must make sure the way is clear") and 5.9 ("Check that the way is clear before you act, just signalling is not enough"). Citing 5.11 suggests its wording is captured, but its own vague condition ("when it is safe") does not appear in the rule or its vague_terms.

- Fix: Either remove 5.11 from evidence (evidence: ["7.25", "5.9"]), or keep it and add to the note: "5.11 adds that after signalling the driver should move only when it is safe to do so."

**Triage:** Fixed with the note option: "5.11 adds that after signalling, the DRIVER should move only when it is safe to do so."

### S2-006. Title claims a point the statement does not express

*clarity* · minor · low confidence

The title "Signalling does not give right-of-way" states a principle from 7.25. The statement only requires checking that the way is clear before turning. The no-right-of-way point appears only in the note, so the title misdescribes the rule's content.

- Fix: Change title to "Check the way is clear after signalling a turn".

**Triage:** Fixed as proposed: title "Check the way is clear after signalling a turn".

## TURN-GEN-05: Yield when turning at intersections

> WHEN turning left or right at any intersection, the DRIVER MUST yield the RIGHT-OF-WAY.

### S2-007. Rule does not say whom the turning driver must yield to

*completeness* · minor · low confidence

The action "yield the RIGHT-OF-WAY" names no road user to yield to. Read alone, it gives a driving model no situation it can recognize or act on. The same cited block names those road users. 7.20: "If you are turning left, you must wait for approaching traffic to pass or turn and for pedestrians in or approaching your path to cross. If you are turning right, you must wait for pedestrians to cross if they are in or approaching your path". The note points to TURN-LT-03 and TURN-RT-06, but the rule itself does not stand on its own as the instructions require.

- Fix: Make the action concrete, e.g. action: "yield the RIGHT-OF-WAY to approaching traffic and to pedestrians in or approaching the DRIVER's path"; statement: "WHEN turning left or right at any intersection, the DRIVER MUST yield the RIGHT-OF-WAY to approaching traffic and to pedestrians in or approaching the DRIVER's path." Alternatively, keep the general wording and add to the note that this restates the handbook's general sentence, and that the concrete duties are in TURN-LT-03 and TURN-RT-06.

**Triage:** Rejected: the note already points to the specific yielding rules (TURN-LT-03, TURN-RT-06); a rule whose scope is completed by sibling rules is not an error (overtaking allow list, b2 S2-010).

## TURN-GEN-06: Slow down before the turn

> WHEN about to turn, the DRIVER MUST slow down before entering the turn.

### S2-008. Amount of slowing is left open but not listed as vague

*vague terms* · minor · medium confidence

The action "slow down before entering the turn" gives no target speed or amount of slowing. The handbook leaves this to the driver and only says it scales with sharpness: 9.4: "the sharper the turn, the slower you should go." A driving model reading only this rule cannot tell how much to slow, yet `vague_terms` is empty.

- Fix: Set vague_terms to [{"term": "slow down", "explanation": "no target speed given; the handbook only says sharper turns need lower speed"}].

**Triage:** Ignored: "slow down" is an action, not a vague phrase; the sharpness advice is in the note (a0 M5).

## TURN-GEN-07: Finish braking before steering

> WHEN turning, the DRIVER MUST finish braking before turning the steering wheel.

### S2-009. Condition 'turning' is broader and vaguer than the handbook's corner-turn context

*condition* · minor · low confidence

The rule's condition is "WHEN turning". The source sentence sits under the section "Turning a corner" and describes the approach to a turn: 9.4: "Slow down before you enter the turn… finish braking before you turn the steering wheel." The braking happens before the turn starts, so "WHEN turning" is slightly circular: the driver must finish braking before turning, while already turning. A model could read it as applying only once a turn is under way. A condition about approaching or entering a turn matches the handbook more closely.

- Fix: Set when: "approaching a turn at a corner". Statement: "WHEN approaching a turn at a corner, the DRIVER MUST finish braking before turning the steering wheel."

**Triage:** Fixed as proposed: when "about to turn" (matches GEN-06).

## TURN-GEN-08: Traffic check on the approach

> WHEN approaching an intersection to make a turn or approaching the stopping point for a THREE-POINT TURN, the DRIVER MUST look all around and check the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes or pulling over.

### S2-010. Two different traffic-check procedures merged; intersection-turn steps applied to the three-point turn

*faithfulness* · major · high confidence

The rule combines two situations that the handbook describes separately. 29.22 (left and right turns) says: "Before slowing down, look all around you. Use your rearview and side mirrors to check traffic behind you. If you change lanes… check your blind spot…". 29.266 (three-point turn) says only: "Before slowing down, check traffic in front and behind you. If necessary, check your blind spot before pulling over to the right side of the road to stop." The merged rule therefore tells a driver approaching a THREE-POINT TURN to "look all around and check the rearview and side mirrors", which 29.266 does not say. It also attaches "if changing lanes or pulling over" to both situations, so lane-change and pull-over checks are mixed across turn types. The note acknowledges the difference but does not fix the statement. The instructions say to keep apart rules that apply to different situations.

- Fix: Split into two rules. TURN-GEN-08: when "approaching an intersection to make a turn", action "look all around and check traffic behind with the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes", evidence ["29.22"]. New rule (e.g. TURN-3PT-xx): when "approaching the place to stop for a THREE-POINT TURN", action "check traffic in front and behind before slowing down, and, if necessary, check the BLIND SPOT before pulling over to the right side of the road to stop", evidence ["29.266"], with vague_terms [{"term":"if necessary","explanation":"does not say when the blind-spot check is needed"}].

**Triage:** Rejected: re-raises a settled triage. Reviewer decision at a0 M8.1: the intersection and three-point-turn approaches state the same steps, so one rule covers both (fewer rules; one concept stated in two places is one rule). The small wording difference ("look all around" vs "check traffic in front and behind") is covered by the note.

### S2-011. "If necessary" qualifier on the three-point-turn blind-spot check dropped

*vague terms* · minor · medium confidence

29.266 makes the blind-spot check before pulling over conditional: "If necessary, check your blind spot before pulling over…". The rule instead states it as a plain obligation when "pulling over". It drops the handbook's qualifier and does not list it as a vague term. A driving model would read the check as always required, although the handbook leaves it to the driver's judgement.

- Fix: In the three-point-turn rule, keep the qualifier: "…and, if necessary, check the BLIND SPOT before pulling over to the right side of the road to stop". Add the vague term {"term":"if necessary","explanation":"does not say when the blind-spot check is needed"}.

**Triage:** Fixed: action ends "…if changing lanes or, if necessary, before pulling over"; add the vague term "if necessary".

## TURN-GEN-09: When to turn on the signal

> WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST turn on the signal before slowing down for the turn, UNLESS there are vehicles waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point.

### S2-012. Condition says any "turn" but the source covers turns at intersections

*scope* · minor · medium confidence

The rule's condition is "approaching a turn", which would also cover turns into driveways or lanes. Block 29.26 sits under "Left and right turns > The approach > Signal" and speaks of "between you and the intersection". The rule's own exception also refers to "the intersection", which has no antecedent in the condition "a turn". So the condition and the exception do not match.

- Fix: Set when to: "approaching a left or right turn at an intersection OR approaching the stopping point for a THREE-POINT TURN".

**Triage:** Rejected: the exception names both places ("the intersection or stopping point"), matching the widened condition from a0 M8.1.

### S2-013. Two situations merged into one rule with mismatched wording

*structure* · minor · low confidence

The rule merges the intersection-turn approach (29.26) and the three-point-turn approach (29.268) into one entry. The merge leaves several awkward pairings. The action "before slowing down for the turn" suits intersection turns. For a three-point turn, 29.268 says only "before slowing down", meaning slowing to the stopping point. The exception "the intersection or stopping point" has to be matched by the reader to each disjunct of the condition. The instructions say to keep apart rules that apply to different situations.

- Fix: Split the entry into two rules. (a) "WHEN approaching a left or right turn at an intersection, the DRIVER MUST turn on the signal before slowing down for the turn, UNLESS there are vehicles waiting to enter the road from side roads or driveways between the DRIVER and the intersection." with evidence ["29.26"]. (b) "WHEN approaching the stopping point for a THREE-POINT TURN, the DRIVER MUST turn on the signal before slowing down, UNLESS there are vehicles waiting to enter the road from side roads or driveways between the DRIVER and the stopping point." with evidence ["29.268"]. Alternatively, keep one rule and add a note explaining how the disjuncts pair up.

**Triage:** Rejected: re-raises a settled triage. Reviewer decision at a0 M8.1: the intersection and three-point-turn approaches state the same steps, so one rule covers both (fewer rules; one concept stated in two places is one rule).

## TURN-GEN-10: Reduce speed steadily on the approach

> WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST steadily reduce speed.

### S2-014. Note weakens the clutch-coasting instruction to 'should not'

*strength* · minor · high confidence

The note says the blocks state the driver "should not coast with a foot on the clutch pedal". Both cited blocks word this as a plain command, which is an INSTRUCTION (MUST NOT), not advice: 29.28: "Do not coast with your foot on the clutch pedal." and 29.270: "…Do not coast with your foot on the clutch pedal." A checker reading the note would take the wrong strength.

- Fix: Change the note to: "The same road-test steps (29.28, 29.270) also say a manual-transmission driver may downshift while slowing (PERMISSION) and must not coast with a foot on the clutch pedal (INSTRUCTION); these are separate rules."

**Triage:** Fixed the note wording: "…may downshift while slowing, and are told not to coast with a foot on the clutch pedal." The steps stay out of scope (a0 S1), so no separate rules.

### S2-015. 'stopping point' for the three-point turn is not stated in the cited block

*faithfulness* · minor · low confidence

The rule's condition reads "approaching … the stopping point for a THREE-POINT TURN". Block 29.270 says only "Steadily reduce speed." The situation comes from its section heading, "Three-point turn > The approach > Speed". Nothing in the cited block mentions a stopping point, so this wording is the extractor's inference.

- Fix: Set when to "approaching a turn OR approaching the place where a THREE-POINT TURN will be made". Add to the note: "For the three-point turn, the situation is taken from the section heading of 29.270 ('Three-point turn > The approach > Speed')."

**Triage:** Rejected: the three-point-turn situation comes from the cited block's own section; settled at a0 M8.1.

## TURN-GEN-11: Following distance while slowing

> WHEN slowing down for a turn behind another vehicle, the DRIVER MUST keep at least a two- to three-second distance behind the vehicle in front.

### S2-016. Ambiguous 'at least two- to three-second' range not flagged

*vague_terms* · minor · medium confidence

The action reads "keep at least a two- to three-second distance". A minimum stated as a range does not say whether two or three seconds is the floor. 29.30 words it the same way: "keep at least a two to three-second distance". The rule keeps this wording but leaves `vague_terms` empty, so a driving model is not told that the minimum gap is open to judgement.

- Fix: Add to vague_terms: {"term": "at least a two- to three-second distance", "explanation": "range given as a minimum; does not say whether two or three seconds is the floor"}.

**Triage:** Rejected: a number the handbook gives is not vague (task.md: "Numbers the handbook gives … are not vague").

### S2-017. Turn context comes only from the section heading, and the note does not say so

*note* · minor · medium confidence

Block 29.30 says only "While slowing down, keep at least a two to three-second distance…". It does not mention turning. The rule's condition "slowing down for a turn" comes from the section heading "Left and right turns > The approach > Space" on the page "The Level Two Road Test", which describes the road test. The note is empty, so a checker is not told that the turn context is inferred from the heading.

- Fix: Set note to: "Block 29.30 does not mention turning; the turn context comes from its section heading 'Left and right turns > The approach > Space' on the Level Two Road Test page, which describes what is expected on the road test."

**Triage:** Rejected: road-test steps are cited as the source without a note; the citation shows where the rule comes from (parking allow list: road-test blocks cited without their lead-in; no "stated on two pages" note needed).

## TURN-GEN-12: No rolling while stopped

> WHEN the DRIVER cannot complete the turn without stopping because the way is not clear or there is a stop sign or red light, the DRIVER MUST come to a complete stop and not let the vehicle roll forward or backward.

### S2-018. "the turn" is not introduced, so the rule does not stand alone

*clarity* · minor · medium confidence

The condition reads "the DRIVER cannot complete the turn without stopping". It uses "the turn" as if a turn were already established, but nothing in the rule says the DRIVER is making a left or right turn. The source section is "Left and right turns > If stopped". The instructions require each rule to name its situation rather than lean on context.

- Fix: when: "the DRIVER is making a left or right turn AND cannot complete the turn without stopping because the way is not clear OR there is a stop sign OR a red traffic light"; update statement accordingly.

**Triage:** Fixed: when "making a turn AND the DRIVER cannot complete it without stopping because the way is not clear or there is a stop sign or red light".

### S2-019. Condition alternatives use lowercase 'or' and paraphrase 'red traffic light'

*format* · minor · medium confidence

The condition joins its alternative facts with lowercase "or": "because the way is not clear or there is a stop sign or red light". The grammar requires FACTs to be joined with OR. It also shortens the handbook's "red traffic light" (29.32: "…you face a stop sign or red traffic light") to "red light".

- Fix: Write the condition as "…because the way is not clear OR there is a stop sign OR there is a red traffic light".

**Triage:** Rejected: alternatives joined by a lowercase "or" inside one fact is the accepted form (overtaking a0 G1; parking allow list).

### S2-020. Positive duty and prohibition combined under MUST

*grammar* · minor · low confidence

The action "come to a complete stop and not let the vehicle roll forward or backward" puts a prohibition (29.34: "Do not let your vehicle roll…") inside a MUST action. A checker comparing modals would miss the MUST NOT. The rule's title ("No rolling while stopped") emphasises the prohibition, not the stop.

- Fix: Either split the rule into a MUST rule ("come to a complete stop") and a MUST NOT rule ("let the vehicle roll forward or backward"), or keep it combined and say so in the note.

**Triage:** Rejected: a positive and a negated phrase in one MUST action, positive first, is the accepted form (overtaking a0 M3; parking allow list).

### S2-021. Note omits the 'do not back up past the stop line' instruction from the same block

*note* · minor · low confidence

Cited block 29.34 also says "If you have to stop after you have passed the stop line, do not back up." This instruction is closely related to not rolling backward. The note mentions the move-forward step but not this one, so a checker cannot tell whether it is covered elsewhere.

- Fix: Add to the note: "29.34 also instructs not to back up if the stop is made after passing the stop line; that is a separate MUST NOT rule."

**Triage:** Rejected: the note need not list other rules from the same block (overtaking S2-002); the back-up instruction is GEN-13.

## TURN-GEN-14: Space when stopped behind another vehicle

> WHEN stopped behind another vehicle at an intersection while waiting to turn, the DRIVER MUST leave enough space to pull out and pass the vehicle ahead without having to back up.

### S2-022. Turn-only condition is not stated in the block text and not explained in the note

*scope* · minor · low confidence

The rule's `when` says "stopped behind another vehicle at an intersection while waiting to turn". The cited block's text has no turn condition: 29.36: "When stopped behind another vehicle at an intersection, leave enough space to pull out and pass without having to back up." The turn context comes only from the section heading "Left and right turns > If stopped > Space". Limiting the rule to turns is reasonable for this topic. However, the note does not say the text itself is general, so a checker may read "while waiting to turn" as handbook wording.

- Fix: Keep the `when` as it is and add to `note`: "The block's text applies to any stop behind another vehicle at an intersection; it is limited to turns here because it sits under the section 'Left and right turns > If stopped'."

**Triage:** Rejected: road-test steps are cited as the source without a note; the citation shows where the rule comes from (parking allow list: road-test blocks cited without their lead-in; no "stated on two pages" note needed).

## TURN-GEN-15: Where to stop before turning

> WHEN the DRIVER's vehicle is the first vehicle approaching an intersection with a red light or stop sign before turning, the DRIVER MUST stop behind the STOP LINE, or at the CROSSWALK if there is no STOP LINE, or at the edge of the sidewalk if there is no CROSSWALK, or at the edge of the intersection if there is no sidewalk.

### S2-023. Same stopping-position rule in 21.10 and 21.12 is not cited

*citation* · minor · medium confidence

The same stop-line, crosswalk, sidewalk, intersection-edge sequence appears in two blocks the rule does not cite. 21.10: "It shows where you must stop. If there is no stop line marked on the road, stop at the crosswalk, marked or not. If there is no crosswalk, stop at the edge of the sidewalk…". 21.12: "If there is no stop line, stop at the crosswalk. If there is no crosswalk, stop at the edge of the sidewalk…". The extractor's instructions say to list every block when the same rule appears in several places. The rule cites only 29.38 and 8.6.

- Fix: Set evidence to ["29.38", "8.6", "21.10", "21.12"].

**Triage:** Fixed as proposed: add `21.10` and `21.12` to GEN-15's evidence.

### S2-024. Force recorded as INSTRUCTION, but a parallel passage says "must stop"

*strength* · minor · medium confidence

29.38 and 8.6 use the plain command "stop", which is INSTRUCTION. Block 21.10 states the same rule with "It shows where you must stop", which is REQUIREMENT wording. The instructions say to record the stronger wording when two passages word the same rule differently, and to say so in `note`. The modal MUST is correct either way, but force should be REQUIREMENT and the note is empty.

- Fix: Set force to "REQUIREMENT". Set note to "Stated on pages 29, 8 and 21. Pages 29 and 8 use the plain command 'stop'; 21.10 says 'where you must stop', so the stronger wording is recorded."

**Triage:** Fixed as proposed (stronger wording recorded, weaker in the note, as the reviewer's principle asks): force REQUIREMENT; note "Stated on pages 29, 8 and 21; 21.10 says 'where you must stop', which is recorded; 29.38 and 8.6 give a plain command."

## TURN-GEN-16: Keep checking traffic while waiting

> WHEN stopped waiting for a green light or for the way to be clear to turn, the DRIVER MUST keep checking traffic all around.

### S2-025. Vague condition "the way to be clear" not listed in vague_terms

*vague terms* · minor · medium confidence

The condition is "stopped waiting for a green light or for the way to be clear to turn". "The way to be clear" leaves to the driver's judgement what gap or sight distance is enough. 29.44 gives no measure: "…waiting for a green light or for the way to be clear, keep checking traffic all around you." The extractor's own example lists the same phrase, "the way is clear", as a vague term ("no gap or sight distance given"). Here `vague_terms` is empty.

- Fix: Set vague_terms to [{"term": "the way to be clear", "explanation": "no gap or sight distance given"}].

**Triage:** Fixed as proposed: add the vague term "the way to be clear".

## TURN-GEN-17: Look left, ahead and right before entering

> WHEN just before entering the intersection to turn, the DRIVER MUST look left, ahead and right, including any sidewalks and paths, to check that the way is clear.

### S2-026. Rule merged from two passages but note is empty

*note* · minor · high confidence

The rule combines 29.44: "Just before entering the intersection, look left, ahead and right to check that the way is clear" (road-test turning guidance) with 16.41: "Check traffic in all directions, including any sidewalks and paths/trails, before entering an intersection" (a general list item, not specific to turns). The phrase "including any sidewalks and paths" comes only from 16.41. The instructions ask for a note when a rule is inferred from two places, but `note` is "".

- Fix: Set note to: "Combined from 29.44 (road-test turn procedure: look left, ahead and right just before entering) and 16.41 (general advice to check all directions, including sidewalks and paths/trails, before entering any intersection). Both are plain commands."

**Triage:** Fixed as proposed: add the note saying the rule combines 29.44 and 16.41, and that "including any sidewalks and paths" comes from 16.41.

### S2-027. Vague timing 'just before' not listed

*vague_terms* · minor · medium confidence

The statement says "WHEN just before entering the intersection to turn". Neither 29.44 nor 16.41 says how soon before entry the look must happen, so "just before" leaves the timing to the driver. Only "the way is clear" is listed in vague_terms.

- Fix: Add to vague_terms: {"term": "just before", "explanation": "no time or distance before entry given"}.

**Triage:** Fixed as proposed: add the vague term "just before".

### S2-028. Section heading cited as evidence

*citation* · minor · low confidence

16.31 is only the list heading "10 ways you can help make Ontario's roads the safest in North America". It states nothing about looking before a turn. The supporting content is in 16.41 alone.

- Fix: Change evidence to ["29.44", "16.41"].

**Triage:** Rejected: settled at a0 C1 (16.31 introduces the list holding 16.41, as overtaking PASS-PROC-01 cites it).

## TURN-GEN-18: Blind spot check if you could be overtaken

> WHEN another vehicle could overtake the DRIVER while turning, the DRIVER MUST check the BLIND SPOT before starting to turn.

### S2-029. Judgement that overtaking is possible not listed as vague

*vague terms* · minor · low confidence

The condition "another vehicle could overtake the DRIVER while turning" leaves it to the driver to decide when overtaking is possible. It gives no criteria, such as lane layout or whether a vehicle is nearby. The source says the same: 29.44: "If it is possible for another vehicle to overtake you while you are turning…". Yet `vague_terms` is empty.

- Fix: Add to vague_terms: {"term": "another vehicle could overtake the DRIVER while turning", "explanation": "does not say what situations make overtaking during a turn possible"}.

**Triage:** Fixed as proposed: add the vague term "another vehicle could overtake the DRIVER while turning".

## TURN-GEN-19: Do not force others to avoid you

> WHEN turning, the DRIVER MUST NOT turn in a way that forces another vehicle or PEDESTRIAN that has the RIGHT-OF-WAY to take action to avoid the DRIVER's vehicle.

### S2-030. Road-test assessment criterion recorded as an INSTRUCTION

*strength* · major · medium confidence

The cited text is not a plain command. It is a road-test evaluation criterion that describes what counts as an inadequate traffic check. 29.44: "You have not properly checked traffic if another vehicle or pedestrian has the right-of-way and must take action to avoid your vehicle." The handbook never says "do not" or "never" here. The rule's own note admits it is "Inferred". Calling it INSTRUCTION with MUST NOT treats a description of good practice as an obligation. By the extractor's table, "a description of good practice" is ADVICE, which takes SHOULD or SHOULD NOT.

- Fix: Set force to "ADVICE" and modal to "SHOULD NOT". The statement becomes: "WHEN turning, the DRIVER SHOULD NOT make the turn in a way that forces another vehicle or PEDESTRIAN that has the RIGHT-OF-WAY to take action to avoid the DRIVER's vehicle." Keep the note explaining that the rule comes from a road-test criterion on checking traffic.

**Triage:** Rejected (reviewer decision): GEN-19 was kept at a0 S5 knowing it is inferred from a grading criterion, and its note says so. It sits among 29.44's plain commands, so INSTRUCTION follows the passage.

### S2-031. Redundant 'turn' in the action after 'WHEN turning'

*wording* · minor · low confidence

The statement reads "WHEN turning, the DRIVER MUST NOT turn in a way that forces…". The action repeats the condition. It would read more clearly if it named the effect to avoid or the manner of the turn.

- Fix: Change the action to "make the turn in a way that forces another vehicle or PEDESTRIAN that has the RIGHT-OF-WAY to take action to avoid the DRIVER's vehicle", and update the statement to match.

**Triage:** Fixed as proposed: action "make the turn in a way that forces…".

### S2-032. Intersection context of the source dropped

*scope* · minor · low confidence

29.44 sits under "Left and right turns > Making the turn > Traffic check" and refers to "Just before entering the intersection". The rule's condition "turning" generalises this to every turn, such as a turn into a driveway or a U-turn, which the cited block does not address. The principle may well hold generally, but the citation supports only turns at intersections.

- Fix: Change the condition to "turning left or right at an intersection". Alternatively, keep "turning" and add to the note: "Source addresses left and right turns at intersections; applied to turns generally."

**Triage:** Fixed as proposed: when "turning left or right at an intersection".

## TURN-GEN-20: Start promptly

> WHEN it is safe to start the turn, the DRIVER MUST move ahead within four to five seconds.

### S2-033. Road-test context not noted

*note* · minor · medium confidence

The cited block comes from page 29, "The Level Two Road Test", under "Left and right turns > Making the turn > Speed". It describes what the examiner checks during the test: 29.50: "Move ahead within four to five seconds after it is safe to start." The rule gives this as a general driving obligation, and `note` is empty, so a checker cannot see where the source comes from or that the timing is a road-test criterion.

- Fix: Set note to: "From the Level Two Road Test section (what the examiner looks for when you make a turn); worded as a plain command, so recorded as INSTRUCTION. The same block also gives separate speed rules for the turn."

**Triage:** Rejected: road-test steps are cited as the source without a note; the citation shows where the rule comes from (parking allow list: road-test blocks cited without their lead-in; no "stated on two pages" note needed).

### S2-034. Condition does not say the driver is waiting to turn

*clarity* · minor · low confidence

"move ahead" assumes the driver is stopped or waiting to make a turn. The condition "it is safe to start the turn" never states that situation. A driving model may not know that the four-to-five-second window starts from a wait at the turn, beginning at the moment it becomes safe to go.

- Fix: when: "the DRIVER is waiting to make a turn AND it becomes safe to start the turn"; action: "start the turn within four to five seconds after it becomes safe"; statement: "WHEN the DRIVER is waiting to make a turn AND it becomes safe to start the turn, the DRIVER MUST start the turn within four to five seconds after it becomes safe." Update the vague_terms entry to match the new wording ("it becomes safe to start the turn").

**Triage:** Fixed as proposed: when "the DRIVER is waiting to make a turn AND it becomes safe to start the turn", action "start the turn within four to five seconds after it becomes safe"; the vague term becomes "it becomes safe to start the turn".

## TURN-GEN-21: Steady, controlled speed in the turn

> WHEN making the turn, the DRIVER MUST turn at a steady speed slow enough to keep full control of the vehicle without slowing down other traffic, increasing speed gradually as the turn is completed.

### S2-035. Condition 'making the turn' does not stand alone

*grammar* · minor · medium confidence

The condition "WHEN making the turn" uses the definite article as if a specific turn had already been introduced. The instructions require each rule to "stand on its own" and to name the situation. Read alone, the rule does not say which turn it means. The cited blocks are general: 29.50: "Make the turn at a steady speed…"; 9.5 (section "Turning a corner"): "Gradually increase speed as you complete the turn." Both apply to any left or right turn.

- Fix: Set when to "making a left or right turn" and statement to "WHEN making a left or right turn, the DRIVER MUST turn at a steady speed slow enough to keep full control of the vehicle without slowing down other traffic, increasing speed gradually as the turn is completed."

**Triage:** Fixed as proposed: when "making a left or right turn".

### S2-036. Vague phrases 'steady speed' and 'without slowing down other traffic' not listed

*vague terms* · minor · medium confidence

The statement keeps the handbook's "steady speed" and "without slowing down other traffic" (29.50). Neither gives a number: the first sets no speed or allowed variation, and the second does not say how much delay to other traffic counts as slowing it down. Only "slow enough to keep full control" and "gradually" are listed in vague_terms.

- Fix: Add to vague_terms: {"term": "steady speed", "explanation": "no speed or allowed variation given"} and {"term": "without slowing down other traffic", "explanation": "does not say how much delay to others is acceptable"}.

**Triage:** Fixed as proposed: add the vague terms "steady speed" and "without slowing down other traffic".

## TURN-GEN-22: Turn into the corresponding lane

> WHEN making a turn, the DRIVER MUST turn into the lane on the intersecting road that corresponds to the lane turned from, without going over any lane markings or curbs, UNLESS the turn is a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons.

### S2-037. Exception does not say what to do when the right lane is blocked

*completeness* · minor · medium confidence

The UNLESS clause removes the obligation when "the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons", but it does not say what the driver should do instead. The same cited block states the alternative: 29.56: "…move directly to the next available lane." A model reading only this rule learns that the corresponding-lane requirement lapses, but not where to end the turn. The note points to other rules (TURN-RT-07, TURN-RT-14) rather than stating it.

- Fix: Add to note: "In the blocked-lane case, 29.56 says to move directly to the next available lane; this is stated as its own rule (TURN-RT-07/TURN-RT-14)." Alternatively, confirm that those rules cite 29.56 for this action.

**Triage:** Rejected: the note already says what the finding asks (it names TURN-RT-07 and TURN-RT-14 for the blocked lane).

### S2-038. "corresponds to the lane turned from" is left open but not listed as vague

*vague terms* · minor · medium confidence

The rule requires turning into "the lane on the intersecting road that corresponds to the lane turned from". Neither 29.52 nor 29.56 explains which lane corresponds, for example when the two roads have different numbers of lanes, or when several lanes turn. The phrase leaves a judgement to the driver, so it should be listed in vague_terms.

- Fix: Add to vague_terms: {"term": "corresponds to the lane turned from", "explanation": "does not say how lanes correspond when the roads have different numbers of lanes or there are multiple turn lanes"}.

**Triage:** Ignored: "corresponds" is the handbook's own term, and the left-turn rules LT-10 to LT-13 spell out the lanes for each road type.

### S2-039. Road-test source not mentioned in note

*note* · minor · low confidence

Both cited blocks come from "The Level Two Road Test" (page 29). There they are stated as evaluation criteria for the test ("Turn into the corresponding lane…", "End your turn in the lane…"), not as general traffic law. The note does not tell a checker this. It is relevant to judging the rule's force and context.

- Fix: Append to note: "Source is the Level Two Road Test checklist (page 29); the handbook words it as a plain instruction."

**Triage:** Rejected: road-test steps are cited as the source without a note; the citation shows where the rule comes from (parking allow list: road-test blocks cited without their lead-in; no "stated on two pages" note needed).

## TURN-GEN-23: Mirror check after the turn

> WHEN returning to normal traffic speed after a turn, the DRIVER MUST check the mirrors to become aware of the traffic situation on the new road.

### S2-040. Three-point-turn rule merged into the left/right-turn rule despite different timing

*rule splitting* · major · medium confidence

The rule folds two situations into one. 29.58 (Left and right turns > Completing the turn) says "As you return to normal traffic speed, check your mirrors to become aware of the traffic situation on the new road." 29.284 (Three-point turn > Resume) says "Check your mirrors before increasing speed." The second block sets a different time for the check: before speeding up, not while speeding up. It also does not apply to a "new road", because a three-point turn ends on the same road. The statement only says "returning to normal traffic speed after a turn", so the three-point-turn timing is lost. The instructions say to keep apart rules that apply to different situations.

- Fix: Limit this rule to left and right turns. when: "returning to normal traffic speed after a left or right turn"; statement: "WHEN returning to normal traffic speed after a left or right turn, the DRIVER MUST check the mirrors to become aware of the traffic situation on the new road."; evidence: ["29.58"]; note: "". Add a separate rule: when "resuming after a three-point turn", action "check the mirrors before increasing speed", force INSTRUCTION, modal MUST, evidence ["29.284"].

**Triage:** Rejected: re-raises a settled triage. Reviewer decision at a0 M8.1: the intersection and three-point-turn approaches state the same steps, so one rule covers both (fewer rules; one concept stated in two places is one rule). The note quotes 29.284's own wording ("check the mirrors before increasing speed").

### S2-041. "a turn" is broader than the cited section

*scope* · minor · medium confidence

29.58 sits under "Left and right turns > Completing the turn". The rule's "after a turn" leaves it unclear which turns are covered, for example U-turns and three-point turns. The note then has to stretch the rule to cover three-point turns.

- Fix: Write "after a left or right turn" in the when field and the statement.

**Triage:** Rejected: settled at a0 M8.2 (GEN-23 covers resuming after a three-point turn, and its note says so).

### S2-042. Note uses capitalised THREE-POINT TURN, which is not in the rule's vocabulary

*vocabulary* · minor · low confidence

The note writes "THREE-POINT TURN" in CAPITALS, but the only vocabulary entry listed for this rule is DRIVER.

- Fix: Write "three-point turn" in lowercase, or drop the note once the three-point-turn case becomes its own rule.

**Triage:** Rejected: THREE-POINT TURN is in the rule set's vocabulary; the judge saw only the entries this rule's statement uses. Notes may use defined terms.

## TURN-GEN-24: Accelerate smoothly after the turn

> WHEN returning to normal traffic speed after a turn, the DRIVER MUST accelerate smoothly to blend with the surrounding traffic, moderately in light traffic.

### S2-043. Light-traffic condition is buried in the action

*grammar* · minor · medium confidence

The action "accelerate smoothly to blend with the surrounding traffic, moderately in light traffic" puts a situational condition (light traffic) inside the ACTION. The grammar expects conditions in WHEN. As written, a model has to parse the action to learn that "moderately" applies only in light traffic. The handbook states this as its own sentence, 29.60: "In light traffic, accelerate moderately." The heavier-traffic counterpart, "In heavier traffic, you may have to accelerate more quickly", appears only in the note.

- Fix: Keep the main rule as: when "returning to normal traffic speed after a turn", action "accelerate smoothly to blend with the surrounding traffic". Add a separate rule: "WHEN returning to normal traffic speed after a turn AND traffic is light, the DRIVER MUST accelerate moderately." Cite 29.60 and 29.286, with vague terms "traffic is light" and "moderately".

**Triage:** Rejected: no new rule (reviewer prefers fewer rules). This is the wording accepted for parking OUT-05 at a0 M7.

### S2-044. THREE-POINT TURN in capitals in the note but not in the rule's vocabulary

*vocabulary* · minor · medium confidence

The note writes "THREE-POINT TURN (29.286)" in capitals, which marks it as a defined term. Only DRIVER is listed among the vocabulary entries this rule uses, so the capitalised term has no definition attached to this rule.

- Fix: Write "three-point turn" in lowercase in the note. Alternatively, make sure THREE-POINT TURN is a vocabulary entry with its handbook evidence.

**Triage:** Rejected: same as S2-042.

### S2-045. "normal traffic speed" not listed as vague

*vague_terms* · minor · low confidence

The condition "returning to normal traffic speed" leaves the target speed open; no speed or reference is given. It is not listed in vague_terms, although "smoothly", "moderately" and "light traffic" are.

- Fix: Add to vague_terms: {"term": "normal traffic speed", "explanation": "no target speed given"}.

**Triage:** Fixed as proposed: add the vague term "normal traffic speed".

## TURN-GEN-26: Signal after passing waiting vehicles

> WHEN approaching a turn or the stopping point for a THREE-POINT TURN AND vehicles are waiting to enter the road from side roads or driveways between the DRIVER and the intersection or stopping point, the DRIVER MUST wait until past those entrances before signalling.

### S2-046. Two different situations merged into one rule with an ambiguous 'or' mapping

*rule structure* · minor · medium confidence

The rule combines two separate handbook rules in one condition: 29.26 (Left and right turns): "…between you and the intersection…so that drivers will not think you are turning before the intersection" and 29.268 (Three-point turn): "…between you and your stopping point…so that drivers will not think you are turning". The when clause, "approaching a turn or the stopping point for a THREE-POINT TURN … between the DRIVER and the intersection or stopping point", leaves the reader to work out that the intersection belongs to the turn and the stopping point to the three-point turn. The instructions say to keep apart rules that apply to different situations. Also, "a turn" is broader than the source: 29.26 covers left and right turns at an intersection only.

- Fix: Split into two rules. TURN-GEN-26: when "approaching an intersection to make a left or right turn AND vehicles are waiting to enter the road from side roads or driveways between the DRIVER and the intersection", action "wait until past those entrances before signalling", evidence ["29.26"]. New rule: when "approaching the stopping point for a THREE-POINT TURN AND vehicles are waiting to enter the road from side roads or driveways between the DRIVER and the stopping point", same action, evidence ["29.268"].

**Triage:** Rejected: re-raises a settled triage. Reviewer decision at a0 M8.1: the intersection and three-point-turn approaches state the same steps, so one rule covers both (fewer rules; one concept stated in two places is one rule).

### S2-047. Action omits that the signal must still come before slowing

*completeness* · minor · low confidence

Both blocks place the delay inside the rule "Turn on your signal before slowing down". The rule says only "wait until past those entrances before signalling". It does not say the DRIVER then signals once past the entrances, so a model could read it as permission to skip or indefinitely delay the signal.

- Fix: Change action to: "wait until past those entrances before signalling, then signal". Add to note: "The default is to signal before slowing down (same blocks)."

**Triage:** Rejected: GEN-09 requires the signal, and this rule only delays it; intended overlap with a companion rule (parking allow list, RS-02/RS-11).

## TURN-RT-01: Right turn close to the right side

> WHEN making a right turn, the DRIVER MUST begin and end the turn close to the right side of the road, UNLESS signs or pavement markings indicate otherwise.

### S2-048. Cited diagram shows a right turn on a red light, not the close-to-the-curb rule

*citation* · minor · low confidence

The rule cites figure 9.8, whose alt text is "a right turn at a red light" (Diagram 2-30). That diagram most likely illustrates the separate rule about turning right on a red signal. It does not clearly support the instruction in 9.9: "…always begin and end a right turn close to the right side of the road." The car in it may be shown near the curb, but the diagram's purpose is the red-light situation. Citing it suggests the rule is about red-light turns, or that the diagram is evidence for it.

- Fix: Remove "9.8" from evidence, leaving ["9.9", "22.96", "22.140"]. If it is kept, add a note such as: "Diagram 2-30 (9.8) shows a right turn at a red light, with the car keeping close to the right curb."

**Triage:** Fixed with the note option: "Diagram 2-30 (9.8) shows a right turn with the car keeping close to the right curb." The diagram was viewed at a0 and shows this.

## TURN-RT-02: Move into the right-hand lane

> WHEN preparing to turn right, the DRIVER MUST move into the right-hand lane when the way is clear, or keep as far to the right of the road as possible if the right-hand lane is not marked.

### S2-049. "right-hand lane" does not say which lane on a multi-lane road

*clarity* · minor · medium confidence

The action says "move into the right-hand lane". On a road with several lanes in the driver's direction, this does not say clearly that the driver must use the rightmost lane. The rule cites two blocks that say it explicitly: 9.3: "move into the proper lane, either the far right lane for a right turn…" and 29.24: "Move into the far left or far right lane…". A driving model reading only this rule could take any lane on the right side as acceptable. Using the cited blocks' wording, "far right lane", removes this doubt.

- Fix: Change action to: "move into the far right lane when the way is clear, or keep as far to the right of the road as possible if lanes are not marked". Update statement to match: "WHEN preparing to turn right, the DRIVER MUST move into the far right lane when the way is clear, or keep as far to the right of the road as possible if lanes are not marked."

**Triage:** Fixed as proposed: "move into the far right lane" (9.3, 29.24).

## TURN-RT-04: Check the right blind spot for cyclists

> WHEN turning right, the DRIVER MUST check the mirrors and the right rear BLIND SPOT for CYCLISTS and other smaller vehicles, including in a bike lane, on a sidewalk or on a trail, so as not to cut them off.

### S2-050. 'other smaller vehicles' is vague but not listed or defined

*vague terms* · minor · medium confidence

The action says "for CYCLISTS and other smaller vehicles", but the rule does not define the phrase or list it in vague_terms (which is empty). In 9.10 the phrase "smaller vehicles" is left open; the same block names "cyclists, limited-speed motorcycles, or moped riders" as examples, but a driving model cannot tell what else counts.

- Fix: Add to vague_terms: {"term": "other smaller vehicles", "explanation": "which vehicles count is not defined; 9.10 gives limited-speed motorcycles and mopeds as examples"}. Alternatively write "for CYCLISTS, limited-speed motorcycles, moped riders and other smaller vehicles".

**Triage:** Fixed as proposed: add the vague term "other smaller vehicles".

### S2-051. Bike lane, sidewalk and trail details come only from advisory 7.20 but are given as MUST

*strength* · minor · low confidence

The phrase "including in a bike lane, on a sidewalk or on a trail" is supported only by 7.20: "You should also check your blind spot for cyclists approaching from behind, particularly in a bike lane to your right, on a sidewalk or a trail." That passage is ADVICE. The command wording in 6.35 and 9.10 does not mention these places. Merging them under MUST gives the advisory detail a strength the handbook does not give it. The note does explain the merge, which the instructions allow for the same rule worded differently. However, 7.20's emphasis on these places, and its "approaching from behind", is extra content and not just a rewording.

- Fix: Either keep the merge and expand the note: "The bike lane, sidewalk and trail locations come only from 7.20, which uses 'should'." Or drop these locations from this MUST rule and write a separate ADVICE rule citing 7.20: "WHEN turning right, the DRIVER SHOULD check the BLIND SPOT for CYCLISTS approaching from behind, particularly in a bike lane to the right, on a sidewalk or on a trail."

**Triage:** Fixed with the note option, following the reviewer's principle (stronger wording recorded, weaker in the note): "The bike lane, sidewalk and trail locations come from 7.20, which uses 'should'." No separate rule.

### S2-052. 9.10's conditional ordering of the blind-spot check is not reflected

*completeness* · minor · low confidence

9.10 says: "Look ahead, left, right and left again before starting to turn. If you have not seen any smaller vehicles or pedestrians, check your right rear blind spot." This ties the check to a point in the sequence, before starting the turn and after the visual scan. The rule's condition "turning right" does not say when the check is made, and the note does not mention 9.10's conditional wording.

- Fix: Change when to "about to start a right turn", or add a note: "9.10 places the right rear blind-spot check after scanning ahead, left, right and left, before starting the turn, and words it as conditional on not having seen smaller vehicles or pedestrians; 6.35 states it without condition."

**Triage:** Ignored: GEN-01 and RT-03 already order the checks before the turn.

## TURN-RT-05: Let small vehicles through first

> WHEN turning right AND a CYCLIST, limited-speed motorcycle or moped rider is going through the intersection, the DRIVER MUST let it go through the intersection before turning.

### S2-053. Rule refers to "the intersection" without placing the turn at one

*clarity* · minor · medium confidence

The condition reads "turning right AND a CYCLIST, limited-speed motorcycle or moped rider is going through the intersection". Nothing earlier in the rule names an intersection, so "the intersection" has no referent and the rule does not stand on its own. The rider could also be read as merely approaching, not yet in, the intersection. 9.10 says: "Let cyclists, limited-speed motorcycles, or moped riders go through the intersection before you turn."

- Fix: when: "turning right at an intersection AND a CYCLIST, limited-speed motorcycle rider or moped rider is going through the intersection"; statement: "WHEN turning right at an intersection AND a CYCLIST, limited-speed motorcycle rider or moped rider is going through the intersection, the DRIVER MUST let that rider go through the intersection before turning."

**Triage:** Fixed as proposed: when "turning right at an intersection AND a CYCLIST, limited-speed motorcycle rider or moped rider is going through the intersection".

### S2-054. Vague pronoun "it" in the action

*clarity* · minor · medium confidence

The action "let it go through the intersection before turning" uses "it" for a list of riders ("a CYCLIST, limited-speed motorcycle or moped rider"). This is unclear, and it mixes vehicles with people. In "limited-speed motorcycle or moped rider" it is also unclear whether "rider" applies to both vehicle types.

- Fix: action: "let that rider go through the intersection before turning", and list the actors as "a CYCLIST, limited-speed motorcycle rider or moped rider".

**Triage:** Fixed as proposed: action "let that rider go through the intersection before turning".

## TURN-RT-06: Wait for pedestrians on a right turn

> WHEN turning right AND PEDESTRIANS are in or approaching the DRIVER's path, the DRIVER MUST wait for them to cross.

### S2-055. Diagram caption named in the note is not cited

*citation* · minor · low confidence

The note relies on the caption: "Diagram 2-20 shows a vehicle waiting for a crossing pedestrian." Block 7.20 also points to it: "…if they are in or approaching your path (Diagram 2-20)." The caption block 7.19-c ("Diagram 2-20") is what ties the figure to that reference, but only the figure 7.19 is cited.

- Fix: Add "7.19-c" to evidence: ["7.20", "7.19", "7.19-c", "19.3"].

**Triage:** Rejected: a diagram named only in the note needs no caption citation (overtaking a0 C2; parking a2 S2-015).

### S2-056. Green-light citation covers a narrower situation without saying so

*citation* · minor · low confidence

Block 19.3 is about a green light: "A green light means you may turn left… When turning left or right you must yield the right-of-way to pedestrians crossing the intersection." It states the same duty only at a green light and only for pedestrians crossing the intersection. The rule cites it as general support but does not explain this in the note.

- Fix: Keep 19.3 and extend the note: "Diagram 2-20 shows a vehicle waiting for a crossing pedestrian. 19.3 restates the duty for turns on a green light (yield to pedestrians crossing the intersection)."

**Triage:** Fixed with the note option: add "19.3 restates the duty for turns on a green light."

## TURN-RT-07: Complete into the right-hand lane

> WHEN completing a right turn AND it is safe, the DRIVER MUST turn into the right-hand lane of the road being entered, UNLESS that lane is blocked by parked vehicles or cannot be used for other reasons.

### S2-057. Vague exception wording not listed in vague_terms

*vague terms* · minor · medium confidence

The exception "cannot be used for other reasons" leaves open which reasons make the right-hand lane unusable. It is taken from 29.56: "…where the right lane is blocked with parked vehicles or cannot be used for other reasons…". The extractor lists only "it is safe" in vague_terms. The instructions require every vague phrase in the statement to be listed.

- Fix: Add to vague_terms: {"term": "cannot be used for other reasons", "explanation": "the other reasons are not specified"}.

**Triage:** Fixed as proposed: add the vague term "cannot be used for other reasons".

## TURN-RT-08: Crossing a bike lane to turn right

> WHEN a right turn at a corner or driveway requires entering or crossing a bike lane, the DRIVER MUST enter the bike lane only after ensuring it can be done safely, and then make the turn.

### S2-058. "Take extra care" is dropped from the rule

*completeness* · minor · medium confidence

Block 6.40 gives two instructions for this situation: "Take extra care when you do this. Enter the bike lane only after ensuring that you can do so safely, and then make the turn." The rule keeps only the second. The instruction to take extra care while entering or crossing the bike lane is not in this rule, and the note does not say it is a separate rule.

- Fix: Set action to "take extra care, enter the bike lane only after ensuring it can be done safely, and then make the turn" and update the statement to match. Add {"term": "extra care", "explanation": "no specific precautions given"} to vague_terms. Alternatively, keep it as a separate rule and say so in the note.

**Triage:** Fixed as proposed: action "take extra care, enter the BIKE LANE only after ensuring it can be done safely, and then make the turn"; add the vague term "extra care".

### S2-059. BIKE LANE is a handbook-defined key term left in lowercase

*vocabulary* · minor · medium confidence

The rule depends on recognising a bike lane, and 6.40 defines one: "Bike lanes are reserved for cyclists. They are typically marked by a solid white line." The rule writes "bike lane" in lowercase and has no vocabulary entry for it, so the driving model gets no strict meaning or visual cue for the term.

- Fix: Add the vocabulary entry {"term": "BIKE LANE", "definition": "A lane reserved for cyclists, typically marked by a solid white line.", "evidence": ["6.40"]}. Write "BIKE LANE" in when, action and statement.

**Triage:** Fixed as proposed: add BIKE LANE to the vocabulary (6.40), and write it in capitals in RT-08 and RT-04. Same kind as parking a2 S2-014 (BIKE BOX).

### S2-060. Diagram caption 6.39-c is not cited although the text and note rely on it

*citation* · minor · low confidence

The text points to the diagram by its caption: 6.40 "(See Diagram 2-12)". The note also names "Diagram 2-12". The rule cites figure 6.39 but not its caption 6.39-c.

- Fix: Set evidence to ["6.40", "6.39", "6.39-c"].

**Triage:** Rejected: a diagram named only in the note needs no caption citation (overtaking a0 C2; parking a2 S2-015).

## TURN-RT-09: Right turn on red

> WHEN facing a red light AND having come to a complete stop AND the way is clear, the DRIVER MAY ONLY turn right, UNLESS a sign prohibits turning right on a red light.

### S2-061. MAY ONLY with 'facing a red light' in the condition forbids ordinary right turns

*strength* · major · high confidence

The instructions define MAY ONLY as "allowed when the condition holds, and not otherwise". Because the condition includes "facing a red light", the statement reads as: a right turn is allowed only when facing a red light, after a complete stop, with the way clear. That would forbid right turns on a green light, or where there is no signal. The handbook restricts only the red-light case. 19.11 says "you may turn right on a red light only after coming to a complete stop and waiting until the way is clear", and 9.12 says "you may make a right turn facing a red light as long as you first come to a complete stop". The note says the modal is meant to limit only right turns on red, which shows the statement does not say what it means. Read literally, it also forbids the left turn on red that 19.11 allows.

- Fix: Use modal MAY: when "facing a red light AND having come to a complete stop AND the way is clear", action "turn right", unless "a sign prohibits turning right on a red light". Statement: "WHEN facing a red light AND having come to a complete stop AND the way is clear, the DRIVER MAY turn right, UNLESS a sign prohibits turning right on a red light." Then add to the note: "19.11 words this as 'only after' a complete stop; a right turn on red without first stopping and waiting until the way is clear is not permitted." Alternatively, add a separate MUST NOT rule for turning right on red without a complete stop.

**Triage:** Fixed: modal MAY (force stays PERMISSION); note "19.11 says a right turn on red is allowed only after a complete stop and once the way is clear." New evidence that reopens a0 G7: task.md defines MAY ONLY as "allowed when the condition holds, and not otherwise", so with "facing a red light" in the condition the rule forbids right turns on a green light. The a0 G7 note is removed.

### S2-062. Yielding to pedestrians and other road users is left out of the permission

*completeness* · minor · medium confidence

9.12 attaches conditions to the permission: "Remember to signal your turn and yield to pedestrians and others using the road." The rule and its note leave these out. A model reading only this rule might turn on red once "the way is clear" without explicitly yielding to pedestrians or signalling. This may be covered by other rules, but the rule's own note does not point to them.

- Fix: Either add "AND yielding to pedestrians and others using the road" to the action, or add to the note: "9.12 also says to signal the turn and yield to pedestrians and others using the road; these are captured as separate rules."

**Triage:** Fixed with the note option: link to TURN-RT-10 (signal and yield on a right turn on red).

## TURN-RT-10: Signal and yield on a right turn on red

> WHEN turning right on a red light, the DRIVER MUST signal the turn and yield to PEDESTRIANS and others using the road.

### S2-063. Condition wording drifts from 'facing a red light'

*wording* · minor · low confidence

The rule's condition reads "turning right on a red light". The handbook says 9.12: "you may make a right turn facing a red light". "On a red light" is looser and could be read as any red light nearby, such as a pedestrian or cross-street signal. The handbook's wording ties the rule to the signal facing the driver's own approach.

- Fix: Set when to "turning right while facing a red traffic light" and update the statement to match: "WHEN turning right while facing a red traffic light, the DRIVER MUST signal the turn and yield to PEDESTRIANS and others using the road."

**Triage:** Fixed as proposed: when "turning right while facing a red light".

## TURN-RT-13: Stay back from a large vehicle turning right

> WHEN a LARGE VEHICLE in front is making a right turn, the DRIVER MUST stay well back until the LARGE VEHICLE has completely cleared the lane and not move up into the space that opens up in the right lane.

### S2-064. Note reports content from an uncited, unshown block

*note/citation* · minor · medium confidence

The note says: "Block 9.62 adds that large vehicles may swing wide on the approach to or within a roundabout, and to give them plenty of room." Block 9.62 is not in `evidence` and is not among the blocks shown, so this content is not supported by the rule's citations. It also describes a different situation (roundabouts), not the right turn this rule covers. A checker cannot verify it from this rule.

- Fix: Remove the 9.62 sentence from the note, leaving: "Reason given: the LARGE VEHICLE swings wide left and its trailer can squeeze a vehicle against the curb." Put the roundabout advice in its own rule that cites 9.62.

**Triage:** Rejected: settled at a0 M8.6 (reviewer chose a note only). Something mentioned only in a note needs no citation (overtaking a0 C2).

### S2-065. A prohibition is folded into a MUST action as "and not move up"

*grammar/modal* · minor · low confidence

The handbook gives a prohibition and a command. 6.57: "do not move up into the space that opens up in the right lane" and "Stay well back until the truck has completely cleared the lane." The rule joins them as "MUST stay well back … and not move up into the space". This tucks a MUST NOT inside a MUST action, so the statement is awkward and can be misparsed: the scope of "until" may seem to cover the negated part. It also leaves the prohibition without its own MUST NOT modal.

- Fix: Reword the action so both parts are clearly obligations, for example: action "stay well back, without moving up into the space that opens up in the right lane, until the LARGE VEHICLE has completely cleared the lane". Alternatively, split it into two rules: one where the DRIVER MUST NOT move up into the space that opens up in the right lane, and one where the DRIVER MUST stay well back until the LARGE VEHICLE has completely cleared the lane.

**Triage:** Rejected: a positive and a negated phrase in one MUST action, positive first, is the accepted form (overtaking a0 M3; parking allow list).

## TURN-RT-14: Right lane blocked: next available lane

> WHEN completing a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons, the DRIVER MUST move directly to the next available lane.

### S2-066. Open-ended "cannot be used for other reasons" not listed as vague

*vague terms* · minor · medium confidence

The condition includes "cannot be used for other reasons", taken from 29.56: "…where the right lane is blocked with parked vehicles or cannot be used for other reasons…". The handbook does not say which reasons count, so the driving model must judge when the lane is unusable. The rule's `vague_terms` list is empty.

- Fix: Set vague_terms to [{"term": "cannot be used for other reasons", "explanation": "reasons other than parked vehicles are not specified"}].

**Triage:** Fixed as proposed: add the vague term "cannot be used for other reasons".

## TURN-LT-01: Left turn from the far left lane

> WHEN making a left turn, the DRIVER MUST begin and end the turn in the far left lane in the DRIVER's direction, UNLESS signs or pavement markings indicate otherwise.

### S2-067. Penalty and REQUIREMENT force rest on an inferred link to a generic offence

*strength* · minor · medium confidence

The handbook's own wording in 9.14 is a plain command: "Unless signs or pavement markings tell you not to, always begin and end a left turn in the far left lane…". Under the extractor's table, that is INSTRUCTION. The rule is labelled REQUIREMENT only because of the penalty, but that penalty comes from 22.141: "Improper left turn". That entry does not mention lanes. It may cover other faults, such as turning from the wrong position or not yielding. Tying it specifically to this lane rule is an inference. The note only says where the penalty came from and does not flag this. The modal stays MUST either way, so the instruction to the driver does not change.

- Fix: Either set force to "INSTRUCTION", or keep REQUIREMENT and expand the note to: "Penalty from the table of offences entry 'Improper left turn' (22.141). The table does not say which left-turn faults this covers, so linking it to the lane rule is an inference. The handbook's own wording in 9.14 is a plain command ('always')."

**Triage:** Rejected: settled at a0 M3. The table entry names this offence, as parking 22.99 did.

## TURN-LT-02: Prepare for a left turn

> WHEN preparing to turn left, the DRIVER MUST move into the far left lane when the way is clear, look ahead, behind, left, right and left again, and check the BLIND SPOTS.

### S2-068. "In your direction" dropped from the far-left-lane requirement

*faithfulness* · minor · medium confidence

The rule says "move into the far left lane". The cited block 9.3 qualifies this: "…or the far left lane in your direction for a left turn." Without the qualifier, a model on a two-way road could read "far left lane" as a lane for oncoming traffic. The qualifier is part of the cited evidence and removes that ambiguity.

- Fix: action: "move into the far left lane in the DRIVER's direction of travel when the way is clear, look ahead, behind, left, right and left again, and check the BLIND SPOTS"; update the statement to match.

**Triage:** Fixed as proposed: "move into the far left lane in the DRIVER's direction" (as LT-01 already says).

### S2-069. Signalling step of the same preparation sequence omitted

*completeness* · minor · low confidence

Both cited blocks start the left-turn procedure with signalling. 9.15 says "To make a left turn, signal well before the turn and move into the far left lane…", and 9.3 says "signal well before the turn". The rule is titled "Prepare for a left turn" but leaves this step out, so the procedure is incomplete. If signalling is covered by a separate rule, this rule's note should say so.

- Fix: Either add "signal well before the turn," at the start of the action, or add a note: "Signalling well before the turn (9.15, 9.3) is covered by a separate rule."

**Triage:** Rejected: signalling is GEN-02; a rule whose scope is completed by sibling rules is not an error (overtaking b2 S2-010).

## TURN-LT-03: Wait for oncoming traffic and pedestrians

> WHEN turning left, the DRIVER MUST wait for approaching traffic to pass or turn and for PEDESTRIANS in or approaching the DRIVER's path to cross.

### S2-070. Intersection condition dropped, so the rule covers every left turn

*condition* · major · medium confidence

The cited text limits this duty to intersections. 7.20 says: "At any intersection where you want to turn left or right, you must yield the right-of-way. If you are turning left, you must wait for approaching traffic…". The rule's condition is only "turning left". That extends it to left turns anywhere, such as into driveways or mid-block, which the cited blocks do not support.

- Fix: Set when to "turning left at an intersection" and statement to "WHEN turning left at an intersection, the DRIVER MUST wait for approaching traffic to pass or turn and for PEDESTRIANS in or approaching the DRIVER's path to cross."

**Triage:** Fixed as proposed: when "turning left at an intersection". Also apply to RT-06 ("turning right at an intersection"), which rests on the same sentence of 7.20.

### S2-071. Green-light block 19.3 cited for a general left-turn rule

*citation* · minor · medium confidence

19.3 applies only at a green light: "A green light means you may turn left… When turning left or right you must yield the right-of-way to pedestrians crossing the intersection." It covers only pedestrians, not waiting for approaching traffic to pass or turn. It is not the source of this rule's wording, and citing it blurs the provenance. If it is kept as a second statement of the pedestrian part, the note should say so.

- Fix: Remove 19.3 from evidence, or keep it and add a note: "19.3 restates the pedestrian part for turns on a green light."

**Triage:** Fixed with the note option: "19.3 restates the pedestrian part for turns on a green light."

### S2-072. Diagram 2-20 is tied to the right-turn sentence

*citation* · minor · low confidence

In 7.20 the reference "(Diagram 2-20)" follows the right-turn sentence: "If you are turning right, you must wait for pedestrians… (Diagram 2-20)". The figure 7.19 alt text describes "a vehicle yielding the right-of-way to approaching vehicle turning right and a pedestrian". It may show a left-turning car yielding, but this is unclear. If it is kept, its caption 7.19-c is not cited, and no note explains what the diagram shows.

- Fix: Either remove 7.19 from evidence, or keep it, add 7.19-c, and add a note saying the diagram shows a left-turning vehicle yielding to an oncoming vehicle and a pedestrian.

**Triage:** Rejected: the alt text shows a vehicle yielding to an approaching vehicle and a pedestrian, which is the left-turn case; the figure supports LT-03.

## TURN-LT-04: Wait for oncoming bicycles

> WHEN turning left AND bicycles are oncoming, the DRIVER MUST stop and wait for the oncoming bicycles to pass before turning.

### S2-073. "bicycles are oncoming" not listed as vague

*vague terms* · minor · low confidence

The condition "bicycles are oncoming" does not say how near an oncoming bicycle must be before the driver has to stop and wait. Read literally, the rule makes the driver wait for any bicycle approaching in the distance. The handbook leaves this to the driver's judgement (6.36: "you must stop and wait for oncoming bicycles to pass before turning"), yet `vague_terms` is empty.

- Fix: Add to vague_terms: {"term": "bicycles are oncoming", "explanation": "no distance or gap given for when an oncoming bicycle requires waiting"}.

**Triage:** Ignored: the handbook's wording, and any oncoming bicycle close enough to conflict is meant; a vague-term entry adds little.

## TURN-LT-06: Opposing left turns pass left of each other

> WHEN two vehicles coming from opposite directions meet in an intersection waiting to turn left, the DRIVER SHOULD turn to the left of the other vehicle after yielding the RIGHT-OF-WAY to PEDESTRIANS and oncoming traffic.

### S2-074. Actor not tied to the two vehicles in the condition

*clarity* · minor · medium confidence

The condition names "two vehicles coming from opposite directions", but the actor is just "the DRIVER", and the action says "the other vehicle". The rule never says that the DRIVER is driving one of those two vehicles. The handbook says "each should turn to the left of the other" (9.17), which makes clear that the advice applies to the driver of each turning vehicle. A model reading only the rule could be unsure whose turn it governs.

- Fix: Set actor to "DRIVER of either vehicle" and the statement to: "WHEN two vehicles coming from opposite directions meet in an intersection waiting to turn left, the DRIVER of either vehicle SHOULD turn to the left of the other vehicle after yielding the RIGHT-OF-WAY to PEDESTRIANS and oncoming traffic."

**Triage:** Fixed as proposed: actor "DRIVER of either vehicle".

## TURN-LT-07: Do not turn beside a small vehicle

> WHEN making a left turn behind a motorcycle, bicycle, limited-speed motorcycle or moped, the DRIVER MUST NOT pull up beside it to make the turn at the same time.

### S2-075. Stay-behind instruction relegated to the note

*completeness* · minor · medium confidence

9.18 gives a positive command right after the prohibition: "Stay behind and turn when the way is clear." The rule puts this only in `note` ("The DRIVER stays behind and turns when the way is clear."), so it has no force, modal or vague-term entry. A checker or model reading the rule fields would not see it as a requirement. "when the way is clear" is also vague but is not listed anywhere.

- Fix: Unless this instruction is extracted as its own rule elsewhere, add a companion rule: when "making a left turn behind a motorcycle, bicycle, limited-speed motorcycle or moped", the DRIVER MUST "stay behind it and turn when the way is clear" (force INSTRUCTION, vague_terms [{"term":"when the way is clear","explanation":"no gap or sight distance given"}], evidence ["9.18"]). Then reword the note to "The same block also instructs staying behind and turning when the way is clear; see the companion rule."

**Triage:** Ignored: LT-07 keeps the gold wording of PASS-USER-05 (reuse rule), and the stay-behind command is in its note. No new rule (reviewer prefers fewer rules).

### S2-076. Intersection context omitted from the condition

*condition* · minor · low confidence

9.18 sets the passage at intersections: "Motorcycles, bicycles, limited-speed motorcycles and mopeds turn left at intersections in the same way as larger vehicles." The rule's condition, "making a left turn behind a motorcycle…", does not say this. Read that way, it applies to any left turn, such as into a driveway. The effect is small, but the scope is broader than the source states.

- Fix: Set `when` to "making a left turn at an intersection behind a motorcycle, bicycle, limited-speed motorcycle or moped" and update `statement` to match.

**Triage:** Fixed as proposed: when "making a left turn at an intersection behind a motorcycle, bicycle, limited-speed motorcycle or moped".

## TURN-LT-08: Wait for the small vehicle to move right

> WHEN the DRIVER has turned left behind a motorcycle, bicycle, limited-speed motorcycle or moped (the smaller vehicle) and is still behind it, the DRIVER MUST NOT pass the smaller vehicle, UNLESS the smaller vehicle has moved right.

### S2-077. Note cites a rule from another rule set

*note* · minor · medium confidence

The note says "Same wording as PASS-USER-06 in the overtaking gold set." That rule is not part of this extraction, and a checker reading only this rule cannot verify it. The note also gives no information about how the rule was derived from 9.18. That derivation is worth recording: the handbook's plain command, 9.18: "Wait for the smaller vehicle to move right before you pass," was recast as a MUST NOT with an UNLESS exception.

- Fix: Replace the note with: "Recasts the handbook's command 'Wait for the smaller vehicle to move right before you pass' as a prohibition on passing until the smaller vehicle has moved right. The same block also states separate rules: do not pull up beside the vehicle to turn at the same time, and stay behind it and turn when the way is clear."

**Triage:** Fixed as proposed: replace the note with the derivation from 9.18 (the command recast as MUST NOT … UNLESS).

### S2-078. "moved right" is not listed as vague

*vague terms* · minor · low confidence

The exception "the smaller vehicle has moved right" keeps the handbook's words, 9.18: "Wait for the smaller vehicle to move right". However, it does not say how far right the vehicle must move, for example to the right side of the lane or out of the lane, before passing is allowed. The driving model has to judge when this condition is met, so the phrase should appear in vague_terms, and vague_terms is currently empty.

- Fix: Set vague_terms to [{"term": "has moved right", "explanation": "does not say how far right the smaller vehicle must move before it may be passed"}].

**Triage:** Ignored: LT-08 now carries the verified overtaking gold wording (PASS-USER-06), which lists no vague term here.

## TURN-LT-12: Left turn: one-way road to two-way road

> WHEN turning left from a one-way road onto a two-way road, the DRIVER MUST turn from the left curb lane to the lane just right of the centre line, then move into the right curb lane when possible.

### S2-079. Handbook's vague phrase "when you can" is reworded as "when possible"

*vague terms* · minor · medium confidence

The instructions say to keep the handbook's own words for vague judgements. The handbook says 9.25: "Then, when you can, move into the right curb lane." The rule's action and vague_terms entry instead use "when possible". The meaning is close. Still, the rule no longer quotes the handbook's wording, and "when possible" could be read as a stricter test (whenever it is physically possible) than "when you can".

- Fix: action: "turn from the left curb lane to the lane just right of the centre line, then, when the DRIVER can, move into the right curb lane"; update statement to match; vague_terms: [{"term": "when the DRIVER can", "explanation": "no criteria given for when the lane change is possible or safe"}]

**Triage:** Rejected: "when possible" for "when you can" is an accepted close paraphrase (overtaking a0 G5).

## TURN-LT-14: After a left turn onto a multi-lane road

> WHEN having turned left onto a multi-lane road, the DRIVER MUST return to normal traffic speed and move into the curb lane when it is safe to do so.

### S2-080. "normal traffic speed" is not listed as vague

*vague terms* · minor · medium confidence

The action tells the driver to "return to normal traffic speed", but the handbook gives no number or definition for it. 29.56: "…return to normal traffic speed and move into the curb lane when it is safe to do so." It presumably means the speed of surrounding traffic within the limit, but nothing says so. Only "when it is safe to do so" is listed in vague_terms.

- Fix: Add to vague_terms: {"term": "normal traffic speed", "explanation": "no speed given; presumably the flow of surrounding traffic"}.

**Triage:** Fixed as proposed: add the vague term "normal traffic speed".

### S2-081. Note omits that the source is road-test guidance

*note* · minor · low confidence

Block 29.56 is on page 29, "The Level Two Road Test", under "Completing the turn". It describes what the examiner expects during the test. The rule presents it as a general instruction without saying so, and a checker should know where it comes from.

- Fix: Append to note: "Source is the Level Two Road Test section (what examiners expect when completing a turn); worded as a plain command."

**Triage:** Rejected: road-test steps are cited as the source without a note; the citation shows where the rule comes from (parking allow list: road-test blocks cited without their lead-in; no "stated on two pages" note needed).

## TURN-LT-15: Left turn on red, one-way to one-way

> WHEN facing a red light AND turning from a one-way road onto a one-way road AND having come to a complete stop AND the way is clear, the DRIVER MAY ONLY turn left.

### S2-082. MAY ONLY reads as restricting the direction of the turn

*modal/ambiguity* · major · high confidence

The statement "WHEN facing a red light AND turning from a one-way road onto a one-way road AND having come to a complete stop AND the way is clear, the DRIVER MAY ONLY turn left" reads literally as: at a red light under these conditions, left is the only permitted movement. That would forbid right turns on red and contradicts 19.11: "you may turn right on a red light only after coming to a complete stop…". The handbook means something different: a left turn on red is allowed only from a one-way road onto a one-way road, after a stop, when clear. The note has to explain the rule away, which shows the statement does not say what is meant. The condition "turning from a one-way road onto a one-way road" also overlaps with the action "turn left".

- Fix: Make the conditions restrict the left turn. when: "facing a red light AND the DRIVER wants to turn left"; action: "turn left from a one-way road onto a one-way road after coming to a complete stop and waiting until the way is clear"; modal: MAY ONLY. statement: "WHEN facing a red light AND the DRIVER wants to turn left, the DRIVER MAY ONLY turn left from a one-way road onto a one-way road after coming to a complete stop and waiting until the way is clear." Alternatively keep the current conditions with modal MAY and action "turn left", and drop the note's explanation.

**Triage:** Fixed: modal MAY, as in S2-061; note records 19.11's "must come to a complete stop first and wait until the way is clear" (see S2-085). The a0 G7 note is removed.

### S2-083. Yield to pedestrians and traffic from 9.38 is left out

*completeness* · minor · medium confidence

9.38 states, in the same block as the permission: "Yield to pedestrians and traffic." The rule neither includes this nor says in the note that it is a separate rule. A model reading only this rule may not yield to pedestrians who are in the crosswalk when it turns on red.

- Fix: Add to the note: "9.38 also instructs drivers to yield to pedestrians and traffic when turning left on red; that is a separate INSTRUCTION rule." Or add that rule separately.

**Triage:** Fixed with the note option: link to TURN-LT-16.

### S2-084. Possible 'unless a sign prohibits' exception omitted

*exception* · minor · low confidence

19.11 begins "Unless a sign tells you not to, you may turn right on a red light…" and then says "You may also turn left on a red light…". The word "also" may carry the sign exception over to left turns, and a sign forbidding the turn would override the permission in any case. The rule's unless field is empty.

- Fix: Set unless: "a sign prohibits the turn", or record in the note that 19.11 states the sign exception only in the right-turn sentence.

**Triage:** Ignored: 19.11 states the sign exception only in the right-turn sentence; a sign overrides the permission in any case.

### S2-085. Note omits the mandatory wording of the stop

*note* · minor · medium confidence

19.11 words the stop as a requirement: "but you must come to a complete stop first and wait until the way is clear". 9.38 words it as part of a permission. The note says only "Stated on two pages". It should record the differing wording, as the instructions require when two passages word a rule differently.

- Fix: Add to the note: "19.11 words the stop and wait as 'must'; the permission itself is 'may' on both pages."

**Triage:** Fixed as proposed: note "19.11 words the stop and wait as 'must'; the permission itself is 'may' on both pages."

## TURN-LT-16: Yield on a left turn on red

> WHEN turning left on a red light from a one-way road onto a one-way road, the DRIVER MUST yield to PEDESTRIANS and traffic.

### S2-086. Key term 'yield' is not a defined vocabulary term

*vocabulary* · minor · low confidence

The action "yield to PEDESTRIANS and traffic" rests on 'yield', a key right-of-way term. It is written in lowercase and has no vocabulary entry, so the rule does not say what yielding requires (wait, let them pass first). The cited block 9.38 only says "Yield to pedestrians and traffic." and does not define the word. If the rule set defines a YIELD term elsewhere, this rule should use it in CAPITALS.

- Fix: Use a defined term, e.g. action: "YIELD to PEDESTRIANS and traffic", and add the vocabulary entry {"term": "YIELD", "definition": "To let other road users go first, waiting until they have passed before proceeding.", "evidence": []} (or cite the handbook block that defines it, if there is one).

**Triage:** Rejected: "yield" is the everyday verb; RIGHT-OF-WAY is the defined term, and its definition explains yielding.

## TURN-LT-17: Stay back from a large vehicle turning left

> WHEN a LARGE VEHICLE in front is making a left turn where there are two left-turning lanes, the DRIVER MUST stay well back until the LARGE VEHICLE has cleared the left turn and not drive up into the left lane.

### S2-087. A prohibition is folded into a MUST action

*grammar* · minor · medium confidence

The action "stay well back until the LARGE VEHICLE has cleared the left turn and not drive up into the left lane" puts a prohibition inside a MUST rule. The handbook states two commands. 6.58: "Do not drive up into the left lane when a large vehicle is making a left turn in front of you. Stay well back until the truck has cleared the left turn…". The grammar provides MUST NOT for prohibitions, and "MUST … not drive" is awkward to parse and compare against other rules.

- Fix: Split into two rules, both citing 6.58. (1) modal MUST, action "stay well back until the LARGE VEHICLE has cleared the left turn". (2) modal MUST NOT, action "drive up into the left lane", statement "WHEN a LARGE VEHICLE in front is making a left turn where there are two left-turning lanes, the DRIVER MUST NOT drive up into the left lane."

**Triage:** Rejected: a positive and a negated phrase in one MUST action, positive first, is the accepted form (overtaking a0 M3; parking allow list).

### S2-088. "the left lane" does not say which lane

*clarity* · minor · medium confidence

The rule says "not drive up into the left lane" but never says that this is the left one of the two left-turning lanes, beside the turning LARGE VEHICLE. The danger the handbook names is in 6.58: "…you may get squeezed between the truck and the curb". A model reading only the rule may not know which lane is meant.

- Fix: Change the action to "drive up into the left one of the two left-turning lanes beside the LARGE VEHICLE".

**Triage:** Fixed as proposed: "not drive up into the left one of the two left-turning lanes".

## TURN-LTL-02: Entering a two-way left-turn lane

> WHEN intending to turn left using a TWO-WAY LEFT-TURN LANE, the DRIVER MUST signal and move into the centre lane shortly before the turn and slow down.

### S2-089. Lowercase 'centre lane' used instead of the defined term

*vocabulary* · minor · medium confidence

The action says "move into the centre lane". The lane meant is the TWO-WAY LEFT-TURN LANE, which is the vocabulary term already used in the condition. A lowercase generic phrase leaves open whether any centre lane is meant. On a road like the one in 9.31, a driving model could read it as the nearest centre or median lane rather than the marked two-way left-turn lane. The handbook ties the two together in 9.32: "The centre lane of some roads is used as a two-way left-turn lane… To use a two-way, left-turn lane, follow these steps".

- Fix: Set action to "signal and move into the TWO-WAY LEFT-TURN LANE shortly before the turn, and slow down". Set statement to "WHEN intending to turn left using a TWO-WAY LEFT-TURN LANE, the DRIVER MUST signal and move into the TWO-WAY LEFT-TURN LANE shortly before the turn, and slow down."

**Triage:** Fixed as proposed: "move into the TWO-WAY LEFT-TURN LANE".

### S2-090. Caption citation adds nothing to the rule

*citation* · minor · low confidence

The rule cites 9.31-c, which reads only "Diagram 2-36". That label states nothing relevant to the rule. Only the image itself (9.31) supports the rule, by showing the lane layout and markings.

- Fix: Remove "9.31-c" from evidence, giving ["9.32", "9.33", "9.31", "18.37"].

**Triage:** Ignored: as a0 C4 (a caption label cited next to its figure is harmless).

## TURN-LTL-03: Position opposite the turn

> WHEN in a TWO-WAY LEFT-TURN LANE, the DRIVER MUST carefully move forward to a spot opposite the road or driveway where the DRIVER wants to turn.

### S2-091. Condition does not state that the driver is using the lane to turn left

*condition* · minor · low confidence

The condition reads only "in a TWO-WAY LEFT-TURN LANE". The handbook frames this as one step in the procedure for turning: 9.32: "To use a two-way, left-turn lane, follow these steps:". The intent to turn left appears only inside the action ("where the DRIVER wants to turn"). The rule does not tie itself to the left-turn manoeuvre, which the source does.

- Fix: when: "using a TWO-WAY LEFT-TURN LANE to turn left"; statement: "WHEN using a TWO-WAY LEFT-TURN LANE to turn left, the DRIVER MUST carefully move forward to a spot opposite the road or driveway where the DRIVER wants to turn."

**Triage:** Fixed as proposed: when "using a TWO-WAY LEFT-TURN LANE to turn left".

## TURN-LTL-04: Turn from the lane only when sure it is clear

> WHEN waiting to turn from a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT make the turn, UNLESS the DRIVER is sure the way is clear.

### S2-092. Vague term omits the subjective 'sure' standard

*vague terms* · minor · low confidence

The exception reads "the DRIVER is sure the way is clear", but `vague_terms` lists only "the way is clear" with the explanation "no gap given". The handbook's added condition, 9.36: "Only go when you are sure the way is clear", is a judgement left to the driver. It sets a level of certainty, not only a gap. The vague-term entry does not show that the handbook leaves the degree of certainty open, especially when waiting vehicles in front block the view of oncoming traffic.

- Fix: Replace the vague term with {"term": "sure the way is clear", "explanation": "no gap, sight distance or level of certainty given; left to driver judgement when the view of oncoming traffic may be blocked"}.

**Triage:** Fixed as proposed: the vague term becomes "sure the way is clear", with the given explanation.

## TURN-LTL-06: Two-way left-turn lane sign

> WHEN a lane is marked by the two-way left-turn sign above the road or on the ground, the DRIVER MUST NOT use the lane for anything other than two-way left turns.

### S2-093. "two-way left turns" is an undefined key term

*vocabulary* · minor · medium confidence

Both the condition and the action depend on the phrase "two-way left turns", but the rule neither defines it nor writes it in CAPITALS. The caption 18.37-c only says "…the lane is only for two-way left turns". A driving model reading only this rule may not know what this means. It means a shared centre lane that vehicles from both directions use to make left turns, as the image with two opposing left-turn arrows shows. Without that, the model cannot tell which manoeuvres the rule forbids.

- Fix: Add a vocabulary entry: {"term": "TWO-WAY LEFT-TURN LANE", "definition": "A lane, marked by a sign above the road or on the ground showing two opposing left-turn arrows, that traffic from both directions may use only to make left turns.", "evidence": ["18.37", "18.37-c"]}. Then set when: "a lane is a TWO-WAY LEFT-TURN LANE" and action: "use the TWO-WAY LEFT-TURN LANE for anything other than making a left turn".

**Triage:** Fixed, using the existing term: when "a lane is marked as a TWO-WAY LEFT-TURN LANE by its sign above the road or on the ground", action "use that lane for anything other than left turns".

### S2-094. The sign's appearance is only in the note, not in the rule

*clarity* · minor · low confidence

The rule refers to "the two-way left-turn sign" but does not say what the sign looks like. The only description is in the note: "two opposing curved left arrows". The rule should stand on its own, so a model can recognize the sign from the rule alone.

- Fix: Change when to: "a lane is marked, above the road or on the ground, by the sign showing two opposing curved left-turn arrows", or use the TWO-WAY LEFT-TURN LANE vocabulary term described in the other finding.

**Triage:** Rejected: a sign may be named by its meaning, with its appearance in the note (overtaking S2-036). The S2-093 fix uses the vocabulary term.

## TURN-SIG-01: Turning on a green light

> WHEN facing a green light AND having yielded to vehicles and PEDESTRIANS already in the intersection, the DRIVER MAY turn left or turn right.

### S2-095. Permission omits the same block's duty to yield to crossing pedestrians

*completeness* · minor · medium confidence

The rule lets the DRIVER turn once they have yielded to "vehicles and PEDESTRIANS already in the intersection". The same cited block adds a stronger condition for turns: 19.3: "When turning left or right you must yield the right-of-way to pedestrians crossing the intersection." A model reading only this rule could conclude that a turn is permitted while pedestrians are starting to cross. That sentence is probably meant to be its own REQUIREMENT rule, but this rule neither reflects it nor points to it in `note`, which is left empty.

- Fix: Add a note: "19.3 also states a separate REQUIREMENT: when turning left or right on a green light, the DRIVER MUST yield the right-of-way to PEDESTRIANS crossing the intersection. That rule is extracted separately and limits this permission." Make sure that companion rule exists, citing 19.3.

**Triage:** Fixed with the note option: link to TURN-SIG-02.

## TURN-SIG-02: Yield to pedestrians on a green light

> WHEN turning left or right on a green light, the DRIVER MUST yield the RIGHT-OF-WAY to PEDESTRIANS crossing the intersection.

### S2-096. Plural PEDESTRIANS does not match the vocabulary term PEDESTRIAN

*vocabulary* · minor · low confidence

The rule writes "yield the RIGHT-OF-WAY to PEDESTRIANS crossing the intersection", but the vocabulary defines only the singular term "PEDESTRIAN". A strict reader or program matching capitalised terms against the vocabulary may not find "PEDESTRIANS". The meaning is clear, so this is a form issue only.

- Fix: Use the defined term exactly. Set action to "yield the RIGHT-OF-WAY to any PEDESTRIAN crossing the intersection" and statement to "WHEN turning left or right on a green light, the DRIVER MUST yield the RIGHT-OF-WAY to any PEDESTRIAN crossing the intersection."

**Triage:** Rejected: plurals of a vocabulary term are covered by its entry (stage 1 accepts them; parking allow list, PARKED).

## TURN-SIG-03: Advance green light

> WHEN facing an ADVANCE GREEN LIGHT, the DRIVER MAY turn left, go straight ahead or turn right from the proper lane.

### S2-097. "the proper lane" is vague but not listed in vague_terms

*vague terms* · minor · medium confidence

The action says "turn left, go straight ahead or turn right from the proper lane". The rule does not say which lane is proper for each movement, and no vocabulary term defines it. 19.17 gives no more detail: "…you may turn left, go straight ahead or turn right from the proper lane." Even so, vague_terms is empty. A driving model cannot tell from this rule which lane it must be in to make each movement.

- Fix: Set vague_terms to [{"term": "the proper lane", "explanation": "does not say which lane is proper for each movement"}].

**Triage:** Fixed as proposed: add the vague term "the proper lane".

### S2-098. Block 19.14 is only a general introduction

*citation* · minor · low confidence

19.14 says only "Flashing green lights and green arrows direct drivers who are turning." It belongs to the general section on turning lights and states nothing about what is permitted on an advance green. The rule's content comes entirely from 19.17, with the images in 19.15 and 19.19.

- Fix: Remove 19.14 from evidence, giving ["19.17", "19.15", "19.19"].

**Triage:** Ignored: 19.14 introduces the turning-lights section that 19.17 belongs to; harmless.

## TURN-SIG-05: Yellow arrow: do not start the left turn

> WHEN a yellow arrow appears after the left-turn green arrow, the DRIVER MUST NOT start a left turn.

### S2-099. Condition does not say the yellow arrow faces the DRIVER

*clarity* · minor · medium confidence

The condition "a yellow arrow appears after the left-turn green arrow" does not tie the signal to the DRIVER's own direction of travel or lane. A model could apply the rule when a yellow arrow is visible on a signal meant for other traffic. The block is about the driver's own left-turn signal: 19.23: "After the left-turn green arrow, a yellow arrow may appear… Do not start your left turn." The figure 19.24 shows a red light with a yellow left arrow.

- Fix: when: "the traffic light facing the DRIVER shows a yellow left-turn arrow after the left-turn green arrow"; statement: "WHEN the traffic light facing the DRIVER shows a yellow left-turn arrow after the left-turn green arrow, the DRIVER MUST NOT start a left turn."

**Triage:** Fixed as proposed: when "the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow". Apply the same wording to SIG-06 and SIG-12.

### S2-100. Note omits the stop-or-complete instruction from the same block

*note* · minor · medium confidence

Block 19.23 continues: "Stop if you can do so safely; otherwise, complete your turn with caution." This is the companion instruction for the same signal, and the rule does not mention it. The note is empty, so a checker cannot tell whether this instruction was captured elsewhere. The block also gives the reason for the signal ("the green light is about to appear for traffic in one or both directions"), and the note could record it.

- Fix: note: "The same block instructs the driver to stop if this can be done safely, and otherwise to complete the turn with caution; that is captured as a separate rule. Reason given: the green light is about to appear for traffic in one or both directions."

**Triage:** Fixed as proposed: note links to TURN-SIG-06 and TURN-SIG-12 and gives the reason (the green light is about to appear for other traffic).

## TURN-SIG-06: Yellow arrow: stop if safe

> WHEN a yellow arrow appears after the left-turn green arrow, the DRIVER MUST stop, UNLESS the DRIVER cannot stop safely.

### S2-101. Actor not limited to left-turning drivers

*actor* · minor · medium confidence

The actor is a bare "DRIVER", so the rule could be read as telling every driver at the signal to stop when a yellow left-turn arrow appears. The block addresses only drivers turning left. 19.23: "After the left-turn green arrow, a yellow arrow may appear… Do not start your left turn. Stop if you can do so safely; otherwise, complete your turn with caution." The figure 19.24 shows a red light with a yellow left arrow, so through traffic is already facing red. The rule should say who it applies to.

- Fix: Set actor to "DRIVER turning left". Change the statement to: "WHEN a yellow arrow appears after the left-turn green arrow, the DRIVER turning left MUST stop, UNLESS the DRIVER cannot stop safely."

**Triage:** Fixed as proposed: actor "DRIVER turning left".

### S2-102. "Do not start your left turn" not captured or cross-referenced

*completeness* · minor · low confidence

19.23 also contains the separate instruction "Do not start your left turn." This rule covers only stopping, and its note points only to TURN-SIG-12 for completing the turn. The note does not say where the prohibition on starting the turn is captured. A checker cannot tell whether that instruction was left out.

- Fix: If no other rule covers it, add a separate rule: "WHEN a yellow arrow appears after the left-turn green arrow, the DRIVER turning left MUST NOT start the left turn." (INSTRUCTION, evidence 19.23, 19.24). Otherwise, name that rule in this rule's note.

**Triage:** Fixed with the note option: link to TURN-SIG-05.

## TURN-SIG-07: Left turn on the green after the arrow

> WHEN the light is green after the left-turn arrow phase AND the way is clear of traffic and PEDESTRIANS, the DRIVER MAY ONLY turn left.

### S2-103. "MAY ONLY turn left" reads as a restriction to left turns

*modal/ambiguity* · major · medium confidence

The handbook limits when the turn is allowed, not which way the driver may go. 19.25: "You can still turn left when the light is green, but only when the way is clear of traffic and pedestrians." The statement "the DRIVER MAY ONLY turn left" reads naturally as "the driver may turn left and nothing else", which would forbid going straight on the green. The intended meaning of MAY ONLY (permitted only when the condition holds) is lost, and a driving model could misread the rule.

- Fix: Split the rule. (1) Permission: modal "MAY", statement "WHEN the light is green after the left-turn arrow phase AND the way is clear of traffic and PEDESTRIANS, the DRIVER MAY turn left." (2) Prohibition, force REQUIREMENT (from "only when"): modal "MUST NOT", action "turn left", unless "the way is clear of traffic and PEDESTRIANS", statement "WHEN the light is green after the left-turn arrow phase, the DRIVER MUST NOT turn left, UNLESS the way is clear of traffic and PEDESTRIANS." Alternatively, keep MAY ONLY and add a note: "MAY ONLY restricts the condition under which a left turn is allowed; it does not restrict the driver to turning left."

**Triage:** Fixed, without splitting: modal MAY, as in S2-061; note "19.25 allows the turn only when the way is clear of traffic and pedestrians." As written, MAY ONLY would forbid left turns on the arrow (SIG-04).

### S2-104. "after the left-turn arrow phase" is not stated in the cited text

*support* · minor · medium confidence

19.25 says only "You can still turn left when the light is green". The link to a preceding arrow phase comes only from the word "still" and the section heading "Simultaneous left turn". The text explaining the arrow phase is not cited, so the condition rests on inference and no note records this.

- Fix: Cite the block that describes the simultaneous left-turn arrow, if one exists. Otherwise add the note: "'After the left-turn arrow phase' is inferred from 'still' in 19.25 and the section heading 'Simultaneous left turn'."

**Triage:** Fixed with the note option: "'After the left-turn arrow phase' comes from 'still' in 19.25, under 'Simultaneous left turn'."

## TURN-SIG-08: Complete the turn if the light turns red

> WHEN the light turns red while the DRIVER is in the intersection making a left turn, the DRIVER MUST complete the turn when it is safe.

### S2-105. Section context (simultaneous left-turn signal) is lost

*scope* · minor · medium confidence

The rule says "the light turns red while the DRIVER is in the intersection making a left turn" and so applies to any signalized left turn. The cited block sits under the section "Simultaneous left turn". It reads 19.25: "You can still turn left when the light is green, but only when the way is clear… If the light turns red when you are in the intersection, complete your turn when it is safe." Here the instruction covers a driver who entered on the green after the left-turn arrow ended. Generalizing to every signalized left turn is a reasonable reading. However, the note is empty, so a checker cannot see that the rule was lifted from this narrower context. "the light" is also never stated to be a traffic light.

- Fix: Set when to: "the traffic light turns red while the DRIVER is in an intersection making a left turn". Add a note: "Stated in the section on simultaneous left-turn signals, for a driver who entered on a green light after the left-turn signal ended; applied here to any signalized left turn."

**Triage:** Fixed with the note option: "Stated in the section on simultaneous left turns; applied to any signalled left turn."

## TURN-SIG-10: No left turn after the through green

> WHEN at a FULLY PROTECTED LEFT TURN AND the green light has appeared for traffic going straight ahead or turning right, the DRIVER MUST NOT begin turning left.

### S2-106. Yellow-phase blocks cited without supporting the rule

*citation* · minor · low confidence

The rule is stated in 19.39: "you may not begin turning left after the green light appears for traffic going straight ahead or turning right." Blocks 19.37 and 19.38 show the matching phase: a red light for left turns while through traffic has "a green light or green arrows." They usefully explain the situation. Blocks 19.35 ("After the left-turn green arrow, a yellow light appears for left-turning vehicles only") and 19.36 (the yellow-light image) describe the earlier yellow phase. They do not support this prohibition; they only back the background sentence in the note.

- Fix: Change evidence to ["19.39", "19.37", "19.38"]. Alternatively, keep 19.35 and 19.36 and add to the note that they are cited only for the yellow-then-red sequence.

**Triage:** Ignored: 19.35 and 19.36 show the yellow-then-red sequence that leads to the phase in 19.39.

## TURN-SIG-11: Fully protected: complete on yellow

> WHEN at a FULLY PROTECTED LEFT TURN AND the left-turn light turns yellow while the DRIVER is in the intersection, the DRIVER MUST complete the turn with caution.

### S2-107. Condition does not say the driver is turning left

*clarity* · minor · low confidence

The condition reads "at a FULLY PROTECTED LEFT TURN AND the left-turn light turns yellow while the DRIVER is in the intersection". It never says the DRIVER is making a left turn on the left-turn signal. The action "complete the turn" only implies it. FULLY PROTECTED LEFT TURN is defined as a signal arrangement for the whole intersection, with separate lights for through and right-turning traffic too. So a driver going straight could read the rule as applying to them. The source makes clear the advice is for left-turning drivers: 19.39: "In these intersections, you may not begin turning left … If the light turns yellow while you are in the intersection, complete your turn with caution."

- Fix: when: "turning left at a FULLY PROTECTED LEFT TURN AND the left-turn light turns yellow while the DRIVER is in the intersection"; action: "complete the left turn with caution"; statement: "WHEN turning left at a FULLY PROTECTED LEFT TURN AND the left-turn light turns yellow while the DRIVER is in the intersection, the DRIVER MUST complete the left turn with caution."

**Triage:** Fixed as proposed: when "turning left at a FULLY PROTECTED LEFT TURN AND the left-turn light turns yellow while the DRIVER is in the intersection".

## TURN-SIG-12: Yellow arrow: complete the turn if unable to stop

> WHEN a yellow arrow appears after the left-turn green arrow AND the DRIVER cannot stop safely, the DRIVER MUST complete the turn with caution.

### S2-108. Rule does not say it applies to the driver turning left on the arrow

*actor/condition* · minor · medium confidence

The actor is the bare "DRIVER", and the condition "a yellow arrow appears after the left-turn green arrow" does not say the driver is turning left or facing that arrow. The handbook speaks only to the left-turning driver. 19.23: "After the left-turn green arrow, a yellow arrow may appear… Do not start your left turn. Stop if you can do so safely; otherwise, complete your turn with caution." The action "complete the turn" also assumes a turn is already under way, but the condition never says so. A model reading only this rule cannot tell which driver it governs.

- Fix: when: "the DRIVER is making a left turn on the left-turn green arrow AND a yellow arrow appears after the left-turn green arrow AND the DRIVER cannot stop safely"; statement: "WHEN the DRIVER is making a left turn on the left-turn green arrow AND a yellow arrow appears after the left-turn green arrow AND the DRIVER cannot stop safely, the DRIVER MUST complete the left turn with caution." Alternatively set actor to "DRIVER turning left".

**Triage:** Fixed with S2-099 and S2-101: the condition names the light facing the DRIVER, and the actor is "DRIVER turning left".

### S2-109. The 'otherwise' branch is split from its stop rule and leans on another rule in the note

*structure* · minor · low confidence

19.23 states a single rule with an exception: "Stop if you can do so safely; otherwise, complete your turn with caution." Here the 'otherwise' branch is a separate entry. Its note, "Exception case of TURN-SIG-06.", depends on another rule to be understood. The instructions say to keep each rule's exceptions with it in one entry and to make each rule stand on its own. Writing a second rule twice is tolerated, so this does not change what the driver is told, but the note gives no self-contained context.

- Fix: Rewrite the note so it stands alone: "19.23 says to stop if this can be done safely, and otherwise to complete the turn with caution; this rule covers the 'otherwise' case. 19.23 also says not to start a left turn on the yellow arrow." Alternatively, merge this case into the stop rule as its UNLESS clause: "…the DRIVER MUST stop, UNLESS the DRIVER cannot stop safely."

**Triage:** Rejected: a note may name another rule (parking allow list); the companion split is a0 M2.

## TURN-SIGN-01: No left turn sign

> WHEN at an intersection with a no-left-turn sign, the DRIVER MUST NOT turn left at the intersection.

### S2-110. The no-left-turn sign is not a defined term

*vocabulary* · minor · medium confidence

The condition relies on the lowercase phrase "no-left-turn sign". The sign is the whole trigger for the rule, and the handbook shows it exactly. 18.18 shows a left arrow inside a red circle with a line through it. 18.9 says: "A red circle with a line through it means the activity shown is not allowed." The sign's appearance is given only in `note`, so a model reading the statement has no strict definition of what to recognize.

- Fix: Add a vocabulary entry: {"term": "NO LEFT TURN SIGN", "definition": "A white square regulatory sign showing a black left-turn arrow inside a red circle with a red line through it, meaning do not turn left at the intersection.", "evidence": ["18.18", "18.18-c", "18.9"]}. Then write the condition as "at an intersection with a NO LEFT TURN SIGN" in `when` and in `statement`.

**Triage:** Rejected: a sign may be named by its meaning and needs no vocabulary entry (overtaking S2-036; parking allow list).

### S2-111. Condition does not require the sign to face the driver's approach

*ambiguity* · minor · medium confidence

"WHEN at an intersection with a no-left-turn sign" could be read as banning left turns from every approach whenever such a sign stands anywhere at the intersection. A regulatory sign applies to the traffic it faces. The caption 18.18-c, "Do not turn left at the intersection.", is addressed to the driver who sees the sign.

- Fix: when: "approaching an intersection AND a NO LEFT TURN SIGN faces the DRIVER's direction of travel"; statement: "WHEN approaching an intersection AND a NO LEFT TURN SIGN faces the DRIVER's direction of travel, the DRIVER MUST NOT turn left at the intersection."

**Triage:** Ignored: every sign rule applies to the traffic the sign faces; spelling it out in one rule only would be inconsistent.

## TURN-SIGN-02: No left turn during posted times

> WHEN a no-left-turn sign shows times AND the current time is within the times shown, the DRIVER MUST NOT turn left.

### S2-112. Days shown on the sign are left out of the condition

*completeness* · minor · medium confidence

The sign in 18.22 restricts left turns at "7 AM - 9 AM, 4 PM - 6 PM, MON - FRI", so it limits both the hours and the days. The rule's condition, "the current time is within the times shown", names only times. A model reading only the rule could apply the ban on a Saturday or Sunday at 8 AM. The days appear only in the note.

- Fix: when: "a no-left-turn sign shows times or days AND the current time and day are within those shown"; statement: "WHEN a no-left-turn sign shows times or days AND the current time and day are within those shown, the DRIVER MUST NOT turn left."

**Triage:** Fixed as proposed: "a no-left-turn sign shows times or days AND the current time and day are within those shown".

### S2-113. Sign type is a lowercase key term without a definition

*vocabulary* · minor · low confidence

The rule is triggered by "a no-left-turn sign", which the model has to recognise visually. In 18.22 this is the regulatory sign showing a left arrow inside a red circle with a slash, with times below. The term is written in lowercase and has no vocabulary entry, so its visual identity is not fixed.

- Fix: Add a vocabulary entry: NO LEFT TURN SIGN, "A regulatory sign showing a left-turn arrow in a red circle with a red slash, sometimes with times or days below", evidence ["18.22"]. Write the term in capitals in the rule.

**Triage:** Rejected: as S2-110.

## TURN-SIGN-03: No right turn on red sign

> WHEN facing a red light at an intersection with a no-right-turn-on-red sign, the DRIVER MUST NOT turn right.

### S2-114. Sign that triggers the rule is not a defined term

*vocabulary* · minor · medium confidence

The whole rule depends on recognising a specific regulatory sign, but it appears only as the lowercase coined phrase "a no-right-turn-on-red sign". It is not in the vocabulary, and its appearance is described only in the note. Figure 18.21 shows the sign: a right arrow in a red circle with a slash, above a signal with the red light lit. A driving model reading the statement alone has no strict definition of which sign this is. It could also confuse it with a plain no-right-turn sign, which forbids right turns at all times.

- Fix: Add a vocabulary entry: {"term": "NO RIGHT TURN ON RED SIGN", "definition": "A regulatory sign showing a right arrow inside a red circle with a diagonal line through it, above a traffic signal with its red light lit, meaning do not turn right when facing a red light at the intersection.", "evidence": ["18.21", "18.21-c"]}. Then write the condition as "facing a red light at an intersection with a NO RIGHT TURN ON RED SIGN".

**Triage:** Rejected: as S2-110.

### S2-115. Penalty inferred from a generic offence line without a note

*note* · minor · low confidence

The penalty "Two demerit points for prohibited turns" comes from 22.136: "Prohibited turns", under 22.96: "Here are the demerit points for driving offences." The handbook does not say that turning right on red against this sign is the "prohibited turns" offence; it could instead fall under another entry such as failing to obey a sign. This is an inference, and the note does not flag it for checkers.

- Fix: Add to the note: "Penalty inferred from the 'Prohibited turns' entry in the two-point demerit table (22.96, 22.136); the handbook does not explicitly link this sign to that offence."

**Triage:** Rejected: settled at a0 M3 (the table entry names this offence).

## TURN-SIGN-04: Lane-use direction signs

> WHEN lane-use arrow signs are shown above the road or on the pavement before an intersection, the DRIVER MUST travel in the direction shown for the DRIVER's lane.

### S2-116. Note wrongly calls block 21.14 weaker wording

*note* · minor · high confidence

The note says 21.14 words the pavement arrows "more weakly ('you may move only in the direction of the arrow')". Block 21.14 reads: "A white arrow painted on a lane means you may move only in the direction of the arrow." "May … only" is a restriction: it forbids every other direction. Under the instructions this is MAY ONLY wording, which is just as binding as 18.34-c: "tell drivers the direction they must travel". The note gives a checker a false account of a conflict between the sources.

- Fix: Change the note to: "Example: lane one must turn left, lane two must turn left or go straight, lane three must turn right. Block 21.14 states the same restriction for painted pavement arrows ('you may move only in the direction of the arrow')."

**Triage:** Fixed, partly: reword the note to say 21.14 words the same restriction as a permission ("may move only", PERMISSION force), and 18.34's "must" is recorded. The merge itself (a0 M4) stands.

### S2-117. Painted lane arrows are limited to 'before an intersection'

*scope* · minor · medium confidence

The condition reads "lane-use arrow signs are shown above the road or on the pavement before an intersection". Block 21.14 is not limited to intersections: "A white arrow painted on a lane means you may move only in the direction of the arrow." The rule cites 21.14 but narrows it to the location given in 18.34-c. Calling a painted arrow a "sign" also blurs the two sources.

- Fix: Change `when` to "lane-use arrow signs are shown above the road or on the pavement before an intersection OR a white arrow is painted on the DRIVER's lane". Alternatively, move 21.14 and 21.15 to a separate pavement-marking rule with modal MAY ONLY.

**Triage:** Fixed as proposed: when "lane-use arrow signs are shown above the road or on the pavement before an intersection OR a white arrow is painted on the DRIVER's lane".

### S2-118. Road-test diagram 29.18 cited with no supporting text

*citation* · minor · low confidence

Block 29.18 is Diagram 6-1-1 on the Level Two Road Test page ("Left and right turns"). It shows an intersection with arrows and no text. Block 21.15 already supplies the pavement-arrow illustration. Citing 29.18 adds no support for the obligation, and it comes from a test-description page rather than a rule statement.

- Fix: Remove "29.18" from `evidence`. If it is kept, add to the note: "29.18 is a road-test diagram showing directional arrows at an intersection."

**Triage:** Ignored: Diagram 6-1-1 shows the arrows; harmless.

## TURN-RBT-01: Left turn at a roundabout from the left lane

> WHEN approaching a multi-lane roundabout intending to turn left, the DRIVER MUST NOT enter the roundabout from the right lane.

### S2-119. Title describes a different rule than the statement

*wording* · minor · medium confidence

The title "Left turn at a roundabout from the left lane" describes the positive lane-choice advice in 9.43: "Use the left lane to turn left or to go straight." The rule itself is the prohibition from the same block: "Do not enter a roundabout from the right lane if you want to turn left." A reader skimming titles would expect a MUST rule about using the left lane, not a MUST NOT rule about the right lane.

- Fix: Change the title to "Left turn at a roundabout: do not enter from the right lane".

**Triage:** Fixed as proposed: title "Left turn at a roundabout: do not enter from the right lane".

### S2-120. Figure caption referenced in note but not cited

*citation* · minor · low confidence

The note relies on "Diagram 2-38", which is the caption 9.42-c: "Diagram 2-38". The rule cites the figure 9.42 but not the caption. The caption is what links the image to 9.43's "(See Diagram 2-38)", so it is directly relevant.

- Fix: Set evidence to ["9.43", "9.42", "9.42-c"].

**Triage:** Rejected: a diagram named only in the note needs no caption citation (overtaking a0 C2; parking a2 S2-015).

## TURN-RBT-02: Right turn at a roundabout from the right lane

> WHEN approaching a multi-lane roundabout intending to turn right, the DRIVER MUST use the right lane.

### S2-121. "multi-lane" qualifier is inferred, not stated, and not noted

*faithfulness* · minor · low confidence

The condition says "approaching a multi-lane roundabout". Block 9.43 never says "multi-lane". It says "Choose which lane to use as you would for any other intersection… Use the right lane to turn right or to go straight." The restriction to roundabouts with more than one lane is a reasonable inference from the left/right lane wording. But it is the extractor's reading, and the note does not say so.

- Fix: Keep the condition and add to note: "The handbook does not say 'multi-lane'; the restriction is inferred from 9.43 distinguishing a left and a right lane. 9.43 also says to choose a lane as for any other intersection."

**Triage:** Fixed as proposed: add the note that "multi-lane" is inferred from 9.43's left and right lanes.

### S2-122. Roundabout and 'right lane' are key terms left undefined

*vocabulary* · minor · low confidence

The rule depends on what counts as a "multi-lane roundabout" and which lane is "the right lane". A roundabout entry could have more than two lanes, and the rule does not say whether "the right lane" means the rightmost lane. Neither term is a vocabulary term, so the rule is less precise than a formal rule should be.

- Fix: Add a ROUNDABOUT vocabulary entry (e.g., "A circular intersection where traffic travels counter-clockwise around a central island.") and write the rule as: "WHEN approaching a multi-lane ROUNDABOUT intending to turn right, the DRIVER MUST use the right-hand lane."

**Triage:** Rejected: definitions are not stretched to cover every case, and the rule uses the handbook's words (parking allow list).

## TURN-RBT-03: Roundabout exit: signal and watch for pedestrians

> WHEN in a roundabout AND the DRIVER has passed the exit before the one the DRIVER wants, the DRIVER MUST use the right-turn signal and watch for PEDESTRIANS at the exit.

### S2-123. Pedestrian lookout is tied to the signalling moment

*fidelity* · minor · medium confidence

The rule puts both actions under one condition: "the DRIVER has passed the exit before the one the DRIVER wants". That timing comes only from 9.57: "Once you have passed the exit before the one you want, use your right-turn signal." The pedestrian instruction comes from 9.54: "Be sure to signal your exit and watch for pedestrians." 9.54 gives no such timing; it applies to exiting in general. Under the merged rule, the duty to watch for pedestrians at the exit seems to start only once the previous exit is passed. A driving model could read it as applying only to that moment, not to the whole exit manoeuvre.

- Fix: Split the rule in two. (1) TURN-RBT-03: when "in a roundabout AND the DRIVER has passed the exit before the one the DRIVER wants", action "use the right-turn signal", statement "WHEN in a roundabout AND the DRIVER has passed the exit before the one the DRIVER wants, the DRIVER MUST use the right-turn signal.", evidence ["9.54","9.57"]. (2) New rule: when "exiting a roundabout", action "watch for PEDESTRIANS at the exit", statement "WHEN exiting a roundabout, the DRIVER MUST watch for PEDESTRIANS at the exit.", evidence ["9.54"].

**Triage:** Fixed, without splitting: action "use the right-turn signal, and watch for PEDESTRIANS when exiting".

## TURN-RBT-04: Roundabout exit: keep the lane

> WHEN exiting a roundabout, the DRIVER MUST stay to the left if the DRIVER entered from the left lane, or stay to the right if the DRIVER entered from the right lane.

### S2-124. Entry-lane conditions are placed in the action instead of WHEN

*grammar* · minor · medium confidence

The action carries its own conditions: "stay to the left if the DRIVER entered from the left lane, or stay to the right if the DRIVER entered from the right lane". The grammar requires conditions to go in CONDITION, and the instructions say to keep apart rules that apply to different situations. Here two situations are packed into one action with "if … or …". A checker cannot tell which situation applies without parsing the action text. The source 9.55 reads: "Stay to the left if you entered from the left lane, or stay to the right if you entered from the right lane."

- Fix: Split into two rules, both citing 9.55. TURN-RBT-04: when "exiting a multi-lane roundabout AND the DRIVER entered the roundabout from the left lane", action "stay to the left", statement "WHEN exiting a multi-lane roundabout AND the DRIVER entered the roundabout from the left lane, the DRIVER MUST stay to the left." TURN-RBT-05: when "exiting a multi-lane roundabout AND the DRIVER entered the roundabout from the right lane", action "stay to the right", statement "WHEN exiting a multi-lane roundabout AND the DRIVER entered the roundabout from the right lane, the DRIVER MUST stay to the right."

**Triage:** Rejected: no split (reviewer prefers fewer rules); the two cases are alternatives in one action.

### S2-125. Condition does not limit the rule to multi-lane roundabouts

*condition* · minor · medium confidence

The WHEN clause "exiting a roundabout" covers every roundabout. The action only makes sense where there are left and right entry lanes. As written, a model could try to apply the rule at a single-lane roundabout. 9.55 itself presupposes entry from "the left lane" or "the right lane".

- Fix: Narrow the condition to "exiting a multi-lane roundabout". Add the note: "Applies only to roundabouts with more than one entry lane, as implied by 9.55."

**Triage:** Fixed as proposed: when "exiting a multi-lane roundabout".

## TURN-USER-01: Watch for pedestrians when turning

> WHEN turning at a CROSSWALK, including a signalled CROSSWALK, the DRIVER MUST watch for PEDESTRIANS crossing.

### S2-126. Condition 'turning at a CROSSWALK' misstates the situation

*condition* · minor · medium confidence

The rule's condition is "turning at a CROSSWALK, including a signalled CROSSWALK". A driver does not turn at a crosswalk; they turn at an intersection and cross a crosswalk. The handbook's heading is general: 6.22: "Watch during turns – Safer, signaled crosswalks aren’t immune…", and it refers to "drivers… busy negotiating the intersection while street-crossers are looking straight ahead." The current wording could stop a driving model from linking the rule to an ordinary turn at an intersection. The phrase "including a signalled CROSSWALK" is also redundant, because CROSSWALK already covers every kind of crosswalk; the handbook mentions signalled crosswalks only to say they are not immune to collisions.

- Fix: when: "turning at an intersection across a CROSSWALK, signalled or not"; statement: "WHEN turning at an intersection across a CROSSWALK, signalled or not, the DRIVER MUST watch for PEDESTRIANS crossing."

**Triage:** Fixed as proposed: when "turning at an intersection across a CROSSWALK, signalled or not".

### S2-127. Left-turn emphasis left only in the note

*completeness* · minor · low confidence

Block 6.22 stresses that "Many more people get hit by cars turning left than by cars turning right". The rule records this only as a reason in the note. A model reading the rule alone gets no signal that left turns need extra attention. This is acceptable as a stated reason, but the note should make clear it is explanatory and not a separate rule.

- Fix: Change the note to: "Block 6.22 gives the reason: many more pedestrians are hit by cars turning left than by cars turning right, because drivers are busy negotiating the intersection while pedestrians look straight ahead. The heading 'Watch during turns' is a plain command, hence INSTRUCTION."

**Triage:** Ignored: the note already gives the left-turn reason.

## TURN-UT-01: Drive around the block to turn around

> WHEN needing to turn around to go in the opposite direction, the DRIVER SHOULD drive around the block, UNLESS driving around the block is not possible.

### S2-128. "not possible" is not listed as a vague term

*vague terms* · minor · medium confidence

The exception "driving around the block is not possible" leaves the judgement to the driver. The handbook gives no criteria for when going around the block is impossible (for example no block grid on a rural road, one-way streets, or traffic). 9.78 says only: "there may be times when this is not possible." The rule still lists no vague terms.

- Fix: Set vague_terms to [{"term": "not possible", "explanation": "does not say what makes driving around the block impossible"}].

**Triage:** Fixed as proposed: add the vague term "not possible".

## TURN-UT-02: Check for a no-U-turn sign

> WHEN about to make a U-TURN, the DRIVER MUST check that there is no sign prohibiting it.

### S2-129. Note relies on a sample test answer that is not cited

*note* · minor · medium confidence

The note says: "The sample test answer gives traffic regulations as the first consideration for a U-turn." The only cited block, 9.80, reads: "Before you make a U-turn, check to make sure there is no sign saying not to." It says nothing about a sample test answer. The note therefore points a checker to material the rule's citations do not include, and the claim cannot be verified from the evidence. It also adds nothing to the rule, which rests fully on 9.80.

- Fix: Set note to "". Alternatively, if the sample test answer is meant as supporting evidence, add its block id to evidence and quote it in the note.

**Triage:** Rejected: settled at a0 C3 (keep the note, drop the citation).

## TURN-UT-03: No U-turn sign

> WHEN a sign prohibits U-TURNS, the DRIVER MUST NOT make a U-TURN.

### S2-130. Penalty is inferred from a general offence line without a note

*note* · minor · medium confidence

The penalty "Two demerit points for prohibited turns." comes from 22.136: "Prohibited turns", listed under 22.96: "Here are the demerit points for driving offences." The table does not mention U-turns or signs. Reading a U-turn against a sign as a "prohibited turn" is a reasonable inference, but the note does not say it is one. A checker cannot tell that the link between the sign and the penalty was made by the extractor.

- Fix: Add to note: "Penalty inferred: the demerit table (22.96, 22.136) lists 'Prohibited turns' at two points without naming U-turns specifically."

**Triage:** Rejected: settled at a0 M3.

### S2-131. U-TURN definition adds 'on the same road', which the cited caption does not support

*vocabulary* · minor · low confidence

The vocabulary defines U-TURN as "A turn made to go in the opposite direction on the same road" and cites 18.20-c. That caption says only "Do not turn to go in the opposite direction. (U-turn)". The qualifier "on the same road" is not supported by the cited block.

- Fix: Change the U-TURN definition to "A turn made to go in the opposite direction." Alternatively, cite a block that supports "on the same road".

**Triage:** Fixed as proposed: U-TURN is "A turn made to go in the opposite direction."

## TURN-UT-04: Visibility needed for a U-turn

> WHEN intending to make a U-TURN, the DRIVER MUST NOT make the U-TURN, UNLESS the DRIVER can see at least 150 metres in both directions.

### S2-132. Force recorded as REQUIREMENT for wording that is a plain command

*strength* · minor · medium confidence

The rule states the 150-metre condition, which 9.81 words as a plain command: "Never make a U-turn unless you can see at least 150 metres in both directions." Under the instructions, "never" is INSTRUCTION wording. The "must" in the same block ("you must be able to see well in both directions") belongs to the vaguer see-well requirement, not to the 150-metre figure. The modal MUST NOT is correct either way, but the force label misstates how the handbook words this rule. The note does not explain the choice.

- Fix: Set "force": "INSTRUCTION" and keep "modal": "MUST NOT". Alternatively, keep REQUIREMENT and change the note to: "9.81 words the 150-metre rule as 'Never…'; REQUIREMENT is recorded because the same block states 'you must be able to see well in both directions'."

**Triage:** Fixed with the note option: REQUIREMENT stays, from "you must be able to see well in both directions"; the note says the 150-metre threshold comes from the "Never…" sentence.

## TURN-UT-06: U-turn: pull over first

> WHEN starting a U-TURN, the DRIVER MUST signal for a right turn, check the mirror and over the shoulder, pull over to the right side of the road and stop.

### S2-133. U-turn procedure cut in two without a note

*completeness* · minor · medium confidence

Block 9.82 gives one continuous U-turn procedure: "To make a U-turn, signal for a right turn, check your mirror and over your shoulder and pull over to the right side of the road. Stop. Signal a left turn and when traffic is clear in both directions, move forward and turn quickly and sharply into the opposite lane. Check for traffic as you turn." The rule keeps only the steps up to "Stop." Read alone, it tells the driver to pull over and stop, but not that the U-turn then continues with a left signal and a turn once traffic is clear. The instructions say not to split one rule into pieces. If the second half is a separate rule, a checker needs to be told so, and the note is empty.

- Fix: Either extend the action to the whole procedure: "signal for a right turn, check the mirror and over the shoulder, pull over to the right side of the road and stop, then signal a left turn and, when traffic is clear in both directions, move forward and turn quickly and sharply into the opposite lane, checking for traffic while turning" (and add vague_terms {"term": "quickly and sharply", "explanation": "no speed or turning radius given"}). Or keep the split and set the note to: "First stage of the U-turn procedure in 9.82; the steps after stopping (signal left, wait until traffic is clear in both directions, turn sharply into the opposite lane) are a separate rule."

**Triage:** Fixed with the note option: link to TURN-UT-07 for the rest of the procedure.

### S2-134. U-TURN definition rests on a no-U-turn sign caption

*vocabulary* · minor · low confidence

U-TURN is defined as "A turn made to go in the opposite direction on the same road." Its only evidence is the caption of a prohibition sign, 18.20-c: "Do not turn to go in the opposite direction. (U-turn)". That caption says nothing about "the same road", so this part of the definition is not supported by its citation. The cited U-turn block 9.82 does support turning back on the same road: "turn quickly and sharply into the opposite lane."

- Fix: Add 9.82 to the evidence of the U-TURN vocabulary entry: "evidence": ["18.20-c", "9.82"].

**Triage:** Fixed with S2-131 ("on the same road" removed).

## TURN-UT-07: U-turn: turning into the opposite lane

> WHEN stopped at the right side of the road to make a U-TURN, the DRIVER MUST signal a left turn and, when traffic is clear in both directions, move forward and turn quickly and sharply into the opposite lane, checking for traffic while turning.

### S2-135. "quickly and sharply" is not listed as a vague term

*vague terms* · minor · medium confidence

The action tells the driver to "turn quickly and sharply into the opposite lane", taken from 9.82: "…move forward and turn quickly and sharply into the opposite lane." The handbook gives no speed for "quickly" and no turning radius or angle for "sharply". Both words leave a judgement to the driver, but `vague_terms` lists only "traffic is clear".

- Fix: Add to vague_terms: {"term": "quickly and sharply", "explanation": "no speed or turning radius given"}.

**Triage:** Fixed as proposed: add the vague term "quickly and sharply".

## TURN-UT-09: Three-point turn starting position

> WHEN about to make a THREE-POINT TURN, the DRIVER MUST stop at the far right side of the road, parallel to the curb and not more than 30 centimetres away, or as far as possible off the travelled part of the road if there is no curb, without blocking an entrance or other traffic.

### S2-136. Road-test positioning presented as a general obligation without saying so

*scope* · minor · medium confidence

Most of the action comes from 29.272, which sits under "The Level Two Road Test > Three-point turn > The approach > Position". It describes what an examiner expects: "Stop so you are parallel to the curb and not more than 30 centimetres away. Where there is no curb, stop as far as possible off the travelled part of the road…". The general section 9.84 says only that "a three-point turn starts from the far right side of the road", and says it as a description, not a command. The note says the two blocks are combined but not that the 30 cm and no-curb details are stated only as road-test guidance. A checker may take the rule to be a general traffic rule.

- Fix: Change the note to: "Combines block 9.84 (a three-point turn starts from the far right side of the road, stated descriptively) with the road-test positioning instructions in 29.272 (parallel to the curb, within 30 centimetres; as far off the travelled road as possible where there is no curb; do not block an entrance or traffic). The 30 cm and no-curb details are stated only in the road-test section. Diagram 2-44 shows the vehicle starting at the right side."

**Triage:** Rejected: road-test steps are cited as the source without a note; the citation shows where the rule comes from (parking allow list: road-test blocks cited without their lead-in; no "stated on two pages" note needed).

### S2-137. No-curb case is buried in the action instead of being a condition

*clarity* · minor · medium confidence

The action "stop at the far right side of the road, parallel to the curb and not more than 30 centimetres away, or as far as possible off the travelled part of the road if there is no curb" puts a situational condition ("if there is no curb") inside the action, after an "or". A reader could take the two placements as free alternatives rather than as two cases that depend on whether there is a curb. The grammar expects situations to go in WHEN.

- Fix: Split into two rules. First: when "about to make a THREE-POINT TURN AND there is a curb", action "stop at the far right side of the road, parallel to the curb and not more than 30 centimetres away, without blocking an entrance or other traffic". Second: when "about to make a THREE-POINT TURN AND there is no curb", action "stop at the far right side of the road, as far as possible off the travelled part of the road, without blocking an entrance or other traffic".

**Triage:** Rejected: no split (reviewer prefers fewer rules); the no-curb case is an alternative in one action, as in parking RS-03/RS-04.

### S2-138. Caption of Diagram 2-44 not cited

*citation* · minor · low confidence

Block 9.84 points to the diagram by its caption: "As shown in Diagram 2-44, a three-point turn starts from the far right side…". The note also names "Diagram 2-44". The rule cites the figure 9.86 but not its caption 9.86-c, which carries that label.

- Fix: Change evidence to ["9.84", "9.86", "9.86-c", "29.272"].

**Triage:** Rejected: a diagram named only in the note needs no caption citation (overtaking a0 C2; parking a2 S2-015).

## TURN-UT-10: Three-point turn procedure

> WHEN making a THREE-POINT TURN, the DRIVER MUST signal left and, when the way is clear in both directions, move forward turning the wheel sharply left to the far side of the road and stop; shift into reverse, signal right, check the way is still clear and back up slowly turning the wheel sharply right to the other side and stop; then shift to forward gear, check traffic and drive forward when the way is clear.

### S2-139. Starting position from the far right side is omitted and its block is not cited

*completeness* · minor · medium confidence

The procedure begins mid-manoeuvre with "signal left and … move forward". It never says where the turn starts. Block 9.84, which the THREE-POINT TURN vocabulary entry itself cites, states: "a three-point turn starts from the far right side of the road." A driving model reading only this rule would not know the required starting position.

- Fix: Change the action to begin: "start from the far right side of the road, signal left and, when the way is clear in both directions, move forward …". Add "9.84" to evidence.

**Triage:** Ignored: the starting position is UT-09; a rule whose scope is completed by sibling rules is not an error.

### S2-140. Forward cross-road movement omits 'slowly and smoothly'

*completeness* · minor · medium confidence

The cited block 29.280 says: "With the steering wheel turned sharply left, move slowly and smoothly across the road." The rule applies "slowly" only to the reversing step. The forward step is written as "move forward turning the wheel sharply left to the far side of the road", which drops the speed guidance from a block it cites.

- Fix: Change the first step to: "move forward slowly and smoothly turning the wheel sharply left to the far side of the road and stop". Keep "slowly" in vague_terms; "smoothly" may also be listed as vague ("no rate given").

**Triage:** Fixed as proposed: "move forward slowly and smoothly turning the wheel sharply left…"; add the vague term "smoothly".

### S2-141. Constraints in the cited block 29.280 are left out of the procedure

*completeness* · minor · low confidence

Block 29.280 is cited, and as part of the same procedure it says: "Use the whole road to make your turn, reversing only once. Do not reverse over the edge or shoulder of the road or into the curb." The rule includes neither the reverse-only-once requirement nor the prohibition on reversing over the edge or shoulder or into the curb. The note does not say whether these are captured in separate rules.

- Fix: Either add to the action: "…, using the whole road and reversing only once, without reversing over the edge or shoulder of the road or into the curb", or state in the note that these are separate rules and give their ids.

**Triage:** Fixed with the note option: link to TURN-UT-11.

### S2-142. Note does not mention that the rule merges the handbook and the road-test pages

*note* · minor · medium confidence

The rule combines the procedure on page 9 (9.85) with the Level Two Road Test guidance on page 29 (29.278, 29.280). The note mentions only the diagram. The instructions ask the note to record a rule inferred from two places.

- Fix: Change the note to: "Diagram 2-44 shows the three numbered movements. The procedure is stated on page 9 (9.85) and repeated in the Level Two Road Test section (29.278, 29.280); both use plain commands."

**Triage:** Rejected: road-test steps are cited as the source without a note; the citation shows where the rule comes from (parking allow list: road-test blocks cited without their lead-in; no "stated on two pages" note needed).

## TURN-UT-11: Three-point turn: use the whole road

> WHEN making a THREE-POINT TURN, the DRIVER MUST use the whole road, reverse only once, and not reverse over the edge or shoulder of the road or into the curb.

### S2-143. A prohibition is folded into a MUST action

*grammar* · minor · medium confidence

The action "use the whole road, reverse only once, and not reverse over the edge or shoulder of the road or into the curb" puts a negative duty inside a MUST rule. The handbook words this part as a separate prohibition: 29.280: "Do not reverse over the edge or shoulder of the road or into the curb." The instructions provide MUST NOT for prohibitions. They also say to keep apart rules that apply to different situations. The first duty covers how to plan the turn; the second covers where the vehicle must not go while reversing. Writing "MUST … and not reverse" bypasses the modal and is easy to misparse.

- Fix: Split into two rules. TURN-UT-11: action "use the whole road and reverse only once"; statement "WHEN making a THREE-POINT TURN, the DRIVER MUST use the whole road and reverse only once." TURN-UT-12: force INSTRUCTION, modal MUST NOT, action "reverse over the edge or shoulder of the road or into the curb"; statement "WHEN making a THREE-POINT TURN, the DRIVER MUST NOT reverse over the edge or shoulder of the road or into the curb." Both cite 29.280.

**Triage:** Rejected: a positive and a negated phrase in one MUST action, positive first, is the accepted form (overtaking a0 M3; parking allow list).

### S2-144. Road-test source context not noted

*note* · minor · medium confidence

The only cited block, 29.280, comes from page 29, "The Level Two Road Test". It describes what an examiner expects during the test, not the general driving chapter. The note is empty, so a checker is not told that the rule comes from road-test guidance.

- Fix: Set note to: "Stated in the Level Two Road Test section (29.280) as what is expected when doing a three-point turn during the test; applied here as general guidance."

**Triage:** Rejected: road-test steps are cited as the source without a note; the citation shows where the rule comes from (parking allow list: road-test blocks cited without their lead-in; no "stated on two pages" note needed).

## TURN-UT-12: Three-point turn: traffic checks

> WHEN making a THREE-POINT TURN, the DRIVER MUST check the mirrors and BLIND SPOT just before starting, wait until the way is clear or traffic has stopped, and check traffic in both directions each time the vehicle stops.

### S2-145. "to let you turn" is dropped from the waiting condition

*faithfulness* · minor · medium confidence

The handbook says 29.276: "Wait until the way is clear or traffic has stopped to let you turn." The rule shortens this to "wait until the way is clear or traffic has stopped". Without the qualifier, the rule could be read as allowing the turn whenever traffic has stopped for any reason, such as a red light ahead. The handbook means traffic that has stopped so the driver can turn.

- Fix: action: "check the mirrors and BLIND SPOT just before starting, wait until the way is clear or traffic has stopped to let the DRIVER turn, and check traffic in both directions each time the vehicle stops"; update the statement to match.

**Triage:** Fixed as proposed: "…or traffic has stopped to let the DRIVER turn…".

### S2-146. Road-test source not noted

*note* · minor · low confidence

The only cited block is in the Level Two Road Test section (29.276, "Three-point turn > Turn around > Traffic check"). It describes what is checked on the test, not a general driving rule. The note is empty and does not say this. A checker should know the rule comes from test criteria worded as plain commands.

- Fix: note: "Taken from the Level Two Road Test checklist for the three-point turn; worded as plain commands."

**Triage:** Rejected: road-test steps are cited as the source without a note; the citation shows where the rule comes from (parking allow list: road-test blocks cited without their lead-in; no "stated on two pages" note needed).

## TURN-TOW-01: Right turn when towing a trailer

> WHEN making a right turn, the DRIVER towing a trailer MUST check traffic, look in the right mirror, signal and slow down, and for a sharp turn move ahead until the front wheels are well ahead of the curb before turning right.

### S2-147. Sharp-turn condition is buried in the action instead of being its own rule

*grammar/structure* · minor · medium confidence

The action mixes steps for every right turn with a step that applies only to sharp turns: "…signal and slow down, and for a sharp turn move ahead until the front wheels are well ahead of the curb before turning right". The handbook states the last step as a separate conditional, 27.40: "If the turn is sharp, move ahead until your vehicle's front wheels are well ahead of the curb before turning to the right." The grammar puts conditions in WHEN, and the instructions say to keep apart rules for different situations. Hiding "for a sharp turn" inside the action makes the rule harder to parse and check, and blurs which steps apply to every right turn.

- Fix: Split into two rules, both citing 27.40.

TURN-TOW-01: when "making a right turn"; action "check traffic, look in the right mirror, signal and slow down"; statement "WHEN making a right turn, the DRIVER towing a trailer MUST check traffic, look in the right mirror, signal and slow down."; vague_terms [].

TURN-TOW-02: when "making a right turn AND the turn is sharp"; action "move ahead until the vehicle's front wheels are well ahead of the curb before turning right"; statement "WHEN making a right turn AND the turn is sharp, the DRIVER towing a trailer MUST move ahead until the vehicle's front wheels are well ahead of the curb before turning right."; vague_terms "the turn is sharp" (no angle or radius given) and "well ahead of the curb" (no distance given).

**Triage:** Rejected: settled at a0 G6 (TOW-01 kept as one rule).

## TURN-TOW-02: Left turn when towing a trailer

> WHEN making a left turn, the DRIVER towing a trailer MUST check traffic, signal, proceed slowly and swing wide by driving well into the intersection before turning.

### S2-148. Condition omits the intersection that the action refers to

*clarity* · minor · low confidence

The action refers to "the intersection" ("swing wide by driving well into the intersection before turning"), but the condition is only "making a left turn". Nothing in the condition sets up an intersection, so "the intersection" has no referent when a left turn is made elsewhere, such as into a driveway. The handbook's own wording assumes an intersection: 27.41: "…swing wide by driving well into the intersection before turning."

- Fix: Set when to "making a left turn at an intersection". The statement then reads: "WHEN making a left turn at an intersection, the DRIVER towing a trailer MUST check traffic, signal, proceed slowly and swing wide by driving well into the intersection before turning."

## No findings (18 rules)

TURN-GEN-13, TURN-GEN-25, TURN-GEN-27, TURN-RT-03, TURN-RT-11, TURN-RT-12, TURN-LT-05, TURN-LT-09, TURN-LT-10, TURN-LT-11, TURN-LT-13, TURN-LT-18, TURN-LTL-01, TURN-LTL-05, TURN-SIG-04, TURN-SIG-09, TURN-UT-05, TURN-UT-08

**Triage:** Fixed as proposed: when "making a left turn at an intersection".

