# Atomic check (stage 2): gold_set\ca\turning\a1_format.json

Judge: openrouter/claude-opus-5.5 · run folder: `runs\20261202-211240-check-atomic-turning-a2` (requests, responses, findings.jsonl, triage.csv) · 85 rules checked, 0 failed calls · $1.9704

**110 findings** (13 major, 97 minor) in 61 rules.

**Triage:** every finding was triaged by the reviewer, who accepted each proposed triage. Fixes were applied to `a2_atomic.json`, which started as an exact copy of `a1_format.json`. Every statement was rebuilt from its fields.
- No rules were added, removed or renumbered; there are still 85 rules and 19 vocabulary terms.
- S2-035 was applied to every specific lane rule: RT-08, LT-09, LT-10, LT-12 and LT-13 now have the sign and arrow UNLESS.
- The stage-1 format check (`check_format.py a2_atomic.json --handbook ca`) passes with no errors.

## TURN-SIG-01: Always signal a turn

> WHEN preparing to turn, the DRIVER MUST signal the turn, even when no other vehicles are seen nearby.

### S2-001. "nearby" narrows the handbook's "around you" and is not listed as vague

*wording* · minor · medium confidence

The action says "even when no other vehicles are seen nearby". The cited block says 9.38: "Even when you do not see other vehicles around you." "Nearby" brings in an unstated notion of proximity. A model could read it as permission to skip the signal when vehicles are visible but not "nearby". The phrase is also not listed in vague_terms.

- Fix: action: "signal the turn, even when no other vehicles are seen around the DRIVER"; statement: "WHEN preparing to turn, the DRIVER MUST signal the turn, even when no other vehicles are seen around the DRIVER."
- **Triage: fixed as proposed.** "around the DRIVER" is 9.38's wording (`error_set.md`, "Part of a handbook sentence or qualifier left out").

### S2-002. Note does not say the stronger wording was chosen over the 'should' passage

*note* · minor · medium confidence

The 'even when' clause comes from a list introduced by 9.33: "You should signal:", which is ADVICE wording. It is merged into a MUST rule on the strength of 9.28: "Always signal…". The instructions require saying in `note` when two passages word a rule differently and the stronger wording is recorded. The note mentions 'should' but does not state that INSTRUCTION/MUST was chosen as the stronger of the two.

- Fix: note: "9.28 is a plain command ('Always signal when you turn…'); 9.33/9.38 word the 'even when no other vehicles are seen' case as advice ('You should signal… Even when you do not see other vehicles around you'). The stronger wording, INSTRUCTION/MUST, is recorded."
- **Triage: fixed as proposed** (MTO turning `error_set.md`, "The stronger of two wordings recorded without saying so").

## TURN-SIG-02: Signal 100 feet before turning

> WHEN preparing to turn, the DRIVER MUST start signaling about 100 feet before the turn.

### S2-003. "about 100 feet" drops the "at least" minimum the rule also cites

*faithfulness* · minor · medium confidence

The action says "start signaling about 100 feet before the turn", which allows signaling somewhat less than 100 feet before the turn. Two of the cited blocks set a minimum instead: 9.33/9.34 say "You should signal: … At least 100 feet before you turn." The left-turn block 10.115 says "Start signaling 100 feet before the turn", with no "about". Only 10.93 (right turns) says "about 100 feet". By choosing the loosest wording for every turn, the rule lets a driver signal under 100 feet, which the 9.34 advice rules out. The note mentions the different wordings but does not resolve them. The distance follows the weakest source while the force follows the strongest.

- Fix: Either keep the right-turn command apart from the general advice, or write the distance as a minimum. For example, action: "start signaling at least 100 feet before the turn", with a note: "10.93 says 'about 100 feet' for right turns; 10.115 says '100 feet' for left turns, both as commands; 9.34 advises 'at least 100 feet' ('should'). The command force is recorded, with the 9.34 minimum." Alternatively, split into a right-turn rule citing 10.88 and 10.93, a left-turn rule citing 10.111 and 10.115, and a general SHOULD rule citing 9.33 and 9.34.
- **Triage: rejected.** It re-raises a0 M5, which recorded the commands' "about 100 feet" and moved 9.34's "at least" to the note; no new evidence.

### S2-004. Approximate distance "about 100 feet" not listed as vague

*vague terms* · minor · medium confidence

The statement contains "about 100 feet". The word "about" leaves open how far from 100 feet the driver may start signaling, yet `vague_terms` is empty. The 100 feet figure itself is precise, but its qualifier is not.

- Fix: If the rule keeps "about", add to vague_terms: {"term": "about 100 feet", "explanation": "tolerance around 100 feet not given"}.
- **Triage: fixed.** Add the vague term "about 100 feet" ("tolerance around 100 feet not given"). The 100 feet itself is a number and not vague.

## TURN-RT-01: Position at right edge

> WHEN preparing to make a right turn, the DRIVER MUST drive close to the right edge of the road, UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION from a one-way street.

### S2-005. T-intersection exception omits 'onto a two-way street'

*completeness* · minor · medium confidence

The exception reads "the DRIVER is in the center lane at a T INTERSECTION from a one-way street". The source limits the situation further: 10.154: "Turn at a “T” intersection from a one-way street onto a two-way street… You may turn either right or left from the center lane." Without the 'onto a two-way street' part, the exception is broader than the handbook states.

- Fix: Change the second exception to: "the DRIVER is in the center lane of a one-way street at a T INTERSECTION where it meets a two-way street". Update the statement to match.
- **Triage: fixed as proposed.** The exception becomes "…the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street" (10.154).

### S2-006. 10.145 states a separate begin-and-end-lane rule

*citation* · minor · low confidence

10.145 says "Begin and end the turn in the lane closest to the right edge of the road. Do not swing wide into another lane of traffic." This is about which lane to turn from and into, and about not swinging wide. The rule does not include these points, but cites the block as support for "drive close to the right edge of the road" (10.89). Citing it blurs what this rule actually covers.

- Fix: Remove 10.145 from evidence and leave it to its own rule. If it is kept, add a note: "10.145 restates the positioning as beginning and ending the turn in the lane closest to the right edge."
- **Triage: rejected.** 10.145 restates the right-edge positioning in the turn examples; a block that fits the rule may stay cited (MTO turning allow list).

## TURN-RT-03: Watch users beside you when turning right

> WHEN making a right turn, the DRIVER MUST watch for PEDESTRIANS crossing the street and for BICYCLISTS and motorcyclists between the vehicle and the curb or riding next to the vehicle.

### S2-007. Pedestrians between the vehicle and the curb are dropped

*faithfulness* · minor · medium confidence

Block 10.92 says to watch for pedestrians as well as cyclists and motorcyclists in that position: "Watch for pedestrians, bicyclists, or motorcyclists between your vehicle and the curb." Block 10.142 says the same: "Watch for pedestrians, motorcycles, and bicycles between your vehicle and the curb." The rule's action limits the pedestrian check to "PEDESTRIANS crossing the street". It places only "BICYCLISTS and motorcyclists" "between the vehicle and the curb". A pedestrian on the curb side of the turning vehicle is therefore not covered.

- Fix: action: "watch for PEDESTRIANS crossing the street, for PEDESTRIANS, BICYCLISTS and MOTORCYCLISTS between the vehicle and the curb, and for BICYCLISTS and MOTORCYCLISTS riding next to the vehicle". Update the statement to match.
- **Triage: fixed as proposed**, with "motorcyclists" kept lowercase (see S2-008).

### S2-008. motorcyclists is lowercase while BICYCLISTS is a defined term

*vocabulary* · minor · medium confidence

The action writes "BICYCLISTS" in capitals as a defined term but leaves "motorcyclists" in lowercase, although both play the same role in 10.92 and 12.98. The inconsistency suggests the two are treated differently, and it leaves the motorcyclist category undefined.

- Fix: Add a vocabulary entry {"term": "MOTORCYCLIST", "definition": "A person riding a motorcycle.", "evidence": []} and write "MOTORCYCLISTS" in the rule.
- **Triage: rejected.** Lowercase "motorcyclists" was kept at a0 V1; a lowercase word is not an error.

### S2-009. 12.94 cites a general intersection scan rather than a right-turn rule

*citation* · minor · low confidence

12.94 says "Before entering an intersection, look left, right, and ahead to check for vehicles, bicyclists, and pedestrians… Pedestrians always have the right-of-way." That is a general intersection-entry rule. Its only link to this rule is that it introduces the list that contains 12.98. Citing it is defensible as the list's lead-in, but it adds no support for the right-turn content.

- Fix: Either drop 12.94 from evidence, or keep it and say in the note that it is cited only as the lead-in to list item 12.98.
- **Triage: rejected.** 12.94 is the intro of 12.98's list and stays cited (a0 C1; CA overtaking a0 C2).

## TURN-RT-04: Shoulder check and slow for right turn

> WHEN approaching a right turn, the DRIVER MUST look over the right shoulder and reduce speed.

### S2-010. Condition 'approaching' is not the handbook's wording

*condition* · minor · low confidence

The rule's condition is "approaching a right turn". The cited blocks only say 10.88: "To make a right turn:" followed by the list step 10.94: "Look over your right shoulder and reduce your speed." The handbook does not say "approaching". The list step sits inside a procedure whose other steps are not cited, so its exact timing is not established by the blocks shown.

- Fix: Set when to "making a right turn", giving: "WHEN making a right turn, the DRIVER MUST look over the right shoulder and reduce speed." Alternatively, keep "approaching" and add a note: "Timing inferred; the handbook lists this as a step in 'To make a right turn'."
- **Triage: rejected.** The step comes before the stop in 10.88's list, so "approaching" is a fair reading; low confidence.

### S2-011. 'reduce speed' not listed as vague

*vague terms* · minor · low confidence

The phrase "reduce speed" gives no target speed or amount of slowing, so it leaves a judgement to the driver. Yet vague_terms is empty.

- Fix: Add to vague_terms: {"term": "reduce speed", "explanation": "no target speed or amount given"}.
- **Triage: rejected.** "Reduce speed" is the handbook's own wording, too minor for an entry (MTO turning allow list, "slow down").

## TURN-RT-05: Stop position before right turn

> WHEN about to make a right turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK, UNLESS turning from a DEDICATED RIGHT TURN LANE with no traffic light or sign requiring a stop.

### S2-012. Red arrow folded into a stop-position rule its citation does not support

*faithfulness* · minor · medium confidence

The condition includes "a red arrow", citing 12.11: "A red arrow means STOP. Do not turn at a red arrow. Remain stopped until a green traffic signal light or green arrow appears." 12.11 gives no stopping position (limit line, crosswalk, intersection). Placed in a right-turn stop-position rule, the red arrow reads like a red light or stop sign: stop at the line, then turn. The handbook instead forbids turning at all until a green signal appears.

- Fix: Drop "a red arrow" from `when` so it reads "about to make a right turn at an INTERSECTION AND facing a red light or a stop sign". Leave the red-arrow prohibition to its own rule, or add a note: "At a red arrow the DRIVER must remain stopped and not turn until a green light or green arrow appears (12.11)."
- **Triage: fixed by a note only.** RT-05's note adds: "At a red arrow the DRIVER may not turn until a green light or green arrow appears (TURN-SIGNL-02)."

### S2-013. Exception wording conflicts with the condition and blurs the curb-light distinction

*clarity* · minor · medium confidence

The condition requires "facing a red light … or a stop sign". The exception then says "with no traffic light or sign requiring a stop". Read literally, any driver who meets the condition also has a light or sign requiring a stop, so the exception can never apply. 10.105 draws a different line: "You may make your turn even if there is a red light for vehicles going straight through the intersection. If there is a traffic light or sign on the right curb of the right turn lane, you must obey that light or sign." The relevant fact is whether there is a light or sign on the right curb of the turn lane, not whether there is any red light.

- Fix: Change `unless` to: "turning from a DEDICATED RIGHT TURN LANE AND there is no traffic light or sign on the right curb of that lane". Update the statement to match.
- **Triage: fixed as proposed.** The UNLESS becomes "turning from a DEDICATED RIGHT TURN LANE AND there is no traffic light or sign on the right curb of that lane" (10.105). As written it could never apply.

### S2-014. Force should be REQUIREMENT

*strength* · minor · low confidence

The duty is limited to red lights and stop signs (12.6: "A red traffic signal light means STOP"; 12.61 STOP sign). The instructions class "a regulatory sign" as REQUIREMENT, and the handbook words these signals as legal meanings. The rule is labelled INSTRUCTION. The modal MUST stays the same either way.

- Fix: Set `force` to "REQUIREMENT".
- **Triage: fixed.** RT-05 and LT-04 become REQUIREMENT: a stop sign is a regulatory sign, and a red light or arrow means STOP (12.6, 12.11).

### S2-015. Stop line omitted as a stopping position

*completeness* · minor · low confidence

12.8 says "You stop at the stop or limit line", but `action` mentions only the LIMIT LINE. A driver facing a red light where the marking is a stop line is not clearly covered.

