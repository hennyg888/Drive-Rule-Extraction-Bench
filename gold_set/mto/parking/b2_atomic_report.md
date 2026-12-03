# Atomic check (stage 2): gold_set\mto\parking\b1_format.json

Judge: openrouter/claude-opus-5.5 · run folder: `runs\20261201-230657-check-atomic-parking-b2` (requests, responses, findings.jsonl, triage.csv) · 62 rules checked, 0 failed calls · $1.475

**66 findings** (14 major, 52 minor) in 45 rules.

**Triage:** every finding has a Triage line below it. Fixes were applied to `b2_atomic.json`, which started as an exact copy of `b1_format.json`.
- **What was checked:** run with `--previous a1_format.json`, limited to the 62 new or edited rules. The script also flagged 31 unchanged rules whose only change is DRIVER's definition; those were not rechecked.
- **Counts:** 28 fixed (9 of them partly), 25 rejected, 13 ignored.
  - Of the 14 major findings, 10 were fixed (5 partly) and 4 rejected: S2-016, S2-028, S2-031 and S2-062 re-raise settled decisions.
  - The 5 partly fixed majors are a3's conflict-resolving exceptions (GEN-02, GEN-04, LOC-01, LOC-02, PULL-04). They stay, but now cite the blocks they rest on.
- **Added rules**, at the end of the OUT group: OUT-08 (S2-037) and OUT-09 (S2-039). Nothing was renumbered.
- **Vocabulary:** WARNING SIGN OF SERIOUS DROWSINESS added (S2-043); ACCESSIBLE PARKING PERMIT redefined (S2-019).
- **Format check on `b2_atomic.json`** (95 rules, 13 vocabulary terms): checks 1–6 and 8 pass. Check 7 still reports PARKED, rejected in a1.

## PARK-GEN-01: Obey stopping, standing and parking signs

> WHEN about to stop, STAND or PARK, the DRIVER MUST watch for and obey signs that prohibit stopping or that limit stopping, standing or parking.

### S2-001. "always" is narrowed to "about to stop, STAND or PARK"

*condition* · minor · low confidence

The handbook does not tie this instruction to the moment of stopping. 11.1: "…always watch for and obey signs that say you may not stop or limit stopping, standing or parking." The rule's condition "about to stop, STAND or PARK" suggests that watching for these signs starts only once the driver has decided to stop. In practice a driver has to notice such signs while driving in order to choose a legal place to stop. Obeying the signs only matters when stopping, so the effect is small, but the condition loses the handbook's "always".

- Fix: Change `when` to "driving on a road where the DRIVER may stop, STAND or PARK", or keep the current condition and add to `note`: "Handbook says 'always watch for'; the condition reflects when obeying applies."

**Triage:** ignored. Obeying the signs only matters when stopping, so the condition loses nothing that a driving model acts on.

### S2-002. Defined terms written in lowercase in the action

*vocabulary* · minor · medium confidence

The condition writes the defined terms in capitals ("STAND or PARK"), but the action uses the same concepts in lowercase: "limit stopping, standing or parking". This is inconsistent. A reader cannot tell whether the lowercase words carry the vocabulary meanings, for example PARK as stopping "for any purpose other than loading or unloading passengers or merchandise" (18.17-c).

- Fix: Change `action` to "watch for and obey signs that prohibit stopping or that limit stopping, STANDING or PARKING" and update `statement` to match. Alternatively, rephrase the action with the defined verb forms, e.g. "signs that limit where the DRIVER may stop, STAND or PARK".

**Triage:** rejected. Lowercase "standing" and "parking" are allowed: only the CAPS term is bound by the vocabulary (a2 S2-036; overtaking a0 V3).

## PARK-GEN-02: Shut down and lock after parking

> WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stopped off the road because of fog OR the vehicle is a snowmobile stopped on a trail in a group.

### S2-003. Exceptions are not supported by any cited block

*citation* · major · high confidence

The rule's exception reads "the stop is a ROADSIDE STOP OR the DRIVER is stopped off the road because of fog OR the vehicle is a snowmobile stopped on a trail in a group". None of the cited blocks says this. 11.12 states the rule without exceptions: "After parking your vehicle, always turn off the ignition and the lights, remove the key and lock the door…". 11.36 and 11.41 likewise give no exceptions. The note says the exceptions are inferred from other rules (PARK-RS-06, PARK-RS-08, PARK-COND-03, PARK-SNOW-02), so they rest on blocks this rule does not cite. They are also broader than the note's own reason. The note says those situations "keep the engine or lights on", yet the exception lifts the whole action, including removing the key and locking the door. Those situations are also arguably not parking at all, so the exceptions are unnecessary. As written, the rule tells the driver it need not lock up or remove the key in those cases, which the cited blocks do not support.

- Fix: Set unless to "" and statement to "WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door." If the interaction with roadside stops, fog and snowmobiles is worth recording, mention it in note only, e.g. "Other rules (PARK-RS-06, PARK-RS-08, PARK-COND-03, PARK-SNOW-02) cover stops where the engine or lights stay on; those are not parking." Alternatively, keep a narrowed exception only if you cite the blocks that state it.

**Triage:** partly fixed. The exception stays: it was added in a3 S3-009 so the rule does not contradict others. Its support is now cited (11.44, 11.48, 11.49, 14.13, 14.27, 30.98), and the note says the exception is inferred from those blocks (overtaking error set: a supporting block not cited). The exceptions are situations where the vehicle is not parked and left, so lifting the whole action, including locking, is intended.

### S2-004. Block 11.30 cited but states nothing of the rule

*citation* · minor · medium confidence

11.30 is the introduction to parallel parking: "…find a space that is about one and one-half times longer than your vehicle… Follow these steps:". It says nothing about turning off the ignition, removing the key or locking the door. The supporting step is 11.36 alone: "Turn off the engine. Remember to remove the key… Lock your vehicle."

- Fix: Change evidence to ["11.12", "11.36", "11.41"].

**Triage:** rejected. The block that introduces a list stays cited with each list item (a0 C1; overtaking allow list, S2-088).

## PARK-GEN-04: Turn off engine when parked over 10 seconds

> WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stopped off the road because of fog OR the vehicle is a snowmobile stopped on a trail in a group.

### S2-005. The three exceptions are not supported by the only cited block

*citation* · major · high confidence

The rule cites only 16.15, which says in full: "Turn off your vehicle if parked more than 10 seconds. Even in cold weather, vehicle engines warm up within 30 seconds." It gives no exceptions. Yet the `unless` field adds three: "the stop is a ROADSIDE STOP OR the DRIVER is stopped off the road because of fog OR the vehicle is a snowmobile stopped on a trail in a group". None of these is supported by the cited block. The note says they come from other rules (PARK-RS-06, PARK-RS-08, PARK-COND-03, PARK-SNOW-02), and says they keep "the engine or lights on". Keeping lights on does not by itself require keeping the engine running, so these exceptions look like the extractor's own synthesis, not the handbook's wording. As written, the rule tells a model to keep the engine running in situations that the cited evidence does not support.

- Fix: Remove the exceptions so the rule matches 16.15: `unless`: ""; statement: "WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle." In the note, say that other rules (PARK-RS-06, PARK-RS-08, PARK-COND-03, PARK-SNOW-02) may require lights or the engine to stay on and take precedence. If the exceptions are kept, cite the blocks that require the engine to stay running in each case and add a note that the exceptions are inferred from those blocks.

**Triage:** partly fixed. The exception stays: it was added in a3 S3-009 so the rule does not contradict others. Its support is now cited (11.44, 11.49, 30.98), and the note says the exception is inferred from those blocks (overtaking error set: a supporting block not cited). The finding's new point is accepted: keeping lights on in fog does not need the engine, so the fog case was removed from GEN-04's exception. GEN-04 now reads "…, UNLESS the stop is a ROADSIDE STOP OR the vehicle is a snowmobile stopped on a trail in a group."

## PARK-LOC-01: Never park on the travelled part of a road

> WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD, UNLESS the DRIVER is parking at a curb where parking is allowed.

### S2-006. The curb-parking exception is inferred, and 'where parking is allowed' is not in the cited blocks

*unsupported exception* · major · medium confidence

The rule adds "UNLESS the DRIVER is parking at a curb where parking is allowed". The source rule has no exception: 11.3: "Never park on the travelled part of a road. Drive off the road onto the shoulder if you must stop for some reason." The exception is inferred from a road-test procedure, 29.246: "…Where there is no curb, park off the travelled part of the road." That passage at most implies that curb-side parking during a parallel park is acceptable. It says nothing about parking being "allowed" at a place. That qualifier, and the general carve-out from an absolute "Never", are not supported by the cited blocks. The note describes 29.246 as one that "separates the cases" but does not say that the exception itself is an inference. A model reading the rule would take the curb exception as handbook-stated.

- Fix: Either remove the exception (unless: "") and cite only 11.2 and 11.3, keeping the handbook's absolute "Never". Or keep a narrower exception that is supported: unless: "the DRIVER is parking parallel at a curb". In that case add a note: "11.3 states no exception; the curb exception is inferred from 29.246 ('Where there is no curb, park off the travelled part of the road'), which implies curb-side parallel parking on the road. 'Where parking is allowed' is not stated in these blocks."

**Triage:** partly fixed. The exception stays: it was added in a3 S3-008 so the rule does not contradict others. Its support is now cited (11.28, whose 'Park parallel to the curb on roads where parking is allowed' supports "where parking is allowed"), and the note says the exception is inferred from those blocks (overtaking error set: a supporting block not cited).

## PARK-LOC-02: Use the shoulder if you must stop

> WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of drowsiness, fog, blowing snow or a whiteout.

### S2-007. Exceptions are not supported by the cited blocks

*citation* · major · high confidence

The `unless` clause says "an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of drowsiness, fog, blowing snow or a whiteout". The cited blocks state no exception: 11.3: "Never park on the travelled part of a road. Drive off the road onto the shoulder if you must stop for some reason." 11.2 only introduces the list. The note admits the exceptions come from other rules (PARK-PULL-04, PARK-LOC-12, PARK-COND-…), and none of their blocks are cited. Several of those situations, by the note's own account, also tell the driver to get off the road, so they do not clearly conflict with this rule. As written, the rule drops the shoulder instruction in exactly those cases, and nothing shown supports that.

- Fix: Set unless to "" and statement to "WHEN the DRIVER must stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder." Shorten the note to point to related rules without calling them exceptions. If a real conflict exists, cite the blocks that state it.

**Triage:** partly fixed. The exception stays: it was added in a3 S3-007 and b0 M1 so the rule does not contradict others. Its support is now cited (13.92, 13.54, 13.58, 13.36, 14.13, 14.27, 14.36, 14.63, 14.73, 14.81), and the note says the exception is inferred from those blocks (overtaking error set: a supporting block not cited). Those rules do conflict with a shoulder duty: they say to get completely off the road, into a safe parking area, or not onto the shoulder.

### S2-008. Condition reworded as 'needs to pull over'

*faithfulness* · minor · medium confidence

The handbook's condition is "if you must stop for some reason" (11.3). The rule says "needs to pull over and stop", which adds "pull over" and so assumes the action the rule requires. The words "on a road that has a shoulder" are a reasonable inference, but the note should say they are inferred.

- Fix: when: "the DRIVER must stop for some reason on a road that has a shoulder". Add to the note: "The condition that the road has a shoulder is inferred; the handbook does not state it."

**Triage:** rejected. "pull over" was added in a2 S2-007 to keep LOC-02 from covering stops required by signals or traffic.

## PARK-LOC-03: No parking on curves, hills or without 125 m view

> WHEN the location is on a curve OR on a hill OR anywhere without a clear view for at least 125 metres in both directions, the DRIVER MUST NOT PARK there.

### S2-009. PARK definition taken from a sign caption narrows 'never park'

*vocabulary* · minor · low confidence

The rule writes the action as "PARK there". Under the vocabulary, PARK means to "stop a vehicle for any purpose other than loading or unloading passengers or merchandise". That definition comes from the caption of the no-parking sign, 18.17-c: "Do not park in the area between the signs. This means you may not stop your vehicle except to load or unload…". The caption explains what that sign means; it is not a general definition of parking. Applied here, the rule lets a driver stop on a curve or hill, or where there is no clear view for 125 m, to load or unload passengers. Block 11.4 states no such exception: "Never park on a curve, hill or anywhere you do not have a clear view…".

- Fix: Add a note: "Block 11.4 states no loading/unloading exception; the PARK definition comes from the no-parking sign caption (18.17-c), so whether brief stops to load or unload are allowed at these locations is not stated in 11.4." Alternatively, write the action in lowercase as "park there" so it keeps the handbook's plain meaning.

**Triage:** rejected. The PARK definition was settled in a0 M1 and a2 S2-010.

## PARK-LOC-16: Do not stop in a bike box

> WHEN stopping for a traffic signal at an intersection that has a BIKE BOX, the DRIVER MUST stop behind the BIKE BOX and not stop in the BIKE BOX.

### S2-010. Action folds a prohibition into a MUST rule

*grammar* · minor · medium confidence

The action "stop behind the BIKE BOX and not stop in the BIKE BOX" puts a negative duty inside a MUST modal, so the statement reads "MUST … not stop in the BIKE BOX". The grammar provides MUST NOT for prohibitions. The second half is also redundant: stopping behind the box already means not stopping in it. 6.44 words the two sentences separately, "you must stop for a traffic signal behind the bike box. Do not stop in the box", but they state a single duty.

- Fix: action: "stop behind the BIKE BOX"; statement: "WHEN stopping for a traffic signal at an intersection that has a BIKE BOX, the DRIVER MUST stop behind the BIKE BOX." Add a note: "6.44 also says 'Do not stop in the box', which this rule covers."

**Triage:** rejected. A positive and a negated phrase in one MUST action is the accepted form (overtaking a0 M3; allow list).

### S2-011. Rule is about stopping at a signal rather than parking or standing

*scope* · minor · low confidence

The topic is parking, stopping and standing, and where each is not allowed. 6.44 is about where to position the vehicle when stopping for a traffic signal, in the section "Sharing the road with cyclists". It is not about stopping or standing in the parking sense. The rule may belong under intersections or sharing the road with cyclists rather than in the PARK set.

- Fix: Either remove the rule from the PARK set, or keep it and add a note: "Stop-line positioning at a signal, included because it restricts where a vehicle may stop."

**Triage:** rejected. The rule was added by reviewer decision (a0 M10.1); scope is settled.

## PARK-LOC-18: Room to clear the tracks before crossing

> WHEN about to cross railway tracks, the DRIVER MUST make sure there is enough room to cross the tracks completely before starting to cross.

### S2-012. Advice is raised to an obligation

*strength* · major · medium confidence

The cited sentence is framed as advice. 8.16: "Avoid stopping in the middle of railway tracks; for example, in heavy traffic, make sure you have enough room to cross the tracks completely before you begin." The governing verb is "Avoid", which the instructions list as ADVICE wording. The "make sure" clause is given only as an example of how to follow that advice ("for example"). Recording the rule as INSTRUCTION with MUST makes it stronger than the handbook's wording. If the extractor read "make sure" as the stronger wording, the note should say so, and it does not.

- Fix: Set force to "ADVICE" and modal to "SHOULD". Statement: "WHEN about to cross railway tracks, the DRIVER SHOULD make sure there is enough room to cross the tracks completely before starting to cross." Alternatively, keep MUST and add to the note: "The block's main wording is 'Avoid stopping…' (advice); 'make sure' is an example of how to follow it; the stronger wording was recorded."

**Triage:** fixed. The finding is right that 'make sure' is given as an example of how to follow 'Avoid stopping…'. LOC-18 is now ADVICE / SHOULD, and the note says why. This corrects the force chosen in a3 S3-001.

## PARK-LOC-19: Do not stop in a roundabout

> WHEN in a roundabout, the DRIVER MUST NOT stop, UNLESS stopping is needed to avoid a collision.

### S2-013. Note adds emergency-vehicle guidance not found in the cited block

*note* · minor · medium confidence

The note says "For an emergency vehicle, exit first and then pull over (PARK-PULL-10)." The only cited block says nothing about emergency vehicles: 9.51: "Keep moving: Once you are in the roundabout, do not stop except to avoid a collision; you have the right-of-way over entering traffic…". The guidance may be stated elsewhere in the handbook, but this rule's citations do not support it. Pointing to another rule's content without citing it can mislead a checker about what 9.51 says.

- Fix: Limit the note to what 9.51 supports: "Reason given: traffic in the roundabout has the right-of-way over entering traffic." If the cross-reference is kept, cite its source block and mark it as stated in another block. For example: "See PARK-PULL-10 (separate block) for what to do when an emergency vehicle approaches in a roundabout."

**Triage:** rejected. A note may name another rule (overtaking allow list, b2 S2-030).

## PARK-SIGN-01: Permissive parking sign

> WHEN in the area between permissive parking signs, the DRIVER MAY PARK there during the times posted, for no longer than any time limit posted on the sign.

### S2-014. Time-limit clause rests on the image alone, and the note does not say so

*note* · minor · medium confidence

The caption only says 18.12-c: "You may park in the area between the signs during the times posted." It says nothing about a maximum duration. The clause "for no longer than any time limit posted on the sign" comes from the sign image, which shows "30 min". The note mentions the example's 30 min, but it does not tell a checker that the time-limit part of the rule is inferred from the image and not from the text.

- Fix: Change the note to: "The sign is a green circle around a P. The signs are used in pairs or groups. The caption states only the posted times; the duration limit is inferred from the sign image, which shows 30 min, 9 AM-6 PM, MON-FRI. The cited blocks do not say what applies outside the posted times."

**Triage:** fixed. The note now says the time limit is taken from the sign image (overtaking error set: a reading not stated in the note).

### S2-015. Key term 'permissive parking signs' is neither defined nor in CAPITALS

*vocabulary* · minor · medium confidence

The condition "in the area between permissive parking signs" depends on the model recognizing one particular sign: a green circle around a P, with times and arrows. The name "permissive parking sign" is the extractor's own label, not handbook text. It appears in lowercase and has no vocabulary entry. The sign's appearance is given only in the note, so a reader of the statement alone cannot identify the sign.

- Fix: Add the vocabulary entry {"term": "PERMISSIVE PARKING SIGN", "definition": "A regulatory sign showing a P inside a green circle, with posted times and arrows, used in pairs or groups to mark an area where parking is allowed during the posted times.", "evidence": ["18.12"]}. Then write the condition as "in the area between PERMISSIVE PARKING SIGNS".

**Triage:** rejected. A sign may be named by its meaning, with its appearance in the note (overtaking allow list, S2-036; a2 S2-018).

## PARK-ACC-01: Accessible parking spaces

> WHEN at a parking space designated for people with disabilities, the DRIVER MUST NOT PARK there, UNLESS a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers is displayed in the vehicle.

### S2-016. PARK's loading/unloading carve-out lets permitless drivers stop in accessible spaces

*vocabulary* · major · medium confidence

