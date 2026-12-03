# Atomic check (stage 2): gold_set\mto\turning\b1_format.json

Judge: openrouter/claude-opus-5.5 · run folder: `runs\20261202-005006-check-atomic-turning-b2` (requests, responses, findings.jsonl, triage.csv) · 66 rules checked, 0 failed calls · $1.5658

Skipped 34 rules already checked: identical to a rule in `gold_set\mto\turning\a1_format.json` (ignoring id and number), with the same vocabulary entries. TURN-GEN-03, TURN-GEN-05, TURN-GEN-06, TURN-GEN-09, TURN-GEN-11, TURN-GEN-13, TURN-GEN-14, TURN-GEN-22, TURN-GEN-23, TURN-GEN-25, TURN-GEN-26, TURN-RT-03, TURN-RT-11, TURN-RT-12, TURN-RT-13, TURN-LT-01, TURN-LT-05, TURN-LT-09, TURN-LT-10, TURN-LT-11, TURN-LT-12, TURN-LT-13, TURN-LT-18, TURN-LTL-01, TURN-LTL-05, TURN-SIG-04, TURN-SIG-09, TURN-SIG-10, TURN-SIGN-01, TURN-SIGN-03, TURN-UT-08, TURN-UT-09, TURN-UT-11, TURN-TOW-01

**83 findings** (7 major, 76 minor) in 50 rules.

**Triage:** every finding has a Triage line below it. Fixes were applied to `b2_atomic.json`, which started as an exact copy of `b1_format.json`. Decisions follow this scope's a0–a3 and b0 triages, the overtaking and parking `allow_list.md` and `error_set.md`, and the reviewer's principles (add as few rules as possible; one concept stated in two places is one rule, at the stronger wording). 66 of 100 rules were checked (`--previous a1_format.json`).
- **Counts:** 24 fixed, 47 rejected, 12 ignored.
  - Of the 7 major findings, 1 was fixed: S2-034 (the "then" ordering in RT-10, also removed from LT-16 under S2-050). 6 were rejected as re-raising settled triages: S2-005, S2-017, S2-025, S2-032, S2-048, S2-061.
- No rules were added, removed or renumbered, and the vocabulary is unchanged: 100 rules and 15 terms. The stage-1 format check passes with no errors.

## TURN-GEN-02: Signal well before turning

> WHEN intending to turn, the DRIVER MUST give the correct signal well before the turn and make sure other DRIVERS can see the signal.

### S2-001. "the correct signal" is left undefined and not listed as vague

*vague terms* · minor · medium confidence

The action says "give the correct signal" but does not say which signal is correct for a turn. None of the cited blocks says either. 5.9 only says "Use your turn signals and brake lights … Give the correct signal well before taking the action". A driving model reading only this rule cannot tell what "correct" means: left versus right indicator, or hand signal versus light. The phrase is not defined in the vocabulary and not listed in vague_terms; only "well before" is listed.

- Fix: Add to vague_terms: {"term": "the correct signal", "explanation": "which signal (direction, light or hand signal) is not specified in the cited text"}. Alternatively, reword the action as "give the turn signal for the direction of the turn well before the turn and make sure other DRIVERS can see the signal", and say in the note that this reading comes from 5.9's "Use your turn signals".

**Triage:** Fixed as proposed: add the vague term "the correct signal".

## TURN-GEN-04: Check the way is clear after signalling a turn

> WHEN having signalled a turn, the DRIVER MUST make sure the way is clear before turning.

### S2-002. Note misstates 5.11 as advice ('should')

*note* · minor · high confidence

The note says "5.11 adds that after signalling, the DRIVER should move only when it is safe to do so." The block is a plain command, not advice: 5.11: "After signalling, move only when it is safe to do so." Under the instructions this is INSTRUCTION wording (MUST), not ADVICE (SHOULD). The note therefore misreports the handbook's strength.

- Fix: Change the note to: "7.25 words this as 'You must make sure the way is clear' (REQUIREMENT); 5.9 gives it as a plain command, 'Check that the way is clear before you act, just signalling is not enough'. The stronger wording is recorded. 5.11 adds the command 'After signalling, move only when it is safe to do so.' Signalling does not give the right-of-way (7.25)."

**Triage:** Fixed as proposed: the note now gives 5.11 as a command ("5.11 adds: after signalling, move only when it is safe to do so.").

### S2-003. Note does not record the differing wordings and the choice of the stronger one

*note* · minor · medium confidence

The cited blocks word the rule at different strengths. 7.25 says "You must make sure the way is clear". 5.9 says "Check that the way is clear before you act". The instructions require the note to say when the stronger wording was recorded, and the current note does not.

- Fix: Add to the note: "Worded as 'must' in 7.25 and as a plain command in 5.9; the stronger wording (REQUIREMENT) is recorded."