- Fix: Change `action` to "stop behind the stop line or LIMIT LINE, or before entering the CROSSWALK if there is no such line, or before entering the INTERSECTION if there is no CROSSWALK". Alternatively, add a note that 12.8 calls it the "stop or limit line".
- **Triage: fixed by a note only.** RT-05's note adds that 12.8 calls it the "stop or limit line".

## TURN-RT-07: No wide right turns

> WHEN making a right turn, the DRIVER MUST begin and end the turn in the lane closest to the right edge of the road, or in a lane that signs or arrows indicate, without turning wide into another lane, UNLESS turning from a one-way street onto a one-way street.

### S2-016. One-way-to-one-way exception is not supported by the cited blocks

*citation* · major · medium confidence

The rule's exception, "UNLESS turning from a one-way street onto a one-way street", appears in none of the cited blocks. 10.88, 10.97, 10.142, 10.145, 10.86 and 10.144 say only "Complete your turn in the right lane. Do not turn wide into another lane" and "Begin and end the turn in the lane closest to the right edge of the road. Do not swing wide…". The note points to TURN-RT-08 and TURN-RT-09 for this case, but the rule itself cites no block that states it, so the exception has no support. It also lifts the start-lane requirement as well as the end-lane requirement, and nothing shown backs either.

- Fix: Add the block ids that describe right turns from a one-way street onto a one-way street to `evidence`. If no such block applies to this rule, set `unless` to "" and the statement to: "WHEN making a right turn, the DRIVER MUST begin and end the turn in the lane closest to the right edge of the road, or in a lane that signs or arrows indicate, without turning wide into another lane."
- **Triage: fixed differently.** Keep the exception (a0 M1) and add `10.152`, which states the one-way case, to RT-07's evidence.

### S2-017. Sign/arrow permission folded into an instruction and narrowed

*strength* · minor · medium confidence

10.142 is permissive wording: "there may be signs or arrows that indicate you can turn from or end in more than one lane". The rule turns this into an alternative inside a MUST: "or in a lane that signs or arrows indicate". This reads as if signs designate a single required lane, and it sits awkwardly with "without turning wide into another lane". The permissive force and the 'more than one lane' meaning are lost.

- Fix: Either set `unless` to "signs or arrows indicate that the turn may be made from or end in more than one lane", or move the sign/arrow case into a separate PERMISSION rule citing 10.142: "WHEN making a right turn AND signs or arrows indicate the turn may be made from or end in more than one lane, the DRIVER MAY begin or end the turn in any lane so indicated."
- **Triage: rejected.** The sign/arrow alternative inside the action was set at a0 M1, following MTO turning c0 M1; no new evidence.

## TURN-RT-09: Right turn one-way to one-way: end lane

> WHEN making a right turn from a one-way street onto a one-way street AND it is safe, the DRIVER MAY end the turn in any lane.

### S2-018. "any lane" does not say which road's lanes

*clarity* · minor · low confidence

The action "end the turn in any lane" does not say whose lanes are meant. 10.152 says "If safe, you may end the turn in any lane", and the diagram 10.153 shows the car's arrows ending in the lanes of the one-way street being entered. A model reading only the rule could take "any lane" to include lanes of other roads or lanes running the other way. The statement also does not say that the turn starts from the far-right lane, which the same block requires: 10.152: "Start the turn in the far-right lane."

- Fix: Set action to "end the turn in any lane of the one-way street being entered". Set statement to "WHEN making a right turn from a one-way street onto a one-way street AND it is safe, the DRIVER MAY end the turn in any lane of the one-way street being entered." Optionally add to the note: "The same block requires starting the turn in the far-right lane."
- **Triage: fixed as proposed.** "end the turn in any lane of the one-way street being entered" (diagram 10.153).

## TURN-RT-11: Dedicated right turn lane: no stop needed

> WHEN turning right from a DEDICATED RIGHT TURN LANE, the DRIVER MAY make the turn without stopping, even if the light for vehicles going straight through the INTERSECTION is red, UNLESS a traffic light or sign on the right curb of the DEDICATED RIGHT TURN LANE requires otherwise.

### S2-019. Permission to turn without stopping omits the pedestrian-yield limit from the same block

*exception* · major · medium confidence

The rule says the DRIVER "MAY make the turn without stopping, even if the light … is red", and its only exception is a curb light or sign. The same cited block limits that permission: 10.105: "…allows you to make a right turn without stopping. … Always yield to pedestrians in a crosswalk when turning." Read alone, as the instructions require, the rule tells a driving model it may roll through the turn even with a pedestrian in the crosswalk. A separate yield rule (TURN-YLD-01) does not stop this permission from being stated too broadly. The instructions say to include each rule's conditions and exceptions with it.

- Fix: Set unless to: "a traffic light or sign on the right curb of the DEDICATED RIGHT TURN LANE requires otherwise OR a pedestrian is in the crosswalk". Update the statement to match: "WHEN turning right from a DEDICATED RIGHT TURN LANE, the DRIVER MAY make the turn without stopping, even if the light for vehicles going straight through the INTERSECTION is red, UNLESS a traffic light or sign on the right curb of the DEDICATED RIGHT TURN LANE requires otherwise OR a pedestrian is in the crosswalk."
- **Triage: rejected.** Yielding to pedestrians is YLD-01's duty, and RT-11's note links it (a0 N2; MTO turning allow list, "A rule whose scope is completed by sibling rules").

### S2-020. 'from a DEDICATED RIGHT TURN LANE' may misdescribe the layout shown in the heading, caption and diagram

*ambiguity* · minor · low confidence

The rule's condition is turning right "from a DEDICATED RIGHT TURN LANE". The section heading and the caption describe the turn the other way: 10.107: "Example of a Right Turn into a Dedicated Lane", under the heading "Right Turn onto a Road with a Dedicated Lane". The diagram 10.106 shows a car turning into a lane of its own on the cross street, next to traffic on that street. The text of 10.105 supports "turn lane", but the rule does not make clear that the lane does not merge into the road being entered. The note mentions the difference but does not resolve it. A model could therefore apply the permission to any right-turn lane.

- Fix: Change when to: "turning right from a DEDICATED RIGHT TURN LANE that continues into its own lane on the road being entered without merging into another lane". Alternatively, state in the note that the diagram shows the receiving lane as dedicated and non-merging.
- **Triage: rejected.** a0 V4 kept "from", with the heading and caption recorded in RT-11's note; no new evidence.

## TURN-LT-01: Position for left turn

> WHEN preparing to make a left turn, the DRIVER MUST drive close to the center divider or into the left turn lane, UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION from a one-way street.

### S2-021. T-intersection exception omits 'onto a two-way street'

*exception* · minor · medium confidence

The exception reads "the DRIVER is in the center lane at a T INTERSECTION from a one-way street". The source only covers one case: 10.154: "Turn at a “T” intersection from a one-way street onto a two-way street… You may turn either right or left from the center lane." Leaving out the destination road widens the exception beyond what the handbook states.

- Fix: unless: "signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street"; update the statement to match.
- **Triage: fixed as proposed** (as S2-005).

### S2-022. Advisory lane-choice tip cited as support for a MUST rule

*citation* · minor · medium confidence

10.32 and 10.33 are introduced as advice: 10.32: "Here are some tips for choosing a lane:". 10.33: "Use the left lane to pass or turn left." They speak of the "left lane", not the center divider or a left turn lane. Citing them as evidence for an INSTRUCTION/MUST rule mixes an advice-level tip with the instruction in 10.111–10.112. The note even calls 10.33 advice. It belongs in its own ADVICE rule, or should be mentioned only in the note.

- Fix: Remove 10.32 and 10.33 from evidence, keeping ["10.111", "10.112", "10.142", "10.154"]. Express the lane-choice tip as a separate ADVICE rule, or keep only the mention in the note.
- **Triage: rejected.** 10.32 is 10.33's list intro (a0 C1), and the weaker "tip" wording is already in the note, as the reviewer principle asks.

### S2-023. Exceptions are inferred from example text but the note does not say so

*note* · minor · low confidence

10.112 states the instruction with no exceptions. The UNLESS clauses come from the general remark in 10.142 ("there may be signs or arrows that indicate you can turn from or end in more than one lane") and from example 7 in 10.154. The note only cross-references other rule ids ("TURN-SIGNL-09 (10.142) and TURN-LT-14 (10.154)"). It does not say that these exceptions are inferred by combining passages, and it points to other rules instead of making this rule self-contained.

- Fix: note: "Instruction from 10.111–10.112. The exceptions are inferred from 10.142 (signs or arrows may allow turning from more than one lane) and 10.154 (at a T intersection from a one-way street onto a two-way street, a left turn may be made from the center lane). 10.33 separately advises using the left lane to turn left."
- **Triage: fixed.** LT-01's note says the exceptions are inferred from 10.142 and 10.154, keeping the links to SIGNL-09 and LT-14. Apply the same note to RT-01.

## TURN-LT-03: Shoulder check and slow for left turn

> WHEN approaching a left turn, the DRIVER MUST look over the left shoulder and reduce speed.

### S2-024. "Approaching" narrows the timing the handbook gives

*condition* · minor · medium confidence

The rule's condition is "approaching a left turn". The cited blocks only say 10.111: "To turn left:" … 10.116: "Look over your left shoulder and reduce your speed." They do not say the step happens on approach. It is one step of a left-turn procedure whose other steps (10.112–10.115) are not cited, so its timing relative to signalling and positioning is not shown. "Approaching" adds timing that the cited blocks do not support.

- Fix: Set when: "making a left turn". Statement: "WHEN making a left turn, the DRIVER MUST look over the left shoulder and reduce speed." Alternatively, keep "approaching" and add a note: "Step of the left-turn procedure in 10.111–10.11x; timing taken from its place in the list."
- **Triage: rejected** (as S2-010).

### S2-025. Amount of speed reduction not flagged as vague

*vague terms* · minor · low confidence

"reduce speed" gives no target speed or amount, as in 10.116: "reduce your speed". It leaves a judgement to the driver, but vague_terms is empty.

- Fix: Add to vague_terms: {"term": "reduce speed", "explanation": "no target speed or amount given"}.
- **Triage: rejected** (as S2-011).

## TURN-LT-04: Stop position before left turn

> WHEN about to make a left turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK.

### S2-026. Red/stop-sign condition narrows an unconditional left-turn step, relying on uncited blocks

*faithfulness* · major · medium confidence

The main source, 10.111/10.117, lists the stop as a plain step of every left turn: 10.111: "To turn left:" and 10.117: "Stop behind the limit line. If there is no limit line, stop before you enter the crosswalk…". It gives no signal or sign condition. The rule adds "AND facing a red light, a red arrow or a stop sign". It justifies this in the note with 12.31 and 12.34 (green light and green arrow), but those blocks are not in `evidence` and are not shown, so the narrowing is not supported by the rule's citations. The cited blocks 12.6, 12.11 and 12.61 only show that red lights, red arrows and STOP signs require a stop. None of them limits the left-turn step in 10.117. As written, the rule changes when the handbook's instruction applies, and a checker cannot verify the reason from the citations.

- Fix: Either cite the blocks the narrowing rests on (add "12.31", "12.34" to evidence) and say in the note that the condition is an inference reconciling 10.117 with the green-signal rules. Or follow 10.117 literally: when: "about to make a left turn at an INTERSECTION", with a note that 10.117 states the stop without condition and that green signals (12.31, 12.34) appear to let drivers proceed without stopping.
- **Triage: rejected.** It re-raises a0 M2 (stop limited to red lights and stop signs). The green-light blocks are named only in the note, which needs no citation (MTO turning allow list).

### S2-027. STOP sign's "full stop" weakened to "stop"

*faithfulness* · minor · low confidence

The rule cites 12.61 for the stop-sign case, and that block requires a full stop: 12.61: "Make a full stop before entering the crosswalk or at the limit line." The action says only "stop behind the LIMIT LINE". For the stop-sign case, this drops the explicit requirement that the stop be complete.

- Fix: Change the action to "make a full stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK". Alternatively, add a note that 12.61 requires a full stop at a STOP sign.
- **Triage: fixed by a note only.** RT-05 and LT-04 add: "12.61 requires a full stop at a stop sign."

## TURN-LT-06: Complete left turn in left lane

> WHEN making a left turn, the DRIVER MUST proceed into the INTERSECTION while turning, without turning the steering wheel too soon and entering the lane of oncoming vehicles, and complete the turn in the left lane, or in any open lane when the street being entered is one-way with three or more lanes in the DRIVER's direction of travel, or in a lane that signs or arrows indicate.

### S2-028. One-way, three-or-more-lane option not supported by citations

*citation* · major · high confidence

The action allows completing the turn "in any open lane when the street being entered is one-way with three or more lanes in the DRIVER's direction of travel". None of the cited blocks say this. 10.119 says only "…to complete your turn in the left lane", and 10.142 speaks only of signs or arrows. The rule's own note says this content belongs to TURN-LT-11, so it is also duplicated here without support.

