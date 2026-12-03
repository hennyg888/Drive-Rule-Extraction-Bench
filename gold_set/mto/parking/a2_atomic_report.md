# Atomic check (stage 2): gold_set\mto\parking\a1_format.json

Judge: openrouter/claude-opus-5.5 · run folder: `runs\20261201-224040-check-atomic-parking-a2` (requests, responses, findings.jsonl, triage.csv) · 78 rules checked, 0 failed calls · $1.8779

**125 findings** (16 major, 109 minor) in 63 rules.

**Triage:** every finding has a Triage line below it. Fixes were applied to `a2_atomic.json`, which started as an exact copy of `a1_format.json`. Decisions follow this scope's a0 and a1 triages and the overtaking `allow_list.md` and `error_set.md`, cited where they apply.
- **Counts:** 76 fixed (7 of them partly), 33 rejected, 16 ignored.
  - Of the 16 major findings, 15 were fixed and 1 was rejected (S2-053, settled in a0 G2).
  - 3 of the 15 were fixed only partly: S2-005 and S2-031 by a note link to the existing rule, and S2-058 by citing the exception's support.
- **Added rules**, appended at the end of their groups, so nothing was renumbered:
  - PAR-11 (S2-056), RS-12 (S2-068), OUT-07 (S2-092);
  - COND-08 (S2-097), COND-09 (S2-101), COND-10 (S2-104);
  - PULL-08 (S2-113), PULL-09 (S2-119).
- **Vocabulary:**
  - BIKE BOX (S2-014) and EMERGENCY VEHICLE (S2-109) were added; the latter uses the overtaking definition.
  - DRIVER now uses the overtaking definition (S2-118).
- **Format check on `a2_atomic.json`** (86 rules, 12 vocabulary terms): checks 1–6 and 8 pass. Check 7 still reports PARKED, rejected in a1.

## PARK-GEN-01: Obey stopping, standing and parking signs

> WHEN signs say the DRIVER may not stop or limit stopping, standing or parking, the DRIVER MUST obey those signs.

### S2-001. The duty to watch for signs is dropped

*completeness* · minor · medium confidence

The handbook tells the driver to look out for these signs as well as obey them. 11.1 says: "…always watch for and obey signs that say you may not stop or limit stopping, standing or parking." The rule's action is only "obey those signs". Its condition, "WHEN signs say…", assumes the sign has already been seen. So the instruction to keep looking for signs, which the handbook justifies by "parking rules change from road to road and place to place", is lost.

- Fix: Set action to "always watch for and obey those signs". The statement becomes: "WHEN signs say the DRIVER may not stop or limit stopping, standing or parking, the DRIVER MUST always watch for and obey those signs." Alternatively, restate the rule as "WHEN driving or about to stop, stand or park, the DRIVER MUST watch for and obey signs that prohibit stopping or that limit stopping, standing or parking." Add a note that the handbook gives the reason that parking rules vary from place to place.

**Triage:** fixed, with S2-002. GEN-01 now reads "WHEN about to stop, STAND or PARK, the DRIVER MUST watch for and obey signs that prohibit stopping or that limit stopping, standing or parking." The reason (rules change from place to place) is in the note.

### S2-002. Condition wording can be misparsed

*clarity* · minor · medium confidence

The condition "signs say the DRIVER may not stop or limit stopping, standing or parking" can be read as "the DRIVER may not stop or [may not] limit stopping…", as if the driver were forbidden to limit stopping. The handbook means signs that either prohibit stopping or limit stopping, standing or parking (11.1: "signs that say you may not stop or limit stopping, standing or parking"). The sign is the thing that limits.

- Fix: Set when to "signs prohibit stopping OR signs limit stopping, standing or parking". The statement becomes: "WHEN signs prohibit stopping OR signs limit stopping, standing or parking, the DRIVER MUST obey those signs."

**Triage:** fixed with S2-001: the action now says "signs that prohibit stopping or that limit stopping, standing or parking".

## PARK-GEN-02: Shut down and lock after parking

> WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door.

### S2-003. Parallel-parking setup paragraph cited although it says nothing about shutting down

*citation* · minor · medium confidence

The rule cites 11.30, but that block only describes how to set up a parallel park: 11.30: "…find a space that is about one and one-half times longer than your vehicle. Check the traffic beside and behind and signal… Stop when your rear bumper is in line with the other vehicle. Follow these steps:". It says nothing about turning off the ignition or lights, removing the key or locking the vehicle. The parallel-parking repetition of this rule is fully supported by the list item 11.36: "Turn off the engine. Remember to remove the key from the ignition… Lock your vehicle." Citing 11.30 adds procedure that is unrelated to this rule.

- Fix: Remove "11.30" from evidence, giving ["11.12", "11.36", "11.41"].

**Triage:** rejected. The block that introduces a list stays cited with each list item (a0 C1; overtaking allow list, S2-088). 11.30 introduces the steps that include 11.36.

## PARK-GEN-04: Turn off engine when parked over 10 seconds

> WHEN the vehicle is parked for more than 10 seconds, the DRIVER MUST turn off the vehicle.

### S2-004. Note claims an emissions rationale not in the cited block

*note* · minor · medium confidence

The note says the rule is "Given as a fuel-efficiency and emissions tip". The cited block, under the page "16: Driving efficiently", says only 16.15: "Turn off your vehicle if parked more than 10 seconds. Even in cold weather, vehicle engines warm up within 30 seconds." The page title supports a fuel-efficiency framing, but nothing shown mentions emissions. That part of the note is not supported by the rule's citations.

- Fix: Change the note to: "Given as a fuel-efficiency tip on the 'Driving efficiently' page (section 'While driving'); reason given: even in cold weather, engines warm up within 30 seconds."

**Triage:** rejected. Page 16 opens with vehicle emissions (16.1–16.3), so "emissions tip" is supported by the page; it is note-only context.

## PARK-LOC-01: Never park on the travelled part of a road

> WHEN stopping to PARK, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD.

### S2-005. The instruction to stop on the shoulder is left out and narrowed by PARK

*completeness* · major · medium confidence

11.3 has two parts: "Never park on the travelled part of a road. Drive off the road onto the shoulder if you must stop for some reason." The rule keeps only the first. Because PARK is defined (from 18.17-c) as stopping "for any purpose other than loading or unloading passengers or merchandise", the rule does not cover brief stops to load or unload. Yet the second sentence of 11.3 tells the driver to pull onto the shoulder for any stop. Neither the rule nor its note captures this, so a model could conclude that stopping on the travelled part to load passengers is fine.

- Fix: Add a separate INSTRUCTION rule, e.g. PARK-LOC-02: when "the DRIVER must stop for some reason", action "drive off the road onto the shoulder", statement "WHEN the DRIVER must stop for some reason, the DRIVER MUST drive off the road onto the shoulder.", vague_terms [{"term":"for some reason","explanation":"reasons not specified"}], evidence ["11.2","11.3"]. Also add to this rule's note: "11.3 also tells drivers to pull onto the shoulder for any stop; see PARK-LOC-02."

**Triage:** partly fixed. The shoulder instruction is already its own rule, PARK-LOC-02, which the judge could not see (duplicates are ignored: CA a2 S2-041). LOC-01's note now points to it, as a missing link to a related rule is an error (overtaking error set, S2-006).

### S2-006. Condition "stopping to PARK" is circular and narrows an unconditional prohibition

*grammar* · minor · medium confidence

The handbook states the prohibition with no condition: 11.3 "Never park on the travelled part of a road." The condition "WHEN stopping to PARK" repeats the action. It also suggests the rule applies only when the driver means to park, not to a vehicle left standing on the road in any other way.

- Fix: Set when to "on a road" and statement to "WHEN on a road, the DRIVER MUST NOT PARK on the TRAVELLED PART OF THE ROAD."

**Triage:** fixed. LOC-01's condition is now "on a road" (a condition that repeats the action, overtaking a0 G2).

## PARK-LOC-02: Use the shoulder if you must stop

> WHEN the DRIVER must stop for some reason, the DRIVER MUST drive off the road onto the shoulder.

### S2-007. Condition reads as covering every stop, including traffic stops

*ambiguity* · major · medium confidence

The condition "the DRIVER must stop for some reason" is broad enough to cover stopping at a red light, a stop sign, for a pedestrian, or in queued traffic. A driving model reading only this rule could conclude it must pull onto the shoulder in those cases. The source is a list of parking rules (11.2: "Here are some basic parking rules:"; 11.3: "Never park on the travelled part of a road. Drive off the road onto the shoulder if you must stop for some reason."). In that context the stop means leaving the vehicle stopped or parked, not stopping as traffic requires. The rule also silently assumes a shoulder exists.

- Fix: Change `when` to "the DRIVER needs to stop the vehicle at the side of the road for some reason other than traffic control or traffic conditions" and update the statement to match. Add a note: "Stated in a list of basic parking rules, after 'Never park on the travelled part of a road'; it concerns pulling over to stop or park, not stops required by signals, signs or traffic. The handbook does not say what to do where there is no shoulder."

**Triage:** fixed, with S2-008. LOC-02 now reads "WHEN the DRIVER needs to pull over and stop for some reason, the DRIVER MUST drive off the road onto the shoulder." The note says it follows 'Never park on the travelled part of a road' and does not cover stops required by signals, signs or traffic.

### S2-008. Lowercase 'must' inside the condition can be confused with the modal

*format* · minor · medium confidence

The `when` field reads "the DRIVER must stop for some reason". This uses the modal word 'must' in lowercase within the condition, which makes the statement read "WHEN the DRIVER must stop…, the DRIVER MUST…". That blurs the condition with an obligation and makes the formal sentence harder to parse.

- Fix: Reword the condition as "the DRIVER needs to stop for some reason" (or as in the previous fix) so that 'MUST' appears only as the modal.

**Triage:** fixed with S2-007 ("needs to pull over and stop").

## PARK-LOC-03: No parking on curves, hills or without 125 m view

> WHEN the location is on a curve OR on a hill OR anywhere without a clear view for at least 125 metres in both directions, the DRIVER MUST NOT PARK there.

### S2-009. 'on a curve' and 'on a hill' are not listed as vague

*vague terms* · minor · medium confidence

The statement keeps the handbook's words "on a curve" and "on a hill". 11.4 says only: "Never park on a curve, hill or anywhere you do not have a clear view…". It gives no sharpness of curve and no grade of hill. A gentle bend or a slight slope could count. Read literally, "hill" would forbid parking on any slope, yet the handbook's concern seems to be limited sight. Only "clear view" is listed in vague_terms, so the driving model is not told that these words are left to judgement.

- Fix: Add to vague_terms: {"term": "on a curve", "explanation": "no degree of curvature given"} and {"term": "on a hill", "explanation": "no grade given; unclear whether any slope counts or only one that limits sight"}.

**Triage:** fixed. "on a curve" and "on a hill" added to vague_terms.

### S2-010. PARK's definition comes from a sign caption, not a general definition

*vocabulary* · minor · low confidence

PARK is defined as "To stop a vehicle for any purpose other than loading or unloading passengers or merchandise", citing 18.17-c. That caption only explains what one particular sign means: "Do not park in the area between the signs. This means you may not stop your vehicle except to load or unload…". Used in this rule, the definition makes 11.4 forbid even a brief non-loading stop on any curve or hill. The general rule in 11.4 ("Never park…") does not clearly say that.

- Fix: Add a note: "PARK is read with the vocabulary meaning taken from the sign caption at 18.17-c; 11.4 itself says only 'Never park', without defining parking." Alternatively, give PARK a definition that does not rest only on the sign caption.

**Triage:** rejected. The PARK definition was settled in a0 M1; re-raising a settled triage needs new evidence (overtaking allow list).

## PARK-LOC-07: Public entrances: 6 metres

> WHEN within 6 metres of a public entrance to a hotel, theatre or public hall AND that building is open to the public, the DRIVER MUST NOT PARK.

### S2-011. Ambiguous 'it' resolved as the building without a note

*note* · minor · low confidence

The handbook says 11.6: "…within six metres of a public entrance to a hotel, theatre or public hall when it is open to the public." The word "it" could refer to the entrance or to the building. The rule reads it as the building ("AND that building is open to the public") but leaves `note` empty. The instructions ask the extractor to note wording that could be read two ways.

- Fix: Set note to: "Handbook says 'when it is open to the public'; 'it' is read as the hotel, theatre or public hall, though it could refer to the entrance."

**Triage:** fixed. LOC-07's note now records that "it" is read as the building, not the entrance.

## PARK-LOC-08: Intersection: 9 metres

> WHEN within 9 metres of an intersection, the DRIVER MUST NOT PARK.

### S2-012. Rule omits the 15-metre distance for intersections controlled by traffic lights

*completeness* · minor · medium confidence

The cited block states two distances: 11.7: "Do not park within nine metres of an intersection or within 15 metres if it is controlled by traffic lights." The rule keeps only the 9-metre part: "WHEN within 9 metres of an intersection, the DRIVER MUST NOT PARK." What it says is correct, since 9 metres applies to every intersection. But nothing in the rule or its note mentions the larger 15-metre limit at signalized intersections. A reader of this rule alone could take 9 metres as the whole restriction at a traffic-light intersection. If the 15-metre case is a separate rule, the note should say so. If it is not, the rule set is missing it.

- Fix: Add a note: "Block 11.7 also sets a 15-metre limit when the intersection is controlled by traffic lights; that case is a separate rule (WHEN within 15 metres of an intersection controlled by traffic lights, the DRIVER MUST NOT PARK)." If no such companion rule exists, add it with evidence ["11.2", "11.7"].

**Triage:** partly fixed. The 15-metre case is already PARK-LOC-09; LOC-08's note now points to it.

## PARK-LOC-12: Watching an animal: pull completely off the road

> WHEN the DRIVER wishes to watch an animal, the DRIVER MUST first find a safe place to pull completely off the road and PARK, and not PARK on the shoulder of the road.

### S2-013. A MUST NOT prohibition is folded into a MUST action

*grammar* · minor · medium confidence

The grammar allows one MODAL per rule. This rule's action is "first find a safe place to pull completely off the road and PARK, and not PARK on the shoulder of the road". That puts a prohibition inside a MUST action, so the statement reads "MUST … and not PARK". The handbook words the two parts as separate commands. 13.58: "find a safe place to pull completely off the road and park first. Do not park on the shoulder of the road…". Because of the merge, the prohibition cannot be read off the modal field, and a checker matching on MUST NOT would miss it. The prohibition can be kept with this rule, which watching an animal triggers. The clean way to do that is to drop the redundant negative clause, since "completely off the road" already excludes the shoulder, and say so in the note. Otherwise, write the prohibition as its own MUST NOT rule.

