# Freeform error check: `gold_set/ca/parking/00_raw_rules.json`

Source: `corpus/ca` · Prompt: `prompts/formal-rules` (system.md, task.md, schema.json) · Topic: parking

Quotations from the handbook are given as `id`: "text", and some are trimmed with "…". Image links point to `handbooks/ca/images/`.

**What was checked**

- All 94 cited block ids were resolved against the corpus HTML. They all exist, and none is a heading.
- The structure was checked by script, with the format script (`check_format.py --handbook ca`). It found 12 errors:
  - Checks 1, 2, 5 and 6 pass: schema, statement matches fields, evidence, vague terms.
  - Check 3 finds one id that does not match its group (M1).
  - Check 4 finds one force and modal pair that is not allowed (CURB-03, M5).
  - Check 7 finds 6 capitalized phrases with no vocabulary entry (M2, M3).
  - Check 8 finds 4 lowercase uses of the vocabulary term PARK (M3).
- Each rule was read against the text of its cited blocks, with the blocks around them.
  - The parking chapter (`11.1`–`11.60`) was read block by block, and so was the section on law enforcement stops (`11.67`–`11.81`).
  - So were the other sections the rules draw on: signalling (`9.26`–`9.39`), emergency flashers (`9.55`–`9.65`), bicycle lanes (`10.72`–`10.77`), the bus lane (`10.103`), merging (`10.160`–`10.165`), signs (`12.84`–`12.90`), right of way at intersections, roundabouts and crosswalks (`12.92`–`12.141`), safety zones (`13.18`–`13.21`), motorcycles (`13.34`–`13.42`), railroad crossings (`13.165`–`13.172`), blind spots and traffic behind (`15.25`–`15.44`), high winds and fog (`15.129`–`15.145`), unattended children (`16.31`–`16.33`), and emergencies (`17.16`–`17.71`).
- The cited diagrams and signs were viewed to confirm what the rules and notes say about them:
  - Diagrams: [11.6](../../../handbooks/ca/images/Find_a_Space-edited.png), [11.9](../../../handbooks/ca/images/Check_Blind_Spots-edited.png), [11.11](../../../handbooks/ca/images/Parallel_Parking.png), [11.21](../../../handbooks/ca/images/ParkingOnAHill.jpg), [11.29](../../../handbooks/ca/images/Coloredcurbs.png), [11.37](../../../handbooks/ca/images/Crosshatchedlines.png).
  - Signs: [11.36](../../../handbooks/ca/images/Disabledpersonparkingsign.png), [11.60](../../../handbooks/ca/images/Electric_Vehicles.png), [12.89](../../../handbooks/ca/images/Sign-Sample-1.png), and [12.90](../../../handbooks/ca/images/Sign-Sample-2.png), which has no parking sign.
- Rules that were left out were searched for in two ways.
  - The whole corpus was searched for "park", "stop", "stand", "curb", "shoulder" and "unattended".
  - It was also searched for stopping described in other words: pulling over or off the road, breakdowns, flashers, and leaving the vehicle.
- Some stops were treated as out of scope.
  - Out of scope: stops that traffic control or right of way requires, such as signals (`12.17`), railroad crossing signals (`13.167`, `13.168`) and emergency vehicles (`13.44`). The topic's "stopping" is the parking chapter's sense, as in 11.33's "No stopping, standing, or parking".
  - Also out of scope: crash duties (`19.34`), driving with parking lights (`9.46`, `15.52`, `15.139`), and the traffic break (`15.152`).
  - In scope: rules for a vehicle stopped at the roadside, such as staying in it or getting out away from traffic. 11.57 gives them in the parking chapter for a stop on a freeway.
  - The borderline cases are listed under M9.
- This scope has no triage records of its own yet (`allow_list.md`, `error_set.md`); they are written at the end of round a. Where the same kind of finding came up in the finished CA overtaking gold set, its ruling is cited from `gold_set/ca/overtaking/allow_list.md` and `error_set.md` as "CA overtaking" with its step and finding id.

**Result:** 53 rules and 7 vocabulary terms. The JSON fits the schema, and every statement matches its fields word for word. The format check's 12 errors are covered by M1, M2, M3 and M5. The errors found are listed below, grouped by severity.

**Triage:** every finding has been triaged, and its decision is recorded as a Triage line under it. Fixes were applied to `a0_freeform.json`, which started as an exact copy of `00_raw_rules.json`. Finding text uses the draft's rule ids, except that the parallel-parking rules are called PAR-01 to PAR-06 throughout (M1).
- 24 findings were fixed as proposed, M9's first 4 among them. M9's other 5 candidates were rejected.
- Rules added, each at the end of its group: PARK-PAR-07 (M7.2), PARK-CURB-07 (M6), PARK-PROH-14 (M9.1), PARK-NOSTP-05 and PARK-NOSTP-06 (M9.2, M9.3), PARK-EMER-12 (M8), PARK-EMER-13 (M7.4) and PARK-EMER-14 (M9.4). No rule was removed, and no existing rule was renumbered apart from the PAR group's ids (M1).
- `a0_freeform.json` has 61 rules and 6 vocabulary terms. Checks 1 to 7 of `check_format.py --handbook ca` pass on it. Check 8 flags one lowercase use, in the new NOSTP-06 ("do-not-block-intersection sign"); it is left to a1.