- Fix: Remove the one-way/three-lane clause from this rule and leave it to TURN-LT-11. If it is kept, cite the block that states it.
- **Triage: fixed differently.** Keep the clause (a0 M1) and add `10.146` and `10.150`, which state it, to LT-06's evidence.

### S2-029. Permission from signs/arrows folded into a MUST

*strength* · major · high confidence

10.142 is permissive: "there may be signs or arrows that indicate you can turn from or end in more than one lane." The rule turns this into one branch of an INSTRUCTION/MUST ('MUST … complete the turn … or in a lane that signs or arrows indicate'). That mixes a PERMISSION into a requirement. The note also says TURN-SIGNL-09 already covers signs or arrows.

- Fix: Drop the signs/arrows branch and remove 10.142 from the evidence, leaving it to the separate PERMISSION rule (TURN-SIGNL-09). Alternatively, write it as its own rule: "WHEN making a turn AND signs or arrows indicate more than one lane, the DRIVER MAY turn from or end in any lane the signs or arrows indicate."
- **Triage: rejected** (as S2-017).

### S2-030. Several distinct rules bundled into one action

*structure* · major · high confidence

The action joins three separate instructions. Proceeding into the intersection and ending in the left lane comes from 10.119. The prohibition "Do not turn the steering wheel too soon and enter the lane of oncoming vehicles" comes from 10.120 and is a MUST NOT. The alternative end lanes come with their own conditions. Putting conditions inside the action ("when the street being entered is one-way…") breaks the grammar, where conditions belong in WHEN. The chain of 'or … or …' also makes the scope of each branch ambiguous.

- Fix: Split into two rules. (1) "WHEN making a left turn, the DRIVER MUST proceed into the INTERSECTION while turning to complete the turn in the left lane." (evidence 10.111, 10.119, 10.109). (2) "WHEN making a left turn, the DRIVER MUST NOT turn the steering wheel too soon and enter the lane of oncoming vehicles." (evidence 10.111, 10.120; vague term 'too soon').
- **Triage: rejected.** The reviewer widened LT-06 at a0 M9.1 instead of adding a rule (fewer rules); alternatives inside the action follow MTO turning c0 M1.

### S2-031. Related sub-item 10.121 not reflected

*completeness* · minor · medium confidence

Block 10.120 contains 10.121: "Keep your wheels pointed straight ahead until it is safe to start your turn." This is the concrete instruction behind 'too soon'. The rule does not state it, and the note does not say it is extracted elsewhere.

- Fix: Add the wheels-straight instruction to the steering rule: "…MUST keep the wheels pointed straight ahead until it is safe to start the turn". Add 'safe' as a vague term, and add a note that the reason is the risk of being pushed into oncoming traffic if hit from behind.
- **Triage: rejected.** 10.121 is LT-07; the atomic judge sees one rule at a time (CA overtaking allow list).

### S2-032. 'left lane' is ambiguous for a two-way street

*clarity* · minor · low confidence

On a two-way street the 'left lane' means the leftmost lane for the driver's direction, just right of the centre line, not a lane of oncoming traffic. The rule does not say which lane it means, so a model could misread it.

- Fix: Write "complete the turn in the left-most lane for the DRIVER's direction of travel" and add a note that the diagram 10.109 shows the car ending in the near lane, right of the centre line.
- **Triage: ignored.** "Left lane" is the handbook's wording, and LT-09 and LT-12 say "closest to the middle of the street".

## TURN-LT-07: Wheels straight while waiting

> WHEN waiting to make a left turn, the DRIVER MUST keep the wheels pointed straight ahead and not turn the steering wheel until it is safe to start the turn.

### S2-033. Action adds a steering-wheel clause not in the handbook

*faithfulness* · minor · medium confidence

The action reads "keep the wheels pointed straight ahead and not turn the steering wheel until it is safe to start the turn". The cited block says only 10.121: "Keep your wheels pointed straight ahead until it is safe to start your turn." It says nothing about the steering wheel. The extra clause is not supported by the citation, adds nothing to what the wheel position already requires, and makes the action a compound of two clauses.

- Fix: Set action to "keep the wheels pointed straight ahead until it is safe to start the turn". Set statement to "WHEN waiting to make a left turn, the DRIVER MUST keep the wheels pointed straight ahead until it is safe to start the turn."
- **Triage: fixed as proposed.** After a0 M9.1 moved 10.120 to LT-06, LT-07's "not turn the steering wheel" has no citation. The action becomes "keep the wheels pointed straight ahead until it is safe to start the turn".

## TURN-LT-08: Smooth acceleration out of left turn

> WHEN making a left turn, the DRIVER MUST accelerate smoothly during and after the turn and allow the steering wheel to straighten in the new lane.

### S2-034. Two separate procedure steps merged into one rule

*rule granularity* · minor · medium confidence

The rule joins two separate list items into one action: 10.122: "Accelerate smoothly during and after the turn." and 10.123: "Allow the steering wheel to straighten in the new lane." One is about speed control and the other about steering. The title ("Smooth acceleration out of left turn") covers only the first. Merging them means a violation of either step counts as a violation of the whole rule, and the steering step is hidden behind the acceleration title.

- Fix: Split into two rules. TURN-LT-08 "Smooth acceleration out of left turn": statement "WHEN making a left turn, the DRIVER MUST accelerate smoothly during and after the turn.", evidence ["10.111","10.122"], vague_terms [smoothly: no acceleration rate given]. TURN-LT-09 "Let steering straighten in new lane after left turn": statement "WHEN completing a left turn, the DRIVER MUST allow the steering wheel to straighten in the new lane.", evidence ["10.111","10.123"], vague_terms []. Alternatively keep one rule, retitle it "Smooth acceleration and straightening out of left turn", and add a note that it combines two consecutive steps of the left-turn procedure.
- **Triage: split rejected** (fewer rules; MTO turning allow list, rejected splits). Fix the title only: "Smooth acceleration and straightening after a left turn".

## TURN-LT-09: Left turn from a two-way street onto a two-way street

> WHEN making a left turn from a two-way street onto a two-way street, the DRIVER MUST start the turn in the left lane closest to the middle of the street and end it in the left lane closest to the middle of the street going in the vehicle's direction.

### S2-035. Sign/arrow exception in cited block 10.142 is omitted

*exception* · major · high confidence

The rule cites 10.142 but leaves `unless` empty. That block says: 10.142: "When making turns, there may be signs or arrows that indicate you can turn from or end in more than one lane." As written, the MUST rule requires the left-most lane at start and end even where signs or lane arrows allow turning from or into other lanes. A driving model would wrongly treat a signed dual left-turn as a violation.

- Fix: Set unless: "signs or arrows indicate the DRIVER may turn from or end in more than one lane". Statement: "WHEN making a left turn from a two-way street onto a two-way street, the DRIVER MUST start the turn in the left lane closest to the middle of the street and end it in the left lane closest to the middle of the street going in the vehicle's direction, UNLESS signs or arrows indicate the DRIVER may turn from or end in more than one lane."
- **Triage: fixed, applied to every specific lane rule.** Add "UNLESS signs or arrows indicate that the turn can be made from or end in more than one lane" to RT-08, LT-09, LT-10, LT-12 and LT-13, with `10.142` in their evidence, as for the general rules at a0 M1 (`error_set.md`, "A sibling rule missing the exception its pair has").

### S2-036. Condition narrowed to 'onto a two-way street' without a note

*faithfulness* · minor · medium confidence

The handbook heading is only 10.143: "Left turn from a two-way street." The rule's condition adds "onto a two-way street". This is a reasonable inference, because the phrase "closest to the middle of the street going in your vehicle's direction" implies a two-way destination street and the diagram shows one. However, the handbook does not state it, and the note does not record the inference.

- Fix: Add to note: "'onto a two-way street' is inferred from the end-lane wording ('closest to the middle of the street going in your vehicle's direction') and from figure 10.144, which shows two-way streets."
- **Triage: fixed as proposed.**

### S2-037. Diagram content not described in note

*note* · minor · low confidence

Figure 10.144 appears to show two arrows from each left-turning vehicle (yellow car 1 and orange truck 1) ending in different lanes of the cross street, along with an unrelated right turn by red car 2. This may illustrate the multi-lane option in 10.142 rather than the single-lane ending the rule requires. The note does not say what the diagram shows, so a checker cannot reconcile it with the rule.

- Fix: Add to note: "Figure 10.144 shows left-turning vehicles with arrows into more than one lane of the cross street; the text requires the lane closest to the middle unless signs or arrows allow otherwise (10.142)."
- **Triage: fixed by a note only, as proposed.** The diagram shows arrows into more than one lane.

## TURN-LT-10: Left turn from a two-way onto a one-way street: start lane

> WHEN making a left turn from a two-way street onto a one-way street, the DRIVER MUST start the turn from the lane closest to the middle of the street.

### S2-038. Handbook's clarifier "(far-left lane)" is dropped

*clarity* · minor · medium confidence

The rule's action says "start the turn from the lane closest to the middle of the street". The handbook adds an explicit gloss in 10.146: "Start the turn from the lane closest to the middle of the street (far-left lane)." Without that gloss, a model reading only the rule could be unsure which lane counts as "the middle of the street". This is especially true on a multi-lane two-way street, and the rule does not say which street (the two-way street being left) is meant.

- Fix: Set action to "start the turn from the lane closest to the middle of the two-way street (the far-left lane)". The statement then reads: "WHEN making a left turn from a two-way street onto a one-way street, the DRIVER MUST start the turn from the lane closest to the middle of the two-way street (the far-left lane)."
- **Triage: fixed as proposed.**

## TURN-LT-11: Left turn onto a multi-lane one-way street: end lane

> WHEN making a left turn onto a one-way street AND there are three or more lanes in the DRIVER's direction of travel, the DRIVER MAY end the turn in any lane that is open.

### S2-039. "any lane that is open" is not listed as a vague term

*vague terms* · minor · medium confidence

The action says "end the turn in any lane that is open", copied from 10.146 and 10.150 ("you may end your turn in any lane that is open"). The handbook does not say what makes a lane "open": not closed or blocked, or clear of other vehicles at that moment. The instructions ask for vague handbook words to be kept in the rule and listed in `vague_terms`, but the list is empty.

- Fix: Set vague_terms to [{"term": "any lane that is open", "explanation": "does not say whether open means not closed or clear of traffic"}].
- **Triage: fixed as proposed.**

## TURN-LT-14: T intersection from a one-way street: center lane

> WHEN turning at a T INTERSECTION from a one-way street onto a two-way street, the DRIVER MAY turn either right or left from the center lane.

### S2-040. "center lane" is not tied to the layout the diagram shows

*ambiguity* · minor · medium confidence

The rule says "turn either right or left from the center lane". Its condition covers any one-way street, but a one-way street with two or four lanes has no single center lane. The permission comes from a specific layout. 10.155 shows a three-lane one-way approach: the left lane turns left, the center lane turns left or right, and the right lane turns right. 10.154 says only "You may turn either right or left from the center lane." A driving model reading the rule alone cannot tell which lane qualifies on other layouts.

- Fix: Change `when` to "turning at a T INTERSECTION from a one-way street with a center lane onto a two-way street" and update `statement` to match. Add to `note`: "The diagram shows a three-lane one-way street; center lane means the middle of three lanes."
- **Triage: fixed by a note only:** "The diagram 10.155 shows a three-lane one-way street; the center lane is the middle of the three."

### S2-041. Rule covering both right and left turns is filed under the left-turn group

*numbering* · minor · low confidence

The rule is numbered TURN-LT-14, but its action is "turn either right or left". The source item (10.154, example 7 of "Examples of Turns") is about turning at a T intersection in either direction. Filing it only under LT may hide it from anyone looking for right-turn rules.

- Fix: Move the rule to a group for turn examples or T intersections, for example TURN-TINT-01. If it stays in LT, say in `note` that it also governs right turns.
- **Triage: rejected.** Group choice is not an error (MTO overtaking ruling).

## TURN-LT-15: Oncoming right signal is not a guarantee

> WHEN turning left AND an oncoming vehicle has its right turn signal on, the DRIVER MUST wait for the oncoming vehicle to start its turn before beginning the left turn.

### S2-042. Condition says 'turning left' but the action happens before the turn begins

*clarity* · minor · low confidence

The condition is "turning left", but the action is to wait "before beginning the left turn". Read literally, the rule only applies once the driver is already turning, which is too late to wait. The handbook (10.182: "When turning left, do not assume… Wait for the vehicle to start its turn before beginning the left turn") means a driver who is preparing or waiting to turn left. A driving model could misread when the rule applies.

- Fix: when: "the DRIVER is waiting to turn left AND an oncoming vehicle has its right turn signal on"; statement: "WHEN the DRIVER is waiting to turn left AND an oncoming vehicle has its right turn signal on, the DRIVER MUST wait for the oncoming vehicle to start its turn before beginning the left turn."
- **Triage: fixed.** The condition becomes "preparing to turn left AND an oncoming vehicle has its right turn signal on".