- Fix: Set action to "first find a safe place to pull completely off the road and PARK". The statement then reads: "WHEN the DRIVER wishes to watch an animal, the DRIVER MUST first find a safe place to pull completely off the road and PARK." Set the note to: "The handbook adds 'Do not park on the shoulder of the road'; the shoulder is not completely off the road. Reason given: other drivers may be distracted by the animal and hit the parked vehicle." Alternatively, add a separate rule: "WHEN the DRIVER wishes to watch an animal, the DRIVER MUST NOT PARK on the shoulder of the road." with force INSTRUCTION, modal MUST NOT and evidence ["13.54", "13.58"].

**Triage:** rejected. A positive and a negated phrase in one MUST action, positive first, is the accepted form (overtaking a0 M3; allow list).

## PARK-LOC-16: Do not stop in a bike box

> WHEN stopping for a traffic signal at an intersection that has a bike box, the DRIVER MUST stop behind the bike box and not stop in the box.

### S2-014. BIKE BOX is a handbook-defined key term but is left lowercase and undefined

*vocabulary* · minor · medium confidence

The rule uses "bike box" and "the box" in lowercase. The rule's whole meaning depends on this term, and the handbook defines it: 6.44: "Bike boxes … It is typically a painted box on the road with a white bicycle symbol inside." Instead of a vocabulary entry citing 6.44, the definition is only paraphrased in the note. A driving model needs a strict, cited definition to recognise the marking.

- Fix: Add the vocabulary entry {"term": "BIKE BOX", "definition": "A box painted on the road at an intersection, typically with a white bicycle symbol inside, where cyclists wait ahead of motor traffic.", "evidence": ["6.44"]}. Set when to "stopping for a traffic signal at an intersection that has a BIKE BOX" and action to "stop behind the BIKE BOX and not stop in the BIKE BOX". Update the statement to match. Drop the definition from the note.

**Triage:** fixed. BIKE BOX added to the vocabulary ("A box painted on the road at an intersection, typically with a white bicycle symbol inside.", evidence 6.44; defined as the thing only, overtaking a0 V2), written in CAPITALS in LOC-16, and the definition removed from the note.

### S2-015. Diagram caption not cited although the text refers to Diagram 2-13

*citation* · minor · low confidence

6.44 ends "See (Diagram 2-13)", and the note relies on Diagram 2-13. The rule cites the figure 6.43 but not its caption 6.43-c ("Diagram 2-13"). The caption is what links the image to the text.

- Fix: Change evidence to ["6.43", "6.43-c", "6.44"].

**Triage:** rejected. The caption only names the diagram; something mentioned only in a note needs no citation (overtaking a0 C2; allow list). The figure 6.43 itself is cited.

## PARK-SIGN-01: Permissive parking sign

> WHEN in the area between permissive parking signs, the DRIVER MAY ONLY PARK there during the times posted.

### S2-016. MAY ONLY adds a prohibition outside the posted times that the handbook does not state

*strength* · major · medium confidence

The caption grants a permission only: 18.12-c: "You may park in the area between the signs during the times posted." By the instructions, MAY ONLY means "allowed when the condition holds, and not otherwise". The rule therefore forbids parking between the signs outside the posted hours. The cited blocks say nothing about those hours. On such signs, the posted hours usually mark when the time limit applies, not the only times parking is allowed. The note admits the reading is inferred: "MAY ONLY is read from 'during the times posted'."

- Fix: Set modal to "MAY" and the statement to: "WHEN in the area between permissive parking signs, the DRIVER MAY PARK there during the times posted." Note that the blocks do not say what applies outside the posted times.

**Triage:** fixed. Modal MAY ONLY → MAY; the note says the blocks do not say what applies outside the posted times. Same error type as overtaking b2 S2-028 (MAY ONLY reading in a prohibition the handbook does not state).

### S2-017. The posted duration limit is left out of the rule

*completeness* · minor · medium confidence

The sign image in 18.12 shows "30 min" as well as "9 AM-6 PM" and "MON-FRI". "30 min" is a limit on how long a driver may park, not a time of day. The rule's "during the times posted" can be read as covering only the hours and days. A driving model could then conclude it may park for any length of time within those hours. The duration appears only in the note.

- Fix: Set action to "PARK there during the times posted, for no longer than any time limit posted on the sign". Keep the note's description of the example sign.

**Triage:** fixed. Action now "PARK there during the times posted, for no longer than any time limit posted on the sign" (the sign image shows 30 min).

### S2-018. "permissive parking signs" is not the handbook's wording and is not defined

*vocabulary* · minor · medium confidence

The handbook does not use the phrase "permissive parking sign". The rule depends on recognising this sign, a green circle around a P with posted times, but describes it only in the note. A reader of the statement alone cannot tell which sign is meant.

- Fix: Add a vocabulary term PERMISSIVE PARKING SIGN: "A regulatory sign with a green circle around a P, showing the times when parking is permitted in the area between such signs; used in pairs or groups." Cite ["18.12", "18.12-c"] as its evidence, and use the term in CAPITALS in the rule.

**Triage:** rejected. A sign may be named by its meaning, with its appearance in the note (overtaking allow list, S2-036; a0 G5).

## PARK-SIGN-02: No stopping sign

> WHEN in the area between no-stopping signs, the DRIVER MUST NOT stop the vehicle, even for a moment.

### S2-019. The no-stopping sign is a key term but is not defined

*vocabulary* · minor · medium confidence

The rule depends entirely on the driving model recognizing the sign, yet "no-stopping signs" is written in lowercase and has no vocabulary entry. Its appearance is given only in the note ("a red circle with a slash over a stop-sign symbol, with arrows"). The handbook defines the sign by its image in 18.15: a red circle with a slash over an octagon, with left and right arrows. The caption 18.15-c says: "Do not stop in the area between the signs… (Used in pairs or groups.)" A term that decides when the rule applies should be a defined vocabulary term backed by the figure, not prose in the note.

- Fix: Add a vocabulary entry: {"term": "NO STOPPING SIGN", "definition": "A regulatory sign showing a red circle with a slash over a stop-sign (octagon) symbol, with arrows pointing toward the controlled area, used in pairs or groups to mark an area where stopping is prohibited.", "evidence": ["18.15", "18.15-c"]}. Then set when to "in the area between NO STOPPING SIGNS" and statement to "WHEN in the area between NO STOPPING SIGNS, the DRIVER MUST NOT stop the vehicle, even for a moment."

**Triage:** rejected. A sign may be named by its meaning, with its appearance in the note (overtaking allow list, S2-036; a0 G5).

## PARK-SIGN-03: No standing sign

> WHEN in the area between no-standing signs, the DRIVER MUST NOT STAND.

### S2-020. Passenger loading exception is carried only by the STAND definition

*clarity* · minor · low confidence

The caption 18.16-c says the sign "means you may not stop your vehicle in this area except while loading or unloading passengers." The rule handles this exception only through the vocabulary definition of STAND ("To stop a vehicle for any purpose other than loading or unloading passengers"). The rule's `unless` is empty and its note does not mention the exception. That reading is formally correct. However, a reader or checker who looks only at the statement cannot see that stopping briefly to pick up or drop off passengers is still allowed between these signs. The note should state where the exception lives.

- Fix: Change the note to: "Regulatory sign used in pairs or groups. The handbook's exception (stopping while loading or unloading passengers is allowed) is captured by the definition of STAND."

**Triage:** rejected. a0 N2 removed exactly this sentence: vocabulary definitions are not repeated in notes.

## PARK-SIGN-04: No parking sign

> WHEN in the area between no-parking signs, the DRIVER MUST NOT PARK.

### S2-021. The no-parking sign is not a defined term

*vocabulary* · minor · medium confidence

The condition "in the area between no-parking signs" depends entirely on recognising one specific sign. It is written in lowercase and has no vocabulary entry, so a model reading only the statement cannot tell which sign is meant. The sign is described only in the note, and only partly. Block 18.17 shows a regulatory sign with a red circle and slash over a P, with arrows pointing left and right beneath it; 18.17-c says it is "Used in pairs or groups."

- Fix: Add a vocabulary entry: {"term": "NO PARKING SIGN", "definition": "A regulatory sign showing a black P inside a red circle with a red slash, with arrows pointing along the road, posted in pairs or groups to mark the stretch where parking is prohibited.", "evidence": ["18.17", "18.17-c"]}. Then write when: "in the area between NO PARKING SIGNS", giving statement: "WHEN in the area between NO PARKING SIGNS, the DRIVER MUST NOT PARK."

**Triage:** rejected. A sign may be named by its meaning, with its appearance in the note (overtaking allow list, S2-036; a0 G5).

### S2-022. Note leaves out the arrows that mark the zone

*note* · minor · medium confidence

The note describes the sign as "a red circle with a slash over a P". The image in 18.17 also shows left and right arrows below the symbol. These arrows show the direction in which the no-parking area extends from each sign, and they are what identify "the area between the signs".

- Fix: Change the note to: "Regulatory sign used in pairs or groups: a red circle with a slash over a P, with arrows pointing along the road toward the restricted area. The caption explains that stopping is allowed only to load or unload passengers or merchandise, which is captured by the definition of PARK."

**Triage:** ignored. The sign's appearance may be given in the note or not at all (overtaking allow list, S2-036).

## PARK-ACC-01: Accessible parking spaces

> WHEN at a parking space designated for people with disabilities, the DRIVER MUST NOT PARK there, UNLESS an ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers is displayed in the vehicle.

### S2-023. The requirement that the permit be valid is dropped

*fidelity* · minor · medium confidence

The sign caption, which the rule cites, requires a valid permit: 18.23-c: "This parking space is only for vehicles displaying a valid Accessible Parking Permit." The rule's exception only says "an ACCESSIBLE PARKING PERMIT … is displayed in the vehicle". Read literally, an expired or invalid permit would meet the exception.

- Fix: unless: "a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers is displayed in the vehicle". Update the statement to match.

**Triage:** fixed. The exception now requires "a valid ACCESSIBLE PARKING PERMIT", as 18.23-c says.

### S2-024. The defined term PARK creates a loading/unloading loophole

*vocabulary* · minor · low confidence

The action uses PARK, which the vocabulary defines as stopping "for any purpose other than loading or unloading passengers or merchandise". That definition comes from the 18.17-c no-parking sign caption. Applied here, it implies a vehicle without a permit may stop in an accessible space to load or unload. Neither 11.26 ("Never park in a space designated for people with disabilities…") nor 18.23-c ("This parking space is only for vehicles displaying a valid Accessible Parking Permit") grants such an exception.

- Fix: Change the action to "use (PARK, stand or stop in) the space". Alternatively, add to the note: "The PARK definition's loading/unloading exception is not stated for accessible spaces; the sign reserves the space for vehicles with a valid permit only."

**Triage:** partly fixed, in the note. The accessible-space sign (18.23) is the no-parking symbol with BY PERMIT ONLY, so PARK's meaning (loading excepted) does apply; the note now says so.

### S2-025. The extension to standing and stopping in reserved curb areas is not mentioned

*completeness* · minor · low confidence

The cited block 11.26 adds: "This also applies to standing or stopping at curb areas reserved for picking up and dropping off passengers with disabilities." The rule covers only parking spaces. Its note does not mention this extension or point to a companion rule, so a checker cannot tell whether the extension was deliberately split off or missed.

- Fix: Add to the note: "11.26 extends the same prohibition to standing or stopping at curb areas reserved for picking up and dropping off passengers with disabilities; this is a separate rule (PARK-ACC-02)." Make sure that rule exists.

**Triage:** fixed. ACC-01's note now points to PARK-ACC-02 for the curb-area extension.

## PARK-ACC-02: Accessible pick-up and drop-off curb areas

> WHEN at a curb area reserved for picking up and dropping off passengers with disabilities, the DRIVER MUST NOT STAND or stop there, UNLESS the vehicle displays a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers AND the stop is to pick up or drop off passengers with disabilities.

### S2-026. STAND's vocabulary meaning conflicts with this rule's passenger-loading exception

*vocabulary* · minor · medium confidence

The action is "STAND or stop there". STAND is defined as "To stop a vehicle for any purpose other than loading or unloading passengers" (18.16-c). Here the sign and text forbid stopping for any purpose, including loading passengers, unless the vehicle has a permit. 18.38-c says the area is reserved for "vehicles displaying a valid Accessible Person Parking Permit picking up and dropping off passengers with disabilities", and 11.26 says the ban "also applies to standing or stopping at curb areas reserved…". The defined STAND excludes passenger loading, which is the very activity the exception permits. That makes "STAND" in CAPITALS redundant beside "stop", and it invites a misreading that loading passengers is generally exempt, as it is under an ordinary NO STANDING sign. The lowercase "stop" already covers everything the rule forbids.

- Fix: Set action to "stop there for any purpose", and the statement to: "WHEN at a curb area reserved for picking up and dropping off passengers with disabilities, the DRIVER MUST NOT stop there for any purpose, UNLESS the vehicle displays a valid ACCESSIBLE PARKING PERMIT belonging to the DRIVER or to one of the passengers AND the stop is to pick up or drop off passengers with disabilities." Add a note: "Although the sign reads NO STANDING, loading passengers is allowed only for permit-displaying vehicles."

**Triage:** fixed. ACC-02's action is now "stop there"; the note explains why NO STANDING here allows no other stop.

### S2-027. Condition does not name the recognizable sign that marks the area

*clarity* · minor · low confidence

The condition says only "at a curb area reserved for picking up and dropping off passengers with disabilities". The handbook shows how such an area is marked: a NO STANDING / BY PERMIT ONLY sign with the wheelchair symbol and arrows (18.38). Because the condition omits the sign, a driving model has no cue for recognizing the situation. The sign appears only in the note.

- Fix: Set when to: "at a curb area reserved for picking up and dropping off passengers with disabilities, as marked by a NO STANDING / BY PERMIT ONLY sign with the wheelchair symbol".

**Triage:** rejected. A sign may be named by its meaning, with its appearance in the note (overtaking allow list, S2-036; a0 G5). The condition is the cited block's own wording.

## PARK-ACC-03: Permit entitles parking in designated areas

> WHEN the person named on an ACCESSIBLE PARKING PERMIT is travelling in the vehicle AND the permit is displayed in the vehicle, the DRIVER MAY PARK, STAND or stop in designated disabled parking, standing and stopping areas.

### S2-028. Display condition is not supported by the only cited block

*citation* · minor · medium confidence

The rule makes "the permit is displayed in the vehicle" a condition of the permission. The only cited block, 11.16, does not make display a condition of the entitlement. It says the card "may be displayed on the dashboard or turned-down sun visor of any vehicle…" (where it can be shown) and that "The permit entitles the vehicle in which the person named on the permit is travelling to park…" (no mention of display). The note says the display wording comes partly from 11.26 ("in the windshield"), but 11.26 is not in `evidence`. As cited, part of the condition rests on an uncited block.