Severity: **Major** means the rule says something the handbook does not, misstates its strength, or breaks the grammar, id or vocabulary contract. **Minor** covers citation, wording, vague-term and note issues.

---

## Major

### M1. The parallel-parking rules use two group codes (PARK-PAR-01, PARK-PARK-02 to PARK-PARK-06)
All six rules have the group field "PARK". PAR-01's id says PAR, so check 3 fails on it: "id is not topic-group-number (PARK-PARK-01)". The other five ids repeat the topic code, as in PARK-PARK-02.
- PAR-01's note talks about the file, not the rule: "Group code PARK used for parallel parking steps."
- task.md: "`id` is these three put together, in that order, separated by `-`: TOPIC-GROUP-NN".
- Fix: set the group to "PAR" in all six rules, so the ids become PARK-PAR-01 to PARK-PAR-06. PAR-01's note becomes `""`.
- Triage: fixed as proposed.

### M2. Capitalized phrases with no vocabulary entry (check 7)
task.md: "List in `vocabulary` every term written in CAPITALS in your rules". PARKING and PARKED are taken under M3.
- **PARALLEL PARKING** (PAR-03, PAR-04, PAR-05) and **PARALLEL PARKED** (PAR-06). The vocabulary term is PARALLEL PARK, and stage 1 accepts only a term and its plural. Fix: use the term itself.
  - PAR-03: "WHEN stopped alongside the vehicle in front of the space to PARALLEL PARK, …"
  - PAR-04: "WHEN backing into a space to PARALLEL PARK, …"
  - PAR-05: "WHEN backing into a space to PARALLEL PARK AND the rear wheel is within 18 inches of the curb, …"
  - PAR-06: "WHEN the DRIVER has finished the steps to PARALLEL PARK, the DRIVER MUST turn off the vehicle and set the parking brake."
- **HOV** (EMER-10): "move completely onto the right shoulder even if in the carpool/HOV lane". CA overtaking a0 V1 rewrote "HOV" as "high-occupancy vehicle". Fix: "even if in the carpool or high-occupancy vehicle lane".
- **NO PARKING** (PROH-01): "WHEN a NO PARKING sign is posted, …". The capitals are the sign's legend, not a defined term. CA overtaking a3 S3-001 names a sign by its meaning and puts its legend in the note. Fix: "WHEN a no-parking sign is posted, the DRIVER MUST NOT park or leave the vehicle there." The note keeps "NO PARKING" (11.41) and the NO PARKING ANY TIME sign in 12.89.
- Triage: fixed as proposed.

### M3. PARK is defined without a source, and limits parking to places that leave some bans empty (vocabulary; checks 7 and 8)
The entry: "To stop and leave a vehicle standing at the side of the road or in a parking space, other than briefly in traffic." Its evidence is empty.
- The handbook never defines parking. It names stopping, standing and parking side by side without saying how they differ:
  - `11.33`: "Red : No stopping, standing, or parking. …"
  - `11.57`: "… A vehicle that is stopped, parked, or left standing on a freeway for more than four hours may be removed."
- task.md: "Do not come up with unfounded definitions for terms from the handbook that have been intentionally left vague." Neither of the definition's limits comes from the handbook:
  - "at the side of the road or in a parking space": PROH-12 bans double parking, and a double-parked vehicle is in neither place. Read with the definition, PROH-12 bans nothing. Parking on a sidewalk (PROH-03) is outside the definition too.
  - "other than briefly in traffic": "briefly" is not in the handbook, and it is vague.
- PARK is in capitals, but stop and stand are not. For example, CURB-05: "the DRIVER MUST NOT stop, stand, or PARK".
- Its other forms fail the format check:
  - Check 7: PARKING (HILL-01 to HILL-05, PROH-08), PARKED (CURB-02).
  - Check 8: lowercase "park" (PAR-01, HILL-01, HILL-02, PROH-12). In HILL-01 and HILL-02, "in park" is the gear position, which is a different sense.
- Fix: remove PARK from the vocabulary, and write park, parked and parking in lowercase, as stop and stand already are. This changes only the casing of 23 rules: GEN-01, GEN-02, HILL-01 to HILL-05, CURB-02, CURB-05, CURB-06, PROH-01 to PROH-11, PROH-13 and EMER-06. PARALLEL PARK stays a term, because 11.3 defines it (M2).
- Triage: fixed as proposed. PARK is removed from the vocabulary. Medium-high confidence.
  - The alternative is to keep PARK as a term defined for the rule set, with empty evidence, as CA overtaking keeps PASS.
  - That would need a definition without the two limits, such as "To stop a vehicle and leave it standing, occupied or not."
  - It would also need every other form reworded, and "in park" written as "in the park position".
  - stop and stand would still be left undefined beside it.