## TURN-CTL-01: Center left turn lane: not a traffic or passing lane

> WHEN on a road with a CENTER LEFT TURN LANE, the DRIVER MUST NOT use the CENTER LEFT TURN LANE as a regular traffic lane or passing lane.

### S2-043. Cited figure 10.62 does not show the prohibition

*citation* · minor · medium confidence

The rule forbids using the CENTER LEFT TURN LANE "as a regular traffic lane or passing lane". This comes only from 10.56: "It is not a regular traffic lane or passing lane." Figure 10.62 shows cars entering the lane to turn left. The yellow car's arrow also leaves the lane toward a through lane. Nothing in the figure shows that driving through or passing in the lane is barred, so it does not support this rule. It belongs with the rules on how to turn from the lane.

- Fix: Change evidence to ["10.56"].
- **Triage: fixed as proposed.** CTL-01 cites only `10.56`.

### S2-044. Force label does not fit the handbook's descriptive wording

*strength* · minor · low confidence

The force is "INSTRUCTION", which the instructions reserve for plain commands such as "do", "don't" or "never". The source sentence is descriptive, not a command: 10.56: "It is not a regular traffic lane or passing lane." The prohibition is inferred from a statement about the lane's purpose. The force label should match that, and the note should say the rule is inferred.

- Fix: Keep the modal MUST NOT. Change force to "REQUIREMENT", since the sentence states what the lane legally is, not a plain command. Add to the note: "The prohibition is inferred from the descriptive sentence 'It is not a regular traffic lane or passing lane' together with 'Use the center left turn lane to prepare for and make a left turn or U-turn.'"
- **Triage: partly fixed.** INSTRUCTION stays (a0 M4); the note adds that the prohibition is inferred from 10.56's description of the lane.

## TURN-CTL-02: 200 feet maximum in center left turn lane

> WHEN using a CENTER LEFT TURN LANE to turn, the DRIVER MUST enter the CENTER LEFT TURN LANE within 200 feet of the turn and not drive in it for more than 200 feet.

### S2-045. Two handbook wordings of different strength are merged without recording the choice

*strength* · minor · medium confidence

The rule combines two passages. 10.114 gives a plain command: "Enter a two-way center left turn lane within 200 feet of the turn." This is an INSTRUCTION. 10.56 uses permission-restriction wording: "You may only drive for 200 feet in the center left turn lane." Under the force table, that fits PERMISSION / MAY ONLY, or a REQUIREMENT read as "may not drive more than". The rule labels both parts INSTRUCTION / MUST. The instructions say: "When two passages word the same rule differently, record the stronger wording and say so in note." The note quotes both passages but does not say which wording sets the force, or why.

- Fix: Add to note: "10.114 words the 200-foot limit as a plain command (INSTRUCTION); 10.56 words it as 'You may only drive for 200 feet', a restriction. Recorded as INSTRUCTION/MUST, the command form."
- **Triage: fixed as proposed.**

### S2-046. Condition 'to turn' is less specific than the handbook's left turn or U-turn

*clarity* · minor · low confidence

The condition "using a CENTER LEFT TURN LANE to turn" leaves the kind of turn open. 10.56 limits the lane's use: "Use the center left turn lane to prepare for and make a left turn or U-turn." 10.114 sits under the "Left Turns" heading. A reader might take "to turn" to include other manoeuvres. The action also mixes a positive and a negative duty under MUST ("MUST … not drive in it"), which reads awkwardly.

- Fix: when: "using a CENTER LEFT TURN LANE to make a left turn or U-turn"; action: "enter the CENTER LEFT TURN LANE no more than 200 feet before the turn, so as to drive in it for no more than 200 feet"; update statement accordingly.
- **Triage: partly fixed.** The condition becomes "using a CENTER LEFT TURN LANE to make a left turn or a U-TURN". The positive-then-negated MUST stays (allowed).

## TURN-CTL-04: Signal and check blind spots before entering center lane

> WHEN moving into a CENTER LEFT TURN LANE to turn left, the DRIVER MUST signal and look over the shoulder to check the BLIND SPOTS.

### S2-047. Timing "moving into" the lane is inferred, not stated, and has no note

*note* · minor · medium confidence

The rule's condition is "moving into a CENTER LEFT TURN LANE to turn left". The cited blocks do not say this. 10.56 introduces the steps as "To turn left from this lane:", and the listed steps 10.58 "Signal." and 10.59 "Look over your shoulder to check your blind spots." do not say when they apply. Reading these steps as happening before entering the lane may be correct, but it comes from the order of the list, not from the wording shown. The note is empty, so a checker cannot see that the timing was inferred or that the rule merges two list steps.

- Fix: Set note to: "Combines two steps (10.58, 10.59) of the list that 10.56 introduces as 'To turn left from this lane:'. That these steps come before entering the center left turn lane is inferred from the order of the list."
- **Triage: fixed as proposed.**

### S2-048. Plural BLIND SPOTS does not match the vocabulary term BLIND SPOT

*vocabulary* · minor · low confidence

The rule writes "BLIND SPOTS", but the vocabulary defines "BLIND SPOT" (singular). The meaning is clear, but a strict reading may not match the capitalised plural to the defined term.

- Fix: Write "check each BLIND SPOT" in the action and statement, or note in the vocabulary that the plural refers to the same term.
- **Triage: rejected.** Plurals are covered by the entry (MTO turning allow list).

## TURN-CTL-05: Merge completely into center lane

> WHEN entering a CENTER LEFT TURN LANE to turn left, the DRIVER MUST merge completely into the CENTER LEFT TURN LANE so as not to block traffic, then turn when it is safe.

### S2-049. Two separate list steps are merged into one MUST rule

*rule splitting* · minor · medium confidence

The rule joins two separate steps from the handbook's list. 10.60 says "Merge completely into the center left turn lane so you do not block traffic." 10.61 says "Turn when it is safe." They are combined as "merge completely … then turn when it is safe" under one MUST. The second step is a timing constraint (do not turn until it is safe). Written as part of a MUST action, it can be read as an obligation to make the turn. The title "Merge completely into center lane" also covers only the first step, so the turn-timing requirement is hidden inside a rule named for merging.

- Fix: Limit this rule to the merge step: action "merge completely into the CENTER LEFT TURN LANE so as not to block traffic"; statement "WHEN entering a CENTER LEFT TURN LANE to turn left, the DRIVER MUST merge completely into the CENTER LEFT TURN LANE so as not to block traffic."; vague_terms []; evidence ["10.56", "10.60", "10.62"]. Add a separate rule, e.g. TURN-CTL-06: "WHEN in a CENTER LEFT TURN LANE to turn left, the DRIVER MUST NOT turn, UNLESS it is safe." Give it a vague term "it is safe" (no criteria given) and evidence ["10.56", "10.61"].
- **Triage: split rejected** (fewer rules). Fix the title only: "Merge completely into center lane, then turn".

## TURN-CTL-06: Respect users already in center lane

> WHEN entering a two-way CENTER LEFT TURN LANE, the DRIVER MUST respect the RIGHT-OF-WAY of any vehicle, BICYCLIST or motorcyclist already in the lane and yield to PEDESTRIANS.

### S2-050. "Always" yield to pedestrians is narrowed to entering the lane

*scope* · minor · medium confidence

10.114 says: "Respect the right-of-way of any vehicle, bicyclist, or motorcyclist already in the lane. Always yield to pedestrians." The word "Always" makes pedestrian yielding unconditional within the left-turn procedure. The rule drops it and ties yielding to PEDESTRIANS to the moment of "entering a two-way CENTER LEFT TURN LANE". Read on its own, the rule suggests the duty ends once the driver is in the lane, for example while making the turn from it.

- Fix: Split into two rules. (1) when: "entering a two-way CENTER LEFT TURN LANE"; action: "respect the RIGHT-OF-WAY of any vehicle, BICYCLIST or motorcyclist already in the lane". (2) when: "entering, driving in or turning left from a CENTER LEFT TURN LANE"; action: "yield to PEDESTRIANS". Cite ["10.111", "10.114"] for both. Alternatively, keep one rule and add the note: "10.114 says 'Always yield to pedestrians'; the pedestrian duty is not limited to entering the lane."
- **Triage: fixed by a note only:** "10.114 says 'Always yield to pedestrians'; while turning, TURN-YLD-01 applies."

### S2-051. Redundant "two-way" qualifier on a defined term

*vocabulary* · minor · low confidence

The vocabulary already defines CENTER LEFT TURN LANE as "A lane in the middle of a two-way street…". Writing "two-way CENTER LEFT TURN LANE" repeats that in lowercase. A reader could take it to mean a narrower kind of lane than the defined term, rather than the lane used by turners from both directions.

- Fix: when: "entering a CENTER LEFT TURN LANE"; statement: "WHEN entering a CENTER LEFT TURN LANE, the DRIVER MUST respect the RIGHT-OF-WAY of any vehicle, BICYCLIST or motorcyclist already in the lane and yield to PEDESTRIANS."
- **Triage: rejected.** "Two-way center left turn lane" is 10.114's own wording.

## TURN-MARK-01: Left across double yellow to a driveway

> WHEN turning left to enter or exit a driveway or private road AND there is a single set of double solid yellow lines, the DRIVER MAY cross the double yellow lines to make the turn.

### S2-052. U-turn case from the same list item is left out

*completeness* · major · medium confidence

The cited block 10.12 reads: "Turning left across a single set of double yellow lines to enter or exit a driveway or private road or make a U-turn." The rule covers only the driveway or private road case and drops "or make a U-turn". A driving model reading this rule alone would not know it may cross a single set of double solid yellow lines to make a U-turn. This is part of the same exception to 10.8, introduced by the same "unless you are:" line.

- Fix: Either widen the rule: when = "turning left to enter or exit a driveway or private road OR making a U-turn AND there is a single set of double solid yellow lines"; title = "Left across double yellow to a driveway or for a U-turn"; statement = "WHEN turning left to enter or exit a driveway or private road OR making a U-turn AND there is a single set of double solid yellow lines, the DRIVER MAY cross the double yellow lines to make the turn." Or add a separate rule TURN-MARK-02 with evidence ["10.8", "10.12"]: "WHEN making a U-turn AND there is a single set of double solid yellow lines, the DRIVER MAY cross the double yellow lines to make the U-turn."
- **Triage: fixed by a note only.** MARK-01's note adds: "The U-turn case is TURN-UT-02." No widening, as the atomic judge cannot see UT-02.

### S2-053. Condition does not say where the double yellow lines are

*clarity* · minor · low confidence

The condition "there is a single set of double solid yellow lines" does not place the lines relative to the vehicle. The handbook's context is the lines the driver must stay to the right of. 10.8 reads: "Stay to the right of these lines unless you are:". Without that, the rule could be read as applying to any double yellow lines in view.

- Fix: Reword when to: "turning left to enter or exit a driveway or private road AND there is a single set of double solid yellow lines at the left of the DRIVER's lane", and update the statement to match.
- **Triage: ignored** (low confidence).

## TURN-MARK-02: No turns across a barrier

> WHEN there is a BARRIER beside the DRIVER's lane, the DRIVER MUST NOT make a left turn or a U-TURN across the BARRIER, UNLESS the turn is made at a designated opening in the BARRIER.

### S2-054. Cites the divided-highway U-turn ban, which has no opening exception

*citation* · minor · medium confidence

The rule's exception is "UNLESS the turn is made at a designated opening in the BARRIER". That exception comes only from 10.13: "…except at designated openings." The rule also cites 10.132: "Never make a U-turn:" and 10.135: "On a divided highway by crossing a dividing section, curb, strip of land, or two sets of double yellow lines." Those blocks state a different, unconditional ban: never, on a divided highway, and with no designated-opening exception. Citing them makes it look as if they support a rule that allows U-turns through openings. The note itself says this ban is handled in TURN-UT-05 and TURN-UT-08.

- Fix: Set evidence to ["10.13"]. Change the note to: "10.135 separately bans U-turns on a divided highway across two sets of double yellow lines, with no designated-opening exception; see TURN-UT-05 and TURN-UT-08."
- **Triage: fixed as proposed.** 10.135 is a different ban with no opening exception. MARK-02's evidence becomes `10.13`, and its note names 10.135 with TURN-UT-05 and TURN-UT-08. This reverses part of a0 C1 on new evidence.

### S2-055. Condition 'beside the DRIVER's lane' is not in the handbook

*faithfulness* · minor · low confidence

The condition "there is a BARRIER beside the DRIVER's lane" is not supported by its citation. 10.13 bans turning "across it" without saying where the barrier lies relative to the driver's lane. The prohibition is already limited by "across the BARRIER" in the action, so the extra positional condition is unsupported and could narrow the rule. For example, a barrier the driver would cross that is not right next to the driver's lane might be read as falling outside it.

- Fix: Set when to: "there is a BARRIER on the road". The statement becomes: "WHEN there is a BARRIER on the road, the DRIVER MUST NOT make a left turn or a U-TURN across the BARRIER, UNLESS the turn is made at a designated opening in the BARRIER."
- **Triage: ignored** (low confidence; the action already says "across the BARRIER").