- Fix: If 11.26 states that the permit must be displayed, add it: evidence ["11.16", "11.26"]. Then reword the note: "11.16 says the permit may be displayed on the dashboard or turned-down sun visor; 11.26 says it is displayed in the windshield." If 11.26 does not support the condition, drop "AND the permit is displayed in the vehicle" from `when` and from `statement`.

**Triage:** fixed. 11.26 added to ACC-03's evidence, which the note already relied on.

## PARK-DOOR-01: Open doors only when safe

> WHEN the vehicle is parked, the DRIVER MUST NOT open a door without first making sure it will not endanger any other person or vehicle or interfere with traffic.

### S2-029. Note does not explain the REQUIREMENT force or the other rules in 11.10

*note* · minor · medium confidence

The handbook words this as a plain command, 11.10: "Never open the door of your parked vehicle…". On its own that is INSTRUCTION wording. REQUIREMENT is justified only by the demerit-point penalty in another part of the handbook, 22.133: "Improper opening of a vehicle door". The rule draws on two places, so a checker should be told why the force is REQUIREMENT. The note is empty. Block 11.10 also contains further rules: the Dutch reach advice, the extra precautions for cyclists, and "keep it open only long enough to load or unload passengers". The note does not say these are separate rules.

- Fix: Set note to: "Handbook wording is a plain command ('Never open the door…', 11.10); force is REQUIREMENT because a three-demerit-point penalty for improper opening of a vehicle door is stated in 22.133. Block 11.10 also gives separate rules: the Dutch reach advice, extra care for cyclists, and keeping a door next to traffic open only long enough to load or unload passengers."

**Triage:** partly fixed. The note now explains the REQUIREMENT force (22.133). The other rules in 11.10 are not listed: a note need not mention sentences of the block that are rules of their own (overtaking allow list, S2-002).

### S2-030. Ambiguous 'it' changes the handbook's subject

*wording* · minor · low confidence

The rule says "making sure it will not endanger any other person or vehicle". The handbook says "making sure that you will not endanger…" (11.10). In the rule, "it" could refer to the door or to the vehicle. The handbook's "you" covers the driver's whole act of opening the door and getting out.

- Fix: Set action to: "open a door without first making sure that doing so will not endanger any other person or vehicle or interfere with traffic", and update statement to match.

**Triage:** fixed. "making sure it will not" → "making sure that doing so will not" (unclear referent, overtaking error set).

## PARK-DOOR-03: Check traffic and cyclists before opening a door

> WHEN parked at the side of the roadway AND about to open a door, the DRIVER MUST check traffic, look behind, and check the mirrors and blind spots for passing cyclists, taking extra precautions not to open the door in a cyclist's path.

### S2-031. Core requirement not to endanger others or interfere with traffic is omitted

*completeness* · major · medium confidence

The main instruction in the cited block is an outcome, not just a set of checks. 11.10 says: "Never open the door of your parked vehicle without first making sure that you will not endanger any other person or vehicle or interfere with traffic." The rule keeps only the checking steps ("check traffic, look behind, and check the mirrors and blind spots…"). It drops the duty to make sure the door will not endanger any person or vehicle (pedestrians included) or interfere with traffic. A model following this rule could do the checks and still open the door into danger.

- Fix: action: "first make sure that opening the door will not endanger any other person or vehicle or interfere with traffic, checking traffic, looking behind, and checking the mirrors and blind spots for passing cyclists, and taking extra precautions not to open the door in a cyclist's path"; update statement to match.

**Triage:** partly fixed. The outcome duty is PARK-DOOR-01, which the judge could not see (duplicates ignored: CA a2 S2-041); DOOR-03's note now points to it.

### S2-032. Citation 11.30 is about pulling into a parallel-parking space, not opening a door

*citation* · minor · high confidence

11.30 reads: "Check the traffic beside and behind and signal your wish to pull over and stop…". This check is made before pulling over to park. It says nothing about opening a door, so it does not support this rule.

- Fix: Remove "11.30" from evidence.

**Triage:** rejected. The block that introduces a list stays cited with each list item (a0 C1; overtaking allow list, S2-088). 11.30 introduces 11.36.

## PARK-DOOR-04: Door next to traffic: minimum time

> WHEN a door of the stopped vehicle must be opened next to traffic, the DRIVER MUST keep it open only long enough to load or unload passengers.

### S2-033. "next to traffic" is not listed as a vague term

*vague terms* · minor · medium confidence

The condition "a door of the stopped vehicle must be opened next to traffic" uses "next to traffic" from 11.10: "When you must open a door next to traffic…". The phrase does not say how close traffic must be, or whether it means only the traffic lane or also cyclists and the bike lane. `vague_terms` is empty, so the driving model is not told that this is a judgement call.

- Fix: Add to vague_terms: {"term": "next to traffic", "explanation": "no distance given; unclear whether it includes cyclists or bike lanes"}.

**Triage:** fixed. "next to traffic" added to vague_terms.

### S2-034. "stopped vehicle" replaces the handbook's "parked vehicle"

*faithfulness* · minor · low confidence

Block 11.10 is about "the door of your parked vehicle", and it sits in a list of parking rules introduced by 11.2. The rule says "the stopped vehicle" instead. That is broader: it could take in a vehicle briefly stopped in a traffic lane. The broader wording is defensible, since loading passengers can happen while stopped, but it departs from the source and the note does not mention it.

- Fix: Use "a door of the parked or stopped vehicle", or keep "stopped" and add a note: "Block 11.10 speaks of a parked vehicle; the sentence on loading passengers is read as covering any stopped vehicle."

**Triage:** rejected. "stopped" was chosen in a0 M1 so the rule covers loading passengers; re-raising needs new evidence.

### S2-035. Actor limited to DRIVER, though passengers also open doors

*actor* · minor · low confidence

11.10 addresses "you" about opening any door to load or unload passengers. That door is often a passenger's door, opened by the passenger. The vocabulary defines DRIVER as "the person operating the vehicle", so the rule covers only the driver. This is a reasonable reading for a driving model, but it narrows who the rule applies to without saying so.

- Fix: Add a note: "The handbook addresses the driver; passengers opening doors are not covered by this rule."

**Triage:** ignored. The actor follows the main passage (overtaking allow list, S2-027).

## PARK-PAR-01: Park parallel to the curb

> WHEN parking on a road where parking is allowed, the DRIVER MUST PARK parallel to the curb, UNLESS signs say that vehicles should be PARKED at an angle.

### S2-036. Lowercase 'parking' used alongside the defined term PARK

*vocabulary* · minor · medium confidence

The condition reads "parking on a road where parking is allowed", while the action uses the defined term "PARK". Both lowercase uses of "parking" mean the same act as the vocabulary term PARK, so writing them in lowercase invites a reader to take them as a different, undefined notion.

- Fix: when: "PARKING on a road where PARKING is allowed"; statement: "WHEN PARKING on a road where PARKING is allowed, the DRIVER MUST PARK parallel to the curb, UNLESS signs say that vehicles should be PARKED at an angle." Also extend the PARK vocabulary entry to cover the form PARKING.

**Triage:** rejected. Lowercase "parking" is allowed: only the CAPS term is bound by the definition (overtaking a0 V3; allow list), and the format check accepts it.

### S2-037. Roads without a curb are not covered

*completeness* · minor · medium confidence

The block defines parallel parking as covering roads with no curb. 11.28: "Parallel parking means parking a vehicle with its wheels parallel and next to the curb or side of the road." The rule's action "PARK parallel to the curb" leaves out roads with no curb. It also does not say the wheels should be next to the curb.

- Fix: action: "PARK with the vehicle's wheels parallel and next to the curb or side of the road"; note: "Handbook defines parallel parking as wheels parallel and next to the curb or side of the road."

**Triage:** rejected. The rule follows its own sentence ("Park parallel to the curb…"); the curb-or-side-of-road wording is in the PARALLEL PARKING definition.

## PARK-PAR-02: Park on the right side

> WHEN parking on a road, the DRIVER MUST PARK on the right side of the road in the direction of traffic, UNLESS the road is a one-way road AND no signs say otherwise.

### S2-038. Lowercase "parking" in the condition mirrors the defined term PARK

*vocabulary* · minor · medium confidence

The `when` field reads "parking on a road" in lowercase, while the `action` uses the defined term "PARK". The vocabulary defines PARK as "To stop a vehicle for any purpose other than loading or unloading passengers or merchandise". Because the condition and the action name the same activity in two different forms, a reader cannot tell whether the condition is meant to carry the defined meaning. The instructions require a word that names a vocabulary term with its defined meaning to be written in CAPITALS.

- Fix: when: "the DRIVER is about to PARK on a road"; statement: "WHEN the DRIVER is about to PARK on a road, the DRIVER MUST PARK on the right side of the road in the direction of traffic, UNLESS the road is a one-way road AND no signs say otherwise."

**Triage:** rejected, as S2-036.

## PARK-PAR-04: Choosing a parallel-parking space

> WHEN PARALLEL PARKING on the right-hand side of the road, the DRIVER MUST find a space about one and one-half times longer than the vehicle.

### S2-039. Condition describes the parking manoeuvre, but the action must come before it

*clarity* · minor · medium confidence

The rule says "WHEN PARALLEL PARKING on the right-hand side of the road, the DRIVER MUST find a space…". Choosing a space happens before the manoeuvre starts, so a model reading the condition literally would only apply the rule once it is already parking, which is too late. The handbook frames it as the first step of the procedure: 11.30: "To parallel park on the right-hand side of the road, find a space that is about one and one-half times longer than your vehicle."

- Fix: when: "the DRIVER intends to PARALLEL PARK on the right-hand side of the road"; statement: "WHEN the DRIVER intends to PARALLEL PARK on the right-hand side of the road, the DRIVER MUST find a space about one and one-half times longer than the vehicle."

**Triage:** fixed. PAR-04's condition is now "choosing a space for PARALLEL PARKING on the right-hand side of the road".

## PARK-PAR-05: Check traffic and signal before pulling over to park

> WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST check the traffic beside and behind, check the mirror before slowing down and check the blind spot before pulling into position.

### S2-040. Title promises a signal step the rule leaves out

*title* · minor · high confidence

The title is "Check traffic and signal before pulling over to park", but the action contains no signalling. The note says "Signalling is PARK-PAR-10." A reader going by the title would expect a signalling obligation that this rule does not state.

- Fix: Change title to "Check traffic, mirror and blind spot when pulling over to parallel park".

**Triage:** fixed. Title now "Check traffic, mirror and blind spot when pulling over to parallel park" (overtaking error set: title that does not match the statement).

### S2-041. Blind-spot check is cut loose from its reverse manoeuvre

*fidelity* · minor · medium confidence

29.234 says: "Before pulling into position to back up, check your blind spot." The rule shortens this to "before pulling into position", which drops what the position is for. It also puts this check under the condition "about to pull over". In fact the blind-spot check comes later, as the driver pulls alongside the vehicle ahead to begin backing up (11.30: "Drive alongside… the vehicle ahead of the empty space…").

- Fix: Change the action to "check the traffic beside and behind, check the mirror for traffic behind before slowing down, and check the blind spot before pulling into position to back up". Update the statement to match.

**Triage:** fixed. Action now ends "check the blind spot before pulling into position to back up".

### S2-042. Right-hand-side qualifier from 11.30 is dropped

*condition* · minor · low confidence

11.30 frames the procedure as "To parallel park on the right-hand side of the road…". The rule's condition, "about to pull over for PARALLEL PARKING", generalises it to any parallel parking. That includes the left side of a one-way road, which 11.28 allows, and for which the beside/behind checks would be mirrored.

- Fix: Change when to "about to pull over for PARALLEL PARKING on the right-hand side of the road", or add a note that 11.30 describes the right-hand-side case.

**Triage:** ignored. The steps are relative to the curb ("toward the curb", "alongside"), so they hold on either side; too minor to act on.

## PARK-PAR-06: Starting position for parallel parking

> WHEN getting into position for PARALLEL PARKING, the DRIVER MUST drive alongside the vehicle ahead of the empty space, leaving about a metre and at least 60 centimetres between the vehicles, and stop when the rear bumper is in line with that vehicle.

### S2-043. Road-test 60 cm minimum is merged into the general parking rule

*faithfulness* · major · medium confidence

The action says "leaving about a metre and at least 60 centimetres between the vehicles". The general instruction in 11.30 says only "leaving about a metre between the vehicles". The "at least 60 centimetres" comes from 29.240, which describes how to perform the parallel-park task on the Level Two road test. Merging the two gives one clause with an approximate target and a hard minimum that no single passage states together. It also presents a road-test criterion as a general on-road requirement.

- Fix: Keep this rule on 11.30 only: action "drive alongside the vehicle ahead of the empty space, leaving about a metre between the vehicles, and stop when the DRIVER's rear bumper is in line with the rear bumper of that vehicle", evidence ["11.30"]. If the road-test guidance is extracted at all, make it a separate rule with when "performing the parallel-park task on the Level Two road test", citing 29.240.

**Triage:** fixed, with S2-044. PAR-06 now rests on 11.30 only ("leaving about a metre"); the road-test 60 cm minimum and stopping point are recorded in the note.

### S2-044. Cited block 29.240 gives a different stopping point than the rule

*citation* · major · high confidence

The rule says to "stop when the rear bumper is in line with that vehicle" (11.30: "Stop when your rear bumper is in line with the other vehicle"). 29.240 instead says "Stop when your vehicle is completely in front of the empty parking space". So 29.240 does not support the stopping part of the action and is cited for a rule it partly contradicts. The note only mentions the difference and does not resolve it.

- Fix: Remove 29.240 from the evidence and from the note. If it is kept elsewhere, record the differing stop point in that rule's own note.

**Triage:** fixed. 29.240 removed from evidence, as 29.248 was removed from SEC-01 in a0 M6 for giving a different instruction; the note records its stopping point.

### S2-045. Right-hand-side condition dropped

*condition* · minor · medium confidence

11.30 begins "To parallel park on the right-hand side of the road…". The rule's condition "getting into position for PARALLEL PARKING" applies to any parallel parking. That includes parking on the left side of a one-way road, which 11.28 allows and for which the positioning would be mirrored.

- Fix: when: "getting into position for PARALLEL PARKING on the right-hand side of the road"

**Triage:** ignored. The steps are relative to the curb ("toward the curb", "alongside"), so they hold on either side; too minor to act on.

### S2-046. Unclear whose bumper is aligned with what

*clarity* · minor · medium confidence

The phrase "stop when the rear bumper is in line with that vehicle" does not say whose rear bumper is meant, or which part of the other vehicle it lines up with. The handbook says "your rear bumper". A driving model needs to know it is the driver's own rear bumper.