### M4. The colored-curb rules are recorded as REQUIREMENTs, but the handbook words them as plain commands (PARK-CURB-01, -02, -03, -05)
CURB-01's note gives the reason for the REQUIREMENTs: "Painted curbs are regulatory markings ('special parking rules')". The handbook does not call them regulatory, and it does not say they must be obeyed:
- `11.28`: "Painted colored curbs have special parking rules."

The table gives REQUIREMENT for "a regulatory sign", not for a marking. The finished CA overtaking gold set records its pavement-marking rules from their wording, as INSTRUCTIONs (PASS-MARK-01, -02 and -04). By their wording, the curb items are:
- `11.30`: "White : Stop only long enough to pick up or drop off passengers." This is a plain command, so INSTRUCTION.
- `11.31`: "Green : Park for a limited time. …" This is a plain command, so INSTRUCTION.
- `11.32`: "Yellow : Load and unload passengers and freight. Do not stop longer than the time posted. If you drive a noncommercial vehicle, you are usually required to stay with your vehicle."
  - The first two sentences are plain commands, so INSTRUCTION (CURB-03).
  - "Required" makes the third a REQUIREMENT (CURB-04, unchanged).
- `11.33`: "Red : No stopping, standing, or parking. …" This is a plain prohibition, so INSTRUCTION (CURB-05).
- `11.34`: "Blue : Parking for a disabled person or someone driving a disabled person with a special placard or special license plate. …" This says whom the parking is for (CURB-06, see M5).
- Fix: CURB-01, CURB-02, CURB-03 and CURB-05 become INSTRUCTIONs. CURB-06, a PERMISSION in the draft, becomes one under M5.
  - Their modals stay MUST or MUST NOT. CURB-03 is rewritten under M5.
  - Each note says: "11.28 says painted curbs have 'special parking rules'; 11.3x words this as a plain command." CURB-01's note drops "regulatory markings".
- Triage: fixed as proposed. Medium confidence for CURB-05. "No stopping, standing, or parking" could also be read as "not allowed", which would make it a REQUIREMENT.

### M5. CURB-03 and CURB-06 do not fit the grammar
- **CURB-03** is a REQUIREMENT with MAY ONLY, which check 4 rejects. The rule reads: "WHEN stopped at a yellow painted curb, the DRIVER MAY ONLY stop to load and unload passengers and freight, for no longer than the time posted."
  - Its note argues with itself: "Force REQUIREMENT with MAY ONLY would conflict with the table; see force note: …".
  - MAY ONLY's place in the condition also invites the misreading that CA overtaking a0 M1 fixed: stopping to load would be allowed only at yellow curbs.
  - Fix, INSTRUCTION / MUST: "WHEN stopped at a yellow painted curb, the DRIVER MUST use the curb only to load and unload passengers and freight, and not stop longer than the time posted."
    - The positive phrase comes first and the negated one last, as CA overtaking allows (a0 M3, M4).
    - The note gives 11.32's two sentences, and points to PARK-CURB-04.
- **CURB-06**: "WHEN at a blue painted curb or a space marked with the disabled person parking sign, the DRIVER MAY ONLY PARK there if the DRIVER is a disabled person or is driving a disabled person, with a special placard or special license plate."
  - The condition "if …" sits inside the action.
  - Moving it to the WHEN clause with MAY ONLY would forbid parking anywhere but a blue curb, which is the misreading CA overtaking a0 M1 fixed.
  - CA overtaking a0 G3 rewrote "SHOULD pass only when…" as "SHOULD NOT pass, UNLESS…".
  - Fix, INSTRUCTION / MUST NOT (M4): "WHEN at a blue painted curb OR a space marked with the disabled person parking sign, the DRIVER MUST NOT park there, UNLESS the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate."
  - The note says that 11.34 says whom the parking is for, and that this is read as a ban for everyone else. It keeps the sign note.
- Triage: fixed as proposed. Medium confidence on CURB-06's force. 11.34 is not worded as a command, but PERMISSION cannot take MUST NOT.

### M6. CURB-05's bus exception also lifts standing and parking (PARK-CURB-05)
The rule reads: "WHEN at a red painted curb, the DRIVER MUST NOT stop, stand, or PARK, UNLESS the DRIVER is driving a bus AND the red zone is marked for buses only."
- `11.33`: "Red : No stopping, standing, or parking. Buses may stop at a red zone marked for buses only."