## TURN-GEN-03: Check blind spots before turning

> WHEN about to turn at an INTERSECTION, the DRIVER MUST check the BLIND SPOTS by looking over the right and left shoulders.

### S2-056. Head-only, no-steering instruction is left in the note

*completeness* · minor · low confidence

15.25 gives plain commands about how to do the check: "Only turn your head when you look. Do not turn your whole body or steering wheel." The rule puts these only in `note`, which a driving model may not treat as binding. Turning the steering wheel while checking over the shoulder could make the vehicle drift. The rule's action covers only the shoulder check.

- Fix: Either fold the instruction into the action: "check the BLIND SPOTS by looking over the right and left shoulders out of the side windows, turning only the head and not the whole body or the steering wheel". Or state it as its own INSTRUCTION rule citing 15.25: "WHEN checking the BLIND SPOTS, the DRIVER MUST NOT turn the whole body or the steering wheel."
- **Triage: rejected.** It re-raises a0 S3: head and body movement is a human technique and stays in the note.

### S2-057. "out of your side windows" omitted from the method

*faithfulness* · minor · medium confidence

15.25 says to "look over your right and left shoulders out of your side windows." The action drops "out of the side windows", which tells the driver where to look.

- Fix: Set action to "check the BLIND SPOTS by looking over the right and left shoulders out of the side windows" and update the statement to match.
- **Triage: rejected** (as S2-056).

## TURN-GEN-05: No fast turns on slippery surfaces

> WHEN driving on ice, packed snow or another slippery surface, the DRIVER SHOULD NOT make fast turns.

### S2-058. Vague phrase "another slippery surface" is not listed

*vague terms* · minor · medium confidence

The condition reads "driving on ice, packed snow or another slippery surface". The handbook names ice and packed snow (15.68: "Ice and packed snow on the road can cause your vehicle to skid"). It then speaks generally of "slippery surfaces" (15.68: "To prevent skidding on slippery surfaces:") without saying what else counts. The phrase leaves it to the driver to judge which surfaces are slippery, so it should be listed in vague_terms. Only "fast turns" is listed.

- Fix: Add to vague_terms: {"term": "another slippery surface", "explanation": "does not say which other surfaces count as slippery"}.
- **Triage: fixed as proposed.**

## TURN-GEN-06: Slow down when changing direction in wet conditions

> WHEN driving in wet or rainy conditions AND changing direction, the DRIVER MUST slow down.

### S2-059. Unquantified "slow down" not listed as a vague term

*vague terms* · minor · medium confidence

The action "slow down" gives no target speed or amount of reduction. The handbook gives no number either (15.107: "Slow down when changing lanes or direction."). Yet `vague_terms` is empty, so the driving model is not told that the amount is left to the driver's judgement.

- Fix: Set vague_terms to [{"term": "slow down", "explanation": "no speed or amount of reduction given"}].
- **Triage: rejected** (as S2-011).

### S2-060. Note does not record that lane changes were dropped from the source

*note* · minor · low confidence

The source says 15.107: "Slow down when changing lanes or direction." The rule keeps only "changing direction", presumably because the topic is turning. The note does not say this, so a checker cannot tell whether the narrowing was deliberate.

- Fix: Set note to: "Given as a step to avoid hydroplaning (15.103). The source also covers changing lanes, which is left out here as outside the turning topic."
- **Triage: fixed as proposed.**

## TURN-SIGNL-01: Right turn on red

> WHEN facing a solid red light AND the DRIVER has made a complete stop at the stop or LIMIT LINE AND has yielded to PEDESTRIANS AND it is safe, the DRIVER MAY turn right, UNLESS a sign prohibits turning right on a red light.

### S2-061. Stop location omits the handbook's fallback when there is no limit line

*completeness* · minor · medium confidence

The condition requires that "the DRIVER has made a complete stop at the stop or LIMIT LINE". The cited block 10.99 says to "Follow the same steps listed above for right turns". Those steps include 10.95, the block that defines LIMIT LINE: "If there is no limit line, stop before you enter the crosswalk. If there is no crosswalk, stop before you enter the intersection." As written, the condition cannot be met at an intersection with no marked line. A model could therefore conclude that right turn on red is never permitted there, or not know where it must stop. The note says the normal right-turn steps apply but does not carry the stop location into the rule.

- Fix: Change when to: "facing a solid red light AND the DRIVER has made a complete stop at the stop or LIMIT LINE, or, if there is no LIMIT LINE, before the CROSSWALK, or, if there is no CROSSWALK, before the INTERSECTION, AND has yielded to PEDESTRIANS AND it is safe". Update statement to match, add 10.95 to evidence, and define CROSSWALK and INTERSECTION if they are not already in the vocabulary.
- **Triage: fixed by a note only:** "Where there is no limit line, TURN-RT-05 gives the stopping point."

## TURN-SIGNL-02: No turn on a red arrow

> WHEN facing a red arrow, the DRIVER MUST NOT turn until a green light or green arrow appears.

### S2-062. The 'STOP and remain stopped' part of the red arrow is left out

*completeness* · minor · medium confidence

12.11 says: "A red arrow means STOP. Do not turn at a red arrow. Remain stopped until a green traffic signal light or green arrow appears." 10.101 adds "…if you are stopped at a red arrow light." The rule only forbids turning: "MUST NOT turn until a green light or green arrow appears". It never says the driver must stop at the red arrow and stay stopped. A driver in a lane controlled by the arrow could read the rule as forbidding only the turn, not as requiring a stop.

- Fix: Either add a companion rule, or recast this one, for example: action "stop and remain stopped, without turning, until a green traffic signal light or green arrow appears", with modal MUST. Alternatively, add a note that the stop obligation in 12.11 is recorded in a separate rule.
- **Triage: fixed by a note only:** "The stop at a red arrow is required by TURN-RT-05 and TURN-LT-04."

### S2-063. Note claims a 'stronger wording' where both passages are equally strong

*note* · minor · medium confidence

The note says "The stronger wording is recorded." However, 10.101 ("may not turn right", REQUIREMENT) and 12.11 ("Do not turn", INSTRUCTION) both map to MUST NOT. The real difference is scope: 10.101 covers right turns only, while 12.11 covers every turn. The note mixes up strength with scope, and the rule takes its general scope from 12.11.

- Fix: Change the note to: "10.101 forbids right turns at a red arrow ('may not', REQUIREMENT); 12.11 forbids any turn at a red arrow ('Do not turn', INSTRUCTION). Both are MUST NOT; the general scope of 12.11 is used, and force REQUIREMENT follows 10.101."
- **Triage: fixed as proposed.** The note now describes the difference as one of scope.

## TURN-SIGNL-03: Left turn on red, one-way to one-way

> WHEN facing a red light AND turning from a one-way street onto a one-way street AND the DRIVER has stopped AND has yielded to other vehicles, PEDESTRIANS and BICYCLISTS who have a green light AND it is safe, the DRIVER MAY turn left, UNLESS a sign prohibits the turn.

### S2-064. "Look both ways" is left out of the rule and only mentioned in the note

*completeness* · minor · medium confidence

10.125 says: "…Yield to other vehicles, pedestrians, or bicyclists who have a green light. Look both ways and turn when it is safe." The rule keeps the yield step and "it is safe" as conditions, but drops the explicit step "Look both ways". It appears only in the note ("10.125 also says to look both ways…"). The permission is therefore stated without one of the steps the handbook lists for this same situation.

- Fix: when: "facing a red light AND turning from a one-way street onto a one-way street AND the DRIVER has stopped AND the DRIVER has looked both ways AND the DRIVER has yielded to other vehicles, PEDESTRIANS and BICYCLISTS who have a green light AND it is safe". Update the statement to match, and remove the look-both-ways sentence from the note.
- **Triage: rejected.** a0 M3 put "look both ways" under "it is safe", with 10.125's wording in the note.

### S2-065. Note relies on another rule ID instead of standing alone

*note* · minor · medium confidence

The note says "The stop is required by TURN-LT-04." The instructions require each rule to stand on its own. A reviewer checking this rule against its own citations cannot verify that cross-reference. The stop condition is already justified by 12.6 ("A red traffic signal light means STOP"), so the cross-reference adds nothing.

- Fix: note: "The need to stop first is inferred from 12.6 (a red traffic signal light means STOP); 10.125 does not repeat it."
- **Triage: rejected.** A note may name another rule (CA overtaking allow list).

### S2-066. Subject missing in the yield fact

*grammar* · minor · low confidence

In the condition "AND the DRIVER has stopped AND has yielded to other vehicles…", the fact "has yielded…" has no subject. Each FACT joined by AND should be a complete fact on its own.

- Fix: Write "AND the DRIVER has yielded to other vehicles, PEDESTRIANS and BICYCLISTS who have a green light" in both the when and statement fields.
- **Triage: fixed.** Write "AND the DRIVER has yielded…" in SIGNL-01 and SIGNL-03.

## TURN-SIGNL-04: Yellow arrow

> WHEN facing a yellow arrow AND the DRIVER cannot stop safely or is already in the INTERSECTION, the DRIVER MUST cautiously complete the turn and pay attention to the next signal.

### S2-067. Lowercase 'or' mixed with AND leaves the condition's grouping ambiguous

*grammar* · minor · medium confidence

The condition reads "facing a yellow arrow AND the DRIVER cannot stop safely or is already in the INTERSECTION". The grammar only allows the keywords AND / OR to join FACTs, but here the disjunction is a lowercase "or". Read formally, it is unclear whether the yellow arrow applies to both alternatives. A parser could read it as (yellow arrow AND cannot stop safely) OR (already in the INTERSECTION), which would extend the rule to any driver in an intersection. The handbook ties both alternatives to the yellow arrow, 12.20: "A yellow arrow means… If you cannot stop safely or you are already in the intersection, cautiously complete your turn."

- Fix: Write the disjunction with the OR keyword, and make each FACT carry the yellow arrow so grouping cannot be misread. when: "facing a yellow arrow AND the DRIVER cannot stop safely OR facing a yellow arrow AND the DRIVER is already in the INTERSECTION"; statement: "WHEN facing a yellow arrow AND the DRIVER cannot stop safely OR facing a yellow arrow AND the DRIVER is already in the INTERSECTION, the DRIVER MUST cautiously complete the turn and pay attention to the next signal."
- **Triage: rejected.** CA overtaking a0 M2 joins alternatives inside an AND chain with a lowercase "or"; set again at a0 M8.

## TURN-SIGNL-05: Flashing yellow arrow

> WHEN facing a flashing yellow arrow AND the DRIVER has yielded to oncoming traffic, the DRIVER MAY turn left with caution.

### S2-068. Commanded yield is reduced to a condition of a mere permission

*strength* · major · medium confidence

12.28 grants permission ("You can turn") and also gives a plain command: "Proceed to turn left after yielding to oncoming traffic and proceed with caution." Under the instructions, a plain command is INSTRUCTION force with modal MUST. The rule instead puts the yield into the `when` of a plain MAY rule: "WHEN facing a flashing yellow arrow AND the DRIVER has yielded to oncoming traffic, the DRIVER MAY turn left with caution." A MAY rule says only what is allowed when its condition holds. It does not forbid turning left without yielding, so the obligation to yield is lost. The note admits the command but does not carry it into the rule. "Proceed with caution" is likewise a command, yet it appears only as part of a permitted action.

- Fix: Either change the modal to MAY ONLY ("WHEN facing a flashing yellow arrow AND the DRIVER has yielded to oncoming traffic, the DRIVER MAY ONLY turn left with caution."), or better, split the rule in two. Rule A, force PERMISSION, modal MAY: "WHEN facing a flashing yellow arrow, the DRIVER MAY turn left." Rule B, force INSTRUCTION, modal MUST: "WHEN facing a flashing yellow arrow AND turning left, the DRIVER MUST yield to oncoming traffic and proceed with caution." Keep vague term "with caution" in Rule B. Cite 12.27 and 12.28 for both rules.
- **Triage: rejected.** It re-raises a0 M3 (no companion rules); no new evidence.

## TURN-SIGNL-06: Green arrow: protected turn

> WHEN facing a green arrow, the DRIVER MAY make a protected turn in the direction the arrow points.

### S2-069. "protected turn" is a key term but is neither defined nor capitalised

*vocabulary* · minor · medium confidence

The action "make a protected turn in the direction the arrow points" depends on what "protected turn" means, but the term is lowercase and has no vocabulary entry. Its meaning appears only in the note ("Oncoming vehicles are stopped by a red light."). The handbook explains it in the cited block, 12.34: "The green arrow allows you to make a protected turn. Oncoming vehicles are stopped by a red traffic signal light." A driving model reading only the statement cannot tell what makes the turn "protected", for example that oncoming traffic is held. This is the kind of key term the instructions say should be defined.