- Fix: Change the action ending to "…and stop when the DRIVER's rear bumper is in line with the rear bumper of that vehicle". Alternatively keep "in line with that vehicle" and say "the DRIVER's rear bumper".

**Triage:** fixed. "stop when the rear bumper of the DRIVER's vehicle is in line with that vehicle".

## PARK-PAR-07: Check before reversing into the space

> WHEN about to reverse into a parallel-parking space, the DRIVER MUST NOT start reversing, UNLESS the DRIVER has looked all around the vehicle and checked the mirrors and both blind spots AND the way is clear or traffic has stopped to let the DRIVER PARK.

### S2-047. Lowercase "or" makes the AND/OR grouping of the exception ambiguous

*grammar* · minor · medium confidence

The exception reads "the DRIVER has looked all around the vehicle and checked the mirrors and both blind spots AND the way is clear or traffic has stopped to let the DRIVER PARK". The grammar requires facts to be joined with the keywords AND/OR, but the disjunction is written as lowercase "or". This leaves the grouping open: it could be read as (checks AND way clear) OR traffic stopped, which would allow reversing without the checks once traffic has stopped. 29.244 says the checks come first in every case: "Before backing up, look all around… Do not start reversing until the way is clear or traffic has stopped to let you park."

- Fix: Make the disjunction a keyword and state the grouping explicitly, e.g. unless: "the DRIVER has looked all around the vehicle and checked the mirrors and both blind spots AND (the way is clear OR traffic has stopped to let the DRIVER complete the parallel park)". Add a note: "The checks are required in both cases; the OR applies only to the way being clear or traffic having stopped."

**Triage:** rejected. Alternatives joined by a lowercase "or" inside one fact of an AND chain is the accepted form, since the grammar has no brackets (overtaking a0 G1; allow list).

### S2-048. PARK used for the parking manoeuvre, not its defined meaning

*vocabulary* · minor · medium confidence

In "traffic has stopped to let the DRIVER PARK", the capitalised PARK should carry its vocabulary meaning: "To stop a vehicle for any purpose other than loading or unloading passengers or merchandise". Here, though, the word means performing the parallel-parking manoeuvre into the space, as in 29.244: "to let you park". Using the defined term in a different sense invites misreading.

- Fix: Replace "let the DRIVER PARK" with "let the DRIVER complete the parallel-parking manoeuvre", in lowercase.

**Triage:** rejected. Stopping in the space is PARK in its defined sense.

### S2-049. Note does not say the source is road-test guidance

*note* · minor · low confidence

The only cited block, 29.244, is in the "The Level Two Road Test > Parallel park" section. It describes what is expected during the test, not a general traffic law. The empty note gives a checker no sign of this context.

- Fix: Set note to: "From the Level Two road test guidance on parallel parking (29.244); worded as a plain command, so recorded as an INSTRUCTION."

**Triage:** ignored. The overtaking set cites road-test steps without such a note; the citation shows the source.

## PARK-PAR-08: Reversing into the space

> WHEN reversing into a parallel-parking space, the DRIVER MUST reverse slowly and carefully with the steering wheel turned fully toward the curb, straighten the wheels when the outside rear corner of the vehicle in front can be seen, turn the wheel fully toward the road to bring the vehicle in line with the curb, and drive forward to straighten if not parallel.

### S2-050. Road-test block 29.246 is cited but describes a different sequence

*citation* · minor · medium confidence

29.246 says: "When your vehicle is about halfway into the space, steer to bring your vehicle in line with the curb. Once you are in the parking space, move forward or backward to fit within the pavement markings…". That is a different cue from the rule's "when the outside rear corner of the vehicle in front can be seen" (11.32). Its other content ("Do not hit the curb…", "Where there is no curb, park off the travelled part of the road") is not in this rule. The note does not mention any of this. Citing the block without explanation suggests it supports the rule's exact steps, which it does not.

- Fix: Remove 29.246 from evidence and cover its distinct content in separate rules. Alternatively, keep it and add to the note: "The road-test description (29.246) gives a looser version: steer toward the curb when about halfway into the space, then adjust forward or backward to fit within markings."

**Triage:** fixed, in the note: the road test (29.246) gives a looser version (steer in line when about halfway into the space).

### S2-051. Right-hand-side condition omitted

*condition* · minor · medium confidence

The steps are introduced in 11.30 with "To parallel park on the right-hand side of the road…". The rule's condition, "reversing into a parallel-parking space", drops this. The directions "toward the curb" and "toward the road" are stated for that situation.

- Fix: when: "reversing into a parallel-parking space on the right-hand side of the road"

**Triage:** ignored. The steps are relative to the curb ("toward the curb", "alongside"), so they hold on either side; too minor to act on.

### S2-052. "continue to reverse" dropped from the straighten step

*fidelity* · minor · medium confidence

11.32 says "straighten your wheels as you continue to reverse." The rule says only "straighten the wheels when the outside rear corner … can be seen". A reader could take this to mean stopping to straighten the wheels.

- Fix: Change the action to read "…straighten the wheels while continuing to reverse when the outside rear corner of the vehicle in front can be seen…" and update the statement to match.

**Triage:** fixed. "straighten the wheels while continuing to reverse when…" (part of a handbook sentence left out, overtaking a0 G4).

## PARK-PAR-09: Final position in the space

> WHEN entering a parallel-parking space, the DRIVER MUST move forward or backward once in the space to fit within the pavement markings or to leave room for the vehicles in front and behind to pull out, and not hit the curb or touch another vehicle.

### S2-053. Positioning step and no-contact prohibition merged into one MUST rule

*rule splitting* · major · high confidence

The action joins two separate instructions that apply at different moments and have opposite modals: a positive step ("move forward or backward once in the space…") and a prohibition ("and not hit the curb or touch another vehicle"). 29.246 states them separately: "Once you are in the parking space, move forward or backward to fit…" and "Do not hit the curb or touch another vehicle while entering your parking space." Folding a MUST NOT into a MUST action with "and not…" breaks the one-modal grammar and hides the prohibition inside the action.

- Fix: Split into two rules. (1) when: "in a parallel-parking space", modal MUST, action: "move forward or backward to fit within the pavement markings or to allow room for the vehicle in front or behind to pull out"; statement: "WHEN in a parallel-parking space, the DRIVER MUST move forward or backward to fit within the pavement markings or to allow room for the vehicle in front or behind to pull out." (2) when: "entering a parallel-parking space", modal MUST NOT, action: "hit the curb or touch another vehicle"; statement: "WHEN entering a parallel-parking space, the DRIVER MUST NOT hit the curb or touch another vehicle." Both cite 29.246.

**Triage:** rejected. Positive phrase first, negated last, in one MUST is the accepted form (overtaking a0 M3; allow list), and PAR-09 was reworded to it in a0 G2 of this report. Re-raising needs new evidence.

### S2-054. Condition 'entering' does not match the positioning step

*condition* · minor · medium confidence

The rule's situation is "entering a parallel-parking space", but the handbook ties the adjustment to the moment after entry: 29.246 "Once you are in the parking space, move forward or backward…". Putting "once in the space" inside the action while the condition says "entering" leaves it unclear when the step applies.

- Fix: For the positioning rule, use when: "the vehicle is in a parallel-parking space". Keep "entering a parallel-parking space" only for the no-contact rule.

**Triage:** rejected. Settled with S2-053 (a0 G2); "once in the space" in the action fixes when the adjustment applies.

### S2-055. 'or' changed to 'and' for the vehicles in front and behind

*faithfulness* · minor · medium confidence

The handbook says "to allow room for the vehicle in front or behind you to pull out" (29.246). The rule says "the vehicles in front and behind", which suggests room must be left for both vehicles at once.

- Fix: Use "to allow room for the vehicle in front or behind to pull out".

**Triage:** fixed. "the vehicles in front and behind" → "the vehicle in front or behind", as 29.246 says.

## PARK-PAR-10: Signal before slowing to parallel park

> WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST signal the intention to pull over and stop before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point.

### S2-056. The exception drops the signal entirely instead of only delaying it

*faithfulness* · major · high confidence

Under the grammar, the UNLESS clause lifts the whole obligation, so the statement reads as if no signal is needed when "vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point". The handbook only changes when to signal. 29.236 says: "Turn on your signal before slowing down unless there are vehicles waiting … Wait until you have passed these entrances so that drivers will not think you are turning…". 11.30 says, with no exception: "signal your wish to pull over and stop". The note mentions the delay, but the rule itself does not, so a model reading only the rule could skip the signal.

- Fix: Split into two rules. Rule A: when "about to pull over for PARALLEL PARKING AND no vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point", action "signal the intention to pull over and stop before slowing down", unless "". Rule B: when "about to pull over for PARALLEL PARKING AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point", action "wait until the vehicle has passed those entrances before signalling the intention to pull over and stop", unless "". Both are INSTRUCTION / MUST, citing 29.236; Rule A also cites 11.30.

**Triage:** fixed, reopening a0 M5's "no twin rule" choice on new evidence: the UNLESS lifts the signal entirely, while 29.236 only delays it. New **PARK-PAR-11** ("WHEN about to pull over for PARALLEL PARKING AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling.", evidence 29.236) now pairs with PAR-10, as RS-11 pairs with RS-02. PAR-10's note points to it.

### S2-057. Right-hand-side context of 11.30 is dropped

*condition* · minor · low confidence

11.30 states the procedure for one case: "To parallel park on the right-hand side of the road…". The rule's condition is general: "about to pull over for PARALLEL PARKING". This is probably harmless, since the road-test text in 29.236 is general, but the scope differs from 11.30's.

- Fix: Add to the note: "11.30 describes parallel parking on the right-hand side of the road; 29.236 states the signal timing without that limit."

**Triage:** ignored. The steps are relative to the curb ("toward the curb", "alongside"), so they hold on either side; too minor to act on.

## PARK-SEC-01: Secure the parked vehicle

> WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to P, or shift into first or reverse gear if the vehicle has a manual transmission, UNLESS the stop is a ROADSIDE STOP.

### S2-058. ROADSIDE STOP exception is not supported by the cited blocks

*unsupported exception* · major · high confidence

The rule adds "UNLESS the stop is a ROADSIDE STOP". None of the cited blocks mentions an exception. 11.35 says: "When you are properly parked, set the parking brake and move the gear selector into park…". 11.41 says: "When parking on a hill, always set the parking brake…". The only roadside-stop text shown, 11.44, merely introduces its own directions and does not say the brake and gear steps are waived. The exception therefore has no support in the blocks shown, and it could wrongly tell the model it need not secure the vehicle during a roadside stop. The exception is also unnecessary: a short roadside stop is not 'properly PARKED', so the condition already excludes it.

- Fix: Set unless to "". Statement: "WHEN the vehicle has been properly PARKED, the DRIVER MUST set the parking brake and move the gear selector to park, or shift into first or reverse gear if the vehicle has a manual transmission." If the roadside-stop steps differ, state that in note, citing those blocks.

**Triage:** partly fixed. The exception stays: it was added in a0 M1 so SEC-01 does not clash with the roadside-stop steps, which differ for a manual transmission. Its support is now cited (11.49 added) and the note says why.

### S2-059. PARKED is in capitals but has no vocabulary entry

*vocabulary* · minor · medium confidence

The condition "the vehicle has been properly PARKED" writes PARKED as a defined term. No PARKED entry appears among the vocabulary the rule uses, so its strict meaning is undefined.

- Fix: Add a vocabulary entry for PARKED, citing the handbook block that defines parking if there is one, or write the word in lowercase: "the vehicle has been properly parked".

**Triage:** rejected. Settled in a1: the PARK entry defines PARKED; the format check's limitation (a1 check 7).

### S2-060. 'properly' is vague but not listed

*vague terms* · minor · medium confidence

The handbook's word "properly" (11.35: "When you are properly parked") is kept in the statement but missing from vague_terms. It leaves open what counts as being parked properly, for example the distance from the curb or the position in the space.

- Fix: Add to vague_terms: {"term": "properly", "explanation": "does not say what makes a parked position proper"}.

**Triage:** fixed. "properly" added to vague_terms.

### S2-061. Condition generalises two situation-specific instructions to all parking

*scope* · minor · medium confidence

11.35 is the last step of the parallel-parking procedure introduced in 11.30 ("To parallel park… Follow these steps:"). 11.41 applies "When parking on a hill". The rule applies to all parking without saying in the note that it combines two specific contexts into a general rule. The generalisation is plausible, but a checker should know it was inferred.

- Fix: Add to note: "Generalised from the parallel-parking step (11.30, 11.35) and hill parking (11.41); the handbook states it in those two contexts." Alternatively, narrow when to "the vehicle has been properly PARKED parallel to the curb OR is PARKED on a hill".

**Triage:** fixed. The note now says the rule is generalised from the parallel-parking step (11.35) and hill parking (11.41).

## PARK-HILL-02: Facing uphill with a curb

> WHEN parking facing uphill with a curb, the DRIVER MUST turn the steering wheel to the left so the wheels are turned towards the road.

### S2-062. Diagram caption not cited although the note relies on it

*citation* · minor · low confidence

The rule's note refers to the diagram by its caption, "Diagram 2-53 B", and 11.39 also points to it: "…(Diagram 2-53 B)". The rule cites the figure 11.42 but not its caption 11.42-c ("Diagram 2-53"). The caption is what links the figure to the text that refers to it.

- Fix: Change evidence to ["11.39", "11.42", "11.42-c"].

**Triage:** rejected. The caption only names the diagram; something mentioned only in a note needs no citation (overtaking a0 C2; allow list).

## PARK-HILL-03: Facing uphill without a curb

> WHEN parking facing uphill without a curb, the DRIVER MUST turn the wheels sharply to the right.

### S2-063. Caption of the cited diagram is not cited

*citation* · minor · low confidence

The rule text says "(Diagram 2-53 C)" (11.40), and the note also points to "Diagram 2-53 C". The figure 11.42 is cited, but its caption 11.42-c, "Diagram 2-53", is not. That caption is what links the figure to the text's reference. The instructions say to cite a figure's caption when its words are directly relevant.

- Fix: Change evidence to ["11.40", "11.42", "11.42-c"].

**Triage:** rejected. The caption only names the diagram; something mentioned only in a note needs no citation (overtaking a0 C2; allow list).

## PARK-RS-01: Checks before a roadside stop

> WHEN about to slow down for a ROADSIDE STOP, the DRIVER MUST check the mirrors and blind spot to see when the way is clear, and scan for signs to see whether the stop is legal.

### S2-064. Front-and-rear traffic scan from 29.171 is left out

*completeness* · minor · medium confidence