The exception lets buses stop, not stand or park. CA overtaking b0 M2 → b2 S2-042 records "an exception that lifts more of the action than it should", fixed by splitting the rule.
- Fix: split the rule. Both rules are INSTRUCTIONs (M4), cite `11.28`, `11.29`, `11.33`, and point to each other in their notes.
  - CURB-05, "Red curb: no stopping": "WHEN at a red painted curb, the DRIVER MUST NOT stop, UNLESS the DRIVER is driving a bus AND the red zone is marked for buses only."
  - New **CURB-07**, "Red curb: no standing or parking": "WHEN at a red painted curb, the DRIVER MUST NOT stand or park." It has no exception.
- Triage: fixed as proposed. Added as **CURB-07**.

### M7. Four rules record the wrong strength for all or part of what they say (PARK-GEN-03, PARK-PARK-05, PARK-NOSTP-01, PARK-EMER-11)
task.md: "Keep the handbook's strength." and "When two passages word the same rule differently, record the stronger wording and say so in `note`."
1. **GEN-03 records the weaker wording.** The rule is ADVICE: "WHEN about to pull next to the curb or away from the curb, the DRIVER SHOULD signal." Its note names the stronger passage but does not record it:
   - `9.33`/`9.37`: "You should signal:" / "Before pulling next to the curb or away from the curb."
   - `9.28`: "Always signal when you turn, change lanes, slow down, or stop."
   - `11.16` (Straight Line Backing): "Signal . Activate the turn signal before pulling up to the curb. Cancel the turn signal once completed."
   - `11.19`: "… Repeat steps 1 and 2 to pull away from the curb."
   - Fix: INSTRUCTION / MUST: "WHEN about to pull next to the curb or away from the curb, the DRIVER MUST signal."
     - Add `9.28`, `11.14` (the lead-in to 11.16) and `11.19` to the evidence.
     - Note: "9.33 words this as 'should'. 9.28 says to always signal when you stop, and the straight-line backing steps give it as a plain command for pulling up to the curb (11.16) and away from it (11.19). The stronger wording is recorded."
     - The finished CA overtaking gold set also records the signal in PASS-PROC-01 as an INSTRUCTION, with 9.33 cited.
   - Medium confidence: 11.16 and 11.19 are steps of a backing exercise, and 9.28 covers stopping but not pulling away.
2. **PAR-05 turns "should" into MUST.** The action ends "…so the vehicle ends parallel to and within 18 inches of the curb."
   - `11.10`: "… You may need to pull forward and backward to straighten out. Your vehicle should now be parallel and within 18 inches of the curb."
   - The note says so, but the MUST stays.
   - Fix: PAR-05's action ends at "…straighten out, pulling forward and backward if needed". The final position becomes a new rule.
     - New **PAR-07**, "End parallel and within 18 inches of the curb", ADVICE / SHOULD: "WHEN straightening out to PARALLEL PARK, the DRIVER SHOULD end with the vehicle parallel to and within 18 inches of the curb."
     - It cites `11.3`, `11.10` and `11.11`. The note says the diagram shows the finished position.
3. **NOSTP-01 makes entering the intersection illegal.** The rule is a REQUIREMENT: "… the DRIVER MUST NOT enter, stop in, or block the INTERSECTION."
   - `12.100`: "… It is against the law to stop or block an intersection where there is not enough space to completely cross before the traffic signal light turns red."
   - `12.31` (Solid Green Light): "… Do not enter the intersection if you cannot get completely across before the traffic signal light turns red."
   - "Against the law" covers stopping and blocking. Entering is a plain command about proceeding on a green light, so it is a different rule.
   - Fix: the action becomes "stop in or block the INTERSECTION". Remove `12.31` from the evidence. The note says that 12.31 gives the related plain command not to enter on a green light without room to get across.
4. **EMER-11 puts a plain command under "consider".** The rule is ADVICE: "… the DRIVER SHOULD consider pulling off the road, activating the emergency flashers and waiting for conditions to improve."
   - `15.145`: "If the fog becomes too thick to drive safely, consider pulling off the road. Activate your emergency flashers and wait for conditions to improve."
   - The second sentence is a plain command for a driver who has pulled off. CA overtaking a0 S3 records "two duties under one ADVICE modal".
   - Fix: EMER-11 becomes "… the DRIVER SHOULD consider pulling off the road." A new rule takes the command.
     - New **EMER-13**, "Flashers and wait after pulling off in fog", INSTRUCTION / MUST: "WHEN the DRIVER has pulled off the road because the fog is too thick to drive safely, the DRIVER MUST activate the emergency flashers and wait for conditions to improve."
     - It cites `15.145`, with the vague term "too thick to drive safely" ("no visibility distance given"). The notes link the two rules.
   - Medium confidence: the command could be read as part of the advice.
- Triage: all four fixed as proposed. Added as **PAR-07** and **EMER-13**.