**Triage:** Fixed as proposed (reviewer's principle: record the stronger wording and say so): add "Worded as 'must' in 7.25 and as a plain command in 5.9; the stronger wording is recorded."

## TURN-GEN-07: Finish braking before steering

> WHEN about to turn, the DRIVER MUST finish braking before turning the steering wheel.

### S2-004. Note does not say that 9.6 words the rule more softly

*note* · minor · medium confidence

The rule cites two blocks that word the same rule with different strengths. 9.4: "finish braking before you turn the steering wheel" is a plain command (INSTRUCTION). 9.6: "Try not to brake and steer at the same time" is softer, ADVICE-level wording. The instructions say: "When two passages word the same rule differently, record the stronger wording and say so in note." The note only says "Block 9.6 adds: try not to brake and steer at the same time." It does not say that 9.6 is a softer restatement of the same rule, or that the stronger wording from 9.4 was chosen.

- Fix: Set note to: "Reason given (9.4): to keep full control of the vehicle. Block 9.6 states the same rule more softly ('Try not to brake and steer at the same time'), noting that drivers often skid when doing more than one thing at a time; the stronger INSTRUCTION wording of 9.4 is recorded."

**Triage:** Rejected: settled at a0 N2 ("try not to" is a plain command, and the note already gives 9.6).

## TURN-GEN-08: Traffic check on the approach

> WHEN approaching an intersection to make a turn or approaching the stopping point for a THREE-POINT TURN, the DRIVER MUST look all around and check the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes or, if necessary, before pulling over.

### S2-005. Two different situations merged, so the turn-approach check is applied to three-point turns

*rule splitting / support* · major · high confidence

The rule joins two separate road-test checks into one action. 29.22 is about left and right turns: "Before slowing down, look all around you. Use your rearview and side mirrors… If you change lanes… check your blind spot by looking over your shoulder." 29.266 is about the three-point turn: "Before slowing down, check traffic in front and behind you. If necessary, check your blind spot before pulling over to the right side of the road to stop." Because they are merged, a driver approaching a three-point turn is told to "look all around and check the rearview and side mirrors" and to check the blind spot "if changing lanes". 29.266 says neither. A driver turning at an intersection is also given the "if necessary, before pulling over" step, which 29.22 does not state. The instructions say to keep apart rules that apply to different situations. The note admits the difference but does not fix the statement.

- Fix: Split into two rules.

(a) TURN-GEN-08, evidence ["29.22"], note "": when "approaching an intersection to make a left or right turn"; action "look all around and check traffic behind with the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes". Statement: "WHEN approaching an intersection to make a left or right turn, the DRIVER MUST look all around and check traffic behind with the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes." vague_terms: [].

(b) New rule, evidence ["29.266"]: when "approaching the stopping point for a THREE-POINT TURN"; action "check traffic in front and behind before slowing down and, if necessary, check the BLIND SPOT before pulling over to the right side of the road to stop". Statement: "WHEN approaching the stopping point for a THREE-POINT TURN, the DRIVER MUST check traffic in front and behind before slowing down and, if necessary, check the BLIND SPOT before pulling over to the right side of the road to stop." vague_terms: [{"term":"if necessary","explanation":"does not say when the blind-spot check is needed"}].

**Triage:** Rejected: re-raises a settled triage (a0 M8.1, a2 S2-010: the intersection and three-point-turn approaches are one rule).

### S2-006. Lowercase "or" used as a connective in the condition

*grammar* · minor · medium confidence

The condition "approaching an intersection to make a turn or approaching the stopping point for a THREE-POINT TURN" joins two facts with a lowercase "or". The grammar requires the keyword "OR" between facts.

- Fix: If the rule is not split, write "approaching an intersection to make a turn OR approaching the stopping point for a THREE-POINT TURN". The split proposed in the other finding removes the issue.

**Triage:** Rejected: alternatives joined by a lowercase "or" inside one fact is the accepted form (overtaking a0 G1; a2 S2-019).

### S2-007. "before pulling over" drops where and why the driver pulls over

*completeness* · minor · medium confidence

29.266 says "before pulling over to the right side of the road to stop". The rule shortens this to "before pulling over", which leaves out the direction and the purpose of pulling over.

- Fix: Write "before pulling over to the right side of the road to stop".

**Triage:** Fixed as proposed: "…if necessary, before pulling over to the right side of the road to stop".

## TURN-GEN-10: Reduce speed steadily on the approach

> WHEN approaching a turn or the stopping point for a THREE-POINT TURN, the DRIVER MUST steadily reduce speed.

### S2-008. "a turn" is broader than the left/right turn approach the block covers

*scope* · minor · medium confidence

Block 29.28 sits under "Left and right turns > The approach > Speed" and says 29.28: "Steadily reduce speed as you approach the turn." The rule's "approaching a turn" is lowercase and undefined. On its own it could also cover U-turns or any other change of direction. The cited block only supports left and right turns.

- Fix: Change `when` to: "approaching a left turn or right turn OR approaching the place to start a THREE-POINT TURN". Update `statement` to match.

**Triage:** Rejected: re-raises a settled triage (a0 M8.1, a2 S2-010: the intersection and three-point-turn approaches are one rule).

### S2-009. "stopping point" for a three-point turn is not in the cited block

*support* · minor · low confidence

Block 29.270, under "Three-point turn > The approach > Speed", only says "Steadily reduce speed." It does not mention a "stopping point". The rule's wording "the stopping point for a THREE-POINT TURN" is the extractor's reading of where the approach ends. It should either be phrased as the approach to the manoeuvre or explained in the note.

- Fix: Replace "the stopping point for a THREE-POINT TURN" with "the place where the DRIVER will make a THREE-POINT TURN". Alternatively, add to the note: "29.270 gives no end point for the approach; 'stopping point' is inferred from the section heading 'The approach'."

**Triage:** Rejected: settled at a2 S2-015.

## TURN-GEN-12: No rolling while stopped

> WHEN making a turn AND the DRIVER cannot complete it without stopping because the way is not clear or there is a stop sign or red light, the DRIVER MUST come to a complete stop and not let the vehicle roll forward or backward.

### S2-010. Condition uses lowercase 'or' instead of the OR keyword

*grammar* · minor · medium confidence

The grammar requires CONDITION := FACT { ("AND" | "OR") FACT }. The rule's when clause is "making a turn AND the DRIVER cannot complete it without stopping because the way is not clear or there is a stop sign or red light". It puts a three-way disjunction, joined by lowercase "or", inside a single "because" fact, so the structure cannot be parsed formally. Taken from 29.32: "…either because the way is not clear or you face a stop sign or red traffic light."

- Fix: when: "making a turn AND the DRIVER must stop before completing it because the way is not clear OR the DRIVER faces a stop sign OR the DRIVER faces a red traffic light"; update the statement to match.

**Triage:** Rejected: alternatives joined by a lowercase "or" inside one fact is the accepted form (overtaking a0 G1; a2 S2-019).

### S2-011. Note omits the 'do not back up past the stop line' instruction in the same block

*note* · minor · medium confidence

Cited block 29.34 also says "If you have to stop after you have passed the stop line, do not back up." This is closely related to the rule's "not let the vehicle roll … backward". The note mentions only the move-forward step, so a checker cannot tell whether this instruction was deliberately left to another rule.

- Fix: Add to note: "The same block also says not to back up if the driver has stopped after passing the stop line; that is a separate INSTRUCTION rule."

**Triage:** Rejected: settled at a2 S2-021 (the back-up instruction is GEN-13; the note need not list it).

## TURN-GEN-15: Where to stop before turning

> WHEN the DRIVER's vehicle is the first vehicle approaching an intersection with a red light or stop sign before turning, the DRIVER MUST stop behind the STOP LINE, or at the CROSSWALK if there is no STOP LINE, or at the edge of the sidewalk if there is no CROSSWALK, or at the edge of the intersection if there is no sidewalk.

### S2-012. Turning condition is awkwardly worded and narrows a general stop rule

*clarity* · minor · medium confidence

The condition "the DRIVER's vehicle is the first vehicle approaching an intersection with a red light or stop sign before turning" is hard to parse. "before turning" can be read as modifying "approaching" or "stop sign", and it is not stated as a separate fact. The cited blocks also state the stopping position for every stop at a red light or stop sign, not only before a turn. 29.38: "If you are the first vehicle approaching an intersection with a red light or stop sign, stop behind the stop line…". 8.6, 21.10 and 21.12 give the same fallbacks with no turning condition at all. Limiting the rule to turns is defensible under the topic, because 29.38 sits under "Left and right turns". However, the note does not say that the handbook states the rule generally, so a checker may wrongly think it applies only to turns.

- Fix: Set when to: "the DRIVER's vehicle is the first vehicle approaching an intersection with a red light or stop sign AND the DRIVER intends to turn at the intersection" and update the statement to match. Add to the note: "The handbook states this stopping position for all stops at a red light or stop sign (8.6, 21.10, 21.12); it is limited here to turns because of the topic and the section heading of 29.38."

**Triage:** Fixed the condition as proposed: "…with a red light or stop sign AND the DRIVER intends to turn at the intersection". The note part is rejected (S4 at a0 kept the rule as a turning rule).

## TURN-GEN-16: Keep checking traffic while waiting

> WHEN stopped waiting for a green light or for the way to be clear to turn, the DRIVER MUST keep checking traffic all around.

### S2-013. Turning context attaches only to the second condition

*ambiguity* · minor · medium confidence

The condition reads "stopped waiting for a green light or for the way to be clear to turn". Read literally, "to turn" qualifies only the second alternative. The first alternative, "stopped waiting for a green light", then covers any stop at a red light, not just a stop before a turn. The cited block sits under "Left and right turns > Making the turn > Traffic check". It says "29.44": "If you are stopped, waiting for a green light or for the way to be clear, keep checking traffic all around you." Both alternatives refer to a driver waiting to make a turn at an intersection. The rule's wording leaves the scope of the first alternative unclear.

- Fix: when: "stopped before making a turn at an intersection AND waiting for a green light or for the way to be clear"; statement: "WHEN stopped before making a turn at an intersection AND waiting for a green light or for the way to be clear, the DRIVER MUST keep checking traffic all around." Keep the vague term "the way to be clear".

**Triage:** Fixed as proposed: when "stopped before making a turn at an intersection AND waiting for a green light or for the way to be clear".

## TURN-GEN-17: Look left, ahead and right before entering

> WHEN just before entering the intersection to turn, the DRIVER MUST look left, ahead and right, including any sidewalks and paths, to check that the way is clear.

### S2-014. Section heading 16.31 cited as evidence

*citation* · minor · medium confidence

The rule cites 16.31, which is only the heading "10 ways you can help make Ontario’s roads the safest in North America". The heading states no rule and gives no part of the content. The instructions say to cite only materials directly relevant to the rule. The note itself names only 29.44 and 16.41 as the sources.

- Fix: Change evidence to ["29.44", "16.41"].

**Triage:** Rejected: settled at a0 C1 and a2 S2-028.

### S2-015. Definite article 'the intersection' has no referent

*clarity* · minor · medium confidence

The condition reads "just before entering the intersection to turn", but no intersection has been named earlier. The instructions require each rule to stand on its own.

- Fix: Set when to "just before entering an intersection to turn" and update the statement to match: "WHEN just before entering an intersection to turn, the DRIVER MUST look left, ahead and right, including any sidewalks and paths, to check that the way is clear."

**Triage:** Fixed as proposed: "just before entering an intersection to turn".

### S2-016. 'paths/trails' shortened to 'paths'

*faithfulness* · minor · low confidence

16.41 says "including any sidewalks and paths/trails". The rule says only "sidewalks and paths", which drops trails from what the driver must check.

- Fix: In action and statement, write "including any sidewalks and paths or trails".

**Triage:** Fixed as proposed: "including any sidewalks and paths or trails".

## TURN-GEN-19: Do not force others to avoid you

> WHEN turning left or right at an intersection, the DRIVER MUST NOT make the turn in a way that forces another vehicle or PEDESTRIAN that has the RIGHT-OF-WAY to take action to avoid the DRIVER's vehicle.

### S2-017. A road-test assessment criterion is recorded as a plain-command prohibition

*strength* · major · medium confidence

29.44 does not command anything here. It states how the road test judges the turn: "You have not properly checked traffic if another vehicle or pedestrian has the right-of-way and must take action to avoid your vehicle." This is an evaluative description of a failed traffic check. It is not a plain command ("do", "don't", "never") and not a "must". Labelling it INSTRUCTION with MUST NOT gives it command strength the handbook wording does not have. The table maps a description of good practice to ADVICE / SHOULD NOT. The note admits the rule is inferred but does not flag the change of strength.

- Fix: Set force to "ADVICE" and modal to "SHOULD NOT". Set statement to: "WHEN turning left or right at an intersection, the DRIVER SHOULD NOT make the turn in a way that forces another vehicle or PEDESTRIAN that has the RIGHT-OF-WAY to take action to avoid the DRIVER's vehicle." Extend the note: "29.44 words this as a road-test criterion for a proper traffic check, not as a command; recorded as ADVICE."

**Triage:** Rejected: re-raises a2 S2-030 (GEN-19 kept at a0 S5 as INSTRUCTION; the note says it is inferred).

### S2-018. The action drops the handbook's framing as a traffic check before the turn

*faithfulness* · minor · low confidence

In 29.44 the sentence is the test of whether the driver "properly checked traffic" before and while turning. The rule's action, "make the turn in a way that forces…", turns this into a rule about the result of the turn. It loses the point that the driver is to check traffic so that no road user with the right-of-way has to react. A driving model gets no guidance on what to do, only on what outcome to avoid.

- Fix: Set action to: "start or continue the turn without having checked traffic well enough that no other vehicle or PEDESTRIAN that has the RIGHT-OF-WAY must take action to avoid the DRIVER's vehicle". Alternatively, keep the current action and add to the note that the handbook presents this as the measure of a proper traffic check.

**Triage:** Rejected: same as S2-017; the wording was set at a2 S2-031.

## TURN-GEN-20: Start promptly

> WHEN the DRIVER is waiting to make a turn AND it becomes safe to start the turn, the DRIVER MUST start the turn within four to five seconds after it becomes safe.

### S2-019. Road-test context not recorded in the note

*note* · minor · medium confidence

The only cited block sits on page 29, "The Level Two Road Test", under "Left and right turns > Making the turn > Speed". 29.50 reads: "Move ahead within four to five seconds after it is safe to start." It describes what the examiner expects during the road test. The rule presents it as a general on-road obligation, and the note is empty, so a checker cannot see where it comes from. The plain-command wording does support INSTRUCTION/MUST, but the source context should be stated.

- Fix: Set note to: "From the Level Two Road Test section (what the examiner checks when making a turn); worded as a plain command 'Move ahead within four to five seconds after it is safe to start'. The same block's advice on turning at a steady speed is a separate rule."

**Triage:** Rejected: road-test blocks are cited as the source without a note (parking allow list; a2 S2-017 and others).

## TURN-GEN-24: Accelerate smoothly after the turn

> WHEN returning to normal traffic speed after a turn, the DRIVER MUST accelerate smoothly to blend with the surrounding traffic, moderately in light traffic.

### S2-020. Light-traffic condition is folded into the action instead of being a separate rule

*structure* · minor · medium confidence

The action "accelerate smoothly to blend with the surrounding traffic, moderately in light traffic" combines two things. One is the general instruction for every turn. The other applies only in a narrower situation, 29.60: "In light traffic, accelerate moderately." Putting the light-traffic condition inside the action breaks the WHEN/action structure. A reader could also wrongly take "moderately" as limiting the acceleration in all traffic. The handbook's contrast for heavier traffic, 29.60: "In heavier traffic, you may have to accelerate more quickly", appears only in the note.

- Fix: Make the action "accelerate smoothly to blend with the surrounding traffic" and change the statement to match. Add a separate rule: "WHEN returning to normal traffic speed after a turn AND traffic is light, the DRIVER MUST accelerate moderately." Cite 29.60 and 29.286 for it, and list "moderately" and "traffic is light" as vague terms.

**Triage:** Rejected: settled at a2 S2-043 (no new rule).

### S2-021. Note uses a capitalised term not in the vocabulary shown

*vocabulary* · minor · low confidence

The note writes "THREE-POINT TURN" in capitals as if it were a defined term. It is not among the vocabulary entries this rule uses, and the statement itself says only "a turn".

- Fix: Write "three-point turn" in lowercase in the note, or define THREE-POINT TURN in the vocabulary and list it as used.

**Triage:** Rejected: settled at a2 S2-042 (THREE-POINT TURN is in the vocabulary).

## TURN-GEN-27: Entering a road from a driveway: yield

> WHEN entering a road from a private road or driveway, the DRIVER MUST yield to vehicles on the road and PEDESTRIANS on the sidewalk.

### S2-022. Diagram caption referenced but not cited

*citation* · minor · low confidence

The rule text and note rely on "Diagram 2-21". 7.22 says "…pedestrians on the sidewalk (Diagram 2-21)", and the note says "Diagram 2-21 shows a vehicle yielding…". The rule cites figure 7.21 but not its caption 7.21-c ("Diagram 2-21"). The caption is the only thing that ties the figure to the text's reference. The instructions say to cite a caption when its words are directly relevant.

- Fix: Add "7.21-c" to the evidence: ["7.21", "7.21-c", "7.22", "22.96", "22.116"].

**Triage:** Rejected: a diagram named only in the note needs no caption citation (overtaking a0 C2; a2 S2-055 and others).

## TURN-RT-02: Move into the far right lane

> WHEN preparing to turn right, the DRIVER MUST move into the far right lane when the way is clear, or keep as far to the right of the road as possible if the right-hand lane is not marked.

### S2-023. Conditions are placed in the action, and the two cases read as a free choice

*grammar* · minor · medium confidence

The action carries two conditions that belong in WHEN: "move into the far right lane when the way is clear, or keep as far to the right of the road as possible if the right-hand lane is not marked". Joining the two with "or" can be read as letting the driver pick either one. The handbook makes them depend on the road. 9.10: "move into the right-hand lane when the way is clear. If the right-hand lane is not marked, keep as far to the right of the road as possible." The unmarked-lane case is its own situation. The instructions say to keep apart rules that apply to different situations and to state conditions in WHEN.

- Fix: Split into two rules.

Rule 1: when = "preparing to turn right AND the way is clear", action = "move into the far right lane", statement = "WHEN preparing to turn right AND the way is clear, the DRIVER MUST move into the far right lane.", evidence ["9.3", "9.10", "29.24"].

Rule 2: when = "preparing to turn right AND the right-hand lane is not marked", action = "keep as far to the right of the road as possible", statement = "WHEN preparing to turn right AND the right-hand lane is not marked, the DRIVER MUST keep as far to the right of the road as possible.", evidence ["9.10"].

**Triage:** Rejected: no split (reviewer prefers fewer rules); the two cases follow 9.10's own sentences.

### S2-024. Vague-term explanation for 'the way is clear' is too narrow

*vague terms* · minor · low confidence

The explanation "no gap given" does not cover what the phrase leaves open. In 9.3, making sure the way is clear means checking blind spots and other road users ("look from side to side and check your blind spots to make sure the way is clear"). No gap, sight distance or set of road users to check is given.

- Fix: Change the explanation to "no gap, sight distance or set of road users to check is given".

**Triage:** Fixed as proposed: the explanation becomes "no gap, sight distance or set of road users to check is given".

## TURN-RT-04: Check the right blind spot for cyclists

> WHEN turning right, the DRIVER MUST check the mirrors and the right rear BLIND SPOT for CYCLISTS and other smaller vehicles, including in a BIKE LANE, on a sidewalk or on a trail, so as not to cut them off.

### S2-025. Advice-only locations are raised to MUST

*strength* · major · medium confidence

The bike lane, sidewalk and trail details come only from 7.20: "You should also check your blind spot for cyclists approaching from behind, particularly in a bike lane to your right, on a sidewalk or a trail." That is ADVICE. The plain commands in 6.35 ("check your mirrors and the blind spot to your right to make sure you do not cut off a cyclist") and 9.10 ("check your right rear blind spot") say nothing about these locations. Merging them into a MUST rule turns the handbook's advice into an obligation. The "stronger wording" provision covers two passages that word the same rule differently. Here the 7.20 content goes beyond the commanded rule. The note admits this but the modal still states MUST for all of it.

- Fix: Drop the 7.20 content from this rule. Set action: "check the mirrors and the right rear BLIND SPOT for CYCLISTS and other smaller vehicles so as not to cut them off", and evidence: ["6.34","6.35","9.10"]. Add a separate ADVICE rule: WHEN turning right, the DRIVER SHOULD check the BLIND SPOT for CYCLISTS approaching from behind, particularly in a BIKE LANE to the right, on a sidewalk or on a trail. Its evidence is ["7.20"].

**Triage:** Rejected: the reviewer's principle (one rule, stronger wording, weaker in the note) applies, and the note already says the locations come from 7.20's "should" (a2 S2-051).

### S2-026. Omits 'approaching from behind' from 7.20

*completeness* · minor · medium confidence

7.20 specifies "cyclists approaching from behind". The rule drops this qualifier while still citing 7.20 for the location list.

- Fix: If 7.20 content is kept, write "CYCLISTS approaching from behind, particularly in a BIKE LANE to the right, on a sidewalk or on a trail".

**Triage:** Fixed as proposed: "…including CYCLISTS approaching from behind in a BIKE LANE, on a sidewalk or on a trail…".

### S2-027. Conditional sequencing in 9.10 not reflected

*faithfulness* · minor · low confidence

9.10 frames the blind-spot check as following the look ahead/left/right/left scan: "If you have not seen any smaller vehicles or pedestrians, check your right rear blind spot." The rule states an unconditional check and does not mention this sequencing. The note does not record it either.

- Fix: Add to note: "9.10 places the right rear blind-spot check after looking ahead, left, right and left again, worded 'If you have not seen any smaller vehicles or pedestrians, check your right rear blind spot'; 6.35 states the check unconditionally."

**Triage:** Ignored: as a2 S2-052.

## TURN-RT-06: Wait for pedestrians on a right turn

> WHEN turning right at an intersection AND PEDESTRIANS are in or approaching the DRIVER's path, the DRIVER MUST wait for them to cross.

### S2-028. Penalty is inferred from a generic offence, not stated for this rule

*penalty* · minor · low confidence

The rule gives the penalty "Three demerit points for failing to yield the right-of-way." The cited blocks never attach that penalty to waiting for pedestrians on a right turn. 22.96 says only "Here are the demerit points for driving offences." and 22.116 lists "Failing to yield the right-of-way" under three points. The link is plausible, because 7.20 frames the duty as yielding the right-of-way. Still, it is an inference, and the instructions allow a penalty only "when the handbook states one for this rule". The note mentions the source but does not say the link is inferred.

- Fix: Keep the penalty but change the note to: "Diagram 2-20 shows a vehicle waiting for a crossing pedestrian. 19.3 restates the duty for turns on a green light. The penalty is inferred: 7.20 frames this duty as yielding the right-of-way, and the table of offences (22.116) gives three demerit points for 'Failing to yield the right-of-way'."

**Triage:** Rejected: settled at a3 S3-008.

### S2-029. Diagram caption is relied on but not cited

*citation* · minor · low confidence

7.20 points to the diagram by its caption: "…if they are in or approaching your path (Diagram 2-20)." The note also names "Diagram 2-20". The rule cites the figure 7.19 but not its caption 7.19-c, which holds the words "Diagram 2-20" that tie the text to the image.

- Fix: Add "7.19-c" to evidence: ["7.20", "7.19", "7.19-c", "19.3", "22.96", "22.116"].

**Triage:** Rejected: a diagram named only in the note needs no caption citation (overtaking a0 C2; a2 S2-055 and others).

## TURN-RT-08: Crossing a bike lane to turn right

> WHEN a right turn at a corner or driveway requires entering or crossing a BIKE LANE, the DRIVER MUST take extra care, enter the BIKE LANE only after ensuring it can be done safely, and then make the turn.

### S2-030. 'Take extra care' is advice wording but is given as MUST

*strength* · minor · low confidence

The rule makes "take extra care" part of a MUST action under INSTRUCTION force. The instructions list "be careful" as ADVICE wording (SHOULD), and 6.40: "Take extra care when you do this" is that kind of soft, care-type wording. The plain command 6.40: "Enter the bike lane only after ensuring that you can do so safely, and then make the turn" does support MUST. Combining the two lets the stronger force cover the care clause too. Because "extra care" is vague and is already listed in vague_terms, this does not change much in practice.

- Fix: Either remove "take extra care" from the action, giving: action "enter the BIKE LANE only after ensuring it can be done safely, and then make the turn"; statement "WHEN a right turn at a corner or driveway requires entering or crossing a BIKE LANE, the DRIVER MUST enter the BIKE LANE only after ensuring it can be done safely, and then make the turn." Then write a separate ADVICE rule: "WHEN a right turn at a corner or driveway requires entering or crossing a BIKE LANE, the DRIVER SHOULD take extra care." Or keep the rule as it is and add a note explaining that "Take extra care" is read as part of the plain command.

**Triage:** Rejected: "Take extra care" is a plain command ("take"), not the table's "be careful"; settled at a2 S2-058.

### S2-031. Diagram caption referenced by the text is not cited

*citation* · minor · low confidence

The text names the diagram by its caption (6.40: "(See Diagram 2-12)"), and the rule's note also refers to "Diagram 2-12". The caption block 6.39-c ("Diagram 2-12") is what links the text to the figure, but only the figure 6.39 is cited.

- Fix: Change evidence to ["6.40", "6.39", "6.39-c"].

**Triage:** Rejected: a diagram named only in the note needs no caption citation (overtaking a0 C2; a2 S2-055 and others).

## TURN-RT-09: Right turn on red

> WHEN facing a red light AND having come to a complete stop AND the way is clear, the DRIVER MAY turn right, UNLESS a sign prohibits turning right on a red light.

### S2-032. Conditional permission should use MAY ONLY

*strength* · major · medium confidence

Both cited blocks make the right turn on red conditional on stopping and the way being clear. 19.11: "you may turn right on a red light only after coming to a complete stop and waiting until the way is clear". 9.12: "you may make a right turn facing a red light as long as you first come to a complete stop…". The instructions define MAY ONLY as "allowed when the condition holds, and not otherwise", which is exactly this wording. Plain "MAY" does not tell the driving model that turning on red without a complete stop, or before the way is clear, is not allowed.

- Fix: Set modal to "MAY ONLY". Statement: "WHEN facing a red light AND having come to a complete stop AND the way is clear, the DRIVER MAY ONLY turn right, UNLESS a sign prohibits turning right on a red light." Alternatively, rephrase so the permission is limited to these conditions, and note that 19.11 says "only after".

**Triage:** Rejected: re-raises a2 S2-061. MAY ONLY on a condition containing "facing a red light" forbids turns on green; the stop requirement is now enforced by RT-10 (b0 M1).

### S2-033. Diagram caption referenced in note but not cited

*citation* · minor · low confidence

The note names "Diagram 2-30", which is the caption 9.8-c, but the evidence cites only the figure 9.8 and not its caption.

- Fix: Add "9.8-c" to evidence, or drop the caption name from the note.

**Triage:** Rejected: a diagram named only in the note needs no caption citation (overtaking a0 C2; a2 S2-055 and others).

## TURN-RT-10: Signal and yield on a right turn on red

> WHEN turning right while facing a red light, the DRIVER MUST come to a complete stop first and wait until the way is clear, then signal the turn and yield to PEDESTRIANS and others using the road.

### S2-034. Signal is placed after the stop and wait, an order the handbook does not give

*faithfulness* · major · medium confidence

The action reads "come to a complete stop first and wait until the way is clear, then signal the turn and yield…". The handbook gives no such order. 9.12: "…as long as you first come to a complete stop and wait until the way is clear. Remember to signal your turn and yield to pedestrians and others using the road." The word "first" applies only to the stop, before the turn. "Remember to signal" is a separate reminder with no timing. Saying "then signal" tells the model to signal only after waiting at the stop line, rather than while approaching and stopping. That changes the procedure and is not supported by the cited blocks.

- Fix: Remove the sequencing. action: "come to a complete stop and wait until the way is clear before turning, signal the turn, and yield to PEDESTRIANS and others using the road". Update the statement to match.

**Triage:** Fixed as proposed: drop the "then" ordering. RT-10's action becomes "come to a complete stop first and wait until the way is clear, signal the turn, and yield to PEDESTRIANS and others using the road".

### S2-035. The 'unless a sign prohibits' exception is dropped

*exception* · minor · low confidence

Both cited blocks begin "Unless a sign tells you not to" (9.12, 19.11). The rule's condition, "turning right while facing a red light", covers turning on red in general and has no exception. Because the rule is a MUST about how to make the turn, the omission does not create a wrong obligation. Still, the rule does not stand on its own: it reads as if a right turn on red is always available.

- Fix: Either add unless: "a sign prohibits a right turn on a red light", or write when: "turning right while facing a red light where no sign prohibits it". Add a note that the permission itself is covered by a separate rule.

**Triage:** Ignored: SIGN-03 covers the sign; RT-10 applies only when the turn is made.

### S2-036. Plural 'PEDESTRIANS' does not match the vocabulary term PEDESTRIAN

*vocabulary* · minor · low confidence

The rule writes "PEDESTRIANS" in capitals, but the vocabulary defines only "PEDESTRIAN". The capitalised plural is not exactly the defined term.

- Fix: Write "yield to any PEDESTRIAN and others using the road", or note that a plural form refers to the defined term PEDESTRIAN.

**Triage:** Rejected: plurals are covered by the vocabulary entry (a2 S2-096).

## TURN-RT-14: Right lane blocked: next available lane

> WHEN completing a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons, the DRIVER MUST move directly to the next available lane.

### S2-037. Disjunction inside the condition written as lowercase "or"

*grammar* · minor · low confidence

The condition joins two alternative facts with a lowercase "or": "the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons". The rule grammar has a keyword for this (CONDITION := FACT { ("AND" | "OR") FACT }), and the condition already uses the keyword AND. Mixing in a lowercase "or" makes the logical structure less explicit to a parser. The meaning is not changed.

- Fix: when: "completing a right turn AND (the right-hand lane of the road being entered is blocked by parked vehicles OR the right-hand lane of the road being entered cannot be used for other reasons)"; update statement to match.

**Triage:** Rejected: alternatives joined by a lowercase "or" inside one fact is the accepted form (overtaking a0 G1; a2 S2-019).

### S2-038. Note omits that the source is road-test guidance

*note* · minor · low confidence

The only cited block sits on page "29: The Level Two Road Test", under "Left and right turns > Completing the turn > Lane". It is written as what the examiner expects during the test. The rule presents it as a general driving instruction without saying so. The note mentions only cross-references to other rules, which a checker cannot verify from this rule alone.

- Fix: note: "Stated in the Level Two Road Test section (29.56) as an exception to ending the turn in the corresponding lane; applied here as general driving guidance. Exception case of TURN-RT-07 and TURN-GEN-22."

**Triage:** Rejected: road-test blocks are cited as the source without a note (parking allow list; a2 S2-017 and others).

## TURN-LT-02: Prepare for a left turn

> WHEN preparing to turn left, the DRIVER MUST move into the far left lane in the DRIVER's direction when the way is clear, look ahead, behind, left, right and left again, and check the BLIND SPOTS.

### S2-039. Signalling well before the turn is left out of the preparation steps

*completeness* · minor · low confidence

The rule is titled "Prepare for a left turn" and lists the preparation steps, but it leaves out the first step both cited blocks give. 9.15: "To make a left turn, signal well before the turn and move into the far left lane…". 9.3: "To turn a corner, signal well before the turn." A model reading only this rule would not learn when to signal. Another rule may cover signalling, but nothing in this rule or its note says so.

- Fix: Either add the step, giving action: "signal well before the turn, move into the far left lane in the DRIVER's direction when the way is clear, look ahead, behind, left, right and left again, and check the BLIND SPOTS", and add "well before the turn" to vague_terms with explanation "no distance or time given". Or add a note: "Signalling well before the turn (9.15, 9.3) is a separate rule, TURN-xx-yy."

**Triage:** Rejected: settled at a2 S2-069 (signalling is GEN-02).

### S2-040. Road-test block's "as soon as the way is clear" is weakened to "when" and not noted

*citation* · minor · medium confidence

The rule cites 29.24: "Move into the far left or far right lane as soon as the way is clear." This is road-test guidance and is stricter about timing than 9.15/9.3 ("when the way is clear"). The rule uses only "when the way is clear", and the note is empty. A checker cannot see that the cited sources word the timing differently or that one of them comes from road-test criteria.

- Fix: Add a note: "29.24 (road test) says to move into the lane 'as soon as the way is clear'; 9.15 and 9.3 say 'when the way is clear'." Alternatively, use "as soon as the way is clear" in the action.

**Triage:** Fixed with the note option: "The road test (29.24) says to do this as soon as the way is clear." This matches RT-02's note.

### S2-041. "when the way is clear" sits inside the action, so its scope is unclear

*clarity* · minor · low confidence

In the action "move into the far left lane … when the way is clear, look ahead, behind, left, right and left again, and check the BLIND SPOTS", it is unclear whether "when the way is clear" limits only the lane change or every step. In 9.15 it limits only the lane move, and the visual checks are separate instructions.

- Fix: Reword the action as: "move into the far left lane in the DRIVER's direction once the way is clear, and look ahead, behind, left, right and left again and check the BLIND SPOTS". Or split the lane move and the visual checks into two rules.

**Triage:** Fixed as proposed: "move into the far left lane in the DRIVER's direction once the way is clear, and look ahead, behind, left, right and left again and check the BLIND SPOTS".

## TURN-LT-03: Wait for oncoming traffic and pedestrians

> WHEN turning left at an intersection, the DRIVER MUST wait for approaching traffic to pass or turn and for PEDESTRIANS in or approaching the DRIVER's path to cross.

### S2-042. Diagram 2-20 is cited, but the text attaches it to the right-turn sentence

*citation* · minor · low confidence

The rule cites figure 7.19 (Diagram 2-20). In block 7.20 the handbook points to this diagram only from the right-turn sentence: "If you are turning right, you must wait for pedestrians to cross if they are in or approaching your path (Diagram 2-20)." The left-turn sentence has no diagram reference. The alt text, "a vehicle yielding the right-of-way to approaching vehicle turning right and a pedestrian crossing intersection", may show a left-turning driver yielding. Even so, the rule's note does not explain what the diagram adds to this left-turn rule.

- Fix: Remove "7.19" from evidence. If the image does show a left-turning vehicle yielding to oncoming traffic and a pedestrian, keep the citation and add to the note: "Diagram 2-20 (7.19) shows a vehicle turning left yielding to an oncoming vehicle and a pedestrian; the text references it from the right-turn sentence."

**Triage:** Rejected: settled at a2 S2-072.

### S2-043. 'approaching traffic' does not say it means oncoming traffic

*clarity* · minor · low confidence

In the rule "wait for approaching traffic to pass or turn", the handbook context (7.20) means oncoming traffic, which may go straight through ("pass") or turn. Without that, a model could read "approaching traffic" as traffic from any direction. The vague-term entry for "approaching" says only "no distance given". It does not say that the direction is left open, and it covers two different uses of the word, for traffic and for pedestrians.

- Fix: Reword the action to "wait for approaching (oncoming) traffic to pass or turn and for PEDESTRIANS in or approaching the DRIVER's path to cross", and update the statement to match. Replace the vague-term entry "approaching" with two entries: {"term": "approaching traffic", "explanation": "no distance or time gap given for when oncoming traffic counts as approaching"} and {"term": "approaching the DRIVER's path", "explanation": "no distance given for when a pedestrian counts as approaching"}.

**Triage:** Ignored: "approaching traffic" is the handbook's wording in 7.20, and "pass or turn" already places it in the intersection.

## TURN-LT-08: Wait for the small vehicle to move right

> WHEN the DRIVER has turned left behind a motorcycle, bicycle, limited-speed motorcycle or moped (the smaller vehicle) and is still behind it, the DRIVER MUST NOT pass the smaller vehicle, UNLESS the smaller vehicle has moved right.

### S2-044. Vague condition 'has moved right' not listed in vague_terms

*vague terms* · minor · medium confidence

The exception "the smaller vehicle has moved right" leaves open how far right the smaller vehicle must move, for example to the right part of the lane or out of the lane, before passing is allowed. The handbook gives no distance or position either. 9.18: "Wait for the smaller vehicle to move right before you pass." The wording is kept from the handbook, but under the instructions it should still be flagged as vague. vague_terms is empty.

- Fix: Set vague_terms to [{"term": "has moved right", "explanation": "does not say how far right or to what position the smaller vehicle must move"}].

**Triage:** Ignored: settled at a2 S2-078 (LT-08 keeps the overtaking gold wording).

### S2-045. Passing is defined only by an inline parenthetical, not a vocabulary term

*vocabulary* · minor · low confidence

The rule defines its subject inline as "(the smaller vehicle)" and uses lowercase "pass". The instructions ask for key terms to be defined terms in CAPITALS. Without that, "pass the smaller vehicle" is not tied to a strict definition, for example whether it includes moving past within the same lane. This does not change the rule's meaning as written, but it weakens formality.

- Fix: Use a defined term for passing, for example PASS: "Changing lanes to move past a slower vehicle, then returning to the original lane." Write the action as "PASS the smaller vehicle".

**Triage:** Rejected: the verb "pass" stays lowercase (overtaking allow list: lowercase verb "pass").

## TURN-LT-14: After a left turn onto a multi-lane road

> WHEN having turned left onto a multi-lane road, the DRIVER MUST return to normal traffic speed and move into the curb lane when it is safe to do so.

### S2-046. "curb lane" is a key lane term but is neither defined nor flagged

*vocabulary* · minor · medium confidence

The action tells the driver to "move into the curb lane". This is the target lane of the rule, yet it is lowercase and has no vocabulary entry. The note itself calls it the "right curb lane", which shows the term needs a strict meaning: the lane next to the right-hand curb or edge in the driver's direction of travel. The block 29.56 uses the term without defining it: "…move into the curb lane when it is safe to do so." A driving model would have to guess what it means where there is a parking lane or a bike lane at the curb.

- Fix: Add a vocabulary entry {"term": "CURB LANE", "definition": "The right-most through lane for traffic moving in the driver's direction.", "evidence": []}. Change the action to "return to normal traffic speed and move into the CURB LANE when it is safe to do so" and update the statement to match.

**Triage:** Ignored: "curb lane" is the handbook's everyday lane name, used the same way in LT-10 to LT-13; definitions are not added for every lane name.

### S2-047. Road-test context of the source is not noted

*note* · minor · low confidence

Block 29.56 sits on page 29, "The Level Two Road Test", under "Completing the turn > Lane". It describes what is expected during the road test, not a general traffic law. The rule presents it as an unqualified INSTRUCTION for every DRIVER, and the note does not say where it comes from. A checker should know the rule rests on road-test guidance.

- Fix: Extend the note: "Source is the Level Two Road Test section (29.56), worded as a plain command; it describes expected practice when completing a left turn. Overlaps the move into the right curb lane in TURN-LT-10 and TURN-LT-12."

**Triage:** Rejected: road-test blocks are cited as the source without a note (parking allow list; a2 S2-017 and others).

## TURN-LT-15: Left turn on red, one-way to one-way

> WHEN facing a red light AND turning from a one-way road onto a one-way road AND having come to a complete stop AND the way is clear, the DRIVER MAY turn left.

### S2-048. Possible sign exception from 19.11 is left out

*exception* · major · medium confidence

19.11 opens with "Unless a sign tells you not to, you may turn right on a red light…" and goes on: "You may also turn left on a red light if you are moving from a one-way road onto a one-way road…". The word "also" suggests the left-turn permission is a parallel case of the same permission, so the sign exception likely covers it too. The rule has `unless: ""`. A driving model could therefore turn left on red where a sign forbids it.

- Fix: Set unless to "a sign prohibits the turn" and the statement to: "WHEN facing a red light AND turning from a one-way road onto a one-way road AND having come to a complete stop AND the way is clear, the DRIVER MAY turn left, UNLESS a sign prohibits the turn." Add to the note that 19.11 words the sign exception against the right-turn sentence, and that the rule reads it as also covering the left-turn sentence that follows with "also".

**Triage:** Rejected: re-raises a2 S2-084 (ignored: 19.11 states the sign exception only in the right-turn sentence).

### S2-049. MAY should be MAY ONLY for a conditional permission

*modal* · minor · low confidence

The handbook allows a left turn on red only in the narrow case of one-way onto one-way, after a complete stop. 19.11 says "you must come to a complete stop first", and the parallel right-turn sentence uses "only after". The instructions define MAY ONLY as "allowed when the condition holds, and not otherwise", which fits this rule exactly. Plain MAY does not say that a left turn on red is barred in every other case, such as from a two-way road or without first stopping.

- Fix: Set modal to "MAY ONLY". Statement: "WHEN facing a red light AND turning from a one-way road onto a one-way road AND having come to a complete stop AND the way is clear, the DRIVER MAY ONLY turn left." Alternatively, keep MAY and add a note that any other left turn on red is not permitted.

**Triage:** Rejected: re-raises a2 S2-082; the stop requirement is now in LT-16 (b0 M1).

## TURN-LT-16: Yield on a left turn on red

> WHEN turning left on a red light from a one-way road onto a one-way road, the DRIVER MUST come to a complete stop first and wait until the way is clear, then yield to PEDESTRIANS and traffic.

### S2-050. Action adds a 'then' sequence the handbook does not state

*faithfulness* · minor · medium confidence

The action reads "come to a complete stop first and wait until the way is clear, then yield to PEDESTRIANS and traffic". Neither cited block orders yielding after the wait. 9.38 says "…after coming to a complete stop and making sure the way is clear. Yield to pedestrians and traffic." 19.11 says "…you must come to a complete stop first and wait until the way is clear." The word "then" makes yielding a later step that starts only once the way is already clear, which is circular. The handbook means the driver yields to pedestrians and traffic as part of making the turn.

- Fix: action: "come to a complete stop first, wait until the way is clear, and yield to PEDESTRIANS and traffic"; statement: "WHEN turning left on a red light from a one-way road onto a one-way road, the DRIVER MUST come to a complete stop first, wait until the way is clear, and yield to PEDESTRIANS and traffic."

**Triage:** Fixed as proposed, with S2-034: "come to a complete stop first, wait until the way is clear, and yield to PEDESTRIANS and traffic".

### S2-051. Title names only the yield, not the main stop requirement

*format* · minor · low confidence

The title "Yield on a left turn on red" leaves out the rule's main content, the complete stop and the wait until the way is clear. That content is what 19.11 states with "must".

- Fix: title: "Left turn on red: stop, wait and yield"

**Triage:** Fixed as proposed: title "Left turn on red: stop, wait and yield". RT-10's title becomes "Right turn on red: stop, wait, signal and yield" to match.

## TURN-LT-17: Stay back from a large vehicle turning left

> WHEN a LARGE VEHICLE in front is making a left turn where there are two left-turning lanes, the DRIVER MUST stay well back until the LARGE VEHICLE has cleared the left turn and not drive up into the left one of the two left-turning lanes.

### S2-052. A prohibition is folded into a MUST action

*grammar/modal* · minor · medium confidence

The handbook gives two separate commands in 6.58: "Do not drive up into the left lane when a large vehicle is making a left turn in front of you" (a prohibition) and "Stay well back until the truck has cleared the left turn" (a positive instruction). The rule joins them under a single modal MUST, with the action "stay well back … and not drive up into the left one of the two left-turning lanes". That hides a MUST NOT inside a MUST action, so a checker reading the modal field sees only an obligation. The instructions expect one modal per rule, with the action phrased to fit it.

- Fix: Make the prohibition the rule's modal: modal "MUST NOT", action "drive up into the left one of the two left-turning lanes". Then either move the stay-back step into a second rule (modal "MUST", action "stay well back until the LARGE VEHICLE has cleared the left turn") or phrase it as an exception: unless "the LARGE VEHICLE has cleared the left turn". Keep "well back" in vague_terms in whichever rule uses it.

**Triage:** Rejected: a positive and a negated phrase in one MUST action, positive first, is the accepted form (overtaking a0 M3; a2 S2-065, S2-087).

### S2-053. Expressway off-ramp is given as an example, but the rule treats two left-turning lanes as a required condition

*condition* · minor · low confidence

6.58 says "This situation can occur on expressway off-ramps that have two left turning lanes". This presents the off-ramp only as one place where the hazard arises. The rule makes "where there are two left-turning lanes" a hard condition. That condition is reasonable, because "the left lane" only has meaning when there are two lanes. However, the note mentions the off-ramp without saying it is only an example. The note also does not say that "This situation" refers back to an earlier block that is not cited, so the rule depends on context outside 6.58.

- Fix: Change the note to: "6.58 gives expressway off-ramps with two left-turning lanes as an example of where this happens; 'This situation' refers back to the preceding text on large vehicles' wide turns. Reason given: risk of being squeezed between the truck and the curb."

**Triage:** Fixed as proposed: the note says 6.58 gives expressway off-ramps as an example of where this happens.

## TURN-LTL-02: Entering a two-way left-turn lane

> WHEN intending to turn left using a TWO-WAY LEFT-TURN LANE, the DRIVER MUST signal and move into the TWO-WAY LEFT-TURN LANE shortly before the turn and slow down.

### S2-054. Bare diagram label cited as evidence

*citation* · minor · medium confidence

The rule cites 9.31-c, whose only text is 9.31-c: "Diagram 2-36". This label adds nothing to the rule. The instructions say to cite a caption only "when the caption's words are directly relevant to the rule". The diagram image itself (9.31) is already cited and shows the lane.

- Fix: Remove "9.31-c" from evidence: ["9.32", "9.33", "9.31", "18.37"].

**Triage:** Rejected: settled at a2 S2-090.

### S2-055. Sign figure cited without its explanatory caption, and only to identify the lane

*citation* · minor · low confidence

18.37 is the two-way left-turn lane sign. It helps a driver recognise the lane, but it says nothing about signalling, moving in or slowing down. That makes it support for the vocabulary term TWO-WAY LEFT-TURN LANE, which already cites 18.37-c, rather than for this action. If the sign is kept, its meaning is stated only in the caption 18.37-c: "…means the lane is only for two-way left turns", and that caption is not cited.

- Fix: Either remove "18.37" from evidence, leaving the sign to the vocabulary entry, or cite both "18.37" and "18.37-c". If it is kept, add a note: "The sign in 18.37 identifies the lane."

**Triage:** Ignored: the sign identifies the lane, and the TWO-WAY LEFT-TURN LANE entry carries its caption.

## TURN-LTL-04: Turn from the lane only when sure it is clear

> WHEN waiting to turn from a TWO-WAY LEFT-TURN LANE, the DRIVER MUST NOT make the turn, UNLESS the DRIVER is sure the way is clear.

### S2-056. Action "make the turn" does not say which turn

*clarity* · minor · low confidence

The action "make the turn" refers back to "waiting to turn" without saying what the turn is. The cited blocks are about left turns: 9.32 says the lane "lets left-turning vehicles from both directions wait for a chance to turn", and 9.36 says "vehicles from the opposite direction also use this lane to turn left". The meaning can be inferred from the lane's name, but the rule does not state the manoeuvre it governs, which goes against the instruction that each rule should stand on its own.

- Fix: when: "waiting in a TWO-WAY LEFT-TURN LANE to turn left"; action: "turn left out of the TWO-WAY LEFT-TURN LANE"; statement: "WHEN waiting in a TWO-WAY LEFT-TURN LANE to turn left, the DRIVER MUST NOT turn left out of the TWO-WAY LEFT-TURN LANE, UNLESS the DRIVER is sure the way is clear."

**Triage:** Fixed as proposed: when "waiting in a TWO-WAY LEFT-TURN LANE to turn left", action "turn left out of the TWO-WAY LEFT-TURN LANE".

## TURN-LTL-06: Two-way left-turn lane sign

> WHEN a lane is marked as a TWO-WAY LEFT-TURN LANE by its sign above the road or on the ground, the DRIVER MUST NOT use that lane for anything other than left turns.

### S2-057. "on the ground" can be misread as a pavement marking

*clarity* · minor · low confidence

The rule says the lane is "marked as a TWO-WAY LEFT-TURN LANE by its sign above the road or on the ground". The caption 18.37-c says "This sign, above the road or on the ground, means the lane is only for two-way left turns." There, "on the ground" most likely means a ground-mounted sign at the roadside. The rule's wording "marked … on the ground" lets a model read it as a symbol painted on the pavement. The cited blocks do not support that reading, and it is a different visual cue for the model to recognise.

- Fix: when: "a TWO-WAY LEFT-TURN LANE sign (two opposing curved left arrows) is mounted above the lane or on a post beside the road"; statement: "WHEN a TWO-WAY LEFT-TURN LANE sign (two opposing curved left arrows) is mounted above the lane or on a post beside the road, the DRIVER MUST NOT use that lane for anything other than left turns." Add to note: "Caption says 'above the road or on the ground', read here as a ground-mounted sign."

**Triage:** Ignored: "above the road or on the ground" is the caption's own wording.

## TURN-SIG-01: Turning on a green light

> WHEN facing a green light AND having yielded to vehicles and PEDESTRIANS already in the intersection, the DRIVER MAY turn left or turn right.

### S2-058. PEDESTRIAN definition goes beyond its cited evidence

*vocabulary* · minor · low confidence

The rule writes "PEDESTRIANS" in capitals, so it relies on the vocabulary entry. That entry defines the term as "A person on foot crossing or using the road or sidewalk, including people using motorized wheelchairs or medical scooters". Its only evidence, 6.17, supports just the inclusion: 6.17: "People operating motorized wheelchair and medical scooters are pedestrians too." The core part, "on foot crossing or using the road or sidewalk", is not supported by the block shown. This does not change what this rule tells a driver to do.

- Fix: Cite a handbook block that defines pedestrian, if one exists. Otherwise, mark the core definition as self-defined, for example by adding a note that only the wheelchair/scooter inclusion comes from 6.17.

**Triage:** Ignored: the definition's core is self-made, and only the wheelchair and scooter inclusion comes from 6.17; this is minor and unchanged since a0.

## TURN-SIG-02: Yield to pedestrians on a green light

> WHEN turning left or right on a green light, the DRIVER MUST yield the RIGHT-OF-WAY to PEDESTRIANS crossing the intersection.

### S2-059. Penalty taken from a generic offence entry, not stated for this rule

*penalty* · minor · medium confidence

The rule's penalty is "Three demerit points for failing to yield the right-of-way." The handbook does not state this penalty in the green-light passage. 19.3 ("When turning left or right you must yield the right-of-way to pedestrians crossing the intersection") gives no penalty. The penalty comes from a general table entry, 22.116: "Failing to yield the right-of-way". Applying that entry to this rule is the extractor's inference, but the instructions allow `penalty` "only when the handbook states one for this rule". The table may also have a more specific pedestrian offence that is not among the blocks shown. The note does flag the source, so the risk is limited.

- Fix: Either set penalty to "" and drop 22.96 and 22.116 from evidence, or keep the penalty and reword the note: "Penalty inferred: the table of offences (22.116) lists 'Failing to yield the right-of-way' at three points; the green-light passage itself states no penalty."

**Triage:** Rejected: settled at b0 m2.

## TURN-SIG-03: Advance green light

> WHEN facing an ADVANCE GREEN LIGHT, the DRIVER MAY turn left, go straight ahead or turn right from the proper lane.

### S2-060. Introductory sentence 19.14 cited as evidence

*citation* · minor · low confidence

19.14 reads: "Flashing green lights and green arrows direct drivers who are turning." It is a general introduction to the section. It states neither the permission nor the movements allowed. The rule is fully supported by 19.17, "When you face a flashing green light or a left-pointing green arrow and a green light, you may turn left, go straight ahead or turn right from the proper lane", together with the two signal images 19.15 and 19.19. The instructions say to cite only the materials directly relevant to the rule.

- Fix: Remove "19.14" from evidence, leaving ["19.17", "19.15", "19.19"].

**Triage:** Rejected: settled at a2 S2-098.

## TURN-SIG-07: Left turn on the green after the arrow

> WHEN the light is green after the left-turn arrow phase AND the way is clear of traffic and PEDESTRIANS, the DRIVER MAY turn left.

### S2-061. "But only when" is weakened from MAY ONLY to MAY

*strength* · major · high confidence

The handbook states the permission as conditional and exclusive. 19.25 says: "You can still turn left when the light is green, but only when the way is clear of traffic and pedestrians." The instructions define MAY ONLY as "allowed when the condition holds, and not otherwise", which is exactly this wording. The rule uses "MAY", which grants the turn when the way is clear but says nothing against turning when it is not. The note even says the turn is allowed "only when the way is clear", yet the modal drops that restriction. A driving model reading only the statement would not learn that turning on the green into oncoming traffic or pedestrians is excluded.

- Fix: Set modal to "MAY ONLY" and statement to: "WHEN the light is green after the left-turn arrow phase AND the way is clear of traffic and PEDESTRIANS, the DRIVER MAY ONLY turn left." Alternatively, keep the green-light situation in `when` and the clear-way condition in `action`: "WHEN the light is green after the left-turn arrow phase, the DRIVER MAY ONLY turn left when the way is clear of traffic and PEDESTRIANS."

**Triage:** Rejected: re-raises a2 S2-103. As MAY ONLY, SIG-07 would forbid left turns on the arrow; "only when the way is clear" is enforced by LT-03 and SIG-02, which its notes name.

## TURN-SIG-08: Complete the turn if the light turns red

> WHEN the light turns red while the DRIVER is in the intersection making a left turn, the DRIVER MUST complete the turn when it is safe.

### S2-062. Rule is generalised beyond the context the block states

*scope* · minor · low confidence

19.25 sits under the heading "Simultaneous left turn". It reads: "You can still turn left when the light is green, but only when the way is clear… If the light turns red when you are in the intersection, complete your turn when it is safe." So the instruction is given for a driver who entered on the green after the left-turn arrow phase. The rule's condition "the light turns red while the DRIVER is in the intersection making a left turn" covers every left turn at any traffic light. The note admits this ("applied to any signalled left turn"), but the block shown does not support that wider scope. The condition also says only "the light", without naming the traffic signal that controls the DRIVER's direction.

- Fix: Either narrow the condition to the stated context: when: "the DRIVER has entered an intersection controlled by traffic lights to turn left on a green light AND the light turns red while the DRIVER is still in the intersection"; statement: "WHEN the DRIVER has entered an intersection controlled by traffic lights to turn left on a green light AND the light turns red while the DRIVER is still in the intersection, the DRIVER MUST complete the turn when it is safe." Or keep the wider scope and change the note to: "Stated in the section on simultaneous left turns, for a left turn made on the green after the arrow; the generalisation to every signalled left turn is an inference."

**Triage:** Rejected: settled at a2 S2-105 (the note says how the rule is applied).

## TURN-SIGN-02: No left turn during posted times

> WHEN a no-left-turn sign shows times or days AND the current time and day are within those shown, the DRIVER MUST NOT turn left.

### S2-063. Rule does not say where the prohibition applies

*completeness* · minor · medium confidence

The condition "a no-left-turn sign shows times or days AND the current time and day are within those shown" does not tie the ban to the place where the sign is posted. Read alone, it could be taken to ban left turns anywhere while such a sign is visible. The sign in 18.22 is the usual sign posted at an intersection or driveway, and 18.22-c says "Do not turn left during the times shown."

- Fix: when: "a no-left-turn sign showing times or days is posted at the intersection or entrance where the DRIVER intends to turn AND the current time and day are within those shown"; update the statement to match.

**Triage:** Ignored: as a2 S2-111 (every sign rule applies where the sign is posted).

### S2-064. Condition wording "times or days" is looser than the sign

*clarity* · minor · low confidence

The caption says "during the times shown". The sign image in 18.22 shows both times and days ("7 AM - 9 AM, 4 PM - 6 PM, MON-FRI"). Writing "times or days" together with "the current time and day are within those shown" is muddled when a sign shows only one of the two.

- Fix: when: "a no-left-turn sign shows the times (and, where given, the days) when it applies AND the current time is within the times shown (on a day shown, where days are given)".

**Triage:** Rejected: settled at a2 S2-112.

## TURN-SIGN-04: Lane-use direction signs

> WHEN lane-use arrow signs are shown above the road or on the pavement before an intersection OR a white arrow is painted on the DRIVER's lane, the DRIVER MUST travel in the direction shown for the DRIVER's lane.

### S2-065. Road-test diagram 29.18 cited without supporting text

*citation* · minor · low confidence

The rule cites 29.18, a bare figure ("Diagram 6-1-1", alt "an intersection with white directional arrows") from page 29, "The Level Two Road Test", section "Left and right turns". The block shown has no text saying drivers must follow lane arrows. In its own section it most likely illustrates how a road-test candidate picks a lane for a turn. The requirement itself is fully supported by 18.34/18.34-c and 21.14/21.15. Citing a road-test illustration alone adds no support and blurs the source of the rule.

- Fix: Remove "29.18" from evidence, giving ["18.34", "18.34-c", "21.14", "21.15"]. If it is kept, add to the note what the diagram shows and why it supports the rule.

**Triage:** Rejected: settled at a2 S2-118.

## TURN-RBT-01: Left turn at a roundabout: do not enter from the right lane

> WHEN approaching a multi-lane roundabout intending to turn left, the DRIVER MUST NOT enter the roundabout from the right lane.

### S2-066. "multi-lane" qualifier not stated in the cited text

*faithfulness* · minor · low confidence

The rule's condition reads "approaching a multi-lane roundabout intending to turn left". The cited text is unqualified: 9.43: "Do not enter a roundabout from the right lane if you want to turn left." A roundabout with a right lane does have more than one lane, so the meaning barely changes. Still, "multi-lane" is the extractor's wording, not the handbook's, and it is left undefined.

- Fix: when: "approaching a roundabout intending to turn left"; statement: "WHEN approaching a roundabout intending to turn left, the DRIVER MUST NOT enter the roundabout from the right lane."

**Triage:** Fixed with a note, for consistency with RBT-02: "The handbook does not say 'multi-lane'; it is inferred from 9.43's left and right lanes."

### S2-067. Diagram caption not cited although the note refers to it

*citation* · minor · low confidence

The note cites "(Diagram 2-38)", which is the caption 9.42-c of the cited figure 9.42. The evidence lists the figure but not its caption. The figure's img alt and src also point to diagram 2-37, so which diagram it is remains unclear.

- Fix: Add "9.42-c" to the evidence. Add to the note: "Figure 9.42 is captioned Diagram 2-38 but its image file is named diagram2-37; it shows a left-turn path through the roundabout from the left lane."

**Triage:** Rejected: a diagram named only in the note needs no caption citation (overtaking a0 C2; a2 S2-055 and others).

## TURN-RBT-02: Right turn at a roundabout from the right lane

> WHEN approaching a multi-lane roundabout intending to turn right, the DRIVER MUST use the right lane.

### S2-068. Cited figure 9.42 appears to show a left turn, not the right-lane right turn

*citation* · minor · low confidence

The rule cites figure 9.42 as support for using the right lane to turn right. The figure's alt text reads "a left turn from a two-way road to a two-way road", and its image file is diagram2-37.jpg. Its caption, however, is "Diagram 2-38". From what is shown, the image does not clearly depict a right turn from the right lane of a roundabout. Block 9.43 alone fully states the rule: "Use the right lane to turn right or to go straight."

- Fix: Keep 9.42 only if the image actually shows lane use at the roundabout, including the right-lane path. Otherwise reduce evidence to ["9.43"]. If 9.42 is kept, add to note: "Figure 9.42 (Diagram 2-38) shows the lane paths through a two-lane roundabout."

**Triage:** Ignored: the figure shows the lane paths through the roundabout (viewed at a0).

### S2-069. 'Turn right' at a roundabout is not defined

*clarity* · minor · low confidence

At a roundabout, "turn right" means leaving at the exit to the right of the approach (normally the first exit). The rule's "intending to turn right" leaves a driving model to infer which exit that is. The handbook's wording is kept, but the meaning is not spelled out. The rule also uses "roundabout" as a key situation term without defining it.

- Fix: Add to note: "At a roundabout, turning right means taking the exit to the right of the approach." Alternatively, define a vocabulary term ROUNDABOUT and use it in the rule: "WHEN approaching a multi-lane ROUNDABOUT intending to turn right, the DRIVER MUST use the right lane."

**Triage:** Ignored: "turn right" is the handbook's wording for the exit choice in 9.43.

## TURN-RBT-03: Roundabout exit: signal and watch for pedestrians

> WHEN in a roundabout AND the DRIVER has passed the exit before the one the DRIVER wants, the DRIVER MUST use the right-turn signal, and watch for PEDESTRIANS when exiting.

### S2-070. Watching for pedestrians is wrongly tied to the signalling condition

*rule splitting* · minor · medium confidence

The rule joins two instructions under one condition: "use the right-turn signal, and watch for PEDESTRIANS when exiting". The condition comes from 9.57: "Once you have passed the exit before the one you want, use your right-turn signal." The pedestrian duty comes only from 9.54: "Be sure to signal your exit and watch for pedestrians", which applies to every exit. With the condition "the DRIVER has passed the exit before the one the DRIVER wants", the pedestrian duty does not clearly apply when leaving by the first exit, where there is no earlier exit to pass. The two duties also have different timing: signalling starts after the earlier exit, while watching for pedestrians happens while exiting.

- Fix: Split into two rules. (1) when: "in a roundabout AND the DRIVER has passed the exit before the one the DRIVER wants"; action: "use the right-turn signal"; evidence ["9.57", "9.54"]. (2) when: "exiting a roundabout"; action: "watch for PEDESTRIANS"; evidence ["9.54"]; statement: "WHEN exiting a roundabout, the DRIVER MUST watch for PEDESTRIANS."

**Triage:** Rejected: settled at a2 S2-123 (no split).

### S2-071. Exit signalling is left unclear for first-exit departures

*completeness* · minor · low confidence

9.54 says, without any condition, "Be sure to signal your exit". The rule makes signalling depend on having "passed the exit before the one the DRIVER wants". A driver leaving by the first exit never meets that condition, so the rule does not tell it to signal, although 9.54 does. The note does not mention this gap.

- Fix: Add to the note: "9.54 requires signalling every exit; when the desired exit is the first one, no earlier exit is passed, so the signal is given as soon as the driver is in the roundabout and approaching that exit." Alternatively, write the condition as "in a roundabout AND approaching the desired exit (having passed the exit before it, if any)".

**Triage:** Fixed with the note option: "9.54 asks for a signal at every exit; when the wanted exit is the first, no earlier exit is passed."

## TURN-RBT-04: Roundabout exit: keep the lane

> WHEN exiting a multi-lane roundabout, the DRIVER MUST stay to the left if the DRIVER entered from the left lane, or stay to the right if the DRIVER entered from the right lane, and watch for vehicles on the right that continue to circulate when exiting from the left lane.

### S2-072. Two rules with different conditions are merged, and their conditions sit inside the action

*rule structure* · minor · medium confidence

The rule joins two handbook items into one entry. 9.55 says "Maintain your lane: Stay to the left if you entered from the left lane, or stay to the right if you entered from the right lane." 9.58 says "Left lane exit: If exiting from the left lane, watch out for vehicles on the right that continue to circulate around the roundabout." The conditions ("if the DRIVER entered from the left lane", "if the DRIVER entered from the right lane", "when exiting from the left lane") are written inside the action instead of in WHEN, which the grammar requires (RULE := WHEN CONDITION, ACTOR MODAL ACTION). As written, the action is a run-on that a model must parse to see which part applies when. 9.58 is a separate rule for a narrower situation (left-lane exit only). The instructions say to keep apart rules that apply to different situations.

- Fix: Split the entry into separate rules.

(1) TURN-RBT-04 "Roundabout exit: keep the left lane": when "exiting a multi-lane roundabout AND the DRIVER entered the roundabout from the left lane", action "stay in the left lane", statement "WHEN exiting a multi-lane roundabout AND the DRIVER entered the roundabout from the left lane, the DRIVER MUST stay in the left lane.", evidence ["9.55"].

(2) TURN-RBT-05 "Roundabout exit: keep the right lane": when "exiting a multi-lane roundabout AND the DRIVER entered the roundabout from the right lane", action "stay in the right lane", statement "WHEN exiting a multi-lane roundabout AND the DRIVER entered the roundabout from the right lane, the DRIVER MUST stay in the right lane.", evidence ["9.55"].

(3) TURN-RBT-06 "Left-lane exit: watch circulating traffic": when "exiting a multi-lane roundabout from the left lane", action "watch for vehicles on the right that continue to circulate around the roundabout", statement "WHEN exiting a multi-lane roundabout from the left lane, the DRIVER MUST watch for vehicles on the right that continue to circulate around the roundabout.", evidence ["9.58"].

Renumber the later rules in the group. Alternatively, rules (1) and (2) may stay as one rule, but rule (3) should be separate.

**Triage:** Rejected: settled at a2 S2-124 and a3 S3-006 (no split).

## TURN-USER-01: Watch for pedestrians when turning

> WHEN turning at an intersection across a CROSSWALK, signalled or not, the DRIVER MUST watch for PEDESTRIANS crossing.

### S2-073. "signalled or not" is a loose fragment rather than a condition

*grammar* · minor · medium confidence

The condition is "turning at an intersection across a CROSSWALK, signalled or not". The trailing "signalled or not" is not a FACT in the grammar. It is also ambiguous: it could mean that the turn is signalled (turn indicator) or that the crosswalk has pedestrian signals. The source, 6.22: "Safer, signaled crosswalks aren't immune to vehicle-pedestrian collisions", only says the rule also holds at signalized crosswalks. The rule already applies to every CROSSWALK without this qualifier.

- Fix: when: "turning at an intersection across a CROSSWALK, including a CROSSWALK with pedestrian signals"; or drop the qualifier and write when: "turning at an intersection across a CROSSWALK". Update the statement to match, and move the clarification to the note: "6.22 stresses that signalized crosswalks are not immune."

**Triage:** Fixed as proposed: when "turning at an intersection across a CROSSWALK"; the note adds that 6.22 includes signalled crosswalks.

## TURN-UT-02: Check for a no-U-turn sign

> WHEN about to make a U-TURN, the DRIVER MUST check that there is no sign prohibiting it.

### S2-074. Note cites a sample test answer that is not among the rule's citations

*citation* · minor · medium confidence

The note says "The sample test answer gives traffic regulations as the first consideration for a U-turn." The only cited block, 9.80, says only: "Before you make a U-turn, check to make sure there is no sign saying not to." It does not mention a sample test answer or traffic regulations as a first consideration. The note therefore relies on material that is not supported by the rule's evidence, and a checker cannot verify it from the cited blocks.

- Fix: Either add the block id of the sample test answer to `evidence` and keep the note, or remove that sentence and set `note` to "".

**Triage:** Rejected: settled at a0 C3 and a2 S2-129.

## TURN-UT-04: Visibility needed for a U-turn

> WHEN intending to make a U-TURN, the DRIVER MUST NOT make the U-TURN, UNLESS the DRIVER can see at least 150 metres in both directions.

### S2-075. Force taken from a different sentence than the one the rule states

*strength* · minor · low confidence

The rule's content is the 150-metre condition. That comes only from 9.81: "Never make a U-turn unless you can see at least 150 metres in both directions." "Never" is a plain command, which the instructions class as INSTRUCTION. The force REQUIREMENT is justified only by the separate sentence 9.81: "…you must be able to see well in both directions." That sentence states no distance, and the rule does not reproduce it. The instructions do allow recording the stronger wording when two passages word the same rule differently. But the note does not make clear whether the extractor treats the two sentences as the same rule, and it describes the 150 m threshold as coming from a different sentence than the force. The modal (MUST NOT) is the same under either force, so the driving behaviour is unchanged.

- Fix: Either set force to "INSTRUCTION" and change the note to: "From 9.81 'Never make a U-turn unless you can see at least 150 metres in both directions.' The same block also says the driver 'must be able to see well in both directions', which is not quantified." Or keep REQUIREMENT and change the note to: "9.81 words this rule twice: 'you must be able to see well in both directions' (REQUIREMENT) and 'Never make a U-turn unless you can see at least 150 metres in both directions' (INSTRUCTION). The stronger wording is recorded."

**Triage:** Rejected: settled at a2 S2-132.

## TURN-UT-05: Illegal U-turn locations

> WHEN on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the view, the DRIVER MUST NOT make a U-TURN.

### S2-076. Whose view is blocked is left unstated

*clarity* · minor · low confidence

The handbook says 9.81: "…near a bridge or tunnel that blocks your view." Here "your" is the driver's. The rule says "that blocks the view", which could be read as any view, or the view of other road users. The rule's meaning is still mostly clear, but restoring the possessor removes the ambiguity.

- Fix: Change `when` to "on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view" and update `statement` to match.

**Triage:** Fixed as proposed: "…that blocks the DRIVER's view". Apply the same to UT-08, which uses the same wording from 9.84.

## TURN-UT-06: U-turn: pull over first

> WHEN starting a U-TURN, the DRIVER MUST signal for a right turn, check the mirror and over the shoulder, pull over to the right side of the road and stop.

### S2-077. One U-turn procedure is split across two rules

*rule splitting* · minor · medium confidence

Block 9.82 gives one continuous procedure: "To make a U-turn, signal for a right turn, check your mirror and over your shoulder and pull over to the right side of the road. Stop. Signal a left turn and when traffic is clear in both directions, move forward and turn quickly and sharply into the opposite lane. Check for traffic as you turn." This rule keeps only the first half and points to TURN-UT-07 for the rest ("The rest of the U-turn procedure is TURN-UT-07"). The instructions say "do not split one rule into pieces". Read alone, this rule ends at "stop", so a model could treat pulling over and stopping as the whole U-turn requirement and not know how to finish the turn.

- Fix: Merge with TURN-UT-07 into one rule: when "making a U-TURN", action "signal for a right turn, check the mirror and over the shoulder, pull over to the right side of the road and stop; then signal a left turn and, when traffic is clear in both directions, move forward and turn quickly and sharply into the opposite lane, checking for traffic while turning". Add vague_terms for "traffic is clear" (no gap given) and "quickly and sharply" (no speed or radius given). If the split is kept, change the note to say that this is only the first step of one handbook procedure.

**Triage:** Rejected: settled at a2 S2-133 (note link, no merge, so ids stay stable).

## TURN-UT-07: U-turn: turning into the opposite lane

> WHEN stopped at the right side of the road to make a U-TURN, the DRIVER MUST signal a left turn and, when traffic is clear in both directions, move forward and turn quickly and sharply into the opposite lane, checking for traffic while turning.

### S2-078. The 'traffic is clear' condition sits inside the action instead of the WHEN clause

*grammar* · minor · medium confidence

The action field contains a condition of its own: "signal a left turn and, when traffic is clear in both directions, move forward and turn…". The grammar puts situations in CONDITION, so a nested "when" inside ACTION makes the rule harder to parse and check. The source block gives the steps in order: 9.82: "Stop. Signal a left turn and when traffic is clear in both directions, move forward and turn quickly and sharply into the opposite lane." Two steps with different triggers are fused into one action: signalling applies as soon as the driver has stopped, while moving and turning apply only once traffic is clear.

- Fix: Either split it into two rules or restructure it. Split: (a) "WHEN stopped at the right side of the road to make a U-TURN, the DRIVER MUST signal a left turn." (b) "WHEN stopped at the right side of the road to make a U-TURN AND signalling a left turn AND traffic is clear in both directions, the DRIVER MUST move forward and turn quickly and sharply into the opposite lane, checking for traffic while turning." If the rule is kept as one, add a note saying that the turn itself is gated on traffic being clear in both directions.

**Triage:** Rejected: no split (reviewer prefers fewer rules); the steps follow 9.82's order.

## TURN-UT-10: Three-point turn procedure

> WHEN making a THREE-POINT TURN, the DRIVER MUST signal left and, when the way is clear in both directions, move forward slowly and smoothly turning the wheel sharply left to the far side of the road and stop; shift into reverse, signal right, check the way is still clear and back up slowly turning the wheel sharply right to the other side and stop; then shift to forward gear, check traffic and drive forward when the way is clear.

### S2-079. Starting position from the far right side is omitted

*completeness* · minor · medium confidence

The handbook says where the manoeuvre begins: 9.84: "As shown in Diagram 2-44, a three-point turn starts from the far right side of the road." The rule's step-by-step procedure starts with "signal left" and never says to begin at the far right side. Without it, the later steps ("to the far side of the road", "to the other side") have no defined starting point. Block 9.84 is not cited.

- Fix: Begin the action with "start from the far right side of the road, signal left and, when the way is clear in both directions, move forward…", and add "9.84" to evidence. Alternatively, state in the note that the starting position is covered by another rule.

**Triage:** Ignored: as a2 S2-139 (the starting position is UT-09).

### S2-080. Diagram caption referenced in note but not cited

*citation* · minor · low confidence

The note relies on the caption: "Diagram 2-44 shows the three numbered movements." The caption block 9.86-c ("Diagram 2-44") is not in evidence; only the figure 9.86 is cited.

- Fix: Add "9.86-c" to evidence, or drop the caption name from the note and say "The figure 9.86 shows the three numbered movements."

**Triage:** Rejected: a diagram named only in the note needs no caption citation (overtaking a0 C2; a2 S2-055 and others).

### S2-081. "sharply" not listed as a vague term

*vague terms* · minor · low confidence

The action says "turning the wheel sharply left" and "turning the wheel sharply right". The handbook gives no steering amount (9.85: "turning the steering wheel sharply left"), yet "sharply" is not in vague_terms, while "slowly" and "smoothly" are.

- Fix: Add {"term": "sharply", "explanation": "no steering angle given"} to vague_terms.

**Triage:** Fixed as proposed: add the vague term "sharply".

## TURN-UT-12: Three-point turn: traffic checks

> WHEN making a THREE-POINT TURN, the DRIVER MUST check the mirrors and BLIND SPOT just before starting, wait until the way is clear or traffic has stopped to let the DRIVER turn, and check traffic in both directions each time the vehicle stops.

### S2-082. Parallel traffic-check instructions in the three-point-turn procedure are not cited

*citation* · minor · medium confidence

The rule cites only the road-test block 29.276. The three-point-turn procedure on page 9, already cited as evidence for the THREE-POINT TURN vocabulary entry, gives the same traffic checks. 9.85: "When the way is clear in both directions, move forward… After checking that the way is still clear… Stop. Shift to forward gear and check traffic. When the way is clear, drive forward." This passage directly supports the rule's "wait until the way is clear" and its checks at each stop, so the rule's evidence is incomplete.

- Fix: Change evidence to ["29.276", "9.85"]. Set note to: "Traffic checks during a three-point turn are stated in the road-test section (29.276) and in the procedure on page 9 (9.85); both are plain commands."

**Triage:** Fixed as proposed: add `9.85` to the evidence, with the note.

## TURN-TOW-02: Left turn when towing a trailer

> WHEN making a left turn at an intersection, the DRIVER towing a trailer MUST check traffic, signal, proceed slowly and swing wide by driving well into the intersection before turning.

### S2-083. Trailer context and intersection condition come only from page context, with no note

*note* · minor · low confidence

Block 27.41 reads: "When making a left turn, check traffic. Signal. Proceed slowly. When you make your turn, swing wide by driving well into the intersection before turning." It never mentions a trailer. The actor "DRIVER towing a trailer" rests only on the page title ("27: Towing"). The condition "at an intersection" is inferred from the phrase "driving well into the intersection". The rule's note is empty, so a checker is not told that both parts were inferred.

- Fix: Set note to: "The block is on the Towing page under 'Curves and turns', so it applies to drivers towing a trailer. 'At an intersection' is inferred from 'driving well into the intersection'."

## No findings (16 rules)

TURN-GEN-01, TURN-GEN-18, TURN-GEN-21, TURN-RT-01, TURN-RT-05, TURN-RT-07, TURN-LT-04, TURN-LT-06, TURN-LT-07, TURN-LTL-03, TURN-SIG-05, TURN-SIG-06, TURN-SIG-11, TURN-SIG-12, TURN-UT-01, TURN-UT-03

**Triage:** Fixed as proposed: TOW-02's note says the block is on the Towing page under "Curves and turns", and "at an intersection" comes from "driving well into the intersection". TOW-01 gets the matching note about the Towing page.