The rule cites 29.171 for the sign check but drops the step that follows it in the same block. 29.171: "Then scan the road for traffic approaching from the front and rear of your of your vehicle. A 150-metre gap in both directions provides enough space…". The rule's action, "check the mirrors and blind spot to see when the way is clear, and scan for signs…", omits this forward and rearward traffic scan. Yet the note and the vague-term explanation rely on the 150-metre gap that this scan is meant to find.

- Fix: Add the scan to the action: "check the mirrors and blind spot to see when the way is clear, scan for signs to see whether the stop is legal, and scan the road for traffic approaching from the front and rear". Update the statement to match. Alternatively, state the scan as its own rule citing 29.171.

**Triage:** fixed. Action now ends "…, and scan the road for traffic approaching from the front and rear".

### S2-065. Note does not say the sign check comes only from the road-test page

*note* · minor · medium confidence

The handbook's general directions for a roadside stop (11.45) say only "check your mirrors and blind spot to see when the way is clear". The duty to "scan for signs to see whether the stop is legal" appears only in 29.171, which describes the Level Two Road Test. The rule merges the two sources into one instruction, but the note mentions only the 150-metre gap. A checker cannot tell that part of the action comes from the road-test description, nor that 29.171 words the blind-spot check differently (a right blind-spot check "just before pulling over" when overtaking on the right is possible).

- Fix: Set note to: "Combined from 11.45 (general roadside-stop directions: mirrors and blind spot) and 29.171 (Level Two Road Test description, which adds scanning for signs to check legality and says a 150-metre gap in both directions provides enough space). 29.171 also calls for a right blind-spot check just before pulling over when traffic or pedestrians may overtake on the right; that is a separate rule."

**Triage:** fixed. The note now says the rule combines 11.45 with the road-test roadside stop (29.171), which adds the sign check and the scan (overtaking error set, S2-018: a rule merged from two sources).

## PARK-RS-02: Signal timing for a roadside stop

> WHEN making a ROADSIDE STOP, the DRIVER MUST turn on the signal before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point.

### S2-066. Required action in the exception case is split into a separate rule

*completeness* · minor · low confidence

The rule ends with "UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point" but does not say what to do then. The same block gives that action right after the exception. 11.46: "…unless there are vehicles waiting to enter the road… Wait until you have passed these entrances so that drivers will not think you are turning before the stopping point." The instructions say "do not split one rule into pieces" and "Make each rule stand on its own". Read alone, this rule leaves a model unsure whether to signal at all when vehicles are waiting. The note's pointer to PARK-RS-11 does not fix this for a reader of this rule only.

- Fix: Either state the full timing in this rule's action: "turn on the signal before slowing down, or, if vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, turn on the signal only after passing those entrances", with unless "". Or keep the split but expand the note to: "When vehicles are waiting, the handbook says to wait until past those entrances before signalling (PARK-RS-11)."

**Triage:** rejected. RS-02's note already points to PARK-RS-11 for the waiting-vehicles case (allow list: a note that already says what the finding asks for).

### S2-067. Note does not say the second citation is from the road-test page

*note* · minor · medium confidence

The rule cites 29.173, which comes from "29: The Level Two Road Test" and repeats 11.46 word for word. The instructions ask the note to tell a checker when a rule is drawn from two places. The note only mentions parallel parking and does not say the rule is stated on two pages.

- Fix: Add to the note: "Stated identically on page 11 (11.46) and in the Level Two Road Test section (29.173), both as a plain instruction."

**Triage:** ignored. The citations already show both sources, and the road-test block repeats the page-11 wording; the overtaking set cites road-test steps (e.g. 29.104) without such a note.

## PARK-RS-03: Roadside stop position

> WHEN making a ROADSIDE STOP where there is a curb, the DRIVER MUST steer to the side, steadily reducing speed, and stop parallel to the curb and not more than about 30 centimetres from it.

### S2-068. Curb-independent steps are tied to the curb condition

*scope* · minor · medium confidence

The rule's condition is "making a ROADSIDE STOP where there is a curb". Its action, however, also includes "steer to the side, steadily reducing speed". The handbook does not limit those steps to curbed roads. 11.47 says "Steer to the side of the road, steadily reducing speed, and stop parallel to the curb or edge of the road", and 29.175 says "Steadily reduce speed as you approach the stop". As written, a model on a road without a curb gets no instruction to steer over and slow steadily from this rule. The note says the no-curb case is handled in PARK-RS-04, so the steering and slowing step may be lost or split unevenly between the two rules.

- Fix: Split the rule in two. First rule: when "making a ROADSIDE STOP", action "steer to the side of the road, steadily reducing speed", evidence ["11.44","11.47","29.175"]. Second rule: when "making a ROADSIDE STOP where there is a curb", action "stop parallel to the curb and not more than about 30 centimetres from it", evidence ["11.44","11.47","29.177"]. Remove 29.175 from the second rule.

**Triage:** fixed. RS-03 keeps the curb stop ("stop parallel to the curb and not more than about 30 centimetres from it", evidence 11.44, 11.47, 29.177). New **PARK-RS-12**: "WHEN making a ROADSIDE STOP, the DRIVER MUST steer to the side of the road, steadily reducing speed." (evidence 11.44, 11.47, 29.175; vague term "steadily").

### S2-069. Vague term listed as the bare word "about"

*vague terms* · minor · low confidence

The vague term entry is just "about". The vagueness actually lies in the whole limit "not more than about 30 centimetres": the rule gives no tolerance beyond 30 cm. Quoting the full phrase would make clear to the model which judgement is left open.

- Fix: Change the entry to {"term": "not more than about 30 centimetres", "explanation": "approximate limit; no tolerance given"}.

**Triage:** fixed. The vague term is now "not more than about 30 centimetres".

## PARK-RS-04: Roadside stop without a curb

> WHEN making a ROADSIDE STOP where there is no curb, the DRIVER MUST stop as far as possible off the TRAVELLED PART OF THE ROAD.

### S2-070. Rule comes from the road-test section but the note does not say so

*note* · minor · low confidence

The only cited block is 29.177, on page "29: The Level Two Road Test", under the section "Roadside stop > The approach > Position". That page describes what the examiner expects during the road test. The rule's ROADSIDE STOP term is defined from a different page, 11.44 ("Parking along roadways"). The rule gives it as a general driving obligation with an empty note, so a checker cannot tell that the support is road-test guidance rather than the general roadside-stop directions.

- Fix: Set note to: "Stated in the Level Two Road Test section's roadside-stop directions (29.177); ROADSIDE STOP is defined on page 11 (11.44). If page 11 states the same direction, cite that block as well."

**Triage:** ignored. The citations already show both sources, and the road-test block repeats the page-11 wording; the overtaking set cites road-test steps (e.g. 29.104) without such a note.

## PARK-RS-05: Do not block entrances or traffic

> WHEN making a ROADSIDE STOP, the DRIVER MUST NOT stop where the vehicle will block an entrance or other traffic.

### S2-071. Note does not record that the rule is stated in two places

*note* · minor · medium confidence

The rule rests on two passages with the same wording: 11.47, "…Do not stop where you will block an entrance or other traffic.", in the Roadside stop directions, and 29.177, "…Do not stop where you will block an entrance or other traffic.", in the Level Two Road Test section. The `note` field is empty. The instructions ask that a checker be told when a rule draws on more than one place, and the example uses notes such as "Stated on two pages…". Without a note, a checker cannot tell why a road-test block is cited.

- Fix: Set note to: "Stated twice with identical wording: in the roadside-stop directions (11.47) and in the Level Two Road Test description of a roadside stop (29.177). Both are plain commands ('Do not stop')."

**Triage:** ignored. The citations already show both sources, and the road-test block repeats the page-11 wording; the overtaking set cites road-test steps (e.g. 29.104) without such a note.

## PARK-RS-06: Hazard lights after a roadside stop

> WHEN stopped for a ROADSIDE STOP, the DRIVER MUST turn off the signal and turn on the HAZARD LIGHTS.

### S2-072. Second source from the road-test page is cited without a note

*note* · minor · low confidence

The rule cites 29.181 from "29: The Level Two Road Test" (section "Roadside stop > The stop > Signal") as well as 11.48 from the Parking page. Both say the same thing: 29.181: "Turn off your signal and turn on your hazard lights." and 11.48: "Turn off your signal and turn on your hazard lights." The note is empty, so a checker is not told that the rule comes from two passages, one of them in road-test instructions rather than the parking rules.

- Fix: Set note to: "Stated in the roadside-stop directions on page 11 (11.48) and repeated, worded the same, in the Level Two road test instructions (29.181)."

**Triage:** ignored. The citations already show both sources, and the road-test block repeats the page-11 wording; the overtaking set cites road-test steps (e.g. 29.104) without such a note.

### S2-073. "the signal" does not say which signal

*clarity* · minor · low confidence

The action "turn off the signal" relies on the reader knowing that the turn signal was switched on while pulling over to the roadside. A driving model reading this rule alone could not be sure which signal is meant.

- Fix: Set action to "turn off the turn signal used to pull over and turn on the HAZARD LIGHTS" and update the statement to match: "WHEN stopped for a ROADSIDE STOP, the DRIVER MUST turn off the turn signal used to pull over and turn on the HAZARD LIGHTS."

**Triage:** fixed. "turn off the turn signal and turn on the HAZARD LIGHTS".

## PARK-RS-07: Secure an automatic vehicle at a roadside stop

> WHEN stopped for a ROADSIDE STOP in a vehicle with an automatic transmission, the DRIVER MUST put the gear selector in P and set the parking brake.

### S2-074. Gear position written as "P" instead of the handbook's "park"

*wording* · minor · medium confidence

The action says "put the gear selector in P", but both cited blocks say "put the gear selector in park" (11.49: "If your vehicle has an automatic transmission, put the gear selector in park and set the parking brake."). "P" is the usual selector marking, but the abbreviation is not the handbook's wording and is less explicit for a reader.

- Fix: action: "put the gear selector in park and set the parking brake"; statement: "WHEN stopped for a ROADSIDE STOP in a vehicle with an automatic transmission, the DRIVER MUST put the gear selector in park and set the parking brake."

**Triage:** rejected. Settled in a1: "park" (the gear position) was reworded to "P" so it is not confused with the vocab term PARK.

### S2-075. Note does not explain the second citation's road-test context

*note* · minor · medium confidence

The rule cites two blocks with nearly identical text. 11.49 is in the general "Roadside stop" guidance. 29.183 is on page "29: The Level Two Road Test" under "Roadside stop > The stop > Park", where it describes what is expected during the road test. The note is empty, so a checker is not told that the rule is stated on two pages or that one of them is a road-test instruction.

- Fix: note: "Stated twice in the same words: in the general roadside-stop directions (11.49) and in the Level Two road test description (29.183)."

**Triage:** ignored. The citations already show both sources, and the road-test block repeats the page-11 wording; the overtaking set cites road-test steps (e.g. 29.104) without such a note.

## PARK-RS-08: Secure a manual vehicle at a roadside stop

> WHEN stopped for a ROADSIDE STOP in a vehicle with a manual transmission, the DRIVER MUST set the parking brake and shift into neutral if not turning off the engine, or into low or reverse if turning off the engine.

### S2-076. Note omits that the rule is repeated in the road-test section

*note* · minor · low confidence

The rule cites two blocks with nearly identical wording: 11.49 ("Parking along roadways" > Roadside stop) and 29.183 ("The Level Two Road Test" > Roadside stop > The stop > Park). Both say: "If your vehicle has a manual transmission, set the parking brake and shift into neutral if not turning off the engine, or shift into low or reverse if turning off the engine." The second source is the road-test description, not general driving guidance. A checker cannot see from the rule why it cites the road-test page, yet `note` is empty. The example in the instructions records repeated sources in the note ("Stated on two pages…").

- Fix: Set note to: "Stated twice in the same words: in the general roadside-stop directions (11.49) and in the Level Two Road Test description of the roadside stop (29.183)."

**Triage:** ignored. The citations already show both sources, and the road-test block repeats the page-11 wording; the overtaking set cites road-test steps (e.g. 29.104) without such a note.

## PARK-RS-09: Roadside stop on a hill

> WHEN making a ROADSIDE STOP on a hill, the DRIVER MUST set the wheels against the curb in the appropriate direction to keep the vehicle from rolling.

### S2-077. "in the appropriate direction" is vague but not listed

*vague terms* · minor · high confidence

The action says "set the wheels against the curb in the appropriate direction". The cited blocks never say which direction is appropriate (11.49: "set your wheels against the curb, in the appropriate direction to keep your vehicle from rolling"). The phrase leaves the wheel direction to the driver, so it is a vague term, yet `vague_terms` is empty.

- Fix: Add to vague_terms: {"term": "in the appropriate direction", "explanation": "direction not given in the cited blocks; depends on uphill/downhill"}.

**Triage:** fixed. "in the appropriate direction" added to vague_terms, explained as given by PARK-HILL-01 to HILL-03.

### S2-078. "on a hill" leaves the slope undefined

*vague terms* · minor · medium confidence

The condition "on a hill" gives no grade at which the rule starts to apply. It is a judgement left to the driver and is not listed in vague_terms.

- Fix: Add to vague_terms: {"term": "on a hill", "explanation": "no slope given"}.

**Triage:** fixed. "on a hill" added to vague_terms.

### S2-079. Rule depends on other rules through its note

*self-containment* · minor · medium confidence

The note says "The appropriate directions are given in PARK-HILL-01 to PARK-HILL-03." The rule is meant to stand on its own, and the cited blocks contain no such directions. A checker cannot verify this cross-reference from the citations. The note also does not say that the same text appears twice, once in the roadside-stop section (11.49) and once in the road-test section (29.183).

- Fix: Change note to: "Stated identically in the roadside-stop section (11.49) and the Level Two road test section (29.183). The cited blocks do not say which direction is appropriate; wheel directions for uphill/downhill parking may be given elsewhere in the handbook."

**Triage:** rejected. A note may name another rule (overtaking allow list, b2 S2-030).

## PARK-RS-10: Right blind spot before pulling over

> WHEN about to pull over for a ROADSIDE STOP AND traffic or pedestrians could overtake the vehicle on the right, the DRIVER MUST check the right blind spot just before pulling over.

### S2-080. "right blind spot" is a key term but not defined

*vocabulary* · minor · medium confidence

The action "check the right blind spot just before pulling over" depends on what the "blind spot" is: which area beside the vehicle, and how to check it (a shoulder check rather than the mirrors). The rule writes it in lowercase and the vocabulary has no entry for it. A driving model reading only this rule cannot tell which area to check. 29.171 gives no definition, so a self-defined term is needed.

- Fix: Add the vocabulary entry {"term": "BLIND SPOT", "definition": "An area beside or behind the vehicle that the driver cannot see in the mirrors and must check by turning to look.", "evidence": []}. Change the action to "check the right BLIND SPOT just before pulling over" and update the statement to match.