### M8. EMER-07 applies freeway-only duties and exceptions to every roadside stop (PARK-EMER-07)
The rule reads: "WHEN stopped on a freeway or roadside because of vehicle trouble, the DRIVER MUST stay inside the vehicle with the doors locked and seat belt on until help arrives, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes." It combines three passages that cover different situations:
- Any stop for vehicle trouble, on any road:
  - `9.60`/`9.65`: "If you need to stop because of vehicle trouble:" / "Call for emergency roadside assistance and stay in your vehicle until help arrives."
- Any stop on a freeway, with the doors locked:
  - `11.57`: "If you must stop on a freeway, park completely off the pavement and stay in your vehicle with the doors locked until help arrives. …"
- A breakdown on a freeway, with the seat belt on and the exceptions:
  - `17.42`/`17.47`: "If your vehicle stops working on the freeway:" / "Stay inside your vehicle with your seat belt on until help arrives."
  - `17.49`: "There are certain circumstances where it is safer to get out of your vehicle and stay away. These include situations where there is:", followed by 17.50–17.52.

So the locked doors, the seat belt and the three exceptions are applied to stops off the freeway, where the handbook gives none of them. They are words added that the handbook does not use for that situation (CA overtaking error_set, "Faithfulness").
- Fix: split by situation.
  - EMER-07 covers the freeway only: "WHEN the vehicle is stopped on a freeway, the DRIVER MUST stay inside the vehicle with the doors locked and the seat belt on until help arrives, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes."
    - Evidence `11.57`, `17.42`, `17.47`, `17.49`–`17.52`. The vague terms stay.
    - Note: "The doors are from 11.57, for any stop on a freeway, and the seat belt from 17.47, for a breakdown on a freeway. 17.49 says it is safer to get out and stay away in these situations, and its list begins 'These include', so it may not be complete. PARK-EMER-12 covers stops off the freeway."
  - New **EMER-12**, "Stay in the vehicle after stopping for vehicle trouble": "WHEN the DRIVER has stopped because of vehicle trouble, the DRIVER MUST stay in the vehicle until help arrives, UNLESS the vehicle is on a freeway."
    - INSTRUCTION, evidence `9.60`, `9.65`.
    - Note: "9.65 also says to call for emergency roadside assistance. The exception is inferred, so that this rule does not contradict PARK-EMER-07's exceptions on a freeway."
    - CA overtaking b3 S3-005 adds an exception inferred to avoid such a clash, and states it in the note.
- Triage: fixed as proposed. Added as **EMER-12**. Medium confidence on the split. The smaller fix, dropping "or roadside" and 9.65, would lose 9.65's rule for stops off the freeway.

### M9. Rules left out
None of these are in the file:
1. **The "Emergency Parking Only" sign.** Figure [12.89](../../../handbooks/ca/images/Sign-Sample-1.png) shows it among the White Regulatory Signs, and no rule covers it.
   - task.md: "Include … rules shown only by a sign". CA overtaking a3 S3-001 added PASS-LOC-07 for the DO NOT PASS sign in the same figure.
   - `12.85` (White Rectangular Sign): "Communicates many important rules you must obey."
   - Suggested **PROH-14**, "Emergency parking only", REQUIREMENT / MUST NOT: "WHEN an emergency-parking-only sign is posted, the DRIVER MUST NOT park there, UNLESS there is an emergency."
     - Evidence `12.85`, `12.89`, with the vague term "emergency" ("not defined"), as in PROH-13.
     - Note, as in PASS-LOC-07: "Rule shown only by the EMERGENCY PARKING ONLY sign among the White Regulatory Signs in figure 12.89; 12.85, under the heading White Rectangular Sign, says these signs communicate 'many important rules you must obey'."
   - Triage: fixed as proposed. Added as **PROH-14**.
2. **Do not stop when merging onto a highway.**
   - `10.164` (Merging): "Merge into highway traffic when safe to do so. Do not stop unless absolutely necessary."
   - `10.161` introduces the list: "… When you enter a highway, you will need to:".
   - Suggested **NOSTP-05**, "Do not stop when merging", INSTRUCTION / MUST NOT: "WHEN entering a highway from an on-ramp, the DRIVER MUST NOT stop, UNLESS it is absolutely necessary."
     - Evidence `10.161`, `10.164`, with the vague term "absolutely necessary" ("no criteria given").
   - Triage: fixed as proposed. Added as **NOSTP-05**.
3. **The "Do Not Block Intersection" sign** in the same figure. NOSTP-01 cites 12.89 and names the sign in its note. But NOSTP-01's condition, not enough space before the light turns red, is not what the sign shows. The sign also applies where there is no signal.
   - Suggested **NOSTP-06**, "Do-not-block-intersection sign", REQUIREMENT / MUST NOT: "WHEN a do-not-block-intersection sign is posted, the DRIVER MUST NOT stop in or block the INTERSECTION."
     - Evidence `12.85`, `12.89`. The note is worded as in 1.
     - NOSTP-01 drops 12.89 from its evidence, and its note points to NOSTP-06.
   - Triage: fixed as proposed. Added as **NOSTP-06**. Medium confidence. The sign could be read only as marking where NOSTP-01 applies. Its sign name trips check 8, which is left to a1.