- Fix: Add the vocabulary entry {"term": "PROTECTED TURN", "definition": "A turn made on a green arrow while oncoming vehicles are stopped by a red traffic signal light.", "evidence": ["12.34"]}. Change the action to "make a PROTECTED TURN in the direction the arrow points". The statement becomes "WHEN facing a green arrow, the DRIVER MAY make a PROTECTED TURN in the direction the arrow points."
- **Triage: ignored.** "Protected turn" is the handbook's phrase, and the note gives its meaning.

## TURN-SIGNL-07: Turn prohibition signs

> WHEN a regulatory sign prohibits a turn, the DRIVER MUST NOT make the prohibited turn.

### S2-070. No U-Turn sign left out of the note, and 'a turn' does not clearly cover U-turns

*clarity* · minor · medium confidence

The note lists the prohibiting signs as "'No Left Turn', 'No Right Turn', 'No Turns', or a red circle with a red line through a turn arrow". It leaves out the first sign in the chart, 12.89: "No U-Turn". The topic covers U-turns. The rule's lowercase "a turn" could be read as left and right turns only, so a reader may not know that the No U-Turn sign falls under this rule.

- Fix: Change `when` to "a regulatory sign prohibits a left turn, a right turn or a U-turn" and `action` to "make the prohibited turn or U-turn". Change the note to: "Regulatory signs shown in the sign chart (12.89): 'No U-Turn', 'No Left Turn', 'No Right Turn' (red circle with a red line through the arrow) and 'NO TURNS'. 12.73 explains that the picture inside the red circle shows what you cannot do."
- **Triage: fixed by a note only.** SIGNL-07's note adds: "The No U-Turn sign is TURN-UT-06."

## TURN-SIGNL-08: Turn-only lane sign

> WHEN a lane-use sign shows that the DRIVER's lane is for turning only, the DRIVER MUST turn in the direction the sign shows.

### S2-071. Rule generalises a single left-turn ONLY sign to every turn-only sign

*unsupported generalisation* · minor · medium confidence

The rule covers any sign showing that "the DRIVER's lane is for turning only", in any direction. The only support is the chart in 12.89, which shows one sign of this kind: a left-turn arrow with the word "ONLY". No right-turn-only sign appears. 12.85 says only that white rectangular signs "Communicates many important rules you must obey." Nothing in these blocks says that the sign applies to a lane. Reading the left-turn ONLY sign as a lane-use sign, and extending it to right turns, is the extractor's inference.

- Fix: Either narrow the condition to what the chart shows: when: "a white regulatory sign shows a left-turn arrow with the word 'ONLY' for the DRIVER's lane", action: "turn left". Or keep the general wording and add to the note: "The chart shows only a left-turn ONLY sign; its application to a lane and to other turn directions is inferred."
- **Triage: fixed by a note only.** SIGNL-08's note says the chart shows only a left-turn ONLY sign, so other directions are inferred.

### S2-072. Singular 'the direction' does not handle the two-arrow sign the note mentions

*ambiguity* · minor · medium confidence

The note says the chart "also shows a lane-use sign with a left-turn arrow and a U-turn arrow". That sign shows two permitted movements and carries no 'ONLY'. The action "turn in the direction the sign shows" assumes a single direction. A model meeting the two-arrow sign cannot tell whether that sign triggers this rule, or which of the two movements is required.

- Fix: Change the action to "make only a turn that the sign shows". Or state that the rule covers only single-arrow 'ONLY' signs, and drop the two-arrow sign from the note or treat it in a separate rule.
- **Triage: fixed by a note only.** The note says the two-arrow sign allows either movement from that lane.

### S2-073. 'lane-use sign' is a key term used without a definition

*vocabulary* · minor · medium confidence

The condition depends on the phrase "a lane-use sign". It is written in lowercase and has no vocabulary entry. The cited blocks never use or define the phrase. A checker cannot tell which signs count: overhead lane signs, roadside signs, or the white 'ONLY' sign in the chart.

- Fix: Describe the sign directly, as "a white regulatory sign with a turn arrow and the word 'ONLY' placed over or beside the DRIVER's lane". Alternatively, add a vocabulary entry LANE-USE SIGN with evidence ["12.89"] and write it in capitals in the rule.
- **Triage: rejected.** A sign named by its meaning needs no entry (MTO turning allow list).

## TURN-SIGNL-09: Multiple turn lanes

> WHEN signs or arrows indicate that a turn can be made from or end in more than one lane, the DRIVER MAY turn from or end the turn in any of the indicated lanes.

### S2-074. Ambiguous 'arrows' not flagged or explained

*clarity* · minor · low confidence

The condition "signs or arrows indicate that a turn can be made from or end in more than one lane" does not say whether "arrows" means pavement markings, arrows on overhead lane-use signs, or traffic-signal arrows. A driving model needs to know what to look for. 10.142 says only: "there may be signs or arrows that indicate you can turn from or end in more than one lane", so the handbook does not settle it either. The rule neither resolves this nor records it in `note`.

- Fix: Add to note: "The handbook (10.142) does not specify whether 'arrows' are pavement markings, lane-use sign arrows or signal arrows; read as any of these that marks the lanes permitted for the turn."
- **Triage: ignored** (low confidence; the handbook does not settle it).

## TURN-SIGNL-10: Left turn yield on green sign

> WHEN turning left on a solid green light AND a left-turn-yield-on-green sign is posted, the DRIVER MUST yield to oncoming traffic before turning.

### S2-075. "to oncoming traffic" is not shown by the cited sign

*faithfulness* · minor · medium confidence

The action reads "yield to oncoming traffic before turning". The only support is the sign image in 12.89, which reads "LEFT TURN YIELD ON GREEN" above a green circle. The sign does not say whom to yield to. Block 12.85 ("Communicates many important rules you must obey") only supports the force. Naming oncoming traffic as the party to yield to is an interpretation, not something the cited blocks show, and the note does not flag it as inferred.

- Fix: Either keep the sign's wording, with action "yield before turning" and statement "WHEN turning left on a solid green light AND a left-turn-yield-on-green sign is posted, the DRIVER MUST yield before turning.", or keep "to oncoming traffic" and add to the note: "The sign does not name whom to yield to; 'oncoming traffic' is inferred from the usual meaning of the sign."
- **Triage: fixed by a note only, as proposed** (the party to yield to is inferred).

## TURN-UT-02: U-turn across a double yellow line

> WHEN there is a single set of double yellow lines, the DRIVER MAY make a U-TURN across the double yellow lines.

### S2-076. Cited diagram shows a divided-road ending, not a U-turn across a single set of double yellow lines

*citation* · minor · medium confidence

The rule permits a U-turn "across the double yellow lines" when "there is a single set of double yellow lines". Figure 10.9 does not show that. It shows a painted median outlined by double yellow lines ("END DIVIDED ROAD" sign), and the car turns beyond the point where the lines end. Its alt text is "Double Solid Yellow Lines. End Divided Road Sign and U-Turn OK Sign". The image illustrates the two-sets / divided-road case, where the U-turn is made after the marking ends, not across it. The note's description ("a car making a U-turn where the double yellow lines end") admits this, but citing the figure as evidence implies it supports crossing a single set. That could mislead a checker.

- Fix: Remove "10.9" from evidence, leaving ["10.8", "10.12", "10.127", "10.128"]. Replace the note's first sentence with: "Figure 10.9 shows a U-turn made where a divided road (two sets of double yellow lines) ends; it does not show a U-turn across a single set and is not cited."
- **Triage: rejected.** The figure, with its U-TURN OK sign, fits the U-turn permission, and CA overtaking PASS-MARK-02 cites it.

### S2-077. Key marking term left lowercase and worded differently from the handbook

*vocabulary* · minor · low confidence

The rule says "a single set of double yellow lines". The governing block 10.8 names the marking "double solid yellow lines", and the rule's whole distinction (one set may be crossed, two sets may not, per the note) depends on what this marking is. The phrase is lowercase and undefined, so it is unclear whether a solid-and-broken yellow pair counts.

- Fix: Add a vocabulary entry, e.g. DOUBLE SOLID YELLOW LINES: "Two parallel solid yellow lines marked between lanes of opposing traffic", with evidence ["10.8"]. Then set when to "there is a single set of DOUBLE SOLID YELLOW LINES" and action to "make a U-TURN across the DOUBLE SOLID YELLOW LINES", and update the statement to match.
- **Triage: rejected.** Lowercase marking names are allowed; the CA overtaking gold set has no such entry.

## TURN-UT-03: U-turn in a residential district

> WHEN in a residential district AND no vehicles are approaching within 200 feet, the DRIVER MAY make a U-TURN.

### S2-078. Drops "you": unclear what vehicles must not be approaching

*fidelity* · minor · medium confidence

The handbook says 10.129: "…if no vehicles are approaching you within 200 feet." The rule says "no vehicles are approaching within 200 feet" and leaves out "you". It no longer says that the 200 feet is measured from the turning vehicle, or that the condition is about traffic coming toward the driver.

- Fix: when: "in a residential district AND no vehicles are approaching the DRIVER within 200 feet"; statement: "WHEN in a residential district AND no vehicles are approaching the DRIVER within 200 feet, the DRIVER MAY make a U-TURN."
- **Triage: fixed as proposed.**

## TURN-UT-04: U-turn at an intersection on green

> WHEN at an INTERSECTION AND facing a green light or green arrow, the DRIVER MAY make a U-TURN, UNLESS a sign prohibits U-TURNS.

### S2-079. Exception paraphrased more broadly than the handbook's NO U-TURN sign

*fidelity* · minor · medium confidence

The rule's exception reads "a sign prohibits U-TURNS", but the handbook names one specific sign: 10.130: "…unless a NO U-TURN sign is posted." The paraphrase is vaguer than the source. A model could read other signs, such as a No Left Turn sign, as also prohibiting U-turns, which this block does not say. It also drops the concrete sign the model must recognize, which the note then has to supply.

- Fix: Set unless to "a NO U-TURN sign is posted". Set statement to "WHEN at an INTERSECTION AND facing a green light or green arrow, the DRIVER MAY make a U-TURN, UNLESS a NO U-TURN sign is posted."
- **Triage: rejected.** a0 G1 names signs by meaning (MTO turning a0 G1); the sign name is in the note.

## TURN-UT-05: U-turn at a divider opening

> WHEN on a divided highway AND a center divider opening is provided, the DRIVER MAY make a U-TURN through the opening.

### S2-080. Note only cross-references other rules and explains nothing

*note* · minor · low confidence

The note reads "See TURN-MARK-02 and TURN-UT-08." It does not say what those rules contain or how they relate to this permission. A checker reviewing this rule alone cannot use it, and the rule is meant to stand on its own. The note would be more useful if it said that the permission comes from the list introduced by 10.127 ("You may make a U-turn:") and its item 10.131 ("On a divided highway if a center divider opening is provided."). It could also mention that the signal and lane requirement in 10.127 is a separate rule.

- Fix: Replace the note with: "Permission from the list introduced in 10.127 ('You may make a U-turn:'), item 10.131. The requirement in 10.127 to signal and use the left turn lane or far-left lane is a separate rule."
- **Triage: rejected.** A note may name another rule.

## TURN-UT-06: No U-turn sign

> WHEN a sign prohibits U-TURNS, the DRIVER MUST NOT make a U-TURN.

### S2-081. Note attributes 'Never' to the wrong block

*note* · minor · high confidence

The note says "10.133 says 'Never'". In fact the word comes from the list's lead-in: 10.132: "Never make a U-turn:". Block 10.133 only gives the list item: "Where a NO U-TURN sign is posted." A checker following the note would look in the wrong block.

- Fix: Change note to: "The NO U-TURN sign (12.72, 12.89) is a red circle with a red line through a U-turn arrow. It is a regulatory sign, and 10.132–10.133 say 'Never make a U-turn … Where a NO U-TURN sign is posted'."
- **Triage: fixed.** The note attributes "Never" to 10.132–10.133, keeping the sign by meaning in the statement.

### S2-082. Condition paraphrases the handbook's named sign loosely

*wording* · minor · medium confidence

The condition is "a sign prohibits U-TURNS". The handbook names a specific sign: 10.133: "Where a NO U-TURN sign is posted". The figures 12.72 and 12.89 show the sign and label it "No U-Turn". The generic wording leaves open which signs count. It also does not keep the handbook's phrase "posted".

- Fix: Set when to "a NO U-TURN sign is posted". The statement becomes: "WHEN a NO U-TURN sign is posted, the DRIVER MUST NOT make a U-TURN."
- **Triage: rejected** (as S2-079).

## TURN-UT-13: Turn around when going the wrong way

> WHEN the DRIVER has entered a roadway against traffic, shown by do-not-enter or wrong-way signs or by road reflectors shining red in the headlights at night, the DRIVER MUST back out or turn around when it is safe.

### S2-083. Optional cues are written as part of the condition and narrow the rule

*condition* · minor · medium confidence