**Triage:** rejected. "blind spot" is written in lowercase, which is not bound by the vocabulary (overtaking a0 V3; allow list), and the prompt does not require entries for simple terms.

### S2-081. Judgement about possible overtaking not listed as vague

*vague terms* · minor · medium confidence

The condition "traffic or pedestrians could overtake the vehicle on the right" paraphrases 29.171: "If there is a chance of traffic or pedestrians overtaking you on the right…". Whether such a chance exists is left to the driver's judgement, and the handbook gives no criteria. Yet `vague_terms` is empty.

- Fix: Change the when field to "about to pull over for a ROADSIDE STOP AND there is a chance of traffic or pedestrians overtaking the vehicle on the right" and update the statement to match. Add the vague term {"term": "there is a chance of", "explanation": "no criteria given for judging the likelihood of being overtaken on the right"}.

**Triage:** fixed. Condition now uses the handbook's "there is a chance of traffic or pedestrians overtaking the vehicle on the right", with "there is a chance of" in vague_terms (possibility wording, overtaking error set).

## PARK-RS-11: Roadside stop: signal after passing waiting vehicles

> WHEN making a ROADSIDE STOP AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling.

### S2-082. Exception to the signal-before-slowing rule is split into a separate rule

*rule structure* · minor · low confidence

The handbook gives one rule with its exception in a single sentence. 11.46 says: "Turn on your signal before slowing down unless there are vehicles waiting to enter the road from side roads or driveways between you and the point where you intend to stop. Wait until you have passed these entrances…" The second sentence only says what to do in the 'unless' case. This rule takes that exception out as a separate entry, and its note says "Signalling otherwise is PARK-RS-02." The instructions say "do not split one rule into pieces. Include each rule's conditions and exceptions with it as one entry." As a result, PARK-RS-02 presumably carries the exception while this rule repeats it. It is also not clear from this rule alone that the signal is still to be turned on, before slowing, once the entrances are passed.

- Fix: Merge this rule into PARK-RS-02 as one entry: when "making a ROADSIDE STOP", action "turn on the signal before slowing down, and, if vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, wait until past those entrances before signalling", evidence ["11.44","11.46","29.173"]. Alternatively, keep this rule but change the action to "wait until past those entrances before turning on the signal, then signal before slowing down" and say in the note that it is the exception stated together with PARK-RS-02.

**Triage:** rejected. The RS-02/RS-11 pair was the a0 M5 decision; RS-11's "wait until past those entrances before signalling" already says the signal follows.

## PARK-OUT-01: Signal and check before leaving a parked position

> WHEN moving from a PARKED position, the DRIVER MUST signal, check for traffic, and pull out only when it is safe.

### S2-083. PARKED is in capitals but not in the vocabulary

*vocabulary* · minor · high confidence

The statement writes "moving from a PARKED position" with PARKED in capitals, which marks it as a defined term. The only vocabulary entry this rule uses is DRIVER, so PARKED has no definition. The instructions require every capitalised term (other than keywords and modals) to be listed in the vocabulary. Without an entry, a reader cannot tell whether a stopped or standing vehicle counts as being in a PARKED position.

- Fix: Add a vocabulary entry for PARKED (for example, "A vehicle left standing at the side of the road or in a parking space, not in motion with traffic"), citing the handbook block that defines parking if one exists. Alternatively, write the condition in lowercase: "moving from a parked position".

**Triage:** rejected. Settled in a1: the PARK entry defines PARKED; the format check's limitation (a1 check 7).

### S2-084. Road-test parallel-parking steps cited as support for a general rule

*citation* · minor · medium confidence

29.254 ("Turn on your signal.") and 29.256 ("Just before pulling out of the parking spot, check your mirrors and your blind spot.") come from the Level Two Road Test procedure under "Parallel park > Resume". They describe scored test steps for one manoeuvre, not the general rule for leaving any parked position. 11.13 ("Before moving from a parked position, always signal and check for traffic, pulling out only when it is safe to do so.") already states the rule fully, and 5.9 restates it. 29.256 also adds a more specific check of mirrors and blind spot that the rule does not include, so the citation set is only loosely matched to the rule.

- Fix: Cite ["11.13", "5.9"] as evidence. If the road-test blocks are kept, add a note: "29.254 and 29.256 (road test, parallel park resume) add that the traffic check means mirrors and blind spot just before pulling out."

**Triage:** rejected. 29.254 and 29.256 support the signal and the traffic check for leaving a parallel-parking space.

## PARK-OUT-02: Prepare the vehicle to leave a roadside stop

> WHEN pulling out from a ROADSIDE STOP or a parking space, the DRIVER MUST release the parking brake and move the gear selector to drive or shift into first gear.

### S2-085. "or a parking space" goes beyond what the cited blocks support

*scope* · minor · medium confidence

The rule applies to "pulling out from a ROADSIDE STOP or a parking space". 11.51 covers only a roadside stop: "When pulling out from a roadside stop, do the following:". The only parking case shown is the road-test parallel park in 29.252, and it does not name drive or first gear. It says only "Release the parking brake and select the correct gear to move back onto the road." So the specific gear wording is supported only for a roadside stop. "A parking space" is also undefined and much wider than a parallel-parking spot beside the road; it could include parking lots and angle stalls, where reversing out is normal.

- Fix: Limit the rule to the roadside stop: when "pulling out from a ROADSIDE STOP", statement "WHEN pulling out from a ROADSIDE STOP, the DRIVER MUST release the parking brake and move the gear selector to drive or shift into first gear.", evidence ["11.51","11.52","29.187"]. If wanted, write a separate rule for leaving a parallel-parked position based on 29.252, using its own wording "select the correct gear to move back onto the road".

**Triage:** fixed. "a parking space" → "a parallel-parking space" in OUT-02, OUT-04 and OUT-05, since the only parking source is the road-test parallel-park resume.

### S2-086. Engine-start step is left in the note rather than the rule

*completeness* · minor · low confidence

Both road-test blocks begin with "Turn on the engine." (29.187, 29.252) before releasing the brake and selecting a gear. The rule cites these blocks as evidence but leaves this step out of the action and mentions it only in the note.

- Fix: Either set action to "turn on the engine, release the parking brake and move the gear selector to drive or shift into first gear" and update the statement to match, or keep the note and state clearly that the engine step comes only from the road-test description.

**Triage:** ignored. The engine-start step comes only from the road test and is in the note.

## PARK-OUT-04: Mirror and blind-spot check before pulling away

> WHEN just before pulling away from a ROADSIDE STOP or a parking space, the DRIVER MUST check the mirrors and blind spot to make sure the way is clear of vehicles and cyclists.

### S2-087. Two sources with different content are merged without a note

*note* · minor · medium confidence

The rule joins two situations, and the cited blocks do not support every part of the action for both. 11.54 (roadside stop) says to "check your mirrors and blind spot to make sure the way is clear of vehicles and cyclists". 29.256 (parallel park, road test) says only "check your mirrors and your blind spot". The phrase "to make sure the way is clear of vehicles and cyclists" is therefore stated only for the roadside stop. The note mentions the left blind spot but does not say that the parking-space half of the rule comes only from the road-test parallel-park section.

- Fix: Set note to: "Roadside-stop wording from 11.54 (with 11.51 introducing the list); the road test repeats it for a roadside stop, specifying the left blind spot (29.191). The parking-space case rests on the road-test parallel-park check (29.256: 'check your mirrors and your blind spot'), which does not mention vehicles and cyclists."

**Triage:** fixed. OUT-04's note now says the parallel-parking case rests on 29.256, which does not mention vehicles and cyclists.

### S2-088. "a parking space" generalises the parallel-park source

*scope* · minor · low confidence

The only support for the parking case is 29.256, in the section "Parallel park > Resume > Traffic check": "Just before pulling out of the parking spot…". The rule says "a parking space" without qualification, which a reader may take to cover any parking space, such as angle or lot spaces. The cited blocks do not support that.

- Fix: Change when to "just before pulling away from a ROADSIDE STOP or from a parallel parking spot", and update the statement to match.

**Triage:** fixed with S2-085.

## PARK-OUT-05: Accelerate smoothly to blend with traffic

> WHEN pulling out from a ROADSIDE STOP or a parking space, the DRIVER MUST return to normal traffic speed by accelerating smoothly to blend with the traffic around the vehicle, accelerating moderately in light traffic.

### S2-089. "parking space" broadens a parallel-park-only source

*scope* · minor · medium confidence

The rule applies to pulling out from "a parking space", which covers angle and perpendicular parking too. The only source for the parking case is 29.258, whose section is "Parallel park > Resume > Speed". 11.51 limits its steps to "When pulling out from a roadside stop". None of the cited blocks supports applying the rule to other kinds of parking space.

- Fix: Narrow the condition. when: "pulling out from a ROADSIDE STOP or from a parallel parking space"; statement: "WHEN pulling out from a ROADSIDE STOP or from a parallel parking space, the DRIVER MUST return to normal traffic speed by accelerating smoothly to blend with the traffic around the vehicle, accelerating moderately in light traffic." Alternatively, keep the wording and add a note that the parking-space case rests only on the parallel-parking resume step (29.258).

**Triage:** fixed with S2-085.

### S2-090. Manual-transmission gear-shift instruction left only in the note

*completeness* · minor · medium confidence

11.55, 29.193 and 29.258 all say: "In a vehicle with manual transmission, shift gears as you increase speed." This is a plain command with a distinct actor qualifier, but it appears only in `note`, so it is not a checkable rule.

- Fix: Extract it as a separate INSTRUCTION rule: "WHEN pulling out from a ROADSIDE STOP or a parallel parking space AND increasing speed, the DRIVER of a vehicle with manual transmission MUST shift gears as speed increases." Cite 11.51, 11.55, 29.193 and 29.258, and remove the sentence from this rule's note.

**Triage:** ignored. Shifting gears while accelerating is driving technique, not parking or stopping (as a0 M10.8 was rejected as not relevant enough).

### S2-091. "normal traffic speed" not listed as vague

*vague terms* · minor · low confidence

The action says "return to normal traffic speed". No cited block says what speed is normal, for example whether it means the speed limit or the prevailing flow. The phrase is vague but is not in `vague_terms`.

- Fix: Add to vague_terms: {"term": "normal traffic speed", "explanation": "not defined; could mean the speed limit or the speed of surrounding traffic"}.

**Triage:** fixed. "normal traffic speed" added to vague_terms.

## PARK-OUT-06: Cancel the signal after pulling out

> WHEN pulling out from a ROADSIDE STOP or leaving a parking space, the DRIVER MUST turn off the left-turn signal as soon as the vehicle is back on the road.

### S2-092. Left-turn signal and 'as soon as' timing applied to every parking space

*faithfulness* · major · medium confidence

Only the roadside-stop blocks name the left-turn signal and the 'as soon as' timing: 11.56 "Turn off your left-turn signal as soon as you are back on the road." The parking-space source says something different. 29.260 (Parallel park > Resume) reads "Turn off your signal after you leave the parking space." It names no signal side and gives looser timing. It is also about a parallel park, not any parking space. The rule "WHEN … leaving a parking space, the DRIVER MUST turn off the left-turn signal as soon as the vehicle is back on the road" carries the left-turn detail and the timing over to all parking spaces. That covers angle or perpendicular spaces, and spaces on the left side of a one-way street, where the signal used to pull out may not be the left one.

- Fix: Split into two rules. (1) when: "pulling out from a ROADSIDE STOP"; action: "turn off the left-turn signal as soon as the vehicle is back on the road"; evidence: ["11.51","11.56","29.195"]. (2) when: "leaving a parallel parking space"; action: "turn off the signal after leaving the parking space"; evidence: ["29.260"].

**Triage:** fixed. OUT-06 is now roadside stop only (left-turn signal, as soon as back on the road; evidence 11.51, 11.56, 29.195). New **PARK-OUT-07**: "WHEN leaving a parallel-parking space, the DRIVER MUST turn off the signal after leaving the parking space." (evidence 29.260).

### S2-093. Note is empty although the rule merges passages from two pages

*note* · minor · medium confidence

The rule combines page 11 roadside-stop guidance (11.56) with road-test instructions on page 29 (29.195, 29.260), and these word the timing and the signal differently. The instructions ask for a note when a rule is inferred from several places or when wordings differ, but `note` is "".

- Fix: Add a note: "Stated on page 11 for roadside stops (left-turn signal, as soon as back on the road) and in the Level Two Road Test for roadside stop and parallel park resumes; 29.260 says only 'after you leave the parking space'."

**Triage:** fixed with S2-092; each rule now has one source wording, and the notes link them.

## PARK-COND-01: Drowsy: pull off and park safely

> WHEN the DRIVER has any warning sign of serious drowsiness, the DRIVER MUST pull off the road, PARK in a safe, secure place such as a well-lit rest stop or truck stop on a busy road, lock the doors, roll up the windows and take a nap.

### S2-094. Warning signs that trigger the rule are neither cited nor given

*citation* · minor · medium confidence

The condition "the DRIVER has any warning sign of serious drowsiness" depends entirely on a list the rule does not contain. 13.27 says only "Here are eight important warning signs…", and 13.36 refers back to them: "If you have one of these symptoms". The note puts the list at 13.28-13.35, but those blocks are not in `evidence`. A model reading only this rule cannot tell when it applies. The list is not shown here, so its content cannot be checked.

- Fix: Add the list item blocks (13.28–13.35) to `evidence`. Either state the eight signs in the `when` field, or add a vocabulary term such as SERIOUS DROWSINESS WARNING SIGN, defined from those blocks and cited to them.

**Triage:** fixed. 13.28–13.35 added to COND-01's evidence, after the intro 13.27; the note that named them was removed.

### S2-095. Separate command to use well-lit rest stops is softened to an example

*faithfulness* · minor · medium confidence

13.36 gives a plain command: "Use well-lit rest stops or truck stops on busy roads." The rule turns it into an illustration: "PARK in a safe, secure place such as a well-lit rest stop or truck stop on a busy road". "Such as" makes the location one optional example rather than an instruction.

- Fix: Rewrite the action as: "pull off the road, PARK in a safe, secure place, using a well-lit rest stop or truck stop on a busy road, lock the doors, roll up the windows and take a nap".

**Triage:** fixed. "such as a well-lit rest stop…" → "using a well-lit rest stop or truck stop on a busy road".

### S2-096. Vague words in the statement not listed in vague_terms

*vague terms* · minor · medium confidence

The statement keeps the handbook's judgement words "well-lit" and "busy road", which give no threshold for lighting or traffic. Neither appears in `vague_terms`; only "safe, secure place" does.

- Fix: Add to `vague_terms`: {"term": "well-lit", "explanation": "no lighting level given"} and {"term": "busy road", "explanation": "no traffic level given"}.

**Triage:** fixed. "well-lit" and "busy road" added to vague_terms.