4. *(Borderline)* **Pulling over in high winds.**
   - `15.134`, under `15.129` ("… When driving in high winds:"): "Be proactive. It may be safer to pull over and wait for the storm to pass."
   - Suggested **EMER-14**, ADVICE / SHOULD: "WHEN driving in high winds, the DRIVER SHOULD consider pulling over and waiting for the storm to pass." Evidence `15.129`, `15.134`.
   - It is the same kind of rule as EMER-11 (fog).
   - Triage: fixed as proposed. Added as **EMER-14**, with the vague term "high winds" ("no wind speed given"). Medium-low confidence: "it may be safer" is weak advice.
5. *(Borderline)* **Pulling off after a tire blowout.**
   - `17.23`: "Once your vehicle has stabilized, continue to slow down and pull off the road where and when it's safe."
   - Triage: rejected. It is the last step of controlling a blowout while driving, and EMER-02 already covers pulling off the road for vehicle trouble. Low confidence.
6. *(Borderline)* **A vehicle stalled on railroad tracks.**
   - `17.68`–`17.71`: "If your vehicle stalls or stops while blocking part of a train track …: Immediately exit your vehicle. Run away from the tracks diagonally …"
   - Triage: rejected (out of scope). These rules are about the people, not the stopped vehicle. NOSTP-02 covers stopping on the tracks. Low confidence.
7. *(Borderline)* **The rest of a law enforcement stop.** EMER-10 takes how to pull over (11.69, 11.70). The rest of the list is about dealing with the officer:
   - `11.71`: "Turn off your radio."
   - `11.72`: "Remain inside your vehicle unless directed to get out by the officer."
   - `11.73`: "Roll down your window …"
   - `11.74`: "… hands in clear view …"
   - `11.78`: "… If you are told to exit the vehicle or stay inside, you must do so."
   - Triage: rejected (out of scope). These rules govern dealing with the officer, not where or how the vehicle is stopped. Low confidence for 11.72.
8. *(Borderline)* **Starting the engine in a closed garage.**
   - `17.91`: "… Never start your vehicle inside the garage with the door closed. …"
   - Triage: rejected (out of scope). It is about starting the vehicle and carbon monoxide, not parking.
9. *(Borderline)* **Straight-line backing** (`11.13`–`11.19`), a backing exercise under the Parking heading.
   - Triage: rejected (out of scope). It is about backing up. GEN-03 takes only its signal step (M7.1).

---

## Minor

### Citations
- **C1. List items are cited without the line that introduces them.** CA overtaking a0 C2 applied "the block that introduces a list stays cited with each list item" to every rule citing a list item. Add:
  - `11.3` ("… To parallel park:") to PAR-02 to PAR-05, whose blocks are its numbered steps.
  - `11.22` ("… To park:") to HILL-02 to HILL-05.
  - `11.28` ("Painted colored curbs have special parking rules.") to CURB-04.
  - `15.25` ("… Check your blind spots before you:") and `13.35` ("… To safely share the road with motorcyclists:") to GEN-06.
  - `12.94` ("… Here are some right-of-way rules at intersections:") to NOSTP-01.
  - `13.166` ("… At railroad or train crossings:") to NOSTP-02.
  - `12.103` ("How to use a roundabout:") to NOSTP-04.
  - `17.42` ("If your vehicle stops working on the freeway:") to EMER-07 (M8), EMER-08 and EMER-09.
  - `11.14` (GEN-03) and `9.60` (EMER-12) are added under M7 and M8.
  - Triage: fixed as proposed.

### Vocabulary
- **V1. SAFETY ZONE includes markings that the handbook gives two ways.** The entry is "A space set aside for pedestrians waiting for buses, streetcars and trolleys, marked by raised buttons or markers on the road."
  - `13.18`: "… Safety zones are marked by raised buttons or markers on a road. …"
  - `13.21`: "Safe Zones are marked by dotted white lines."
  - CA overtaking a0 V5 defines SAFETY ZONE without its markings for this reason.
  - Fix: "A space set aside for pedestrians waiting for buses, streetcars, and trolleys.", evidence `13.18`. PROH-11's note records the two markings.
  - Triage: fixed as proposed.

### Conditions and wording
- **G1. PROH-10's two distances overlap.** The condition reads "WHEN within 20 feet of a marked or unmarked CROSSWALK OR within 15 feet of a CROSSWALK where a curb extension is present".
  - Read literally, the 20-foot case covers every crosswalk, so the 15-foot case adds nothing.
  - The note says so, but ends with an instruction to the checker: "Checker should read the wording both ways."
  - `11.50`: "Within 20 feet of an unmarked or marked crosswalk, or within 15 feet of a crosswalk where a curb extension is present."
  - Fix: "WHEN within 20 feet of a marked or unmarked CROSSWALK where no curb extension is present OR within 15 feet of a CROSSWALK where a curb extension is present, …".
    - Note: "11.50 joins the two distances with 'or'. Read literally, the 15-foot case would add nothing to the 20-foot one, so it is read as replacing 20 feet where a curb extension is present."
  - Triage: fixed as proposed. Medium confidence.