The rule uses the defined term PARK, which the vocabulary defines from 18.17-c as "To stop a vehicle for any purpose other than loading or unloading passengers or merchandise". Read with that definition, the rule only forbids stopping for other purposes. A driver without a permit could therefore stop in an accessible space to load or unload passengers or merchandise. The cited blocks do not allow this. 18.23-c: "This parking space is only for vehicles displaying a valid Accessible Parking Permit." 11.26: "Never park in a space designated for people with disabilities unless you display an Accessible Parking Permit…". The note even says "PARK's meaning applies", which makes the loophole explicit. The 18.17-c definition belongs to the ordinary no-parking sign and is not stated for accessible spaces in the blocks shown.

- Fix: Write the action without the defined term, so the ban covers any use of the space. Set action to "park or stop the vehicle in that space" and the statement to: "WHEN at a parking space designated for people with disabilities, the DRIVER MUST NOT park or stop the vehicle in that space, UNLESS a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers is displayed in the vehicle." In the note, replace "so PARK's meaning applies" with: "18.23-c reserves the space only for vehicles displaying a permit; 18.17-c's loading/unloading exception for ordinary no-parking signs is not stated for accessible spaces."

**Triage:** rejected. Re-raises a2 S2-024 with no new evidence: the accessible-space sign (18.23) is the no-parking symbol with BY PERMIT ONLY, so PARK's meaning applies, and ACC-01's note says so.

## PARK-ACC-02: Accessible pick-up and drop-off curb areas

> WHEN at a curb area reserved for picking up and dropping off passengers with disabilities, the DRIVER MUST NOT stop there, UNLESS the vehicle displays a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers AND the stop is to pick up or drop off passengers with disabilities.

### S2-017. Action says only "stop" though the handbook and sign speak of standing or stopping

*fidelity* · minor · medium confidence

The action is "stop there". Block 11.26 says "This also applies to standing or stopping at curb areas reserved…", and the sign in 18.38 reads "NO STANDING". Stopping and standing are separate regulatory terms. Naming only "stop" leaves it unclear whether a briefly standing vehicle (e.g. waiting with a driver aboard) is covered.

- Fix: action: "stop or stand there"; statement: "WHEN at a curb area reserved for picking up and dropping off passengers with disabilities, the DRIVER MUST NOT stop or stand there, UNLESS the vehicle displays a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers AND the stop is to pick up or drop off passengers with disabilities."

**Triage:** rejected. Settled in a2 S2-026: "stop" covers standing, since to STAND is to stop.

### S2-018. Condition does not say how the reserved curb area is recognized

*clarity* · minor · medium confidence

The condition "at a curb area reserved for picking up and dropping off passengers with disabilities" gives no visible cue. The rule itself rests on the sign in 18.38 ("NO STANDING", wheelchair symbol, "BY PERMIT ONLY", arrows). Without naming that sign, a driving model cannot tell from the condition when the rule applies.

- Fix: when: "at a curb area reserved for picking up and dropping off passengers with disabilities, such as one marked by a NO STANDING / BY PERMIT ONLY sign showing the wheelchair symbol"

**Triage:** rejected. A sign may be named by its meaning, with its appearance in the note (overtaking allow list, S2-036; a2 S2-018). Same as a2 S2-027.

## PARK-ACC-03: Permit entitles parking in designated areas

> WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle AND the permit is displayed in the vehicle, the DRIVER MAY PARK, STAND or stop in designated disabled parking, standing and stopping areas.

### S2-019. ACCESSIBLE PARKING PERMIT definition builds in display, making the rule's display condition redundant

*vocabulary* · minor · medium confidence

The vocabulary defines ACCESSIBLE PARKING PERMIT as "A laminated permit, displayed in a vehicle, showing that a person with a disability is travelling in it." Under that definition the permit is displayed by definition, so the rule's separate condition "AND the permit is displayed in the vehicle" adds nothing. The definition also suggests the permit proves a person with a disability is in the vehicle, while 11.16 says it is a card that "may be displayed" and is "issued to the permit holder, not a specific vehicle". Display is a condition of use (11.26: "unless you display an Accessible Parking Permit"), not part of what the permit is.

- Fix: Change the vocabulary definition to: "A laminated card issued to a named person with a disability (the permit holder), not to a specific vehicle, which may be displayed in a vehicle in which that person is travelling." Keep evidence ["11.16"]. Leave the rule's condition "AND the permit is displayed in the vehicle" as it is.

**Triage:** fixed. ACCESSIBLE PARKING PERMIT is now "A laminated card that may be displayed in any vehicle in which a person with a disability is travelling.", close to 11.16's own words, so display stays a condition of the rules. It does not say "issued to a person", because of company permits (a0 V2).

## PARK-DOOR-01: Open doors only when safe

> WHEN the vehicle is parked, the DRIVER MUST NOT open a door without first making sure that doing so will not endanger any other person or vehicle or interfere with traffic.

### S2-020. Judgement phrases not listed as vague terms

*vague terms* · minor · medium confidence

The statement keeps the handbook's judgement-based wording, "making sure that doing so will not endanger any other person or vehicle or interfere with traffic". It gives no criteria for when opening a door endangers someone or interferes with traffic: no distance or gap to traffic, and no check to perform. 11.10 itself only says: "…without first making sure that you will not endanger any other person or vehicle or interfere with traffic." The instructions require each vague phrase kept in the rule to be listed in `vague_terms`, but the list is empty.

- Fix: Set vague_terms to: [{"term": "endanger any other person or vehicle", "explanation": "no clearance or check specified for judging danger"}, {"term": "interfere with traffic", "explanation": "does not say what degree of obstruction counts"}]

**Triage:** fixed. "endanger any other person or vehicle" and "interfere with traffic" added to vague_terms.

## PARK-DOOR-03: Check traffic and cyclists before opening a door

> WHEN parked at the side of the roadway AND about to open a door, the DRIVER MUST check traffic, look behind, and check the mirrors and blind spots for passing cyclists, taking extra precautions not to open the door in a cyclist's path.

### S2-021. Parallel-parking intro paragraph cited but says nothing about opening a door

*citation* · minor · medium confidence

The rule cites 11.30, which is about choosing and approaching a parallel-parking space. It reads: 11.30: "…find a space that is about one and one-half times longer than your vehicle. Check the traffic beside and behind and signal your wish to pull over and stop…". Its "check the traffic" step refers to pulling over, not to opening a door. The door-opening instruction for parallel parking is in 11.36 ("Check traffic before opening your door"), which the rule already cites. 11.30 only introduces the steps and gives the rule no direct support.

- Fix: Remove "11.30" from evidence: ["6.47", "11.2", "11.10", "11.11", "11.36", "11.41"].

**Triage:** rejected. The block that introduces a list stays cited with each list item (a0 C1; overtaking allow list, S2-088).

## PARK-DOOR-04: Door next to traffic: minimum time

> WHEN a door of the stopped vehicle needs to be opened next to traffic, the DRIVER MUST keep it open only long enough to load or unload passengers.

### S2-022. "stopped vehicle" does not match the handbook's "parked vehicle"

*faithfulness* · minor · medium confidence

The rule's condition reads "a door of the stopped vehicle needs to be opened next to traffic". The cited block 11.10 frames the whole passage around a parked vehicle: "Never open the door of your parked vehicle…", "…cyclists, who often ride close to parked cars…". It does not mention stopped vehicles in general. "Stopped" is broader (for example, stopped in traffic) and may be read as a defined parking or stopping status that the vocabulary does not define. This changes the rule's scope slightly and is not supported by the citation.

- Fix: when: "a door of the parked vehicle must be opened next to traffic"; statement: "WHEN a door of the parked vehicle must be opened next to traffic, the DRIVER MUST keep it open only long enough to load or unload passengers."

**Triage:** rejected. Settled in a0 M1 and a2 S2-034: "stopped" covers loading passengers.

## PARK-PAR-05: Check traffic, mirror and blind spot when pulling over to parallel park

> WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST check the traffic beside and behind, check the mirror before slowing down and check the blind spot before pulling into position to back up.

### S2-023. Right-hand-side condition of 11.30 dropped

*condition* · minor · medium confidence

The procedure in 11.30 is framed for one situation: "To parallel park on the right-hand side of the road, … Check the traffic beside and behind…". The rule's condition, "about to pull over for PARALLEL PARKING", drops this qualifier. Read alone, the "traffic beside and behind" check from 11.30 seems to apply to parallel parking on either side, for example on the left of a one-way road. The mirror and blind-spot checks from 29.234 are not tied to a side, so the generalisation is probably harmless. Still, it is not recorded anywhere.

- Fix: Either keep the condition as is and add to note: "11.30 describes the procedure for parallel parking on the right-hand side of the road; 29.234 (road-test checks) is not limited to a side, so the rule is applied generally." Or restrict the 11.30 part, with when: "about to pull over for PARALLEL PARKING on the right-hand side of the road".

**Triage:** ignored, as a2 S2-042: the steps are relative to the curb, so they hold on either side.

## PARK-PAR-06: Starting position for parallel parking

> WHEN getting into position for PARALLEL PARKING, the DRIVER MUST drive alongside the vehicle ahead of the empty space, leaving about a metre between the vehicles, and stop when the rear bumper of the DRIVER's vehicle is in line with that vehicle.

### S2-024. Right-hand-side condition from the handbook is dropped

*condition* · minor · medium confidence

The cited block frames this procedure for one side of the road only. 11.30: "To parallel park on the right-hand side of the road, find a space … Drive alongside, or parallel to, the vehicle ahead of the empty space, leaving about a metre between the vehicles. Stop when your rear bumper is in line with the other vehicle." The rule's condition, "getting into position for PARALLEL PARKING", leaves this out. The rule therefore reads as covering every parallel park, including the left side of a one-way road, which 11.28 permits. The cited steps are not written for that case.