## PARK-COND-02: Fog: get off the road into a safe parking area

> WHEN driving in fog AND visibility is decreasing rapidly or the fog is too dense to continue, the DRIVER MUST pull off the road into a safe parking area and wait for the fog to lift.

### S2-097. The 'too dense' case is made a firm obligation, though 14.27 only says 'try to'

*faithfulness* · major · medium confidence

The rule joins two different passages into one obligation. For the condition "the fog is too dense to continue", it says the DRIVER "MUST pull off the road into a safe parking area and wait for the fog to lift". Block 14.27 says: "If the fog is too dense to continue, pull completely off the road and try to position your vehicle in a safe parking area." That passage makes getting into a safe parking area a best effort. The firm part is pulling completely off the road. 14.27 also says nothing about waiting for the fog to lift; only 14.11 and 14.36 say that, for rapidly decreasing visibility. The note mentions 'try to position', but the statement does not reflect it.

- Fix: Split the rule in two. Rule 1: when: "driving in fog AND visibility is decreasing rapidly"; action: "pull off the road into a safe parking area and wait for the fog to lift"; evidence: ["14.11","14.13","14.36"]. Rule 2: when: "driving in fog AND the fog is too dense to continue"; action: "pull completely off the road and try to position the vehicle in a safe parking area"; evidence: ["14.13","14.27"]. Add "try to position" to Rule 2's vague_terms if needed.

**Triage:** fixed, as proposed. COND-02 now covers only visibility decreasing rapidly (14.11, 14.13, 14.36). New **PARK-COND-08**: "WHEN driving in fog AND the fog is too dense to continue, the DRIVER MUST pull completely off the road and try to position the vehicle in a safe parking area." (14.13, 14.27).

### S2-098. Lowercase 'or' inside the condition breaks the grammar and leaves the grouping unclear

*grammar* · minor · high confidence

The condition reads "driving in fog AND visibility is decreasing rapidly or the fog is too dense to continue". The grammar requires the keyword OR in capitals to join FACTs. With a lowercase 'or', it is unclear how 'AND' and 'or' group.

- Fix: If the rule is not split, write: "driving in fog AND (visibility is decreasing rapidly OR the fog is too dense to continue)". Otherwise, split the rule as in the finding above.

**Triage:** rejected. Alternatives joined by a lowercase "or" inside one fact of an AND chain is the accepted form, since the grammar has no brackets (overtaking a0 G1; allow list). The split in S2-097 also removed the "or".

### S2-099. Emergency flashers instruction from 14.27 is neither included nor mentioned

*completeness* · minor · low confidence

Block 14.27, which the rule cites, goes on: "Turn on your emergency flashers, in addition to keeping on your low-beam headlights." This applies once the vehicle is pulled off the road in dense fog. The rule does not include it, and the note does not point to another rule that covers it.

- Fix: Add to the note: "14.27 also requires turning on emergency flashers and keeping low-beam headlights on when pulled off in dense fog; this is covered as a separate rule." If no other rule covers it, extract that rule.

**Triage:** fixed. COND-02's note now points to PARK-COND-03 (lights) and PARK-COND-08.

## PARK-COND-03: Lights when stopped off the road in fog

> WHEN stopped off the road because the fog is too dense to continue, the DRIVER MUST turn on the HAZARD LIGHTS and keep the low-beam headlights on.

### S2-100. Condition drops "completely" off the road

*fidelity* · minor · medium confidence

14.27 says: "If the fog is too dense to continue, pull completely off the road and try to position your vehicle in a safe parking area. Turn on your emergency flashers…" The rule's condition reads only "stopped off the road". It loses "completely", which the handbook stresses. It also does not mention the safe parking area, and no note points to the companion step. A model could read the rule as applying to a vehicle stopped partly on the shoulder.

- Fix: Set when to "stopped completely off the road because the fog is too dense to continue". Update the statement to match: "WHEN stopped completely off the road because the fog is too dense to continue, the DRIVER MUST turn on the HAZARD LIGHTS and keep the low-beam headlights on." Add a note: "The same block instructs pulling completely off the road and trying to position the vehicle in a safe parking area; that step is a separate rule."

**Triage:** fixed. COND-03's condition is now "stopped completely off the road because…", and its note points to PARK-COND-08.

## PARK-COND-05: Blowing snow or whiteout: get off the road

> WHEN driving in blowing snow or a whiteout AND visibility is decreasing rapidly or is near zero, the DRIVER MUST look for an opportunity to pull off the road into a safe parking area, and wait for conditions to improve.

### S2-101. Hedged 'try … if possible' advice for near-zero visibility is turned into an unconditional MUST

*strength* · major · medium confidence

The rule merges two passages of different strength. 14.81 is a plain command: "If visibility is decreasing rapidly, do not stop on the road. Look for an opportunity to pull off the road…". 14.73 is hedged: "Try to get off the road when visibility is near zero. Pull into a safe parking area if possible." Because the rule joins "decreasing rapidly or is near zero" under one MUST, the near-zero case loses both the "try" and the "if possible". That makes the 14.73 situation stricter than the handbook states it.

- Fix: Split into two rules. Rule A (INSTRUCTION, MUST, evidence ["14.63","14.81"]): "WHEN driving in blowing snow or a whiteout AND visibility is decreasing rapidly, the DRIVER MUST look for an opportunity to pull off the road into a safe parking area, and wait for conditions to improve." Rule B (evidence ["14.63","14.73"]): "WHEN driving in blowing snow or a whiteout AND visibility is near zero, the DRIVER MUST try to get off the road and pull into a safe parking area, where possible." Alternatively give Rule B force ADVICE and modal SHOULD, reflecting the hedging, and list "where possible" as a vague term.

**Triage:** fixed, as proposed. COND-05 now covers only visibility decreasing rapidly (14.63, 14.81). New **PARK-COND-09**: "WHEN driving in blowing snow or a whiteout AND visibility is near zero, the DRIVER MUST try to get off the road, and pull into a safe parking area if possible." (14.63, 14.73), keeping the handbook's "try" and "if possible" (vague term). It stays INSTRUCTION, since "Try to…" is a plain command.

### S2-102. Prohibition 'do not stop on the road' in the cited block is neither in the rule nor mentioned in the note

*completeness* · minor · medium confidence

14.81 says "If visibility is decreasing rapidly, do not stop on the road." This is a stopping prohibition that falls squarely within the parking/stopping topic. The rule cites 14.81 but leaves this sentence out. The note does not say whether a separate rule covers it.

- Fix: Add a separate rule: "WHEN driving in blowing snow or a whiteout AND visibility is decreasing rapidly, the DRIVER MUST NOT stop on the road." (INSTRUCTION, MUST NOT, evidence ["14.63","14.81"]). Or, if such a rule already exists, name it in this rule's note.

**Triage:** partly fixed. 14.81's "do not stop on the road" is already in PARK-LOC-15, which cites 14.81; COND-05's note now points to it.

### S2-103. Vague phrases 'an opportunity' and 'wait for conditions to improve' are not listed

*vague terms* · minor · medium confidence

The statement says "look for an opportunity" and "wait for conditions to improve". Neither phrase says when an opportunity counts as suitable or how much conditions must improve before the driver resumes. Neither appears in vague_terms.

- Fix: Add to vague_terms: {"term":"an opportunity","explanation":"no criteria for a suitable place or moment"} and {"term":"wait for conditions to improve","explanation":"no threshold for when to resume driving"}.

**Triage:** fixed. "an opportunity" and "wait for conditions to improve" added to COND-05's vague_terms; "wait for the fog to lift" added to COND-02's likewise.

## PARK-COND-06: Stuck gas pedal: stop, preferably off the road

> WHEN the gas pedal sticks AND lifting it with the foot has not worked, the DRIVER MUST turn on the HAZARD LIGHTS, shift to neutral, stop as soon as it is safe to do so, preferably off the road, turn off the ignition and not drive away.

### S2-104. Advice 'preferably off the road' is folded into a MUST rule

*strength* · minor · medium confidence

In 15.5 the stop itself is a plain command: "…stop as soon as you safely can, preferably off the road." Where the vehicle stops is only a preference. The rule puts both under one MUST: "MUST … stop as soon as it is safe to do so, preferably off the road". The word 'preferably' still marks the location as softer, but the single modal leaves its strength unclear. A checker could treat stopping on the road as a breach of a MUST. The instructions say to keep the handbook's strength and keep rules of different strength apart.

- Fix: Drop 'preferably off the road' from this rule and its vague_terms entry. Action becomes: "turn on the HAZARD LIGHTS, shift to neutral, stop as soon as it is safe to do so, turn off the ignition and not drive away". Add a separate ADVICE rule: when "the gas pedal sticks AND lifting it with the foot has not worked", the DRIVER SHOULD "stop off the road". Statement: "WHEN the gas pedal sticks AND lifting it with the foot has not worked, the DRIVER SHOULD stop off the road." Cite 15.5.

**Triage:** fixed. "preferably off the road" moved out of the MUST (a requirement and advised wording sharing one modal, overtaking a0 M6). New **PARK-COND-10**: "WHEN the gas pedal sticks AND lifting it with the foot has not worked, the DRIVER SHOULD stop off the road." (ADVICE, 15.5).

### S2-105. Steps outside the parking topic are bundled into the stopping rule

*scope* · minor · low confidence

The topic is parking, stopping and standing. The action also includes 'turn on the HAZARD LIGHTS, shift to neutral', which handle the emergency rather than the stop. These steps come from 15.5 ("turn on your hazard lights, shift to neutral and stop…"), so they are supported, but they widen the rule beyond the topic. The title, "Stuck gas pedal: stop, preferably off the road", does not mention them.

- Fix: Either keep the full procedure and say in the note that the hazard-light and neutral steps are part of the same instruction in 15.5, or narrow the action to the stopping steps: "stop as soon as it is safe to do so, turn off the ignition and not drive away".

**Triage:** ignored. The hazard-light and neutral steps are part of the same instruction in 15.5, which was added whole in a0 M10.4.

## PARK-COND-07: Headlights out: stop off the road

> WHEN the headlights go out AND they stay out after the switch is checked, the DRIVER MUST turn on the HAZARD LIGHTS and bring the vehicle to a safe stop off the road.

### S2-106. The instruction to check the switch immediately is reduced to a condition

*completeness* · minor · low confidence

15.7 begins with a plain command: "Check the switch immediately. If the lights stay out, turn on your hazard lights…". The rule's condition, "they stay out after the switch is checked", treats checking the switch as something that has already happened. It drops both the duty to check and the word "immediately". A model reading only this rule is never told to check the switch first, or to do it at once.

- Fix: Either set action to "check the headlight switch immediately, and if the headlights stay out, turn on the HAZARD LIGHTS and bring the vehicle to a safe stop off the road" with when "the headlights go out", or add a note: "15.7 first instructs the driver to check the switch immediately; that step is a precondition here."

**Triage:** fixed, in the note: the block first says to check the switch immediately.

## PARK-PULL-01: Emergency vehicle: stop near the right-hand curb

> WHEN an emergency vehicle is approaching with its flashing red or red and blue lights, or siren or bell sounding, AND the DRIVER is bringing the vehicle to a stop, the DRIVER MUST stop as near as is practical to the right-hand curb or edge of the roadway, UNLESS the road is a one-way road or a divided highway having more than two lanes of traffic.

### S2-107. Lowercase "or" joins facts in the condition instead of the OR keyword

*grammar* · minor · medium confidence

The grammar requires facts in a CONDITION to be joined with "AND" or "OR". The `when` field reads "an emergency vehicle is approaching with its flashing red or red and blue lights, or siren or bell sounding, AND …". Here "or siren or bell sounding" is a separate fact joined by a lowercase "or". This also leaves the grouping with the AND clause unclear.

- Fix: when: "(an emergency vehicle is approaching with its flashing red or red and blue lights OR an emergency vehicle is approaching with its siren or bell sounding) AND the DRIVER is bringing the vehicle to a stop"; update the statement to match.

**Triage:** rejected. Alternatives joined by a lowercase "or" inside one fact of an AND chain is the accepted form, since the grammar has no brackets (overtaking a0 G1; allow list).

### S2-108. "from any direction" dropped from the condition

*completeness* · minor · medium confidence

13.91 says: "When an emergency vehicle is approaching your vehicle from any direction…". The rule says only "an emergency vehicle is approaching". A driving model could read this as applying only to vehicles approaching from behind. Oncoming emergency vehicles are also covered by the handbook.

- Fix: Write "an emergency vehicle is approaching the DRIVER's vehicle from any direction with …".

**Triage:** fixed. "approaching from any direction" in PULL-01 and PULL-02.

### S2-109. Key term "emergency vehicle" is not a defined vocabulary term

*vocabulary* · minor · low confidence

The whole rule depends on recognizing an "emergency vehicle", but the term is lowercase and has no vocabulary entry. The cited blocks identify it only by its signals (flashing red or red and blue lights, siren or bell).

- Fix: Add a vocabulary entry EMERGENCY VEHICLE (for example, "A vehicle such as a police, fire or ambulance vehicle responding with flashing red or red and blue lights, or siren or bell sounding"), citing its defining block if the handbook has one. Write it in CAPITALS in the rule.

**Triage:** fixed. EMERGENCY VEHICLE added to the vocabulary with the overtaking definition and evidence 13.89, and written in CAPITALS in PULL-01 to PULL-05 and the new PULL-08.

## PARK-PULL-02: Emergency vehicle on a one-way or divided road: closest curb

> WHEN an emergency vehicle is approaching with its flashing red or red and blue lights, or siren or bell sounding, AND the DRIVER is on a one-way road or a divided highway having more than two lanes of traffic, the DRIVER MUST stop at the closest curb or edge of the roadway.

### S2-110. The 'as near as is practical' qualifier is dropped

*faithfulness* · major · medium confidence

The rule says the DRIVER MUST "stop at the closest curb or edge of the roadway", which is an absolute duty. In 13.92 the duty to pull over is qualified: "you are required to bring your vehicle as near as is practical to the right-hand curb or edge of the roadway". The next sentence, "When on a one-way road or divided highway … move to the closest curb or edge of the roadway", only changes which curb is meant, and it still sits inside that practicality qualifier. As written, the rule would require a stop right at the curb even where traffic or obstacles make that impractical. The handbook does not ask for that.

- Fix: action: "stop as near as is practical to the closest curb or edge of the roadway"; statement: "WHEN an emergency vehicle is approaching with its flashing red or red and blue lights, or siren or bell sounding, AND the DRIVER is on a one-way road or a divided highway having more than two lanes of traffic, the DRIVER MUST stop as near as is practical to the closest curb or edge of the roadway."; add vague_terms: [{"term": "as near as is practical", "explanation": "no distance or criterion given"}].

