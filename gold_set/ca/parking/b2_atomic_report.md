# Atomic check (stage 2): gold_set/ca/parking/b1_format.json

Judge: anthropic/claude-opus-5-5 · run folder: `runs\20261130-224304-check-atomic-parking-b2` (requests, responses, findings.jsonl, triage.csv) · 37 rules checked, 0 failed calls · $0.8062

Skipped 27 rules already checked: identical to a rule in `gold_set/ca/parking/a1_format.json` (ignoring id and number), with the same vocabulary entries. PARK-GEN-02, PARK-GEN-05, PARK-GEN-07, PARK-GEN-08, PARK-PAR-04, PARK-PAR-07, PARK-HILL-01, PARK-HILL-05, PARK-CURB-05, PARK-CURB-07, PARK-PROH-01, PARK-PROH-02, PARK-PROH-03, PARK-PROH-04, PARK-PROH-05, PARK-PROH-06, PARK-PROH-09, PARK-PROH-11, PARK-PROH-12, PARK-PROH-13, PARK-PROH-14, PARK-NOSTP-03, PARK-NOSTP-04, PARK-EMER-02, PARK-EMER-04, PARK-EMER-11, PARK-EMER-12

**38 findings** (3 major, 35 minor) in 22 rules.

**Proposed triage:** each finding has a **Proposed triage** line after its fix. The decisions follow the CA parking triage records: the a0–a3 and b0 reports, `allow_list.md` and `error_set.md`. The triage was accepted as proposed. The fixes have been applied to `b2_atomic.json`, which started as an exact copy of `b1_format.json`: GEN-03, GEN-06, HILL-02, HILL-06, EMER-09 and EMER-10 changed. Stage 1 on `b2_atomic.json` passes all 8 checks with no format errors (64 rules, 6 vocab terms).
- 6 findings, all minor, are proposed for a fix:
  - a citation added: S2-001 (GEN-03 cites 11.15);
  - a citation removed: S2-014 (HILL-06 drops figure 11.21);
  - an action reworded: S2-011 (HILL-02's manual-transmission alternative in brackets);
  - notes: S2-004 (GEN-06), S2-030 (EMER-09, correcting b0 m2's wording) and S2-031 (EMER-10).
- 32 findings are proposed for rejection. 21 of them re-raise an a0–a3 or b0 decision without new evidence.
- All 3 major findings re-raise settled decisions and are proposed for rejection: S2-016 (CURB-03's "only", a0 M5, a2 S2-029), S2-020 (PROH-10, a0 G1, a2 S2-046) and S2-025 (EMER-01's inferred exception, a3 S3-005).
- No rule is added or removed, and no id changes.

## PARK-GEN-03: Signal before pulling to or away from the curb

> WHEN about to pull next to the curb or away from the curb, the DRIVER MUST signal.

### S2-001. Note relies on block 11.15, which is not cited

*citation* · minor · medium confidence

The note says 11.19 makes the driver repeat "steps 1 and 2", namely "the traffic check (11.15) and the signal (11.16)". It uses 11.15 to identify which steps are meant, but 11.15 is not in `evidence`. A checker cannot confirm from the cited blocks that "step 2" is the signal. 11.19 says only: "Repeat steps 1 and 2 to pull away from the curb."

- Fix: Add "11.15" to `evidence`, so that the mapping of steps 1 and 2 to the traffic check and the signal can be checked.
- **Proposed triage: fix as proposed.** The note's reading of 11.19's "steps 1 and 2" rests on 11.15 being the list's first item, as PAR-03's condition rests on the neighbouring steps it cites (a2 S2-015). Evidence: 9.28, 9.33, 9.37, 11.14, 11.15, 11.16, 11.19.

### S2-002. MUST for pulling away rests only on a step in the backing procedure

*strength* · minor · low confidence

The only general statement about pulling next to or away from the curb is advice: 9.33/9.37: "You should signal: … Before pulling next to the curb or away from the curb." 9.28 ("Always signal when you … stop") is a command, but it covers stopping, not pulling away. The imperative wording for pulling away comes only from the straight-line backing procedure (11.14: "To back up in a straight line:"; 11.19: "Repeat steps 1 and 2 to pull away from the curb"). That is a step in a parking manoeuvre, not a general command. Raising every pull-away from the curb to MUST stretches the handbook's general "should". The note does disclose this, which makes it borderline.

- Fix: Either keep MUST and add to the note: "The command for pulling away appears only within the straight-line backing procedure; the general list (9.33/9.37) uses 'should'." Or split the rule. Keep MUST for pulling next to the curb (evidence 9.28, 11.16). Make pulling away SHOULD, with force ADVICE (evidence 9.33, 9.37), adding 11.19 as context in the note.
- **Proposed triage: rejected.** Re-raises a0 M7.1 and a2 S2-004 (`allow_list.md`: GEN-03 keeps MUST for pulling away from the curb). No new evidence.

### S2-003. Kind of signal left unspecified

*clarity* · minor · low confidence

The action "signal" does not say which signal or which direction. 11.16 specifies "Activate the turn signal … Cancel the turn signal once completed." A driving model reading only this rule would not know to use the turn signal, or to cancel it afterwards.

- Fix: action: "activate the turn signal, and cancel it once the manoeuvre is completed"; update `statement` to match.
- **Proposed triage: rejected.** "signal" is 9.28's and 9.37's own word. Cancelling the turn signal belongs to the straight-line backing exercise, which is out of scope apart from its signal step (a0 M9.9). Low confidence.

## PARK-GEN-06: Look before opening the door after parking

> WHEN the vehicle is parked AND the DRIVER is about to open the door or exit, the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows, turning only the head and not the whole body or the steering wheel, look carefully for passing vehicles, bicycles and motorcycles, and exit only when safe.

### S2-004. Parallel-parking step generalised to all parking without a note

*note* · minor · low confidence

The exit steps come from 11.12, which sits under "Parking > Parallel Parking": "Turn off your vehicle and set the parking brake. Before you exit your vehicle, look carefully for passing vehicles, bicycles, and motorcycles. Exit when safe." The rule applies them to any parked vehicle ("WHEN the vehicle is parked"). That broader reading is reasonable, because the door checks in 15.33 and 13.40 are general. But the note does not say that the 11.12 part comes from the parallel-parking procedure and has been extended to all parking.

- Fix: Add to note: "11.12 appears in the parallel-parking procedure; it is applied here to exiting after any parking because 15.25/15.33 and 13.40 state the door checks generally."
- **Proposed triage: fix as proposed, shortened.** The rule applies 11.12's checks after any parking, a reading the note should state (`error_set.md`: "An inference or reading not stated in the note"). The note adds: "11.12 is in the parallel-parking steps; the rule applies after any parking because 15.33 and 13.40 give the door checks generally."

### S2-005. Merged rule drops the 'next to traffic' condition of the motorcyclist check

*faithfulness* · minor · low confidence

The note cites 13.40 as the source of the motorcyclist check, but the rule leaves out its condition: 13.40: "Check for motorcyclists before you open your door next to traffic." The rule's action mentions motorcycles only through the 11.12 wording. Nothing in the rule shows the 13.40 condition, so the rule looks like it fully states 13.40 when it does not. This does not change behaviour, because 11.12 already requires looking for motorcycles before every exit, but it is imprecise.

- Fix: Either mention it in the note ("13.40 adds the condition 'next to traffic'; the check is already required in every case by 11.12"), or drop 13.35/13.40 from evidence, since 11.12 alone supports the motorcycle check.
- **Proposed triage: rejected.** 11.12 asks for the motorcycle check before every exit, which contains 13.40's narrower case (next to traffic). The judge agrees the meaning does not change. Low confidence.

## PARK-PAR-01: Choose a long enough space and signal

> WHEN about to PARALLEL PARK, the DRIVER MUST look for a space at least three feet longer than the vehicle and, once a space is found, turn on the signal to show the plan to park.

### S2-006. Two separate actions with different triggers combined in one rule

*rule splitting* · minor · medium confidence

The action joins two obligations that apply at different moments: choosing a space ("look for a space at least three feet longer than the vehicle") and signalling ("once a space is found, turn on the signal"). Because the second has its own condition, it sits inside the action instead of in `when`. The instructions say to keep apart rules for different situations and to put conditions in the condition. 11.4: "Look for a space at least three feet longer than your vehicle. When you find a space, turn on your signal to show that you plan on parking." Read as one rule, a checker cannot tell whether a driver who signals but picks a short space has broken one obligation or both. The meaning is unchanged, which is why this is minor.

- Fix: Split into two rules. PARK-PAR-01 "Choose a long enough space": when "about to PARALLEL PARK", action "look for a space at least three feet longer than the vehicle", statement "WHEN about to PARALLEL PARK, the DRIVER MUST look for a space at least three feet longer than the vehicle.", evidence ["11.3","11.4"]. PARK-PAR-02 "Signal once a space is found": when "about to PARALLEL PARK AND a space at least three feet longer than the vehicle has been found", action "turn on the signal to show the plan to park", statement "WHEN about to PARALLEL PARK AND a space at least three feet longer than the vehicle has been found, the DRIVER MUST turn on the signal to show the plan to park.", evidence ["11.3","11.4"]. Renumber the later PAR rules to follow.
- **Proposed triage: rejected.** Re-raises a2 S2-012 (`allow_list.md`: one handbook step or block at one strength stays one rule).

## PARK-PAR-02: Pull up alongside the front vehicle

> WHEN about to PARALLEL PARK AND a space has been found, the DRIVER MUST pull up alongside the vehicle in front of the space leaving about two feet between the vehicles, stop once the rear bumper is aligned with the front of the space, and keep the signal on.

### S2-007. Rule relies on another rule to say which signal to keep on

*self-containment* · minor · medium confidence

The action ends "and keep the signal on", and only the note explains that this is "the one turned on when the space was found (PARK-PAR-01)". The instructions require each rule to stand on its own, without leaning on other rules. A driving model reading only this statement is not told which signal is meant. The cited block 11.5 says only "Keep your signal on.", so the referent comes from a block this rule does not cite.

- Fix: Name the signal in the action, for example: "…, and keep the turn signal toward the parking space on". Cite the step-1 block that switches the signal on (the step preceding 11.5) as evidence.
- **Proposed triage: rejected.** "Keep your signal on" is 11.5's own wording, and the note names the rule that turns the signal on (a2 S2-014).

### S2-008. Note calls the figure "Diagram 11.6" and describes it beyond what its alt text shows

*note* · minor · low confidence

The note says "Diagram 11.6 shows the vehicle stopped alongside the car ahead of the space." Figure 11.6 has no caption naming it a diagram. Its alt text is "Find a parallel parking space", which suggests it illustrates step 1, finding the space, rather than step 2. The image does show a car beside a parked car with turning-radius lines. The note therefore presents a block id as a diagram name and may overstate what the figure is meant to show.

- Fix: Reword the note: "Figure 11.6 (alt: 'Find a parallel parking space') shows the vehicle positioned beside the parked car ahead of the space. The signal is the one turned on when the space was found." Alternatively, drop 11.6 from the evidence if it belongs to step 1.
- **Proposed triage: rejected.** Re-raises a2 S2-013 (`allow_list.md`: "Diagram" for a cited figure, and figure 11.6 stays on PAR-02).

## PARK-PAR-05: Straighten out within 18 inches of the curb

> WHEN backing into a space to PARALLEL PARK AND the rear wheel is within 18 inches of the curb, the DRIVER MUST begin turning the steering wheel away from the curb and straighten out, pulling forward and backward if needed.

### S2-009. Parallel-parking figure cited without supporting this step

*citation* · minor · low confidence

The rule cites figure 11.11, an unlabelled overview diagram of the whole parallel-parking manoeuvre. It shows the blue car already parked between two cars, with a turning circle and lines from a centre point. It does not show the 18-inch threshold, the rear wheel nearing the curb, or the steering wheel being turned away from the curb. The step itself is fully supported by 11.10: "Begin turning the steering wheel away from the curb when your rear wheel is within 18 inches of the curb. You may need to pull forward and backward to straighten out." The diagram's final position fits the separate final-position rule better than this one.

- Fix: Remove "11.11" from evidence, giving ["11.3", "11.10"]. Alternatively keep it and add to the note: "Figure 11.11 shows the overall parallel-parking geometry and final position; it does not depict the 18-inch threshold."
- **Proposed triage: rejected.** Figure [11.11](../../../handbooks/ca/images/Parallel_Parking.png) was viewed: it shows the straightened-out position that PAR-05's "straighten out" ends in (a0 checked it for PAR-05). Low confidence.

## PARK-PAR-06: Secure the vehicle after parking

> WHEN the DRIVER has finished the steps to PARALLEL PARK, the DRIVER MUST turn off the vehicle and set the parking brake.

### S2-010. Condition treats the final parking step as something done after the steps

*clarity* · minor · medium confidence

The rule's condition is "the DRIVER has finished the steps to PARALLEL PARK". In the handbook, 11.12 ("Turn off your vehicle and set the parking brake…") is itself the last step of the list that 11.3 introduces ("To parallel park:"). It is not an action that follows a finished procedure. As written, the condition is circular: the parking is not finished until this step is done. A model could also read it as optional follow-up rather than part of completing the parallel park. What the driver is told to do does not change.

- Fix: Set when to "the DRIVER has brought the vehicle to rest in the final position when PARALLEL PARKING" and update statement to: "WHEN the DRIVER has brought the vehicle to rest in the final position when PARALLEL PARKING, the DRIVER MUST turn off the vehicle and set the parking brake." Set note to: "11.12 is the final step of the parallel-parking procedure listed under 11.3."
- **Proposed triage: rejected.** 11.12 is not one of the numbered steps: it follows steps 1 to 5 (11.4 to 11.10), so "has finished the steps" is accurate.

## PARK-HILL-02: Sloping driveway

> WHEN parking on a sloping driveway, the DRIVER MUST turn the wheels so the vehicle will not roll into the street, leave the vehicle in park, or in gear for a manual transmission, and set the parking brake.

### S2-011. Ambiguous action list reads as alternatives

*clarity* · minor · medium confidence

The action "turn the wheels so the vehicle will not roll into the street, leave the vehicle in park, or in gear for a manual transmission, and set the parking brake" puts ", or in gear …" in the middle of a comma list. A reader could take the "or" to join the list items, as if turning the wheels and leaving the vehicle in park were alternatives. The handbook requires all three steps. 11.23: "Turn the wheels … leave the vehicle in park and set the parking brake." The manual-transmission clause is only a substitute for 'park'. 11.22: "leave the vehicle in park, or in gear for manual transmission".

- Fix: Change action to: "turn the wheels so the vehicle will not roll into the street AND leave the vehicle in park (in gear for a manual transmission) AND set the parking brake". Update statement accordingly, or write the action as: "turn the wheels so the vehicle will not roll into the street, leave the vehicle in park (or in gear if it has a manual transmission), and set the parking brake".
- **Proposed triage: fix, in the judge's second form.** The action becomes "turn the wheels so the vehicle will not roll into the street, leave the vehicle in park (or in gear for a manual transmission), and set the parking brake". The brackets keep the alternative to "park", which a2 S2-021 added, from reading as an alternative to the other steps. HILL-01, where the alternative ends the action, stays.

### S2-012. Unspecified wheel direction not listed as vague

*vague terms* · minor · low confidence

The phrase "turn the wheels so the vehicle will not roll into the street" leaves the driver to judge which way to turn the wheels. Neither 11.23 nor this rule says which way, so the driving model gets no concrete direction. vague_terms is empty, but this is a judgement left to the driver and should be flagged.

- Fix: Add to vague_terms: {"term": "turn the wheels so the vehicle will not roll into the street", "explanation": "direction of the wheels (toward or away from the curb or edge) not stated"}.
- **Proposed triage: rejected.** The action gives a test the driver can apply (the vehicle will not roll into the street), not a judgement left open. 11.23 gives no direction. Low confidence.

## PARK-HILL-03: Downhill: wheels toward the curb

> WHEN parking headed downhill, the DRIVER MUST turn the front wheels into the curb or right toward the side of the road.

### S2-013. Note's two-case reading of 'or' is not reflected in the statement

*clarity* · minor · low confidence

The note says "11.24's 'or' is read as these two cases", meaning wheels into the curb where there is a curb and toward the side of the road where there is none. The statement does not encode that split. It says "turn the front wheels into the curb or right toward the side of the road", which a model could read as a free choice. The figure 11.21 supports the split: "Downhill: turn the wheels toward the curb… No Curb: turn the wheels toward the shoulder of the road." The practical effect is small, because turning into a right-side curb is also turning right. Still, the statement and the note disagree on how the rule should be read.

- Fix: Either keep the handbook wording and drop the claim from the note, or make the cases explicit: action: "turn the front wheels into the curb, or, where there is no curb, right toward the side of the road"; statement: "WHEN parking headed downhill, the DRIVER MUST turn the front wheels into the curb, or, where there is no curb, right toward the side of the road."
- **Proposed triage: rejected.** Re-raises a2 S2-022, which kept 11.24's wording and stated the two-case reading in the note.

## PARK-HILL-06: Uphill with curb: wheel gently touching the curb

> WHEN parking headed uphill AND there is a curb, the DRIVER SHOULD let the front wheel gently touch the curb.

### S2-014. Figure 11.21 does not show the wheel touching the curb

*citation* · minor · medium confidence

Figure 11.21 shows only the wheel directions. Its uphill panel and label read "Uphill: turn the wheels away from the curb." Nothing in the image shows a wheel resting gently against the curb, so the figure does not support this rule. The rule rests on 11.25: "The wheel should gently touch the curb." Block 11.22, which introduces the list ("To park:"), is acceptable as context. The figure belongs with the rule about turning the wheels (PARK-HILL-04).

- Fix: Change evidence to ["11.22", "11.25"].
- **Proposed triage: fix as proposed.** Figure [11.21](../../../handbooks/ca/images/ParkingOnAHill.jpg) was viewed: the uphill panel and its caption show only the wheels turned away from the curb (HILL-04), not the wheel touching the curb. Evidence: 11.22, 11.25 (`error_set.md`: "A cited block that does not support the rule").

### S2-015. Rule does not say the wheel touches the curb after turning away and rolling back

*completeness* · minor · low confidence

In 11.25 the touch is the result of a manoeuvre: "Turn your front wheels away from the curb … and let your vehicle roll back a few inches. The wheel should gently touch the curb." Read on its own, "let the front wheel gently touch the curb" does not say how the wheel comes to rest against the curb. A reader could take it as steering into the curb rather than rolling back with the wheels turned away. The instructions require each rule to stand on its own.

- Fix: Set when to "parking headed uphill AND there is a curb AND the front wheels have been turned away from the curb" and action to "let the vehicle roll back until the front wheel gently touches the curb". Update statement to match.
- **Proposed triage: rejected.** The note ties the touch to HILL-04's turn and roll back. Low confidence.

## PARK-CURB-03: Yellow curb: loading only, within posted time

> WHEN stopped at a yellow painted curb, the DRIVER MUST use the curb only to load and unload passengers and freight, and not stop longer than the time posted.

### S2-016. 'only' is added and turns a description of the curb's use into an exclusive obligation

*faithfulness* · major · medium confidence

The rule says the DRIVER "MUST use the curb only to load and unload passengers and freight". Block 11.32 only says "Yellow: Load and unload passengers and freight." This describes what the curb is for. It does not say "only", and it is not worded as a requirement. The extractor's own note admits this: "11.32 does not say 'only'." Writing an inferred exclusivity under MUST/INSTRUCTION makes the rule stronger than the handbook. A plain command is present only in the next sentence: "Do not stop longer than the time posted."

- Fix: Split the rule. Keep the time-limit instruction as PARK-CURB-03: force INSTRUCTION, modal MUST NOT, when "stopped at a yellow painted curb", action "stop longer than the time posted". Statement: "WHEN stopped at a yellow painted curb, the DRIVER MUST NOT stop longer than the time posted." Write the curb's use as a separate rule: force PERMISSION, modal MAY ONLY, when "at a yellow painted curb", action "stop to load and unload passengers and freight". Statement: "WHEN at a yellow painted curb, the DRIVER MAY ONLY stop to load and unload passengers and freight." Add a note to the second rule saying that the restriction is read from the curb's described use in 11.32, not from explicit wording.
- **Proposed triage: rejected.** Re-raises a0 M5 and a2 S2-029. a0 M5 replaced MAY ONLY with the place in its condition by this MUST form, and a2 S2-029 states the reading of "only" in the note. No new evidence.

### S2-017. Two statements of different strength are merged into one action

*structure* · minor · medium confidence

The action joins the curb's described use ("Load and unload passengers and freight") with a separate plain command ("Do not stop longer than the time posted"). These differ in force, so one force/modal cannot fit both faithfully. The condition "stopped at a yellow painted curb" also sits awkwardly with "use the curb only to load": the restriction on why the driver may stop there is written as if the driver has already stopped.

- Fix: Apply the split given in the previous finding, so that each rule has a single action and a force that matches its wording in 11.32.
- **Proposed triage: rejected.** Re-raises a0 M5 and a2 S2-030 (`allow_list.md`: a positive and a negated phrase in one MUST action).

## PARK-CURB-06: Blue curb: disabled parking only

> WHEN at a blue painted curb OR a space marked with the disabled person parking sign, the DRIVER MUST NOT park there, UNLESS the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate.

### S2-018. Force INSTRUCTION does not match the handbook's descriptive wording

*strength* · minor · medium confidence

The rule is labelled force "INSTRUCTION", which the instructions reserve for a plain command such as "do", "don't" or "never". The cited text contains no command. 11.34 is a description of who the curb is for: "Blue: Parking for a disabled person or someone driving a disabled person with a special placard or special license plate." 11.28 says only "Painted colored curbs have special parking rules." A colored curb marking is a regulatory restriction, so REQUIREMENT fits the source better. The modal MUST NOT stays valid under either force, so the rule's meaning does not change.

- Fix: Set force to "REQUIREMENT" and keep modal "MUST NOT". Add to the note: "Prohibition inferred from the curb color marking, a regulatory marking; the handbook states it descriptively, not as a command."
- **Proposed triage: rejected.** Re-raises a0 M4, a2 S2-037 and a3 S3-007 (`allow_list.md`: the colored-curb rules are INSTRUCTIONs).

### S2-019. Lowercase 'or' mixed with AND makes the exception ambiguous

*grammar* · minor · medium confidence

The unless field reads "the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate". The grammar joins facts only with the keywords AND and OR. Here a lowercase "or" sits next to a keyword AND, so the grouping is unclear. It could be read as "disabled person" OR ("driving a disabled person" AND "placard"), which would wrongly free a disabled driver without a placard. 11.34 requires the placard or plate in both cases.

- Fix: Make the grouping explicit, for example: unless = "the vehicle displays a special placard or special license plate for a disabled person AND the DRIVER is that disabled person or is driving that disabled person". Update the statement to match.
- **Proposed triage: rejected.** Re-raises a2 S2-036 (`allow_list.md`: the parts of one case joined by a lowercase "or" inside one fact).

## PARK-PROH-10: Not near a crosswalk

> WHEN within 20 feet of a marked or unmarked CROSSWALK where no curb extension is present OR within 15 feet of a CROSSWALK where a curb extension is present, the DRIVER MUST NOT park or leave the vehicle.

### S2-020. Added condition narrows the 20-foot ban beyond what the handbook says

*faithfulness* · major · medium confidence

The rule's `when` limits the 20-foot ban to places "where no curb extension is present". The handbook does not say this. 11.50 reads: "Within 20 feet of an unmarked or marked crosswalk, or within 15 feet of a crosswalk where a curb extension is present." Read as written, a driver 15–20 feet from a crosswalk that has a curb extension is still within 20 feet of a crosswalk, so parking there is banned. The rule instead lets that driver park, which changes what the driver is told. The note admits the phrase is the extractor's interpretation and not 11.50's words. A ground-truth rule should not put an interpretation into its conditions as if it were the handbook's text.

- Fix: Keep the handbook's wording in the condition and move the interpretation to the note: when = "within 20 feet of a marked or unmarked CROSSWALK OR within 15 feet of a CROSSWALK where a curb extension is present"; statement = "WHEN within 20 feet of a marked or unmarked CROSSWALK OR within 15 feet of a CROSSWALK where a curb extension is present, the DRIVER MUST NOT park or leave the vehicle." Note: "11.50 joins the two distances with 'or'; read literally, the 15-foot case is contained in the 20-foot one. It may be meant to replace 20 feet where a curb extension is present, but the handbook does not say so."
- **Proposed triage: rejected.** Re-raises a0 G1 and a2 S2-046. a0 G1 chose this reading so that the 15-foot case is not empty, and the note says it is the reading, not 11.50's words. No new evidence.

## PARK-NOSTP-01: Do not stop in or block an intersection

> WHEN there is not enough space to completely cross an INTERSECTION before the traffic signal light turns red, the DRIVER MUST NOT stop in or block the INTERSECTION.

### S2-021. Definition block 12.94 cited as rule evidence

*citation* · minor · medium confidence

The rule cites 12.94 as evidence. That block only defines an intersection and gives general look-and-yield advice: 12.94: "An intersection is any place where one road meets another road… Here are some right-of-way rules at intersections:". It says nothing about stopping in or blocking an intersection. The definition already supports the INTERSECTION vocabulary entry, which cites 12.94. The rule itself rests entirely on 12.100: "It is against the law to stop or block an intersection where there is not enough space to completely cross before the traffic signal light turns red." The instructions say to cite only material directly relevant to the rule.

- Fix: Change evidence to ["12.100"].
- **Proposed triage: rejected.** Re-raises a2 S2-051 (`allow_list.md`: the block that introduces a list stays cited; NOSTP-01 keeps 12.94).

## PARK-NOSTP-02: Never stop on the tracks or start crossing without room

> WHEN at a railroad crossing, the DRIVER MUST NOT stop on the tracks or begin crossing without enough room to completely cross the tracks.

### S2-022. Combined action can be misread as allowing a stop on the tracks when there is room

*clarity* · minor · medium confidence

The action "stop on the tracks or begin crossing without enough room to completely cross the tracks" can be read two ways. "without enough room" might qualify both verbs, as if stopping on the tracks were banned only when room is lacking. The handbook makes them two separate commands: 13.172: "Never stop on the railroad tracks. Wait and do not begin proceeding if you do not have enough room to completely cross the tracks." The ban on stopping on the tracks has no condition. The handbook's positive instruction to "Wait" is also left out.

- Fix: Separate the two prohibitions in the action so the condition plainly attaches only to beginning to cross. Set action: "stop on the tracks, and MUST NOT begin crossing (but must wait) when there is not enough room to completely cross the tracks". Alternatively, split into two rules: (1) "WHEN at a railroad crossing, the DRIVER MUST NOT stop on the tracks." (2) "WHEN at a railroad crossing AND there is not enough room beyond the tracks to completely cross them, the DRIVER MUST wait and MUST NOT begin crossing." Cite 13.166 and 13.172 for both.
- **Proposed triage: rejected.** Re-raises a2 S2-053, which kept 13.172's two sentences as one rule. "without enough room to completely cross the tracks" can only qualify "begin crossing".

## PARK-NOSTP-06: Do-not-block-intersection sign

> WHEN a do-not-block-INTERSECTION sign is posted at an INTERSECTION, the DRIVER MUST NOT stop in or block the INTERSECTION.

### S2-023. Defined term embedded in a lowercase sign name

*vocabulary* · minor · medium confidence

The condition reads "a do-not-block-INTERSECTION sign". This puts the defined term INTERSECTION inside a hyphenated lowercase compound that names a sign. The sign in 12.89 reads "DO NOT BLOCK INTERSECTION". Here the word is the sign's text, not a use of the vocabulary term "Any place where one road meets another road". Mixing the two makes the sign name hard to parse and does not match how the sign appears.

- Fix: Set when to: "a DO NOT BLOCK INTERSECTION sign is posted at an INTERSECTION". Add the vocabulary entry {"term": "DO NOT BLOCK INTERSECTION sign", "definition": "A white rectangular regulatory sign reading DO NOT BLOCK INTERSECTION.", "evidence": ["12.89"]}. Alternatively, write the sign name in quotes: "a sign reading 'DO NOT BLOCK INTERSECTION' is posted at an INTERSECTION".
- **Proposed triage: rejected.** Re-raises a1 and a2 S2-057 (`allow_list.md`: a sign named by its meaning, with a vocabulary term inside the name).

### S2-024. 'stop in' broadens the sign's wording

*faithfulness* · minor · low confidence

The sign in 12.89 says only "DO NOT BLOCK INTERSECTION". The action "stop in or block the INTERSECTION" adds a separate ban on stopping in the intersection. Read literally, this could forbid briefly stopping inside the intersection without blocking it, for example while yielding during a turn. The note admits the addition is an inference.

- Fix: Set action to "block the INTERSECTION" and statement to "WHEN a DO NOT BLOCK INTERSECTION sign is posted at an INTERSECTION, the DRIVER MUST NOT block the INTERSECTION." Keep a note that stopping in the intersection where traffic would be blocked is what the sign targets.
- **Proposed triage: rejected.** Re-raises a2 S2-058, which states the reading of "stop in" in the note.

## PARK-EMER-01: Flashers when stopping for vehicle trouble

> WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers, UNLESS the vehicle is on a freeway.

### S2-025. Freeway exception is not supported by the cited blocks

*citation* · major · high confidence

The rule adds "UNLESS the vehicle is on a freeway", but neither cited block mentions freeways or any exception. 9.60 reads: "If you need to stop because of vehicle trouble:" and 9.61 reads: "Turn on your emergency flashers. If your vehicle does not have emergency flashers, use your turn signals." Both are unconditional. The note says the exception is inferred from block 17.48, but 17.48 is not in `evidence`. As cited, the exception removes the instruction in a whole class of situations without support. A model would conclude that flashers are not required on a freeway, which the cited text does not say. The note also admits the exception was "inferred so that the two rules do not contradict each other", rather than stated by the handbook.

- Fix: If 17.48 really limits this instruction on freeways, add "17.48" to `evidence`. Then reword the note to say exactly what 17.48 states and how it narrows 9.61, for example: "17.48 says that on a freeway the driver may decide whether to use the flashers; the general instruction in 9.61 is therefore limited to non-freeway roads." Otherwise, remove the exception: `unless`: ""; `statement`: "WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers, or the turn signals if the vehicle has no emergency flashers." Record in the note that the freeway passage (PARK-EMER-09) words this differently.
- **Proposed triage: rejected.** Re-raises a3 S3-005 (`allow_list.md`: an exception inferred so that two rules do not contradict each other, stated in the note). The judge cannot see PARK-EMER-09. As with EMER-12's exception (a0 M8), the other rule's blocks are not added to the evidence.

## PARK-EMER-07: Stay in the vehicle on a freeway until help arrives

> WHEN the vehicle is stopped on a freeway because of an emergency or vehicle trouble, the DRIVER MUST stay inside the vehicle with the doors locked and the seat belt on until help arrives, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.

### S2-026. The exception closes a list the handbook leaves open

*completeness* · minor · medium confidence

17.49 says "There are certain circumstances where it is safer to get out of your vehicle and stay away. These include situations where there is:", followed by 17.50–17.52. The list is open-ended. The rule's `unless` ("there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes") reads as complete, so a model would treat any other unsafe situation as still requiring it to stay inside. The note mentions that the list may not be complete, but the statement itself does not. The rule also drops the reason the handbook gives for the exception: that it is safer to get out and stay away.

- Fix: Set `unless` to "it is safer to get out of the vehicle and stay away, such as when there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes". Update `statement` to match, and add "safer" to `vague_terms` with the explanation "the handbook's list of such situations is not exhaustive".
- **Proposed triage: rejected.** Re-raises a0 M8, which wrote the three situations as the exceptions and says in the note that the list may not be complete. An exception worded "it is safer …, such as" would make the rule's scope vague.

### S2-027. The condition uses 'emergency', which is not the handbook's wording

*faithfulness* · minor · medium confidence

The cited blocks say "If you must stop on a freeway" (11.57) and "If your vehicle stops working on the freeway" (17.42). The word "emergency" appears in neither; it comes only from the section heading. Writing "because of an emergency or vehicle trouble" and then listing "emergency" as a vague term adds vagueness the handbook does not have. It also narrows 11.57, which covers any stop the driver must make on a freeway.

- Fix: Set `when` to "the DRIVER must stop on a freeway OR the vehicle stops working on a freeway". Update `statement` to match, and remove the `vague_terms` entry for "emergency".
- **Proposed triage: rejected.** Re-raises a3 S3-006, which narrowed the condition so that a law enforcement stop is not covered. The judge's condition would undo that and put a lowercase modal in the condition (a2 S2-060).

### S2-028. The 17.49 exception is applied to the locked-doors instruction from 11.57

*faithfulness* · minor · low confidence

11.57 ("stay in your vehicle with the doors locked until help arrives") states no exception. The exceptions in 17.49–17.52 appear only under the disabled-vehicle list on page 17, which includes 17.47's seat-belt instruction. Merging the two passages attaches page 17's exceptions to 11.57's locked-doors instruction, which the handbook does not explicitly do. This is a defensible merge, but the note does not say that the exception comes only from page 17.

- Fix: Add to `note`: "The exceptions (17.49–17.52) appear only in the disabled-vehicle section on page 17; 11.57 states no exception and is merged here as the same rule."
- **Proposed triage: rejected.** The note already gives each part's source: the doors from 11.57, the seat belt from 17.47, and the situations from 17.49 (a0 M8). Low confidence.

## PARK-EMER-09: Emergency flashers on a disabled freeway vehicle

> WHEN the vehicle stops working on the freeway, the DRIVER MAY use the emergency flashers at the DRIVER's discretion.

### S2-029. "at the DRIVER's discretion" is not listed as a vague term

*vague terms* · minor · medium confidence

The statement keeps the handbook's phrase "at the DRIVER's discretion" (17.48: "Use your emergency flashers at your discretion"). This leaves the decision of when to use the flashers entirely to the driver, but `vague_terms` is empty. The only guidance the handbook gives (17.48: "They can help other vehicles see you at night and in different weather conditions") appears only in the note.

- Fix: Set vague_terms to [{"term": "at the DRIVER's discretion", "explanation": "no criteria given for when to use the flashers; handbook only says they help visibility at night and in different weather"}].
- **Proposed triage: rejected.** Re-raises a2 S2-065 (`allow_list.md`: EMER-09 keeps "at the DRIVER's discretion", the wording that makes it a PERMISSION).

### S2-030. Note makes a claim about 9.61 that the cited blocks do not support

*note* · minor · medium confidence

The note says the general instruction in 9.61 (PARK-EMER-01) "does not apply on a freeway". Neither cited block (17.42, 17.48) says anything about 9.61, and that block is not shown, so a checker cannot verify that it excludes freeways. The claim could also mislead readers about how the two rules relate.

- Fix: Rewrite the note as: "The handbook adds that flashers can help other vehicles see you at night and in different weather conditions. Worded with 'at your discretion', so recorded as PERMISSION; compare the general flasher instruction in PARK-EMER-01."
- **Proposed triage: fix, in a changed form.** b0 m2's wording could be read as saying that 9.61 itself excludes the freeway; it is PARK-EMER-01's inferred exception that does. The note's last sentence becomes: "Softer than the general instruction in 9.61; PARK-EMER-01 has an exception for the freeway so that the two rules do not contradict each other."

## PARK-EMER-10: Stopping for law enforcement

> WHEN a law enforcement officer signals the DRIVER to pull over, the DRIVER MUST turn on the right turn signal, move completely onto the right shoulder even if in the carpool or high-occupancy vehicle lane, and stop in a well-lit area when possible.

### S2-031. Trigger condition is not supported by the cited blocks

*citation* · minor · medium confidence

The rule's `when` field reads "a law enforcement officer signals the DRIVER to pull over". Neither cited block states this. 11.69 says only "Turn on your right turn signal to acknowledge that you see the officer." 11.70 says only "Move completely onto the right shoulder, even if in the carpool/HOV lane. Stop in a well-lit area when possible." The situation is implied only by the section heading "Law Enforcement Stops > During a Law Enforcement Stop". The block that introduces this list, which probably describes being signalled to stop, is not cited, so the rule's condition lacks a direct citation.

- Fix: Add to `evidence` the block that introduces the 'During a Law Enforcement Stop' list and describes the officer signalling the driver to stop. If no such block exists, add this note: "Condition inferred from the section heading 'During a Law Enforcement Stop'; the cited list items do not state the trigger."
- **Proposed triage: fix, the note form.** No block introduces the list: 11.69 follows the headings "Law Enforcement Stops" and "During a Law Enforcement Stop". a2 S2-066 read the condition from them and from the actions. The note adds: "The condition is read from the heading 'During a Law Enforcement Stop' and from the actions, which are for pulling over; no block states it."

## PARK-EMER-14: Pulling over in high winds

> WHEN driving in high winds, the DRIVER SHOULD pull over and wait for the storm to pass when it is safer to do so.

### S2-032. 'the storm' has no referent in the rule

*clarity* · minor · medium confidence

The action says "wait for the storm to pass", but the rule's condition only mentions "driving in high winds". No storm is named in the rule, so a reader of the rule alone must guess what 'the storm' means. The note concedes this: "15.134's 'the storm' is the high winds of 15.129." Rules are required to stand on their own.

- Fix: Set action to "pull over and wait for the high winds to pass when it is safer to do so". Statement: "WHEN driving in high winds, the DRIVER SHOULD pull over and wait for the high winds to pass when it is safer to do so."
- **Proposed triage: rejected.** Re-raises a2 S2-071, which keeps 15.134's "the storm" and ties it to 15.129's high winds in the note.

### S2-033. Condition placed inside the action instead of the WHEN clause

*grammar* · minor · low confidence

The situation in which pulling over is advised, "when it is safer to do so", is written inside the action. The grammar puts conditions in CONDITION (WHEN … AND …), so the rule's situation is split across two fields. 15.134 says: "It may be safer to pull over and wait for the storm to pass."

- Fix: when: "driving in high winds AND it is safer to stop than to continue"; action: "pull over and wait for the high winds to pass". Statement: "WHEN driving in high winds AND it is safer to stop than to continue, the DRIVER SHOULD pull over and wait for the high winds to pass." Change the vague term to "it is safer to stop than to continue" (no criterion given).
- **Proposed triage: rejected.** Re-raises a2 S2-072, which wrote 15.134's "It may be safer" as "when it is safer to do so" in the action, with the vague term. Low confidence.

## PARK-EMER-15: Return to the vehicle and get back in on the right side

> WHEN the vehicle is disabled on a freeway AND the DRIVER is out of the vehicle, the DRIVER MUST return to the vehicle as soon as the DRIVER can and get back in on the right side, away from traffic, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes.

### S2-034. Rule is about re-entering a broken-down vehicle, not about parking or stopping

*scope* · minor · low confidence

The topic is limited to "parking, stopping and standing a vehicle, and where each is not allowed". This rule only says when the driver should return to and get back into a disabled vehicle (17.46: "Return to your vehicle as soon as you can. Get back into the vehicle from the right side (away from traffic)."). It says nothing about where or how the vehicle may be stopped or parked. At most it is a side issue of emergency stopping, and it may not belong in a parking ground-truth set.

- Fix: Drop the rule from the parking set, or keep it and add to `note`: "Included as part of the emergency-stopping procedure on freeways; the rule concerns driver conduct after the vehicle is stopped, not where stopping is allowed."
- **Proposed triage: rejected.** In scope (`allow_list.md`: staying with a vehicle stopped on a freeway, and getting out on the side away from traffic). Returning to it is the other half of EMER-08's former action (b0 M1).

### S2-035. Exceptions rest on advisory 'safer' wording but cancel a MUST

*strength* · minor · low confidence

The exceptions come from 17.49: "There are certain circumstances where it is safer to get out of your vehicle and stay away. These include…". That is advice wording ("it is safer"), not a stated exemption. The UNLESS clause turns it into a hard carve-out from an INSTRUCTION. The note explains the link but does not say the exceptions come from advisory text, or that "These include" makes the list open-ended. A checker could read the listed cases as the only exemptions.

- Fix: Extend `note`: "The exceptions come from 17.49, which uses advisory wording ('it is safer to get out of your vehicle and stay away') and an open list ('These include'); other situations where staying away is safer may also exempt the driver from returning."
- **Proposed triage: rejected.** The note already says the exceptions are where it is safer to get out and stay away, and that the list may not be complete (b0 M1). PARK-EMER-16 holds 17.49's advice.

## PARK-EMER-16: Get out and stay away when it is safer

> WHEN the vehicle is disabled on a freeway AND there is a guardrail, an area to safely stay away from the freeway lanes, or not enough space on the shoulder, the DRIVER SHOULD get out of the vehicle and stay away.

### S2-036. List of situations joined with commas and lowercase 'or' instead of the OR keyword

*grammar* · minor · medium confidence

The CONDITION reads "the vehicle is disabled on a freeway AND there is a guardrail, an area to safely stay away from the freeway lanes, or not enough space on the shoulder". The grammar requires FACTs to be joined by the keywords AND or OR. Here the alternatives are joined by commas and a lowercase "or", so the precedence between AND and the alternatives is left implicit. A parser could read the condition as "(disabled AND guardrail) OR area OR not enough space".

- Fix: when: "the vehicle is disabled on a freeway AND (there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes)"; update the statement to match word for word.
- **Proposed triage: rejected.** b0 M2 chose this form because the grammar does not mix AND and OR in one condition (`allow_list.md`: the parts of one case joined by a lowercase "or" inside one fact, a2 S2-036).

### S2-037. Non-exhaustive list presented as a closed condition

*completeness* · minor · medium confidence

17.49 introduces the list with "These include situations where there is:", so the three situations are only examples. The rule's condition makes them the only triggers. The note mentions this, but a model reading only the statement would conclude the advice applies only in these three cases.

- Fix: Add the handbook's openness to the rule itself: when: "the vehicle is disabled on a freeway AND it is safer to be outside the vehicle, such as when there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes". Then list "it is safer" as a vague term with the explanation "only examples given".
- **Proposed triage: rejected.** As S2-026: the note says the list may not be complete (a0 M8, b0 M2).

### S2-038. Overlapping vague-term entries

*vague terms* · minor · low confidence

The rule lists both "safely stay away" and "stay away", with nearly the same explanation ("no distance given" and "no distance or place given"). "safely stay away" in the condition describes an area, so its vagueness is about what makes the area safe. "stay away" in the action leaves open what to stay away from and how far.

- Fix: Keep "stay away" with the explanation "does not say from what or how far". Change the "safely stay away" entry to: term "an area to safely stay away", explanation "does not say what makes an area safe".
- **Proposed triage: rejected.** "safely stay away" has the same explanation in EMER-07 and EMER-15, and the two entries cover different words. Low confidence.

## No findings (15 rules)

PARK-GEN-01, PARK-GEN-04, PARK-PAR-03, PARK-HILL-04, PARK-CURB-01, PARK-CURB-02, PARK-CURB-04, PARK-PROH-07, PARK-PROH-08, PARK-NOSTP-05, PARK-EMER-03, PARK-EMER-05, PARK-EMER-06, PARK-EMER-08, PARK-EMER-13