- Fix: Set when to "getting into position for PARALLEL PARKING on the right-hand side of the road". Set statement to "WHEN getting into position for PARALLEL PARKING on the right-hand side of the road, the DRIVER MUST drive alongside the vehicle ahead of the empty space, leaving about a metre between the vehicles, and stop when the rear bumper of the DRIVER's vehicle is in line with that vehicle."

**Triage:** ignored, as a2 S2-042: the steps are relative to the curb, so they hold on either side.

## PARK-PAR-08: Reversing into the space

> WHEN reversing into a parallel-parking space, the DRIVER MUST reverse slowly and carefully with the steering wheel turned fully toward the curb, straighten the wheels while continuing to reverse when the outside rear corner of the vehicle in front can be seen, turn the wheel fully toward the road to bring the vehicle in line with the curb, and drive forward to straighten if not parallel.

### S2-025. Right-hand-side scope of the procedure is dropped

*condition* · minor · medium confidence

The steps are given only for parking on the right-hand side of the road. 11.30 says: "To parallel park on the right-hand side of the road… Follow these steps:". The rule's condition, "reversing into a parallel-parking space", is general. The directions "toward the curb" and "toward the road" are relative, so applying them to a left-side space would not be wrong in direction. However, the rule states more generally than its source.

- Fix: when: "reversing into a parallel-parking space on the right-hand side of the road" (and update the statement to match).

**Triage:** ignored, as a2 S2-042: the steps are relative to the curb, so they hold on either side.

### S2-026. "the vehicle in front" is ambiguous

*clarity* · minor · medium confidence

11.32 says "the outside rear corner of the vehicle in front of your space", meaning the parked vehicle ahead of the empty space. The rule's "the vehicle in front" could be read as any vehicle ahead of the driver.

- Fix: Change the phrase to "when the outside rear corner of the parked vehicle in front of the space can be seen".

**Triage:** fixed. "the outside rear corner of the parked vehicle in front of the space", as 11.32 says.

### S2-027. Condition frames the whole manoeuvre as 'reversing' but the action includes driving forward

*clarity* · minor · low confidence

The condition "reversing into a parallel-parking space" does not cover the last step, "drive forward to straighten if not parallel", which is not reversing. The condition also partly repeats the action "reverse slowly…".

- Fix: when: "parallel parking on the right-hand side of the road AND the vehicle is stopped with its rear bumper in line with the vehicle ahead of the empty space"; keep the action as the sequence of steps.

**Triage:** ignored. The condition names the manoeuvre, and the final forward step is part of the same 11.30 step list.

## PARK-PAR-09: Final position in the space

> WHEN entering a parallel-parking space, the DRIVER MUST move forward or backward once in the space to fit within the pavement markings or to leave room for the vehicle in front or behind to pull out, and not hit the curb or touch another vehicle.

### S2-028. A positioning step and a no-contact prohibition are merged under the wrong condition

*rule structure* · major · high confidence

The handbook gives two separate instructions that apply at different times. 29.246: "Once you are in the parking space, move forward or backward to fit within the pavement markings or to allow room for the vehicle in front or behind you to pull out." Separately: "Do not hit the curb or touch another vehicle while entering your parking space." The rule puts both under a single condition, "entering a parallel-parking space", and moves the real trigger for the adjustment into the action ("once in the space"). It also turns the prohibition into a MUST clause ("and not hit the curb or touch another vehicle") instead of a MUST NOT rule. As a result, the WHEN does not match when the adjustment applies. The statement also reads awkwardly as one obligation that bundles a prohibition, so a checker cannot evaluate the two parts separately.

- Fix: Split into two rules, both citing 29.246. (1) when: "the DRIVER's vehicle is in a parallel-parking space", modal MUST, action: "move forward or backward to fit within the pavement markings or to leave room for the vehicle in front or behind to pull out". Statement: "WHEN the DRIVER's vehicle is in a parallel-parking space, the DRIVER MUST move forward or backward to fit within the pavement markings or to leave room for the vehicle in front or behind to pull out." (2) when: "entering a parallel-parking space", modal MUST NOT, action: "hit the curb or touch another vehicle". Statement: "WHEN entering a parallel-parking space, the DRIVER MUST NOT hit the curb or touch another vehicle."