- **G2. GEN-08's condition is broader than the handbook's rule.** The rule reads: "WHEN the vehicle is parked AND it is hot or sitting in the sun, the DRIVER MUST NOT leave children or animals in the vehicle, even with a window slightly open."
  - `16.33`: "It is dangerous and illegal to leave children or animals in a hot vehicle. The temperature inside a parked vehicle can rise rapidly when it is sitting in the sun. This is true even if a window is left slightly open. …"
  - "Sitting in the sun" is the reason the inside gets hot, not a second case of the ban. CA overtaking a0 K1 records "a condition broader than the handbook's context".
  - Fix: "WHEN the parked vehicle is hot, the DRIVER MUST NOT leave children or animals in the vehicle, even with a window slightly open." The vague term "hot" stays. The note gives the sun as the reason.
  - Triage: fixed as proposed.
- **G3. GEN-04 leaves out how to look.** The rule reads: "… the DRIVER MUST check the blind spots by looking over the right and left shoulders."
  - `15.25`: "To check your blind spots, look over your right and left shoulders out of your side windows. Only turn your head when you look. Do not turn your whole body or steering wheel. Check your blind spots before you:"
  - A turned steering wheel moves the car while it pulls out. CA overtaking a2 S2-043 records "part of a handbook phrase left out".
  - Fix: "… the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows, turning only the head and not the whole body or the steering wheel."
  - Triage: fixed as proposed. Medium confidence.

### Penalty
- **P1. EMER-06's penalty is not for breaking this rule.** The rule: "WHEN the DRIVER must stop on a freeway, the DRIVER MUST PARK completely off the pavement." Its penalty: "A vehicle stopped, parked or left standing on a freeway for more than four hours may be removed."
  - The removal follows from staying more than four hours, whether or not the vehicle is off the pavement.
  - task.md: "`penalty`: only when the handbook states one for this rule".
  - Fix: penalty `""`. The note keeps the sentence: "11.57 adds that a vehicle stopped, parked, or left standing on a freeway for more than four hours may be removed."
  - Triage: fixed as proposed.

### Vague terms
- **VT1. Measures with their units are listed as vague.** PAR-02 lists "about two feet", and PAR-04 lists "about a 45-degree angle". task.md: "Numbers the handbook gives (30 metres, 1 metre) are not vague; keep their units."
  - Fix: remove both entries.
  - Triage: fixed as proposed.
- **VT2. Vague words not listed.** CA overtaking's error set calls this its most common error.
  - EMER-05: "safely" ("no criteria given").
  - PAR-05: "if needed" ("no criteria given"), after M7.2.
  - Fix: add these entries.
  - Triage: fixed as proposed.

### Notes
- **N1. PROH-02 to PROH-13 do not say why they are REQUIREMENTs.** Only PROH-01's note gives the reason: "Listed under 'Illegal Parking' with 'Never park or leave your vehicle'."
  - `11.40` alone is a plain command ("Never park or leave your vehicle:"), which the table maps to INSTRUCTION. The strength comes from the heading "Illegal Parking" (`11.39`).
  - CA overtaking b3 S3-004 and S3-011 record "the reason for a strength or modal reading left implicit, so judges keep raising it".
  - Fix: each note begins "REQUIREMENT: listed under the heading 'Illegal Parking'; 11.40 words it as a plain command." The heading is not cited.
  - Triage: fixed as proposed. PROH-01's note, rewritten under M2, opens the same way.
- **N2. EMER-01's note names the wrong rule.** It reads: "On a freeway, 17.48 instead leaves flashers to the driver's discretion (see PARK-EMER-08)." That rule is EMER-09.
  - Fix: "see PARK-EMER-09".
  - Triage: fixed as proposed.
- **N3. PROH-12's condition is inferred, and the note does not say so.** The rule reads: "WHEN next to a vehicle already parked at the curb, the DRIVER MUST NOT double park or leave the vehicle double parked."
  - `11.52`: "Double parked."
  - The condition gives the usual meaning of double parking, which the handbook does not state. CA overtaking a0 K2 records "an inference or reading not stated in the note".
  - Fix: note "11.52 says only 'Double parked'; the condition gives the usual meaning of double parking, which the handbook does not define."
  - Triage: fixed as proposed.
- **N4. Notes do not link related rules.**
  - PROH-13 ↔ EMER-06. PROH-13 bans parking on a freeway except in an emergency, and EMER-06 says how to park when a stop there is needed.
  - HILL-01 ↔ HILL-02. Both require the parking brake and the park gear, because 11.23 repeats 11.22's duty for a sloping driveway.
  - Fix: a short note in both rules of each pair. CA overtaking a0 N1 and N2 record "a missing link to a related rule".
  - Triage: fixed as proposed.