The rule's `when` is "the DRIVER has entered a roadway against traffic, shown by do-not-enter or wrong-way signs or by road reflectors shining red in the headlights at night". This can be read as applying only when one of those cues is present. The handbook makes the instruction depend only on having entered against traffic, and gives the cues as possible signs of it. 12.70: "If you enter a roadway against traffic, DO NOT ENTER and WRONG WAY signs may be posted. When it is safe, back out or turn around." Signs "may be posted", so they are not always there. A driving model could wrongly conclude that it need not turn around when it is going the wrong way but sees no sign or red reflector.

- Fix: Set when to "the DRIVER has entered a roadway against traffic" and update the statement to match: "WHEN the DRIVER has entered a roadway against traffic, the DRIVER MUST back out or turn around when it is safe." Move the cues to the note: "Handbook says DO NOT ENTER and WRONG WAY signs may be posted, and at night road reflectors shining red in the headlights show the driver is going the wrong way; these are indicators, not conditions."
- **Triage: fixed as proposed.** The cues move to the note.

## TURN-YLD-01: Yield to pedestrians when turning

> WHEN turning, the DRIVER MUST yield to PEDESTRIANS in a CROSSWALK.

### S2-084. 10.114 supports a broader, context-specific statement than the rule

*citation* · minor · medium confidence

10.114 is about entering a two-way center left turn lane: "Enter a two-way center left turn lane within 200 feet of the turn. … Always yield to pedestrians." It is not limited to pedestrians "in a CROSSWALK", and its situation is entering the center turn lane, not the turn itself. Citing it for "yield to PEDESTRIANS in a CROSSWALK" when turning mixes two different rules. That rule belongs with a center-left-turn-lane rule. The intro 10.111 ("To turn left:") is cited only to carry 10.114.

- Fix: Remove 10.114 and 10.111 from the evidence. If wanted, write a separate rule: "WHEN entering a two-way center left turn lane, the DRIVER MUST yield to PEDESTRIANS.", with evidence ["10.111", "10.114"]. Drop the 10.114 part of the note.
- **Triage: rejected.** 10.114 states the same pedestrian yield for left turns, with 10.111 as its list intro.

### S2-085. General right-of-way blocks cited for a turning rule

*citation* · minor · medium confidence

12.94 ("Pedestrians always have the right-of-way") and 12.136 ("Pedestrians have the right-of-way in marked or unmarked crosswalks. If there is a limit line … stop at the limit line") are general right-of-way statements about intersections and crosswalks. They do not mention turning. They support a general pedestrian right-of-way rule, not this turning-specific one. 12.136 also contains a separate limit-line rule.

- Fix: Reduce the evidence to ["10.105"]. Optionally keep 12.136 and say in the note that it states the general crosswalk right-of-way. Remove the 12.94 reference from the note or mark it as background only.
- **Triage: rejected.** The general right-of-way blocks state the same duty and may stay as support.

## TURN-YLD-02: Left turn: yield to dangerous approaching traffic

> WHEN turning left at an INTERSECTION, the DRIVER MUST check for PEDESTRIANS and give the RIGHT-OF-WAY to any PEDESTRIAN or approaching vehicle that is close enough to be dangerous.

### S2-086. Danger qualifier may be read as limiting yielding to pedestrians

*ambiguity* · minor · medium confidence

The action reads "give the RIGHT-OF-WAY to any PEDESTRIAN or approaching vehicle that is close enough to be dangerous." A model could read "close enough to be dangerous" as applying to pedestrians too, so that it yields only to pedestrians who are close enough to be dangerous. The cited context block says 12.94: "…Pedestrians always have the right-of-way." The rule copies 12.97 faithfully, but it leaves this reading open and has no note to resolve it.

- Fix: Rewrite the action as "check for PEDESTRIANS and give the RIGHT-OF-WAY to any PEDESTRIAN, and to any approaching vehicle that is close enough to be dangerous". Add the note: "12.94 states that pedestrians always have the right-of-way, so the danger qualifier in 12.97 is read as applying to approaching vehicles."
- **Triage: fixed as proposed.**

## TURN-YLD-03: T intersection: through traffic first

> WHEN turning from the ending road at a T INTERSECTION without stop or yield signs, the DRIVER MUST yield to vehicles, BICYCLISTS and PEDESTRIANS on the through road.

### S2-087. 10.154 covers a different, narrower situation than the rule

*citation* · minor · medium confidence

The rule is limited to a "T INTERSECTION without stop or yield signs", which comes from 12.96. Cited block 10.154 does not mention signs. It describes a specific manoeuvre: 10.154: "Turn at a 'T' intersection from a one-way street onto a two-way street. Traffic going straight through the intersection has the right-of-way." It supports the general principle, but it neither establishes the no-signs condition nor is limited to it. The note cites 10.154 as equal support for the rule without saying this.

- Fix: Keep 10.154 only as supporting evidence and add to the note: "10.154 states the same right-of-way for a one-way-to-two-way T intersection, without reference to signs." Alternatively, remove 10.154 from evidence.
- **Triage: fixed by a note only, as proposed.**

### S2-088. T INTERSECTION definition lacks the handbook evidence that describes it

*vocabulary* · minor · medium confidence

T INTERSECTION is treated as self-defined (evidence []), but the handbook describes the through road in 12.96: "…on the through road (continuing to go straight)…" and defines intersection in 12.94: "An intersection is any place where one road meets another road." The definition also uses INTERSECTION in capitals, which is not among the vocabulary entries shown for this rule. The rule's phrases "ending road" and "through road" depend on this definition.

- Fix: Set T INTERSECTION evidence to ["12.94", "12.96"]. Change the definition to: "A place where one road ends at another road that continues straight through (the through road)."
- **Triage: rejected.** No block defines a T intersection, so the self-made definition with empty evidence stands (MTO overtaking ruling).

### S2-089. Actor narrowed to motor-vehicle drivers although the handbook binds bicyclists too

*actor* · minor · low confidence

12.92 says "Other vehicles, bicyclists, and pedestrians must wait for the person who has the right-of-way." The rule's actor is DRIVER, defined as "A person driving a motor vehicle". A bicyclist turning from the ending road is therefore not covered, and the note does not mention this.

- Fix: Add to the note: "12.92 applies the same duty to bicyclists and pedestrians on the ending road; this rule covers motor-vehicle drivers only."
- **Triage: ignored.** Bicyclists on the ending road are outside the driving model's actions.

## TURN-YLD-04: Blind pedestrians: right-of-way when turning

> WHEN turning AND a PEDESTRIAN using a guide dog or white cane is nearby, the DRIVER MUST give the PEDESTRIAN the RIGHT-OF-WAY.

### S2-090. 'nearby' condition is taken from the rationale, not the rule

*faithfulness* · minor · medium confidence

The rule applies only when the blind pedestrian "is nearby" and lists "nearby" as a vague term. In 12.139 the right-of-way is unconditional: "Pedestrians using guide dogs or white canes have the right-of-way at all times." The word "nearby" appears only in the reason the handbook gives for being careful: "…blind pedestrians rely on sound to know there is a vehicle nearby." Turning that reason into a limiting condition adds a vague threshold the handbook does not set. It also suggests the duty ends at some undefined distance.

- Fix: Set when: "turning AND a PEDESTRIAN using a guide dog or white cane is crossing or about to cross the DRIVER's path". Statement: "WHEN turning AND a PEDESTRIAN using a guide dog or white cane is crossing or about to cross the DRIVER's path, the DRIVER MUST give the PEDESTRIAN the RIGHT-OF-WAY." Keep a vague_terms entry for "about to cross" (no distance or timing given). Add to the note: "12.139 gives these pedestrians the right-of-way at all times; this rule scopes it to turning."
- **Triage: fixed.** The condition becomes "turning AND there is a PEDESTRIAN using a guide dog or white cane"; drop the vague term "nearby". 12.139's right-of-way holds "at all times".

## TURN-YLD-05: Entering a road from a driveway or alley

> WHEN entering a road from a driveway, alley or private road, the DRIVER MUST proceed with caution and yield to the traffic already occupying the lanes.

### S2-091. Driveway, alley and private-road condition is not supported by the cited blocks

*unsupported condition* · major · high confidence

The rule limits itself to "entering a road from a driveway, alley or private road". The only block stating the yield duty is general: 12.100: "When entering traffic, you must proceed with caution and yield to the traffic already occupying the lanes." No cited block ties that duty to driveways, alleys or private roads. "Private road" does not appear in any cited block at all. 13.164 mentions driveways and alleys only to allow crossing a sidewalk. As written, the rule narrows a general requirement and adds an unsupported situation. A driving model would not apply it to other cases of entering traffic, for example pulling out from a curb or shoulder.

- Fix: Set when: "entering traffic". Set statement: "WHEN entering traffic, the DRIVER MUST proceed with caution and yield to the traffic already occupying the lanes." Set title: "Entering traffic: yield to traffic in the lanes". If driveways or alleys are to be mentioned, do it only in the note, as examples, and drop "private road".
- **Triage: partly fixed.** Keep the reviewer's condition (a0 M9.3). The note says the rule applies 12.100's general entering-traffic duty to entering a road from a driveway, alley or private road.

### S2-092. 13.164 cited although it does not support the yield rule

*citation* · minor · high confidence

13.164 says: "An alley is any road no wider than 25 feet… You may drive on or cross a sidewalk to enter or exit a driveway or alley. The speed limit in an alley is 15 mph." It defines an alley, gives a separate permission and states a speed limit. It says nothing about proceeding with caution or yielding to traffic. The note itself says the block only "allows driving on or across a sidewalk", which is a separate PERMISSION rule.

- Fix: Set evidence to ["12.94", "12.100"]. Remove the 13.164 sentence from the note, or extract it as its own PERMISSION rule.
- **Triage: fixed as proposed.** Evidence becomes `12.94`, `12.100`; 13.164 stays in the note only.

## TURN-USER-02: Turning across light rail tracks

> WHEN about to turn across light rail tracks, the DRIVER MUST check for approaching LIGHT RAIL VEHICLES and complete the turn only when the traffic light indicates the DRIVER may proceed.

### S2-093. Traffic-light step is written as if every track crossing has a signal

*clarity* · minor · medium confidence

The action says "complete the turn only when the traffic light indicates the DRIVER may proceed", but the condition "about to turn across light rail tracks" does not say a traffic light is present. 13.31 says "Complete your turn only when the traffic light indicates you may proceed", which assumes a signalized turn. A model reading the rule at an unsignalized crossing cannot tell whether it may ever complete the turn there.

- Fix: Limit the signal part to signalized turns. Either split the rule, or rewrite the action: "check for approaching LIGHT RAIL VEHICLES and, where a traffic light controls the turn, complete the turn only when the traffic light indicates the DRIVER may proceed". Add a note: "13.31 assumes the turn is controlled by a traffic light."
- **Triage: fixed by a note only:** "13.31 assumes the turn is controlled by a traffic light."

### S2-094. LIGHT RAIL VEHICLE definition adds examples the blocks shown do not support

*vocabulary* · minor · low confidence

The self-defined entry gives "such as a light rail train, streetcar or trolley". The blocks shown only say "light rail vehicles" operating "On public roads" (13.27). Streetcars and trolleys are not mentioned there, so the definition widens the term beyond what its supporting blocks show.

- Fix: Define it as: "A rail vehicle that operates on tracks on public roads." Alternatively, cite the handbook block that names streetcars or trolleys, if one exists.
- **Triage: rejected.** LIGHT RAIL VEHICLE follows the CA overtaking gold set (a0 V2).

## TURN-BIKE-01: Bike lane use when turning

> WHEN driving on a road with a BIKE LANE, the DRIVER MUST NOT drive in the BIKE LANE, UNLESS preparing to turn AND within 200 feet of the INTERSECTION or turn.

### S2-095. Other listed exceptions are dropped, so lawful uses of the bike lane become prohibited

*completeness* · major · medium confidence

The statement "the DRIVER MUST NOT drive in the BIKE LANE, UNLESS preparing to turn AND within 200 feet…" reads as a full prohibition with turning as its only exception. The note says that 10.73–10.74 give other exceptions (parking where permitted, entering or leaving the road). The rule cites 10.72, "It is illegal to drive in a bicycle lane unless you are:", which introduces that whole list. Read on its own, the rule tells the model it must not enter the bike lane to park or to leave the road, which the handbook allows. Mentioning this only in the note does not fix the statement.

- Fix: Narrow the rule to the turning exception so it no longer claims a full prohibition. Write it as a PERMISSION: when "preparing to turn AND within 200 feet of the INTERSECTION or turn", "the DRIVER MAY drive in the BIKE LANE". Alternatively, keep MUST NOT and list every exception in `unless`: "preparing to turn AND within 200 feet of the INTERSECTION or turn, OR parking where permitted, OR entering or leaving the road".
- **Triage: rejected.** It re-raises a0 M4: only the topic's exceptions are stated, the others are in the note (CA overtaking a2 S2-048).

### S2-096. 13.115 cited although its text is about passing clearance

*citation* · minor · low confidence