**Triage:** fixed. PULL-02's action is now "stop as near as is practical to the closest curb or edge of the roadway", with the vague term.

### S2-111. Lowercase 'or' in the condition instead of the OR keyword

*grammar* · minor · low confidence

The grammar joins FACTs with the keywords AND and OR. The condition instead joins its alternatives with lowercase "or": "with its flashing red or red and blue lights, or siren or bell sounding". It then uses AND to add the road-type fact. This mix makes the grouping hard to parse, for example whether "siren or bell sounding" is a separate fact from the lights.

- Fix: when: "an emergency vehicle is approaching with its flashing red or red and blue lights OR an emergency vehicle is approaching with its siren or bell sounding, AND the DRIVER is on a one-way road or a divided highway having more than two lanes of traffic". Alternatively, add a note that the light and siren alternatives together form one fact.

**Triage:** rejected. Alternatives joined by a lowercase "or" inside one fact of an AND chain is the accepted form, since the grammar has no brackets (overtaking a0 G1; allow list).

## PARK-PULL-03: Emergency vehicle: stop parallel and clear of intersections

> WHEN stopping for an approaching emergency vehicle, the DRIVER SHOULD stop parallel to the roadway and clear of any intersections, including highway on and off ramps.

### S2-112. "emergency vehicle" is a key term left undefined and in lowercase

*vocabulary* · minor · low confidence

The rule's condition is "stopping for an approaching emergency vehicle". The phrase is in lowercase and has no vocabulary entry, yet it is the whole trigger for the rule. A driving model has to recognize when the condition holds: is it any police car, fire truck or ambulance, or only one using flashing lights or a siren? The cited block 13.92 does not define the term. Its section heading, "Reacting to an approaching emergency vehicle", shows only that the rule concerns emergency vehicles approaching.

- Fix: Add a vocabulary entry for EMERGENCY VEHICLE, citing the handbook block that defines it if one exists, and write the condition as "WHEN stopping for an approaching EMERGENCY VEHICLE". If the handbook gives no definition, state in `note` that the trigger comes from the section heading of 13.92.

**Triage:** fixed. EMERGENCY VEHICLE added to the vocabulary with the overtaking definition and evidence 13.89, and written in CAPITALS in PULL-01 to PULL-05 and the new PULL-08.

## PARK-PULL-04: Emergency vehicle: keep off the shoulder

> WHEN stopping for an approaching emergency vehicle, the DRIVER MUST NOT move onto, drive on or stop on the shoulder of the roadway.

### S2-113. Freeway-only 'drive on' ban is applied to every road

*scope* · major · high confidence

The statement forbids the driver to "move onto, drive on or stop on the shoulder of the roadway" on any road. Only 13.103 supports "drive on", and it is limited to freeways: 13.103: "Don't drive on or block the shoulder on freeways." The general passage, 13.92, covers only moving onto or stopping: 13.92: "Do not move onto or stop on the shoulder of the roadway…". The note says 13.103 is for freeways, but the statement does not. A model reading only the rule would think driving on the shoulder is banned on every road.

- Fix: Split into two rules. (1) when: "stopping for an approaching EMERGENCY VEHICLE"; action: "move onto or stop on the shoulder of the roadway"; evidence: ["13.92", "13.99"]. (2) when: "on a freeway AND clearing the way for an approaching EMERGENCY VEHICLE"; action: "drive on or block the shoulder"; evidence: ["13.103"]; note: "Reason given: emergency vehicles will use the shoulder if all lanes are blocked."

**Triage:** fixed, as proposed. PULL-04 is now "MUST NOT move onto or stop on the shoulder of the roadway" (13.92). New **PARK-PULL-08**: "WHEN on a freeway AND an EMERGENCY VEHICLE is approaching with its lights or siren on, the DRIVER MUST NOT drive on or block the shoulder." (13.99, 13.103).

### S2-114. Lights-or-siren condition from 13.99 left out

*condition* · minor · medium confidence

The rule cites 13.99, which sets the situation: 13.99: "When you see an approaching emergency vehicle with its lights or siren on, prepare to clear the way." The rule's condition says only "stopping for an approaching emergency vehicle". It does not say the vehicle has its lights or siren on, which is how the model would recognize the situation.

- Fix: when: "stopping for an approaching emergency vehicle that has its lights or siren on"

**Triage:** fixed in the new PULL-08, whose condition (from 13.99) includes "with its lights or siren on". PULL-04's 13.92 is under 13.91, which the EMERGENCY VEHICLE term already covers.

### S2-115. 'emergency vehicle' is a key term but not defined

*vocabulary* · minor · low confidence

The rule depends on recognizing an "emergency vehicle", but the term is written in lowercase and has no vocabulary entry. It is a key term that needs a strict definition for the rule to be formal.

- Fix: Add a vocabulary entry EMERGENCY VEHICLE, citing the handbook block that defines it if there is one. Write the rule's condition as "stopping for an approaching EMERGENCY VEHICLE".

**Triage:** fixed. EMERGENCY VEHICLE added to the vocabulary with the overtaking definition and evidence 13.89, and written in CAPITALS in PULL-01 to PULL-05 and the new PULL-08.

## PARK-PULL-05: Keep shoulders, intersections and ramps clear

> WHEN approaching an emergency vehicle that is stopped with its lights flashing, the DRIVER MUST keep roadway shoulders, intersections and highway ramps clear for emergency-vehicle use.

### S2-116. Condition 'stopped with its lights flashing' is not supported by the cited blocks

*unsupported condition* · major · medium confidence

The rule applies only "WHEN approaching an emergency vehicle that is stopped with its lights flashing". Neither cited block states this condition. 13.114 says only: "Keep roadway shoulders, intersections and highway ramps clear for emergency-vehicle use." 13.110 is just the heading "Tips to remember". The section heading "Reacting to a stopped emergency vehicle or tow truck" gives a context of a stopped emergency vehicle. It does not mention flashing lights, and it does not limit the tip to the moment of approaching. The added detail narrows when the driver keeps these areas clear, so the rule may not fire when emergency vehicles need those areas, for example when they are responding but not yet stopped.

- Fix: Remove the unsupported qualifier, or base the condition only on what the section shows. For example, when: "an emergency vehicle is stopped on or near the road". Statement: "WHEN an emergency vehicle is stopped on or near the road, the DRIVER MUST keep roadway shoulders, intersections and highway ramps clear for emergency-vehicle use." Add a note that the condition comes from the section heading 'Reacting to a stopped emergency vehicle or tow truck'.

**Triage:** fixed. PULL-05's condition is now "approaching a stopped EMERGENCY VEHICLE or tow truck", from the section heading, without the unsupported "lights flashing"; the note says so.

### S2-117. Action 'keep … clear' does not say what the driver must not do

*clarity* · minor · low confidence

Under the parking topic, "keep roadway shoulders, intersections and highway ramps clear" presumably means not stopping, standing or parking in those places. The rule never says so. A driving model cannot tell whether it must avoid driving through these areas or only avoid stopping in them. The source text itself is general, so the note should at least record that the rule is read as a stopping/parking restriction.

- Fix: Add to note: "Read as: do not stop, stand or park on roadway shoulders, in intersections or on highway ramps, so they stay available for emergency vehicles; the handbook words it only as 'keep … clear'."

**Triage:** fixed, in the note: read as not stopping on shoulders, in intersections or on ramps.

## PARK-PULL-06: Police signal: pull over to the right and stop

> WHEN a police officer signals the DRIVER to pull over, the DRIVER MUST pull over as far to the right as it is safe to do so and come to a complete stop.

### S2-118. DRIVER definition does not fit a moving driver being signalled

*vocabulary* · minor · low confidence

The DRIVER vocabulary entry is "The person operating the vehicle that is being parked, stopped or stood, or is about to be." In this rule the condition is "a police officer signals the DRIVER to pull over", which applies to a driver who is moving. Block 5.21 ("When a police officer signals you to pull your vehicle over, you must pull over…") applies to any driver on the road. The driver could be counted as "about to" stop, but the definition reads as limited to drivers already engaged in parking. A reader could wrongly conclude that the rule applies only to such drivers.

- Fix: Broaden the DRIVER definition to "The person operating a vehicle." Alternatively, add a note: "DRIVER here means any driver on the road who is signalled by police, not only one already parking or stopping."

**Triage:** fixed. DRIVER now uses the overtaking definition, "A person driving a motor vehicle on the road.", since the rule set now covers moving drivers (COND, PULL).

## PARK-PULL-07: Pulled over by police: stop on the shoulder

> WHEN the vehicle is being pulled over by a police officer, the DRIVER MUST stop on the shoulder of the roadway, away from traffic, UNLESS the officer directs the DRIVER to stop elsewhere.

### S2-119. Side-street alternative and 'where possible' are dropped, making the shoulder mandatory

*faithfulness* · major · high confidence

The rule says the DRIVER "MUST stop on the shoulder of the roadway, away from traffic", so the only exception is an officer's direction. But 13.97 says: "bring your vehicle to a stop outside of traffic lanes and onto the shoulder of the roadway where possible, or turn and stop on a side street with less traffic if in the immediate vicinity". This is an alternative the handbook allows, not just a softer wording of the same rule. Choosing the stronger wording should not remove it. As written, the rule forbids turning onto a nearby quieter side street and gives no way out when there is no shoulder. The note mentions this but the statement leaves it out.

- Fix: Set action to "bring the vehicle to a safe stop on the shoulder of the roadway, away from traffic". Set unless to "the officer directs the DRIVER to stop elsewhere OR there is no shoulder available OR a side street with less traffic is in the immediate vicinity". Add vague_terms: "immediate vicinity" (no distance given) and "less traffic" (no measure given). Alternatively, add a separate PERMISSION rule: "WHEN the vehicle is being pulled over by a police officer AND a side street with less traffic is in the immediate vicinity, the DRIVER MAY turn and stop on that side street."

**Triage:** fixed. PULL-07's action is now "bring the vehicle to a safe stop on the shoulder of the roadway, away from traffic, where possible". New **PARK-PULL-09** (PERMISSION): "WHEN the vehicle is being pulled over by a police officer AND a side street with less traffic is in the immediate vicinity, the DRIVER MAY turn and stop on that side street, UNLESS the officer directs the DRIVER to stop elsewhere." (13.97). Recording the stronger wording no longer drops the alternative.

### S2-120. 'safe stop' wording omitted

*faithfulness* · minor · medium confidence

13.115 says "bring it to a safe stop on the shoulder", but the action reads only "stop on the shoulder of the roadway". The handbook's own qualifier is dropped, and it is a vague term that should be listed.

- Fix: Set action to "bring the vehicle to a safe stop on the shoulder of the roadway, away from traffic". Add vague_terms: {"term": "safe stop", "explanation": "what makes the stop safe is not specified"}.

**Triage:** fixed with S2-119: "safe stop" and "where possible" are in the action and in vague_terms.

### S2-121. Heading block 13.110 cited

*citation* · minor · high confidence

13.110 is only the heading "Tips to remember". It states no part of the rule; the content is in 13.115 and 13.97.

- Fix: Set evidence to ["13.97", "13.115"].

**Triage:** rejected. The block that introduces a list stays cited with each list item (a0 C1; overtaking allow list, S2-088). 13.110 ("Tips to remember") introduces the list holding 13.115.

## PARK-SNOW-01: Snowmobile stopped on a trail: visible and to the right

> WHEN a snowmobile must stop on a trail, the DRIVER of a snowmobile MUST select a location where the snowmobile will be visible and pull over to the right as far as possible.

### S2-122. Vague 'visible' location not listed in vague_terms

*vague terms* · minor · medium confidence

The action says "select a location where the snowmobile will be visible". This does not say visible to whom, from what distance, or in what conditions (curves, crests, night). The handbook gives no criterion either (30.98: "always select a location where you will be visible…"). Only "as far as possible" is listed in vague_terms, so this judgement left to the driver is not flagged.

- Fix: Add to vague_terms: {"term": "where the snowmobile will be visible", "explanation": "no sight distance or viewpoint given (e.g. to approaching riders)"}.

**Triage:** fixed. "where the snowmobile will be visible" added to vague_terms.

### S2-123. Lowercase 'must' in the condition reads like a modal

*grammar* · minor · low confidence

The condition "a snowmobile must stop on a trail" puts the word "must" inside the WHEN clause. MUST is a modal keyword in the grammar, so a reader could take it as a second obligation rather than a situation. The handbook's "If you must stop" only means the rider needs or chooses to stop.

- Fix: when: "the DRIVER of a snowmobile needs to stop on a trail"; statement: "WHEN the DRIVER of a snowmobile needs to stop on a trail, the DRIVER of a snowmobile MUST select a location where the snowmobile will be visible and pull over to the right as far as possible."

**Triage:** fixed. Condition now "the DRIVER of a snowmobile needs to stop on a trail".

## PARK-SNOW-02: Snowmobiles parked in a group: single file

> WHEN riding snowmobiles in a group AND parking them, the DRIVER of a snowmobile SHOULD PARK the snowmobiles in single file and leave them running.

### S2-124. Trail-stop context is dropped from the condition

*condition* · minor · medium confidence

The advice sits in a passage about stopping on the trail. 30.98: "If you must stop on the trail, always select a location where you will be visible … If you are riding in a group, you should park the snowmobiles in single file…". The rule's condition, "riding snowmobiles in a group AND parking them", has no location. Read alone, it applies to parking a group of snowmobiles anywhere, such as a lot or a staging area. The handbook gives the advice for a stop on the trail, where being seen by other trail users is the concern.

- Fix: when: "riding snowmobiles in a group AND stopping on the trail"; statement: "WHEN riding snowmobiles in a group AND stopping on the trail, the DRIVER of a snowmobile SHOULD PARK the snowmobiles in single file and leave them running."

**Triage:** fixed. Condition now "riding snowmobiles in a group AND stopping on the trail".

### S2-125. Group action given to a single driver

*clarity* · minor · low confidence

The actor is "the DRIVER of a snowmobile", but the action is "PARK the snowmobiles in single file". That is a formation for the whole group, so one driver cannot do it alone. A model reading the rule cannot tell whether it must line up its own vehicle behind the others or arrange the whole group.

- Fix: action: "PARK the snowmobile in single file with the other snowmobiles of the group and leave it running"

**Triage:** fixed. Action now "PARK the snowmobile in single file with the other snowmobiles of the group and leave it running".

## No findings (15 rules)

PARK-GEN-03, PARK-LOC-04, PARK-LOC-05, PARK-LOC-06, PARK-LOC-09, PARK-LOC-10, PARK-LOC-11, PARK-LOC-13, PARK-LOC-14, PARK-LOC-15, PARK-DOOR-02, PARK-PAR-03, PARK-HILL-01, PARK-OUT-03, PARK-COND-04