---

## For a1: lowercase vocabulary terms

Check 8 flags 4 lowercase uses of PARK (listed under M3). A proposed ruling, so that a1 can run straight after this triage:
- **If M3 is fixed as proposed**, PARK is no longer a vocabulary term, so check 8 has nothing left to flag for it. a1 runs `check_format.py --handbook ca` with no `--allow-lowercase`.
  - PARALLEL PARK stays in capitals wherever it is used (M2).
  - "double park" (PROH-12) is not the term PARALLEL PARK, and stays lowercase.
- **If PARK is kept** (M3's alternative), it is written in capitals wherever the defined act is meant: PAR-01's "plan to PARK" and PROH-12's "double PARK". HILL-01's and HILL-02's gear position becomes "in the park position".
- Triage: accepted, the first ruling. a1 runs with no `--allow-lowercase`. NOSTP-06, added under M9.3, names its sign in lowercase ("do-not-block-intersection sign"), so check 8 flags it at a1.

---

## Checked and found correct
- All 94 cited ids exist, and none is a heading. The figures cited for diagrams and signs show what the rules and notes claim:
  - [11.6](../../../handbooks/ca/images/Find_a_Space-edited.png): the car pulled up alongside the car ahead of the space (PAR-02).
  - [11.9](../../../handbooks/ca/images/Check_Blind_Spots-edited.png): backing in at about 45 degrees (PAR-04).
  - [11.11](../../../handbooks/ca/images/Parallel_Parking.png): the finished position, parallel to the curb (PAR-05).
  - [11.21](../../../handbooks/ca/images/ParkingOnAHill.jpg): downhill with the wheels toward the curb, uphill with the wheels away from it, and with no curb the wheels toward the shoulder (HILL-03 to HILL-05).
  - [11.29](../../../handbooks/ca/images/Coloredcurbs.png): white, blue, yellow and green curbs, and a red curb at a BUS sign (CURB-01 to CURB-06).
  - [11.36](../../../handbooks/ca/images/Disabledpersonparkingsign.png): the wheelchair-symbol sign (CURB-06).
  - [11.37](../../../handbooks/ca/images/Crosshatchedlines.png): a disabled space with its crosshatched area (PROH-06).
  - [11.60](../../../handbooks/ca/images/Electric_Vehicles.png): the EV charging sign (PROH-07).
  - [12.89](../../../handbooks/ca/images/Sign-Sample-1.png): NO PARKING ANY TIME, EMERGENCY PARKING ONLY and DO NOT BLOCK INTERSECTION among the White Regulatory Signs (PROH-01, NOSTP-01, M9).
- Strength:
  - GEN-01, GEN-02, GEN-07 and GEN-08 are REQUIREMENTs ("illegal"), and so is NOSTP-01 ("against the law").
  - CURB-04 is a REQUIREMENT ("required"). It drops 11.32's "usually", and its note says so and that the exceptions are not given. The handbook gives none to write as UNLESS.
  - NOSTP-02 to NOSTP-04, EMER-01 to EMER-05, EMER-08, EMER-10, HILL-01 to HILL-05, PAR-01 to PAR-04 and PAR-06 are INSTRUCTIONs, from plain commands. HILL-01's "Remember to …" is one too.
  - EMER-09 is a PERMISSION ("at your discretion").
- EMER-01 (turn on the flashers when stopping for vehicle trouble) and EMER-09 (flashers at discretion on a freeway) do not contradict each other. Turning them on satisfies both rules.
- HILL-02 repeats HILL-01's brake and gear duty, because 11.23 repeats it for a sloping driveway (N4).
- PROH-07 cites 11.59 and 11.60. An EV charging space is a space for fueling zero-emission vehicles, and the sign helps a driver recognise one.
- GEN-01 is a driving rule, kept for its parking exception (10.73: "Parking (where permitted)"). GEN-02 keeps only the stopping and parking parts of 10.103, as its note says.
- GEN-07 and GEN-08 govern leaving a parked vehicle, so they are in scope.
- NOSTP-02 keeps 13.172's "do not begin proceeding if you do not have enough room". It is the same block at the same strength, and it is what keeps a driver from stopping on the tracks.
- NOSTP-03 is general, although 12.140 sits in the section on blind pedestrians. The command itself is general, and the note gives the reason.
- DRIVER is defined for the rule set to cover the driver once the vehicle has stopped, which GEN-06 to GEN-08 need.
- CROSSWALK, INTERSECTION and ROUNDABOUT match the definitions in the finished CA overtaking gold set.
- EMER-08's "as soon as possible", for 17.46's "as soon as you can", is not raised. It does not change the rule.
- Rule order within groups is not raised: it does not change any rule's meaning.