13.115 says "When you cannot change lanes to pass a bicyclist, allow at least three feet…". Its only link to this rule is the closing words "Remember to:", which introduce the list that contains 13.119. None of its content supports a bike-lane or turning rule.

- Fix: Remove 13.115 from the evidence, keeping 13.119. If it stays only as the lead-in to 13.119, say so in the note.
- **Triage: rejected** (list intro; as S2-009).

### S2-097. "the INTERSECTION" has no antecedent and "or turn" is left loose

*clarity* · minor · low confidence

The phrase "within 200 feet of the INTERSECTION or turn" refers to a definite intersection that the condition never introduces. 10.75 says "within 200 feet of an intersection", while 10.91 and 13.119 measure the distance from the turn itself.

- Fix: Reword the exception as: "preparing to turn AND within 200 feet of the point where the turn begins". Add a note that 10.75 measures the distance from the intersection and 10.91/13.119 from the turn.
- **Triage: fixed.** The exception becomes "preparing to turn AND within 200 feet of the turn"; the note says 10.75 measures from the intersection (MTO turning `error_set.md`, "A referent that is unclear").

## TURN-BIKE-02: Check for cyclists before entering bike lane to turn

> WHEN entering a BIKE LANE to turn, the DRIVER MUST check the BLIND SPOTS for BICYCLISTS and enter only when it is safe.

### S2-098. Citation 13.115 is about passing a cyclist, not turning

*citation* · minor · medium confidence

13.115 says: "When you cannot change lanes to pass a bicyclist, allow at least three feet between your vehicle and the bicyclist… Remember to:". This is the three-feet passing rule, not checking for cyclists before entering a bike lane to turn. Its only link to this rule is that it introduces the list containing 13.117, and nothing in the rule draws on its content.

- Fix: Remove "13.115" from evidence. If 13.117 is kept, state in the note that it comes from the 'Passing a Bicyclist' list.
- **Triage: rejected** (list intro).

### S2-099. The 'enter only when safe' part rests on a passing-a-cyclist passage

*faithfulness* · minor · medium confidence

The clause "enter only when it is safe" is supported only by 13.117: "Only merge toward the curb or into the bike lane when it is safe." That item sits in the 'Passing a Bicyclist' section, not in the turning text. The turning passages (10.91: "You can drive in a bike lane within 200 feet from the turn. Check for bicyclists in your blind spots.") and 10.83 ("Check your blind spots before entering a bike lane.") only say to check blind spots. The rule therefore merges guidance from a different context without saying so.

- Fix: Replace the note with: "Combines 10.83 (check blind spots before entering a bike lane), 10.91 (right turns: check for bicyclists in blind spots when driving in the bike lane within 200 feet of the turn) and 13.117 (from 'Passing a Bicyclist': only merge into the bike lane when it is safe)." Alternatively, drop "and enter only when it is safe" and cite only 10.83, 10.88 and 10.91.
- **Triage: fixed as proposed**, with the note naming the three sources.

### S2-100. Note refers to another rule instead of explaining the sources

*note* · minor · medium confidence

The note is only "See TURN-BIKE-01." Rules must stand on their own, and the note should tell a checker what it needs to know. This rule is inferred from several places: a general bike-lane note, a right-turn step and a passing list. The turn steps in 10.88/10.91 are specific to right turns, while the rule says "to turn" generally.

- Fix: Rewrite the note to list the combined sources (as above). Also state that 10.91 appears under Right Turns and that the general wording rests on 10.83, which applies to any entry into a bike lane.
- **Triage: fixed** (merged with S2-099).

### S2-101. Plural BLIND SPOTS does not match vocabulary term BLIND SPOT

*vocabulary* · minor · low confidence

The vocabulary defines "BLIND SPOT", but the rule writes "BLIND SPOTS". The meaning is the same, but an exact-match check of terms will not find it.

- Fix: Write "check each BLIND SPOT for BICYCLISTS", or accept plural forms explicitly in the vocabulary convention.
- **Triage: rejected** (plurals).

## TURN-BIKE-03: Merge behind a cyclist to turn

> WHEN preparing to make a turn AND a BICYCLIST is in the path toward the turn, the DRIVER MUST merge safely behind the BICYCLIST.

### S2-102. Added condition 'in the path toward the turn' is not in the handbook and is not listed as vague

*vague terms* · minor · medium confidence

The rule's condition "a BICYCLIST is in the path toward the turn" is the extractor's own wording. 13.118 says only "Merge safely behind a bicyclist when preparing to make a turn." The phrase "in the path toward the turn" is undefined: it does not say whether it covers a cyclist ahead in the same lane, alongside in a bike lane, or on the side being turned toward. It is also missing from `vague_terms`. The block sits under "Passing a Bicyclist", which implies a cyclist beside or ahead of the vehicle on the side of the turn, but the rule does not say this.

- Fix: Set when to "preparing to make a turn AND a BICYCLIST is ahead of or beside the vehicle on the side of the turn" and add a note: "Listed under 'Passing a Bicyclist' (13.115 'Remember to:'); the handbook does not say where the cyclist is; the position is inferred." If the phrase is kept as worded, add the vague term {"term": "in the path toward the turn", "explanation": "position of the cyclist relative to the turn not specified"}.
- **Triage: partly fixed.** Add the vague term "in the path toward the turn" ("position of the BICYCLIST not given").

## TURN-BIKE-04: Cyclists turn like drivers

> WHEN making a left or right turn, the BICYCLIST MUST make the turn in the same way DRIVERS do, using turn lanes.

### S2-103. Hand signals dropped from the action

*completeness* · major · high confidence

The cited source block says 13.87: "Make left and right turns in the same way drivers do, using hand signals and turn lanes." The rule's action keeps only "using turn lanes" and leaves out hand signals. The note even says "13.87 also says to use hand signals". This splits one requirement into pieces and drops part of it. A model reading only the statement would not learn that a bicyclist must signal by hand when turning.

- Fix: Set action to "make the turn in the same way DRIVERS do, using hand signals and turn lanes". Set statement to "WHEN making a left or right turn, the BICYCLIST MUST make the turn in the same way DRIVERS do, using hand signals and turn lanes." Remove "13.87 also says to use hand signals" from the note.
- **Triage: rejected.** It re-raises a0 S2 (human hand signals out of scope).

## TURN-BIKE-05: Cyclists may use the left turn lane

> WHEN making a left turn, the BICYCLIST MAY use the left turn lane.

### S2-104. Rule drops the one-way street context of its only source block without a note

*scope* · minor · medium confidence

The rule's only citation is example 5, on turning between one-way streets. 10.150 reads: "5. Left turn from a one-way street onto a one-way street. Start the turn from the far-left lane. Bicyclists can legally use the left turn lane for their left turns." The rule applies the permission to every left turn ("WHEN making a left turn"). The sentence itself reads as general, so the wider reading is plausible. Still, the cited block supports it only inside the one-way-to-one-way example, and the note does not mention this. A checker cannot tell that the wider scope is an inference.

- Fix: Add a note: "The permission appears in the example for a left turn from a one-way street onto a one-way street (10.150); the sentence is worded generally, so it is applied to all left turns." If a general statement appears elsewhere in the handbook, cite that block as well.
- **Triage: fixed by a note only, as proposed.**

## TURN-BIKE-06: Slower bicyclists keep right, except to turn

> WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn.

### S2-105. Statement drops the non-turning exceptions it admits exist

*completeness* · major · medium confidence

The statement says the bicyclist "MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn." The rule's own note says that 13.102, 13.104, 13.105 and 13.107 list further exceptions to the same requirement in 13.101 ("…must ride as close as possible to the right curb or edge of the road, unless:"): passing, avoiding a hazard, a lane too narrow to share, and a one-way road with two or more lanes. Read on its own, the statement tells a slower bicyclist to keep right while passing or avoiding a hazard, which the handbook does not require. The instructions say to "Include each rule's conditions and exceptions with it as one entry". Leaving exceptions out because they fall outside the topic turns a qualified requirement into a broader one. A note does not fix a wrong statement.

- Fix: Add all the listed exceptions to `unless` and cite their blocks. unless: "passing another vehicle OR preparing to make a left turn OR avoiding a hazard OR the lane is too narrow to share OR approaching a right turn OR riding on a one-way road with two or more lanes". Add 13.102, 13.104, 13.105 and 13.107 to evidence. Change the note to: "Only the turn exceptions concern the topic; the others are included so the requirement is not overstated."
- **Triage: rejected** (as S2-095).

### S2-106. "as close as possible" not listed as vague

*vague terms* · minor · medium confidence

The action "ride as close as possible to the right curb or edge of the road" sets no distance and leaves the judgement to the rider. Yet `vague_terms` is empty. "slower than the flow of traffic" is also left open: no speed margin is given.

- Fix: Set vague_terms to [{"term":"as close as possible","explanation":"no distance from the curb or edge given"},{"term":"slower than the flow of traffic","explanation":"no speed difference given"}].
- **Triage: partly fixed.** Add "as close as possible" ("no distance given"), as in CA overtaking PASS-USER-14; not "slower than the flow of traffic".

## TURN-RAB-01: Right turn at a multi-lane roundabout

> WHEN turning right at a ROUNDABOUT with multiple lanes, the DRIVER MUST choose the right lane and exit in the right lane.

### S2-107. "the right lane" could be read as "the correct lane"

*clarity* · minor · low confidence

The action says "choose the right lane and exit in the right lane". This copies 12.112: "Turn right (yellow car): Choose the right lane and exit in the right lane." The lead-in 12.111 says "choose your entry or exit lane based on your destination", so in a sentence about choosing lanes "right lane" can also be read as "correct lane". The rule should say plainly that the lane meant is the right-hand (rightmost) lane, which the image 12.115 shows. It should also say "enter" rather than "choose", so the action describes driving the model can do.

- Fix: action: "enter the ROUNDABOUT in the right-hand lane and exit in the right-hand lane"; statement: "WHEN turning right at a ROUNDABOUT with multiple lanes, the DRIVER MUST enter the ROUNDABOUT in the right-hand lane and exit in the right-hand lane."
- **Triage: rejected.** "The right lane" is 12.112's wording.

## TURN-RAB-02: Left turn at a multi-lane roundabout

> WHEN turning left at a ROUNDABOUT with multiple lanes, the DRIVER MUST enter in the left lane and continue driving counter-clockwise until reaching the exit in the chosen direction.

### S2-108. Exit is described as 'the exit in the chosen direction' rather than the left exit

*clarity* · minor · medium confidence

The rule's condition already fixes the manoeuvre as a left turn, yet the action ends with "until reaching the exit in the chosen direction". This copies 12.114 ("…until you reach the exit in the direction you choose") but leaves the target exit open for a model reading the rule alone. The figure 12.119 ("blue car turning left") shows the car going about three-quarters of the way around and leaving by the exit to the driver's left. Saying so makes the rule concrete.

- Fix: action: "enter in the left lane and continue driving counter-clockwise until reaching the exit to the left"; statement: "WHEN turning left at a ROUNDABOUT with multiple lanes, the DRIVER MUST enter in the left lane and continue driving counter-clockwise until reaching the exit to the left."
- **Triage: fixed as proposed.**

### S2-109. Exit-lane choice from 12.111 is left out

*completeness* · minor · low confidence

12.111 says "choose your entry or exit lane based on your destination. This is shown in the image below." The rule gives only the entry lane, and its note says the car circles on the inner lane and exits to the left. It says nothing about which lane the driver leaves the roundabout from, so part of the lane choice the cited blocks describe is missing.

- Fix: If the image 12.119 shows the car leaving from the inner lane, add that to the action, for example "...until reaching the exit to the left, exiting from the left lane". Otherwise add to the note: "The image does not clearly show which exit lane is used."
- **Triage: fixed by a note only:** "The image does not clearly show which exit lane is used."

## TURN-RAB-03: Signal when exiting a roundabout

> WHEN changing lanes in a ROUNDABOUT OR exiting a ROUNDABOUT, the DRIVER MUST signal.

### S2-110. Title omits the lane-change half of the rule

*wording* · minor · medium confidence

The title is "Signal when exiting a roundabout", but the rule also covers changing lanes inside a roundabout ("changing lanes in a ROUNDABOUT OR exiting a ROUNDABOUT"), as does the source, 12.109: "Signal when you change lanes or exit." The title therefore describes only part of the rule.

- Fix: Change the title to "Signal when changing lanes in or exiting a roundabout".
- **Triage: fixed as proposed.**

## No findings (24 rules)

TURN-SIG-03, TURN-SIG-04, TURN-RT-02, TURN-RT-06, TURN-RT-08, TURN-RT-10, TURN-RT-12, TURN-LT-02, TURN-LT-05, TURN-LT-12, TURN-LT-13, TURN-CTL-03, TURN-GEN-01, TURN-GEN-02, TURN-GEN-04, TURN-UT-01, TURN-UT-07, TURN-UT-08, TURN-UT-09, TURN-UT-10, TURN-UT-11, TURN-UT-12, TURN-USER-01, TURN-USER-03