**Triage:** rejected. Re-raises a2 S2-053 with no new evidence; the positive-then-negated form is accepted (overtaking a0 M3; this scope's a0 G2).

### S2-029. Vague term listed too narrowly

*vague terms* · minor · low confidence

The vague term is given as just "room". The phrase that leaves the judgement open is "leave room for the vehicle in front or behind to pull out": the handbook gives no distance, and how much room is needed depends on the other vehicle. Listing only the single word is less precise than the instructions expect.

- Fix: Change the vague term to {"term": "leave room for the vehicle in front or behind to pull out", "explanation": "no distance given"}.

**Triage:** fixed. The vague term is now "leave room for the vehicle in front or behind to pull out" (overtaking error set: vague entry narrower than the phrase).

## PARK-PAR-10: Signal before slowing to parallel park

> WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST signal the intention to pull over and stop before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point.

### S2-030. Exception drops the whole signal duty instead of only delaying it

*exception scope* · minor · medium confidence

The rule says the DRIVER "MUST signal the intention to pull over and stop before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways…". Read on its own, the UNLESS removes the duty to signal at all when such vehicles are waiting. The handbook only changes the timing. 29.236: "Turn on your signal before slowing down unless there are vehicles waiting… Wait until you have passed these entrances…". 11.30 requires signalling in every case: "signal your wish to pull over and stop". The note points to PARK-PAR-11, but the rule itself is misleading taken alone.

- Fix: Keep the signal duty unconditional and limit the exception to its timing. Set action to "signal the intention to pull over and stop before slowing down, or, where vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, as soon as those entrances have been passed" and set unless to "". Alternatively, add to the note: "The exception only delays the signal until the entrances are passed; it does not remove the duty to signal."

**Triage:** rejected. The waiting-vehicles case is PARK-PAR-11, added in a2 S2-056, and PAR-10's note points to it, as RS-02 points to RS-11 (allow list: a note that already says it).

## PARK-SEC-01: Secure the parked vehicle

> WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission, UNLESS the stop is a ROADSIDE STOP.

### S2-031. Parallel-parking and hill-parking steps generalised to all parking

*scope* · major · medium confidence

The rule applies to every vehicle that "has been properly PARKED". The cited blocks give this step only in two settings. 11.35 is a step in the parallel-parking list, introduced by 11.30: "To parallel park on the right-hand side of the road… Follow these steps:". 11.41 covers hill parking only: "When parking on a hill, always set the parking brake…". Nothing shown states it for parking in general, such as angle or perpendicular parking or a parking lot. The note admits the rule is "Generalised", but a driving model would read it as a universal obligation that the blocks do not support. Merging the two passages also loses 11.41's own condition ("on a hill") and its stronger "always".

- Fix: Split into two rules. (1) when: "the DRIVER has finished parallel parking and the vehicle is properly PARKED"; action: "set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission"; evidence ["11.30", "11.35"]. (2) when: "PARKING on a hill"; action: "always set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission"; evidence ["11.41"]. Use the UNLESS ROADSIDE STOP exception and the 11.49 citation only where they are still needed.

**Triage:** rejected. Re-raises a2 S2-061, which recorded the generalisation in the note. 11.41's 'on a hill' case is covered, since the rule applies to every properly parked vehicle.

### S2-032. PARKED is in capitals but has no vocabulary entry

*vocabulary* · minor · medium confidence

The statement writes "properly PARKED" in capitals, marking it as a defined term. Only DRIVER and ROADSIDE STOP are listed among the vocabulary the rule uses. A reader cannot tell what counts as PARKED, for example whether it differs from a ROADSIDE STOP, and that distinction is exactly what the exception depends on.

- Fix: Add a vocabulary entry for PARK/PARKED (e.g. "Leaving a vehicle stopped at the side of the road or in a parking space, other than briefly for a ROADSIDE STOP"), citing a handbook definition if there is one. Otherwise write "parked" in lowercase.

**Triage:** rejected. Settled in a1: the PARK entry defines PARKED.

## PARK-RS-01: Checks before a roadside stop

> WHEN about to slow down for a ROADSIDE STOP, the DRIVER MUST check the mirrors and blind spot to see when the way is clear, scan for signs to see whether the stop is legal, and scan the road for traffic approaching from the front and rear.

### S2-033. Conditional right blind-spot check in 29.171 is left out

*completeness* · minor · medium confidence

The rule cites 29.171 and takes its sign check and front-and-rear scan, but leaves out the last instruction of the same block: 29.171: "If there is a chance of traffic or pedestrians overtaking you on the right, check your right blind spot just before pulling over." This step has its own condition and timing (just before pulling over, not before slowing down), so it cannot simply be added to this rule's action. The note does not say it is handled elsewhere, so a checker cannot tell whether it was dropped. If no other rule covers it, the procedure the driving model receives is incomplete.

- Fix: Add a separate rule. id PARK-RS-02, force INSTRUCTION, modal MUST, actor DRIVER. when: "about to pull over for a ROADSIDE STOP AND there is a chance of traffic or pedestrians overtaking the DRIVER on the right". action: "check the right blind spot just before pulling over". unless: "". statement: "WHEN about to pull over for a ROADSIDE STOP AND there is a chance of traffic or pedestrians overtaking the DRIVER on the right, the DRIVER MUST check the right blind spot just before pulling over." vague_terms: [{"term": "a chance of traffic or pedestrians overtaking", "explanation": "no likelihood or distance given"}]. evidence: ["29.171"]. In this rule's note, add: "The conditional right blind-spot check in 29.171 is rule PARK-RS-02."

**Triage:** partly fixed. The check is already PARK-RS-10 (duplicates ignored: CA a2 S2-041); RS-01's note now points to it.

## PARK-RS-06: Hazard lights after a roadside stop

> WHEN stopped for a ROADSIDE STOP, the DRIVER MUST turn off the turn signal and turn on the HAZARD LIGHTS.

### S2-034. Note omits that the rule is cited from two separate passages

*note* · minor · low confidence

The rule cites two passages that state the same instruction. 11.48 is in the general roadside-stop directions: "Turn off your signal and turn on your hazard lights." 29.181 is in the Level Two Road Test section: "Turn off your signal and turn on your hazard lights." Yet `note` is empty. The instructions' example uses `note` for a rule "Stated on two pages". A checker should also know that one source describes what is expected during a road test rather than general driving.

- Fix: Set note to: "Stated twice with the same wording: in the roadside stop directions (11.48) and in the Level Two Road Test description of a roadside stop (29.181)."

**Triage:** ignored, as a2 S2-067: the citations show both sources, and the road-test block repeats the page-11 wording.

## PARK-RS-09: Roadside stop on a hill

> WHEN making a ROADSIDE STOP on a hill, the DRIVER MUST set the wheels against the curb in the appropriate direction to keep the vehicle from rolling.

### S2-035. Note omits that the rule is stated on two pages

*note* · minor · medium confidence

The rule cites two blocks with the same text. 11.49 (Parking along roadways) and 29.183 (The Level Two Road Test) both say: "When parking on a hill, set your wheels against the curb, in the appropriate direction to keep your vehicle from rolling." The note mentions only the cross-reference to PARK-HILL rules. It does not say the rule is stated in two places, both as a plain command, which the instructions ask a checker to be told.

- Fix: Set note to: "Stated twice with identical wording, on page 11 (Roadside stop) and page 29 (Level Two Road Test, Roadside stop > Park), both as a plain command. The appropriate wheel directions are given in PARK-HILL-01 to PARK-HILL-03."

**Triage:** ignored, as a2 S2-067: the citations show both sources, and the road-test block repeats the page-11 wording.

## PARK-RS-12: Roadside stop: steer to the side, slowing steadily

> WHEN making a ROADSIDE STOP, the DRIVER MUST steer to the side of the road, steadily reducing speed.

### S2-036. Road-test block cited without saying so in the note

*citation* · minor · low confidence

The rule cites 29.175, which comes from "The Level Two Road Test" section, where the examiner describes what is expected during the test: 29.175: "Steadily reduce speed as you approach the stop…". It supports only the "steadily reducing speed" part of the rule, not "steer to the side of the road". The main source, 11.47, already states the whole action: "Steer to the side of the road, steadily reducing speed…". The note does not say that a second passage, set in the road-test context, repeats part of the rule. A checker could take 29.175 as an independent general instruction, or wonder why a road-test block is cited.

- Fix: Change note to: "Stated in 11.47; the speed part is repeated in the Level Two road-test description (29.175). Where to stop is PARK-RS-03 (curb) and PARK-RS-04 (no curb)." Alternatively, drop 29.175 from evidence and keep ["11.44", "11.47"].

**Triage:** ignored, as a2 S2-067: the citations show both sources, and the road-test block repeats the page-11 wording.

## PARK-OUT-02: Prepare the vehicle to leave a roadside stop

> WHEN pulling out from a ROADSIDE STOP or a parallel-parking space, the DRIVER MUST release the parking brake and move the gear selector to drive or shift into first gear.

### S2-037. Drive/first-gear step is applied to parallel-parking spaces without support

*faithfulness* · major · high confidence

The rule tells a driver leaving "a parallel-parking space" to "move the gear selector to drive or shift into first gear". The only cited block for parallel parking, 29.252, says only: "Release the parking brake and select the correct gear to move back onto the road." The drive/first-gear wording comes from 11.51/11.52, which cover only "pulling out from a roadside stop". Combining the two blocks adds a gear choice the handbook does not give for parallel parking, where the correct gear may depend on the vehicle's position. The note admits the difference but leaves the statement unchanged.

- Fix: Split into two rules. (1) PARK-OUT-02: when "pulling out from a ROADSIDE STOP", statement "WHEN pulling out from a ROADSIDE STOP, the DRIVER MUST release the parking brake and move the gear selector to drive or shift into first gear.", evidence ["11.51","11.52","29.187"]. (2) A new rule: "WHEN moving back onto the road from a parallel-parking space, the DRIVER MUST turn on the engine, release the parking brake and select the correct gear.", evidence ["29.252"], with vague_terms [{"term":"the correct gear","explanation":"gear not specified"}].

**Triage:** fixed, reversing b0 m5 on the finding's point that the gear wording is not stated for parallel parking (as 29.248 was kept off SEC-01 in a0 M6). OUT-02 is now roadside stop only (11.51, 11.52, 29.187). New **PARK-OUT-08**: "WHEN moving back onto the road from a parallel-parking space, the DRIVER MUST turn on the engine, release the parking brake and select the correct gear to move back onto the road." (29.252; vague term "the correct gear").

### S2-038. Cited instruction to turn on the engine is left out of the action

*completeness* · minor · medium confidence

Both road-test blocks, 29.187 and 29.252, begin with "Turn on the engine." This is part of the same resume step, but the rule mentions it only in the note. A driving model reading the statement would not see it.

- Fix: Either put the step in the action, for example "turn on the engine, release the parking brake and move the gear selector to drive or shift into first gear", or keep the note and make clear that this step rests only on 29.187/29.252.

**Triage:** partly fixed. The engine step is in the new OUT-08, which follows 29.252. For the roadside stop it stays in OUT-02's note, since 11.52 does not state it.

## PARK-OUT-04: Mirror and blind-spot check before pulling away

> WHEN just before pulling away from a ROADSIDE STOP or a parallel-parking space, the DRIVER MUST check the mirrors and blind spot to make sure the way is clear of vehicles and cyclists.

### S2-039. Roadside-stop check merged with a parallel-parking check whose stated purpose is not supported

*rule splitting / support* · minor · medium confidence

The rule combines two situations from different sections into one entry: a ROADSIDE STOP and a parallel-parking space. The action, "check the mirrors and blind spot to make sure the way is clear of vehicles and cyclists", comes only from the roadside-stop passage: 11.54: "Just before pulling away from the stop, check your mirrors and blind spot to make sure the way is clear of vehicles and cyclists." The parallel-parking source says only 29.256: "Just before pulling out of the parking spot, check your mirrors and your blind spot." So for parallel parking, the "clear of vehicles and cyclists" part is not supported by the citations. The note admits this, but the statement still applies it. The instructions say to keep apart rules that apply to different situations. The merged form also blurs that the road test names the left blind spot only for the roadside stop (29.191).

- Fix: Split the rule into two. PARK-OUT-04: when "just before pulling away from a ROADSIDE STOP", action "check the mirrors and blind spot (the left blind spot) to make sure the way is clear of vehicles and cyclists", evidence ["11.51","11.54","29.191"], note "The road test (29.191) specifies the left blind spot." New rule: when "just before pulling out of a parallel-parking space", action "check the mirrors and blind spot", evidence ["29.256"], note "Stated in the Level Two road-test description."

**Triage:** fixed, as for S2-037. OUT-04 is now roadside stop only (11.51, 11.54, 29.191). New **PARK-OUT-09**: "WHEN just before pulling out of a parallel-parking space, the DRIVER MUST check the mirrors and blind spot." (29.256).

## PARK-OUT-05: Accelerate smoothly to blend with traffic

> WHEN pulling out from a ROADSIDE STOP or a parallel-parking space, the DRIVER MUST return to normal traffic speed by accelerating smoothly to blend with the traffic around the vehicle, accelerating moderately in light traffic.

### S2-040. Light-traffic condition is buried inside the action

*grammar* · minor · medium confidence

The action ends with "…, accelerating moderately in light traffic". This puts a condition (light traffic) inside the ACTION instead of in WHEN. The resulting sentence merges two situations, so a model cannot cleanly tell when the "moderately" part applies. The handbook gives it as a separate sentence: 11.55: "In light traffic, accelerate moderately."

- Fix: Split into two rules. Rule 1: when "pulling out from a ROADSIDE STOP or a parallel-parking space", action "return to normal traffic speed by accelerating smoothly to blend with the traffic around the vehicle". Rule 2: when "pulling out from a ROADSIDE STOP or a parallel-parking space AND traffic is light", action "accelerate moderately", force INSTRUCTION, modal MUST, vague terms "moderately" and "traffic is light".

**Triage:** ignored. The trailing clause reads clearly as the light-traffic case; splitting it would add a rule for little gain.

### S2-041. Manual-transmission gear-shift instruction is left in the note

*completeness* · minor · low confidence

All cited blocks give a plain command: 11.55: "In a vehicle with manual trans­mission, shift gears as you increase speed." The extractor put this only in the note: "In a manual vehicle, shift gears as speed increases." A note is not a rule, so this INSTRUCTION drops out of the rule set.

- Fix: Either add a separate rule: "WHEN pulling out from a ROADSIDE STOP or a parallel-parking space AND driving a vehicle with manual transmission, the DRIVER MUST shift gears as speed increases." (force INSTRUCTION, evidence 11.55, 29.193, 29.258), or make the note say that this is covered by its own rule.

**Triage:** ignored, as a2 S2-090: gear shifting is driving technique, not parking or stopping.

## PARK-OUT-07: Cancel the signal after leaving a parallel-parking space

> WHEN leaving a parallel-parking space, the DRIVER MUST turn off the signal after leaving the parking space.

### S2-042. Unclear which signal is cancelled, and redundant timing

*clarity* · minor · medium confidence

The action "turn off the signal after leaving the parking space" refers to "the signal" without saying it is the turn signal switched on to pull out, so the rule does not stand on its own as the instructions require. The condition "WHEN leaving a parallel-parking space" also clashes with the action's "after leaving the parking space": the rule seems to apply while the driver is still leaving, yet the action happens only afterwards. The source, 29.260: "Turn off your signal after you leave the parking space." (section Parallel park > Resume > Cancel signal), describes the turn signal used to resume driving.

- Fix: when: "the DRIVER has left a parallel-parking space with the turn signal on"; action: "turn off the turn signal"; statement: "WHEN the DRIVER has left a parallel-parking space with the turn signal on, the DRIVER MUST turn off the turn signal."

**Triage:** fixed. OUT-07 now reads "WHEN the DRIVER has left a parallel-parking space, the DRIVER MUST turn off the turn signal."

## PARK-COND-01: Drowsy: pull off and park safely

> WHEN the DRIVER has any warning sign of serious drowsiness, the DRIVER MUST pull off the road, PARK in a safe, secure place, using a well-lit rest stop or truck stop on a busy road, lock the doors, roll up the windows and take a nap.

### S2-043. Condition does not list the eight warning signs it refers to

*completeness* · major · high confidence

The rule is triggered by "any warning sign of serious drowsiness", but neither the rule nor the vocabulary says what those signs are. They are listed only in the cited blocks, e.g. 13.28: "You have difficulty keeping your eyes open.", 13.34: "Your vehicle drifts into the next lane…", 13.35: "You have drifted off the road…". 13.36 says "If you have one of these symptoms…", so the trigger is this closed list of eight. A model reading only the rule cannot tell when it applies, and the phrase is not listed in vague_terms either.

- Fix: Write the signs into the condition: "when": "the DRIVER has difficulty keeping the eyes open OR the DRIVER's head keeps tilting forward OR the DRIVER's mind keeps wandering and the DRIVER cannot concentrate OR the DRIVER yawns frequently OR the DRIVER cannot remember details of the last few kilometres travelled OR the DRIVER is missing traffic lights and signals OR the vehicle drifts into the next lane and the DRIVER has to jerk it back OR the vehicle has drifted off the road and narrowly avoided a crash". Alternatively, define a vocabulary term SERIOUS DROWSINESS SIGN, list the eight signs and cite 13.27–13.35.

**Triage:** fixed with a vocabulary term rather than eight conditions. **WARNING SIGN OF SERIOUS DROWSINESS** lists the eight signs (evidence 13.27–13.35). COND-01 now reads "WHEN the DRIVER has any WARNING SIGN OF SERIOUS DROWSINESS…".

### S2-044. Rest-stop wording is reworded and made ambiguous

*faithfulness* · minor · medium confidence

13.36 says "Use well-lit rest stops or truck stops on busy roads." The rule turns this into "PARK in a safe, secure place, using a well-lit rest stop or truck stop on a busy road". This reads as if a rest stop is the only acceptable safe place. It also leaves open whether "well-lit" and "on a busy road" apply to both rest stops and truck stops. The handbook gives this as a separate command that illustrates what a safe, secure place is.

- Fix: Keep the handbook's sentence structure: "action": "pull off the road and PARK in a safe, secure place, such as a well-lit rest stop or truck stop on a busy road, then lock the doors, roll up the windows and take a nap". Alternatively, split the rest-stop command into its own rule. Add a note on how the modifiers are read.

**Triage:** rejected. Re-raises a2 S2-095, which replaced "such as" so the rest-stop command is not softened to an example.

### S2-045. Note is empty, though the rule rests on a list and a lead-in sentence

*note* · minor · medium confidence

The rule draws its trigger from the list in 13.28–13.35, introduced by 13.27, while the action comes from 13.36. The note does not explain this. 13.27 also contains a separate advice rule, "Always avoid driving when you are feeling drowsy". The note should say that this is not part of this rule. The action also bundles steps that are not about parking (lock the doors, roll up the windows, take a nap) under the parking topic, with no comment.

- Fix: "note": "The trigger is the list of eight warning signs in 13.28–13.35, introduced by 13.27; the action is from 13.36. The general advice in 13.27 to avoid driving when drowsy is a separate ADVICE rule. Locking the doors, rolling up the windows and napping are included because 13.36 states them in the same instruction."

**Triage:** ignored. With S2-043 the trigger is defined in the vocabulary. The 13.27 advice not to drive when drowsy is not a parking rule.

## PARK-COND-02: Fog: get off the road into a safe parking area

> WHEN driving in fog AND visibility is decreasing rapidly, the DRIVER MUST pull off the road into a safe parking area and wait for the fog to lift.

### S2-046. Note does not record that the passages word the rule differently

*note* · minor · medium confidence

The rule uses force INSTRUCTION / MUST, which matches the plain command in 14.36: "pull off the road into a safe parking area and wait for the fog to lift." However, 14.11 frames the same step as advice: "there are a number of safe driving tips you should follow. If visibility is decreasing rapidly, move off the road…". 14.13 also calls the list "safe-driving tips". The instructions say that when two passages word the same rule differently, the stronger wording is recorded and the note says so. The note only says "Stated in 14.11 and 14.36" and does not mention the softer "tips you should follow" framing. A checker cannot see why MUST was chosen over SHOULD.

- Fix: Change note to: "Stated in 14.11 and 14.36. 14.11 and 14.13 present it among 'safe driving tips you should follow'; 14.36 words it as a plain command ('pull off the road…'), so the stronger INSTRUCTION wording is recorded. When the fog is too dense to continue, see PARK-COND-08 (and PARK-COND-03 for lights). Blowing snow and whiteouts are PARK-COND-05 and PARK-COND-09."

**Triage:** fixed. COND-02's note now records 14.11's softer 'tips you should follow' and 14.36's plain command, which is the wording recorded (overtaking a0 M8).

## PARK-COND-06: Stuck gas pedal: stop, preferably off the road

> WHEN the gas pedal sticks AND lifting it with the foot has not worked, the DRIVER MUST turn on the HAZARD LIGHTS, shift to neutral, stop as soon as it is safe to do so, turn off the ignition and not drive away.

### S2-047. Title promises 'preferably off the road' but the rule omits it

*completeness* · minor · medium confidence

The title is "Stuck gas pedal: stop, preferably off the road", but the action only says "stop as soon as it is safe to do so". The handbook puts the location in the same sentence as the stop: 15.5: "…stop as soon as you safely can, preferably off the road." The note moves this to a separate rule ("PARK-COND-10"). That splits one instruction into pieces, which the instructions forbid ("do not split one rule into pieces"). A model reading only this rule would not learn where it should stop, even though its title says so.

- Fix: Set action to "turn on the HAZARD LIGHTS, shift to neutral, stop as soon as it is safe to do so, preferably off the road, turn off the ignition and not drive away". Update the statement to match. Add a note: "'preferably off the road' is softer, advisory wording within the instruction." Drop the cross-reference to PARK-COND-10, or merge PARK-COND-10 into this rule.

**Triage:** fixed, as a title fix (overtaking error set). COND-06 is now "Stuck gas pedal: stop as soon as it is safe". The a2 S2-104 split (MUST stop; SHOULD stop off the road) stays.

### S2-048. Note's cross-reference to its own cited block is confusing

*note* · minor · medium confidence

The note says "15.5 says to stop preferably off the road (PARK-COND-10)", but 15.5 is this rule's own and only citation. Pointing a checker to another rule for content of the same block is confusing. It also shows the detail was left out of this rule on purpose.

- Fix: Rewrite the note as: "The same block says to first try lifting the pedal with the foot, and not to reach down with the hands while the vehicle is moving; it also says to call for help." Include 'preferably off the road' in the action.

**Triage:** fixed. COND-06's note now says the 'preferably off the road' advice is recorded as PARK-COND-10.

## PARK-COND-10: Stuck gas pedal: stop off the road if possible

> WHEN the gas pedal sticks AND lifting it with the foot has not worked, the DRIVER SHOULD stop off the road.

### S2-049. Statement drops 'preferably' and 'as soon as you safely can', so off-road stopping reads as the goal

*faithfulness* · minor · medium confidence

The statement says only "the DRIVER SHOULD stop off the road". 15.5 says: "stop as soon as you safely can, preferably off the road". In the handbook, stopping off the road is a preference inside an immediate stop. Read alone, the rule could suggest the driver keep driving with a stuck pedal until an off-road spot appears. The title ("stop off the road if possible") keeps the qualifier, but the statement does not. The note mentions the wording but does not fix the rule. Once the qualifier is restored, it is a vague term and needs a vague_terms entry.

- Fix: Set action to "stop off the road where possible when stopping as soon as it is safe to do so". Statement: "WHEN the gas pedal sticks AND lifting it with the foot has not worked, the DRIVER SHOULD stop off the road where possible when stopping as soon as it is safe to do so." Add vague_terms: [{"term": "where possible", "explanation": "does not say when an off-road stop is possible"}, {"term": "as soon as it is safe", "explanation": "no criterion for safety given"}].

**Triage:** fixed. COND-10 is now "…the DRIVER SHOULD stop off the road where possible.", with the vague term "where possible". The note quotes 15.5's "as soon as you safely can, preferably off the road".

## PARK-COND-11: Tire blowout: stop off the road

> WHEN a tire blows out, the DRIVER MUST take the foot off the gas pedal to slow down, steer the vehicle firmly in the intended direction and bring the vehicle to a stop off the road.

### S2-050. Most of the rule is emergency vehicle control, outside the parking/stopping topic

*scope* · minor · medium confidence

The topic is "parking, stopping and standing a vehicle, and where each is not allowed". Block 15.16 is about handling a blowout: "Take your foot off the gas pedal to slow down and steer the vehicle firmly in the direction you want to go. Bring the vehicle to a stop off the road." Only the last sentence, where to stop, touches the topic. The rule's action also includes "take the foot off the gas pedal to slow down, steer the vehicle firmly in the intended direction". These are emergency steering steps, not parking or stopping rules. Keeping them puts out-of-scope content into the parking ground truth.

- Fix: Limit the rule to the stopping element. Set action to "bring the vehicle to a stop off the road" and statement to "WHEN a tire blows out, the DRIVER MUST bring the vehicle to a stop off the road." Set vague_terms to []. Add the note: "Block 15.16 also instructs slowing by releasing the gas pedal and steering firmly; these are emergency-handling steps outside the parking topic."

**Triage:** ignored, as a2 S2-105 did for COND-06: 15.16 gives the steps as one instruction, and the rule was added whole in a3 S3-003.

## PARK-PULL-01: Emergency vehicle: stop near the right-hand curb

> WHEN an EMERGENCY VEHICLE is approaching from any direction with its flashing red or red and blue lights, or siren or bell sounding, AND the DRIVER is bringing the vehicle to a stop, the DRIVER MUST stop as near as is practical to the right-hand curb or edge of the roadway, UNLESS the road is a one-way road or a divided highway having more than two lanes of traffic.

### S2-051. Stop is made a condition instead of being required

*completeness* · minor · medium confidence

The rule only applies "AND the DRIVER is bringing the vehicle to a stop", so on its own it reads as if stopping were optional. The cited block 13.91 says the stop itself is mandatory: "you are required to bring your vehicle to an immediate stop." The note says 13.91 "requires the immediate stop", but the rule does not carry that requirement, and it is unclear whether another rule does. A model reading only this rule would not learn that it must stop.

- Fix: Fold the obligation into the action. Set when: "an EMERGENCY VEHICLE is approaching from any direction with its flashing red or red and blue lights, or siren or bell sounding". Set action: "bring the vehicle to an immediate stop as near as is practical to the right-hand curb or edge of the roadway". Alternatively, make sure a separate rule cites 13.91 for the immediate stop and name its id in the note.

**Triage:** rejected. The general duty to stop (13.91) is a traffic-control stop, left out of scope in b0 and a3 S3-004. PULL-01 is about where to stop.

### S2-052. Shoulder prohibition not reflected for 'edge of the roadway'

*clarity* · minor · medium confidence

The action says to stop near "the right-hand curb or edge of the roadway". The same cited block, 13.92, adds: "Do not move onto or stop on the shoulder of the roadway, as emergency vehicles may be travelling along it." Without this, a model could read "edge" as allowing it to pull onto the shoulder. The note does not say that the shoulder case is covered elsewhere.

- Fix: Add to the note: "'Edge of the roadway' excludes the shoulder; 13.92 forbids moving onto or stopping on the shoulder (separate rule)."

**Triage:** fixed. PULL-01's note now says 'edge of the roadway' does not include the shoulder (PARK-PULL-04).

### S2-053. Ambiguous lowercase 'or' and scope of 'more than two lanes'

*grammar* · minor · low confidence

The condition joins alternatives with lowercase "or" inside one FACT: "flashing red or red and blue lights, or siren or bell sounding". The grammar provides OR for this. The exception "a one-way road or a divided highway having more than two lanes of traffic" also leaves open whether the lane count applies to one-way roads. The handbook wording is equally ambiguous, but the note does not flag it as wording that could be read two ways.

- Fix: Rewrite the condition as "an EMERGENCY VEHICLE is approaching from any direction with its flashing red or red and blue lights OR an EMERGENCY VEHICLE is approaching from any direction with its siren or bell sounding". Add to the note: "13.92 is ambiguous whether 'having more than two lanes' qualifies one-way roads as well as divided highways."

**Triage:** partly fixed. The lowercase "or" inside one fact of an AND chain is the accepted form (overtaking a0 G1). The note now records that 13.92 is unclear whether 'having more than two lanes' qualifies one-way roads.

## PARK-PULL-02: Emergency vehicle on a one-way or divided road: closest curb

> WHEN an EMERGENCY VEHICLE is approaching from any direction with its flashing red or red and blue lights, or siren or bell sounding, AND the DRIVER is on a one-way road or a divided highway having more than two lanes of traffic, the DRIVER MUST stop as near as is practical to the closest curb or edge of the roadway.

### S2-054. The 'immediate' stop from 13.91 is dropped

*completeness* · minor · low confidence

The rule cites 13.91 for the duty to stop: 13.91: "…you are required to bring your vehicle to an immediate stop." The action "stop as near as is practical to the closest curb or edge of the roadway" leaves out that the stop must be immediate. Nothing in the rule now says how promptly the driver must stop. 13.91 is cited only as the trigger, yet its main content is lost.

- Fix: Set action to "immediately stop as near as is practical to the closest curb or edge of the roadway" and update the statement to match. Alternatively, add to note: "13.91 requires the stop to be immediate; this rule only governs where to stop on one-way roads and divided highways with more than two lanes."

**Triage:** partly fixed, in the note: 13.91 requires the stop to be immediate. The duty to stop itself is out of scope, as for S2-051.

## PARK-PULL-04: Emergency vehicle: keep off the shoulder

> WHEN stopping for an approaching EMERGENCY VEHICLE, the DRIVER MUST NOT move onto or stop on the shoulder of the roadway, UNLESS the EMERGENCY VEHICLE is a police vehicle signalling the DRIVER to pull over.

### S2-055. Police pull-over exception is not supported by the cited block

*citation* · major · high confidence

The rule adds the exception "UNLESS the EMERGENCY VEHICLE is a police vehicle signalling the DRIVER to pull over", but the only cited block states the prohibition without any exception. 13.92 says: "Do not move onto or stop on the shoulder of the roadway, as emergency vehicles may be travelling along it." Nothing in 13.92 mentions police signalling a driver to pull over or allows the shoulder in that case. The exception changes when the prohibition applies, yet it rests on no cited evidence. The note points to PARK-PULL-07 for police stops, which suggests the extractor drew on another passage without citing it. If that situation is a separate rule, it does not belong in this rule's `unless`.

- Fix: Remove the exception: set unless to "" and statement to "WHEN stopping for an approaching EMERGENCY VEHICLE, the DRIVER MUST NOT move onto or stop on the shoulder of the roadway." If the handbook states a police pull-over exception elsewhere, keep it only with that block added to evidence and a note saying the rule draws on two places.

**Triage:** partly fixed. The exception stays: it was added in a3 S3-010 so the rule does not contradict others. Its support is now cited (13.97, which tells a driver being pulled over to stop on the shoulder where possible), and the note says the exception is inferred from those blocks (overtaking error set: a supporting block not cited).

## PARK-PULL-05: Keep shoulders, intersections and ramps clear

> WHEN approaching a stopped EMERGENCY VEHICLE or tow truck, the DRIVER MUST keep roadway shoulders, intersections and highway ramps clear for emergency-vehicle use.

### S2-056. 'emergency-vehicle use' is written in lowercase although EMERGENCY VEHICLE is a defined term

*vocabulary* · minor · medium confidence

The action says "keep roadway shoulders, intersections and highway ramps clear for emergency-vehicle use". It refers to the defined term EMERGENCY VEHICLE in lowercase and hyphenated form, while the condition of the same rule uses the capitalised term. The instructions require a phrase that names a vocabulary term with its defined meaning to be written in CAPITALS.

- Fix: action: "keep roadway shoulders, intersections and highway ramps clear for use by EMERGENCY VEHICLEs"; statement: "WHEN approaching a stopped EMERGENCY VEHICLE or tow truck, the DRIVER MUST keep roadway shoulders, intersections and highway ramps clear for use by EMERGENCY VEHICLEs."

**Triage:** fixed. "clear for use by EMERGENCY VEHICLES".

### S2-057. 'keep … clear' does not say what the driver must not do

*clarity* · minor · low confidence

The action "keep roadway shoulders, intersections and highway ramps clear" copies 13.114: "Keep roadway shoulders, intersections and highway ramps clear for emergency-vehicle use." A driving model reading only the statement cannot tell whether this forbids stopping or parking there, or also forbids driving through those areas. That reading is given only in the note ("Read as: do not stop on…"). This rule is filed under parking, but its statement does not say it concerns stopping or parking.

- Fix: Keep the handbook wording and make the parking meaning visible in the note, which already explains it. Add to the note: "The statement itself does not say whether passing through these areas is also forbidden; the handbook leaves this open." Alternatively, add "clear" to vague_terms with the explanation "does not say whether only stopping or also driving through is excluded".

**Triage:** rejected. The note already gives the reading (allow list: a note that already says it).

## PARK-PULL-06: Police signal: pull over to the right and stop

> WHEN a police officer signals the DRIVER to pull over, the DRIVER MUST pull over as far to the right as it is safe to do so and come to a complete stop.

### S2-058. Police pull-over rule is outside the parking topic

*scope* · minor · low confidence

The topic is "parking (parking, stopping and standing a vehicle, and where each is not allowed)". Block 5.21 sits under "Obey police" on the page "Driving along". It is about obeying a police officer's signal: "When a police officer signals you to pull your vehicle over, you must pull over as far to the right as you safely can and come to a complete stop." The rule does involve stopping, but it is a rule about complying with police, not about where or when a vehicle may be parked, stopped or left standing. If it stays in the ground-truth set for this topic, extractions that correctly leave it out would be wrongly penalised.

- Fix: Either remove PARK-PULL-06 from the parking set and keep it for a police-compliance or general-driving topic, or keep it and add a note: "Included because it requires the driver to stop; the source is the 'Obey police' section, not a parking section."

**Triage:** rejected. The rule was added by reviewer decision (a0 M10.5); scope is settled.

## PARK-PULL-07: Pulled over by police: stop on the shoulder

> WHEN the vehicle is being pulled over by a police officer, the DRIVER MUST bring the vehicle to a safe stop on the shoulder of the roadway, away from traffic, where possible, UNLESS the officer directs the DRIVER to stop elsewhere.

### S2-059. Side-street alternative is left out of a MUST rule

*exception* · major · medium confidence

The rule says the DRIVER "MUST bring the vehicle to a safe stop on the shoulder of the roadway … where possible", and its only exception is the officer's direction. But 13.97 gives the shoulder and a side street as equal options: "…onto the shoulder of the roadway where possible, or turn and stop on a side street with less traffic if in the immediate vicinity." Read alone with the stronger MUST, this rule makes turning onto a nearby quieter side street a violation. Putting the side street in a separate rule (PARK-PULL-09) does not remove that conflict.

- Fix: Set unless to: "a side street with less traffic is in the immediate vicinity and the DRIVER turns and stops there OR the officer directs the DRIVER to stop elsewhere". The statement becomes: "WHEN the vehicle is being pulled over by a police officer, the DRIVER MUST bring the vehicle to a safe stop on the shoulder of the roadway, away from traffic, where possible, UNLESS a side street with less traffic is in the immediate vicinity and the DRIVER turns and stops there OR the officer directs the DRIVER to stop elsewhere." Add "immediate vicinity" to vague_terms with the explanation "no distance given".

**Triage:** fixed. PULL-07 now ends "…, UNLESS the officer directs the DRIVER to stop elsewhere OR the DRIVER turns and stops on a side street with less traffic in the immediate vicinity.", with the vague terms. Under a MUST, a separate permission rule (a2 S2-119) did not remove the conflict.

### S2-060. Cites a bare heading block

*citation* · minor · medium confidence

13.110 is only the heading "Tips to remember" and states nothing about the rule. The instructions say to cite only materials directly relevant to the rule.

- Fix: Change evidence to ["13.97", "13.115"].

**Triage:** rejected. The block that introduces a list stays cited with each list item (a0 C1; overtaking allow list, S2-088). 13.110 introduces the list holding 13.115.

## PARK-PULL-08: Freeway: do not drive on or block the shoulder

> WHEN on a freeway AND an EMERGENCY VEHICLE is approaching with its lights or siren on, the DRIVER MUST NOT drive on or block the shoulder.

### S2-061. Rule is only partly within the parking topic

*scope* · minor · low confidence

The topic is parking, stopping and standing a vehicle, and where each is not allowed. 13.103 ("Don't drive on or block the shoulder on freeways…") is a rule about clearing the way for emergency vehicles. Its "block the shoulder" part can be read as a ban on stopping on the shoulder, which is within scope. Its "drive on" part is about lane use, not parking or stopping. Including the whole rule in a parking ground-truth set may count it against extractions that rightly leave it out. The rule itself matches the cited blocks.

- Fix: Keep the rule and add a note: "Included because blocking the shoulder means stopping on it; the 'drive on' part is outside the parking topic." Alternatively, limit the action to the stopping part: "stop on or otherwise block the shoulder".

**Triage:** ignored. The rule matches its cited block, and was split off in a2 S2-113.

## PARK-PULL-09: Pulled over by police: may stop on a nearby side street

> WHEN the vehicle is being pulled over by a police officer AND a side street with less traffic is in the immediate vicinity, the DRIVER MAY turn and stop on that side street, UNLESS the officer directs the DRIVER to stop elsewhere.

### S2-062. Advice turned into a permission

*strength* · major · medium confidence

In 13.97 the side-street option is one branch of a piece of advice: "you should bring your vehicle to a stop outside of traffic lanes and onto the shoulder of the roadway where possible, or turn and stop on a side street with less traffic if in the immediate vicinity." The word "should" governs both choices. The rule instead uses force PERMISSION and modal MAY, which only says the driver is allowed to do this. That loses the handbook's advice to get out of the traffic lanes, and the instructions say to keep the handbook's strength.

- Fix: Set force to "ADVICE" and modal to "SHOULD". Merge this rule with PARK-PULL-07 as one rule with two alternatives: action "stop outside of traffic lanes on the shoulder of the roadway where possible, or turn and stop on a side street with less traffic if one is in the immediate vicinity". Alternatively, keep this rule separate with modal SHOULD and add a note that 13.97 gives it as an alternative to stopping on the shoulder.

**Triage:** rejected. In 13.97 the 'should' requires getting out of the traffic lanes (PULL-07). The side street is offered with 'or' as an allowed alternative, which is a permission. As ADVICE, it would advise preferring a side street.

### S2-063. Other enforcement officers are left out

*scope* · major · medium confidence

The condition says "being pulled over by a police officer", but 13.97 applies to "Police or other enforcement officers". The rule therefore does not cover a driver pulled over by a non-police enforcement officer. The exception's "the officer" has the same narrowing.

- Fix: Change when to: "the vehicle is being pulled over by a police officer or other enforcement officer AND a side street with less traffic is in the immediate vicinity". Update the statement to match.

**Triage:** fixed. PULL-07 and PULL-09 now say "a police officer or other enforcement officer", as 13.97 does. PULL-06 stays police only, as 5.21 says.

## PARK-PULL-10: Roundabout: exit before pulling over for an emergency vehicle

> WHEN in a roundabout AND an EMERGENCY VEHICLE approaches, the DRIVER MUST exit at the intended exit and proceed beyond the traffic island before pulling over.

### S2-064. "the traffic island" does not say which island

*clarity* · minor · low confidence

The rule says "proceed beyond the traffic island before pulling over". A roundabout has a central island and splitter islands at each exit, and the definite article does not say which one is meant. The handbook uses the same words (9.64: "proceed beyond the traffic island before pulling over"), but in the rule "after exiting" makes clear it is the island at the exit, not the central one. Without a note, a model may not see this. The rule also says "the intended exit" where the handbook says "your intended exit".

- Fix: Set action to "exit at the DRIVER's intended exit and proceed beyond the traffic island at that exit before pulling over". Update the statement to match. Add the note: "The handbook says only 'the traffic island'; read in context, this is the island separating the exit from the entry lanes."

**Triage:** fixed. "exit at the DRIVER's intended exit and proceed beyond the traffic island at that exit before pulling over".

## PARK-PULL-12: Turning in an intersection: go straight, then pull over

> WHEN in an intersection AND preparing to make a turn AND an EMERGENCY VEHICLE is approaching, the DRIVER SHOULD abandon the turn, clear the intersection by proceeding straight when safe to do so, then pull to the right and stop.

### S2-065. Rule is about yielding to emergency vehicles, not parking

*scope* · minor · low confidence

The topic is "parking (parking, stopping and standing a vehicle, and where each is not allowed)". 13.94 is in the section "Reacting to an approaching emergency vehicle". It tells the driver how to clear an intersection and yield: "abandon the turn and clear the intersection by proceeding straight… then pull to the right and stop." The stop is a yielding manoeuvre, not a rule about where stopping or parking is allowed. The rule may therefore fall outside the requested scope. It could still be kept for the "pull over and stop" element.

- Fix: Either drop the rule from the parking set as out of scope, or keep it and add to `note`: "Included because it requires the driver to pull over and stop; the primary subject is yielding to emergency vehicles."

**Triage:** rejected. The rule was added by reviewer decision (a3 S3-002); scope is settled.

### S2-066. EMERGENCY VEHICLE definition narrows the handbook's description

*vocabulary* · minor · low confidence

The vocabulary defines EMERGENCY VEHICLE as a vehicle "identified by flashing red or blue lights, a siren or bell, or alternating flashes of white light". 13.89 lists the categories "police, fire, ambulance and special public-utility vehicles" and says they are "easily identified through" those signals. It does not say they are defined by them. 13.89 also warns that services use "bicycles, snowmobiles, all-terrain vehicles, motorcycles, buses and trucks", and the definition omits this. A model could fail to recognize an emergency vehicle of an unusual type.

- Fix: Change the definition to: "A police, fire, ambulance or special public-utility vehicle (which may be a car, bicycle, snowmobile, ATV, motorcycle, bus or truck), usually identified by flashing red or blue lights, a siren or bell, or alternating flashes of white light from its headlamp high beams."

**Triage:** rejected. EMERGENCY VEHICLE uses the overtaking definition, and a definition is not stretched to cover every case (overtaking allow list, S3-010).

## No findings (17 rules)

PARK-LOC-07, PARK-LOC-08, PARK-LOC-17, PARK-PAR-04, PARK-PAR-11, PARK-RS-03, PARK-RS-10, PARK-OUT-06, PARK-COND-03, PARK-COND-05, PARK-COND-07, PARK-COND-08, PARK-COND-09, PARK-PULL-03, PARK-PULL-11, PARK-SNOW-01, PARK-SNOW-02
