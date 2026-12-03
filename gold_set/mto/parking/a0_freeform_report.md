# Freeform error check: `gold_set/mto/parking/00_raw_rules.json`

Source: `corpus/mto` · Prompt: `prompts/formal-rules` (system.md, task.md, schema.json) · Topic: parking

Quotations from the handbook are given as `id`: "text", and some are trimmed with "…". Image links point to `handbooks/mto/images/`.

**What was checked**

- Every cited block id was resolved against the corpus HTML. They all exist, so there are no dangling citations.
- I scripted checks of the structure: the statement matches its fields, the id matches topic-group-number, numbers run in sequence, force agrees with modal, every CAPS term is in the vocabulary, and every vague term appears in its statement.
- Each rule was read against the text of its cited blocks, and against the blocks around them (list intros, section headings, the road-test task each block belongs to).
- The cited signs and diagrams were viewed to confirm what the notes say about them:
  - Signs: [18.12](../../../handbooks/mto/images/3-1-6.jpg), [18.15](../../../handbooks/mto/images/3-1-9.jpg), [18.16](../../../handbooks/mto/images/3-1-10.jpg), [18.17](../../../handbooks/mto/images/3-1-11.jpg), [18.23](../../../handbooks/mto/images/3-1-17.jpg), [18.38](../../../handbooks/mto/images/3-1-31.jpg).
  - Diagrams: [2-50](../../../handbooks/mto/images/2-40.jpg) (11.11), [2-52](../../../handbooks/mto/images/2-42.jpg) (11.29), [2-53](../../../handbooks/mto/images/2-43.jpg) (11.42).
- The whole corpus was searched for "park", "stand", "stop" (in its negated and locational forms), "shoulder", "pull over/off", "hazard lights/flashers" and "curb" to find rules that were left out.

**Result:** 65 rules in 11 groups (GEN 6, LOC 15, SIGN 4, ACC 3, DOOR 4, PAR 9, SEC 1, HILL 3, RS 10, OUT 6, COND 4) and 11 vocabulary terms. The JSON fits the schema, and every statement matches its fields word for word. Ids, numbering and force/modal pairs are all valid, and every listed vague term appears in its statement. The scripted CAPS check found two terms with no vocabulary entry (M2, V3). The errors found are listed below, grouped by severity.

**Triage:** every finding was triaged, and fixes were applied to `a0_freeform.json`, which started as an exact copy of `00_raw_rules.json`. Each decision is recorded under its finding as a **Triage** line. Minor findings were decided against the overtaking rulings (`gold_set/mto/overtaking/a0_freeform_report.md` and `allow_list.md`), which are cited where they apply.
- Finding text uses the original rule ids. Where an id changed, the current id in `a0_freeform.json` is given as "(now …)".
- GEN-02 and GEN-05 were removed, so the GEN group was renumbered: old GEN-03, 04 and 06 are now GEN-02, 03 and 04. No note referred to a GEN rule.
- New rules were added at the end of their groups (overtaking ruling: append, don't renumber): LOC-16, PAR-10, RS-11, COND-05 to COND-07. There are two new groups at the end of the file: **PULL** (stopping for emergency vehicles and police), PULL-01 to PULL-07, and **SNOW** (stopping and parking snowmobiles), SNOW-01 and SNOW-02.
- After all fixes there are 78 rules in 13 groups (GEN 4, LOC 16, SIGN 4, ACC 3, DOOR 4, PAR 10, SEC 1, HILL 3, RS 11, OUT 6, COND 7, PULL 7, SNOW 2) and 10 vocabulary terms. The scripted checks pass with no warnings:
  - statements match their fields, and ids, numbering and force/modal pairs are valid;
  - every CAPS term is in the vocabulary, and every vocabulary term is used;
  - every vague term appears in its statement, and no condition mixes AND and OR;
  - every cited id exists, and every rule id named in a note exists.

Severity: **Major** means the rule says something the handbook does not, misstates its strength, contradicts another rule, or breaks the grammar or vocabulary contract. **Minor** covers citation, wording, vague-term, scope or note issues.

---

## Major

### M1. The PARK definition adds "and leave", and its narrow legal meaning breaks several rules (PARK, DOOR-01, DOOR-04, GEN-03, GEN-06, SEC-01, COND-01)
The vocabulary entry is "To stop **and leave** a vehicle for any purpose other than loading or unloading passengers or merchandise". The cited caption gives only the second half:
- `18.17-c`: "Do not park in the area between the signs. This means you may not stop your vehicle except to load or unload passengers or merchandise."

"And leave" is made up. Then, because every CAPS use of PARK/PARKED is bound to this definition, the handbook's everyday "park" (11.10, 11.12, 13.36, 16.15) takes on a meaning it does not have there:
- **DOOR-04** contradicts itself. "WHEN a door of the PARKED vehicle must be opened next to traffic, the DRIVER MUST keep it open only long enough to load or unload passengers." A vehicle stopped to load or unload passengers is, by definition, not PARKED, so the rule can never apply.
- **DOOR-01** ("WHEN the vehicle is PARKED, … MUST NOT open a door without first making sure…") stops covering a car stopped to drop off a passenger. That is the most common case for dooring, and the case `11.10` itself mentions.
- **GEN-06**: "WHEN the vehicle is PARKED for more than 10 seconds, … MUST turn off the vehicle." `16.15` is an anti-idling tip about a driver sitting in the car. Under "stop and leave", the rule only applies once the driver has walked away.
- **COND-01**: "PARK in a safe, secure place … lock the doors, roll up the windows and take a nap". The driver stays in the vehicle, so by the definition this is not PARKING.
- **Roadside stop clash.** A ROADSIDE STOP to "check something outside your vehicle" (`11.44`) is "stop and leave" for a non-loading purpose, so it counts as PARKED. GEN-03 then requires turning off the ignition and lights and locking the door, and SEC-01 requires a manual car to be in first or reverse. Both conflict with RS-06 (turn on the HAZARD LIGHTS) and RS-08 (neutral if the engine stays on).
- Fix: drop "and leave" ("To stop a vehicle for any purpose other than loading or unloading passengers or merchandise"). Keep CAPS PARK only in the sign and location rules that rest on the legal meaning (LOC, SIGN, ACC, PAR). Where the handbook means "stopped" in the everyday sense, use lowercase "parked" or "stopped": DOOR-01 to DOOR-04, GEN-03, GEN-04, GEN-06, COND-01. Alternatively, scope GEN-03 and SEC-01 so they don't apply to a ROADSIDE STOP.
- **Triage: fixed as proposed.**
  - PARK is now "To stop a vehicle for any purpose other than loading or unloading passengers or merchandise; PARKED describes a vehicle in that state." The evidence stays `18.17-c`.
  - Lowercase everyday wording now appears in GEN-03 and GEN-04 (now GEN-02 and GEN-03: "the vehicle has been parked"), GEN-06 (now GEN-04), DOOR-01, DOOR-02, DOOR-03 and COND-01 ("park in a safe, secure place…"). LOC-12's note was changed the same way.
  - DOOR-04 now reads "WHEN a door of the stopped vehicle must be opened next to traffic…".
  - SEC-01 also got the scoping: "…, UNLESS the stop is a ROADSIDE STOP." Its note points to RS-07 and RS-08. GEN-03, with lowercase "parked", no longer reaches a roadside stop.

### M2. NO STANDING is in CAPS but not in the vocabulary (PARK-SIGN-03)
"WHEN in the area between NO STANDING signs, the DRIVER MUST NOT STAND." task.md requires a vocabulary entry for every CAPS term. The sibling rules write the sign name in lowercase: "no-stopping signs" (SIGN-02) and "no-parking signs" (SIGN-04).
- `18.16-c`: "Do not stand in the area between the signs…" ([sign](../../../handbooks/mto/images/3-1-10.jpg))
- Fix: "WHEN in the area between no-standing signs, the DRIVER MUST NOT STAND."
- **Triage: fixed as proposed.**

### M3. ACC-01 and ACC-03 disagree on where the permit must be displayed
- ACC-01 exception: "…UNLESS an ACCESSIBLE PARKING PERMIT … is displayed **in the windshield**."
- ACC-03 condition: "…AND the permit is displayed **on the dashboard or the turned-down sun visor**, the DRIVER MAY PARK, STAND or stop in designated disabled … areas."

A permit on the sun visor makes parking allowed under ACC-03 and forbidden under ACC-01. The handbook words it both ways:
- `11.26`: "Never park in a space designated for people with disabilities unless you display an Accessible Parking Permit in the windshield of your vehicle."
- `11.16`: "…a laminated card that may be displayed on the dashboard or turned-down sun visor…"

ACC-01's own note even says "The permit may be displayed on the dashboard or the turned-down sun visor", which goes against its statement.
- Fix: use one display condition in both rules ("is displayed in the vehicle"), and record both of the handbook's wordings in the notes.
- **Triage: fixed as proposed.**
  - ACC-01's exception now ends "…is displayed in the vehicle", and ACC-03's condition ends "…AND the permit is displayed in the vehicle".
  - Both notes now say that 11.26 gives the windshield and 11.16 gives the dashboard or turned-down sun visor.

### M4. A stated penalty with INSTRUCTION force (PARK-DOOR-01)
DOOR-01 has a penalty, "Three demerit points (improper opening of a vehicle door)", from `22.133` (under "Three points", `22.112`). The force table lists "a stated penalty" as REQUIREMENT, but the rule records INSTRUCTION.
- Fix: force `REQUIREMENT`; the modal stays MUST NOT.
- **Triage: fixed as proposed.**

### M5. An action inside the exception, and the parallel-parking signal exception is lost (PARK-RS-02, PARK-PAR-05)
- RS-02: "…MUST turn on the signal before slowing down, UNLESS vehicles are waiting to enter the road … between the vehicle and the stopping point, **in which case wait until past those entrances before signalling**." The grammar has `EXCEPTION := FACT {AND|OR FACT}`, but the UNLESS clause holds an instruction.
- RS-02's condition is "making a ROADSIDE STOP", but it also cites `29.236` (the parallel-park approach) and `29.268` (the three-point-turn approach, which is outside the topic). Its note says "The same rule applies before parallel parking and before a three-point turn", but the statement doesn't cover those cases.
- PAR-05 cites `29.236` but leaves its exception out of the statement, pointing to RS-02 in the note ("see PARK-RS-02"). RS-02 only covers roadside stops, so no rule states the exception for parallel parking.
  - `29.236`: "Turn on your signal before slowing down unless there are vehicles waiting to enter the road from side roads or driveways between you and your stopping point. Wait until you have passed these entrances so that drivers will not think you are turning before your parallel parking position."
- Fix:
  - RS-02's exception ends at "…between the vehicle and the stopping point." Add a companion rule: "WHEN making a ROADSIDE STOP AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling."
  - Drop `29.236` and `29.268` from RS-02.
  - Give PAR-05's signalling the same UNLESS, or add a parallel-parking twin of the RS-02 pair, citing `29.236`.
- **Triage: fixed. The RS-02 part is as proposed; PAR-05's signalling gets the same UNLESS (no twin rule).**
  - **RS-02**: the exception now ends "…between the vehicle and the stopping point." `29.236` and `29.268` were dropped, so its evidence is `11.44`, `11.46`, `29.173`. The note points to RS-11 and PAR-10.
  - New **PARK-RS-11**, "Roadside stop: signal after passing waiting vehicles": "WHEN making a ROADSIDE STOP AND vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point, the DRIVER MUST wait until past those entrances before signalling." INSTRUCTION, evidence `11.44`, `11.46`, `29.173`.
  - **PAR-05**: an UNLESS on PAR-05 as written would also have excused the mirror and blind-spot checks. So the signalling was moved into its own rule, and PAR-05 keeps the checks, with evidence `11.30`, `29.234`.
  - New **PARK-PAR-10**, "Signal before slowing to parallel park": "WHEN about to pull over for PARALLEL PARKING, the DRIVER MUST signal the intention to pull over and stop before slowing down, UNLESS vehicles are waiting to enter the road from side roads or driveways between the vehicle and the stopping point." Evidence `11.30`, `29.236`. The wait-until-past instruction is in its note.

### M6. Conflicting passages merged without being reconciled; the cited block contradicts the rule (PARK-SEC-01, PARK-RS-08)
SEC-01: "WHEN properly PARKED, … MUST set the parking brake and move the gear selector into park, or shift into **first or reverse** gear if the vehicle has a manual transmission." It cites `29.248`, which says something different for the same act of parking (the road-test "Park" step after parallel parking):
- `29.248`: "…If your vehicle has manual transmission, set the parking brake and shift into **neutral if not turning off the engine, or shift into low or reverse** if turning off the engine…"

The note sends the reader to RS-08, a roadside-stop rule, for this variant. But `29.248` is about parking in a space, not a roadside stop, and RS-08 also cites it. So the parking-space variant is in neither rule's scope, and SEC-01 cites a block that contradicts its action.
- Fix: SEC-01 cites `11.30`, `11.35`, `11.41`. Either give it the road-test variant as a condition split (engine off → first/low or reverse; engine on → neutral), or note the conflict and leave `29.248` out of its evidence. Drop `29.248` from RS-08 and RS-09.
- **Triage: fixed by noting the conflict.**
  - SEC-01's evidence is now `11.30`, `11.35`, `11.41`.
  - Its note now records that the road-test step 29.248 says neutral if the engine is not turned off, and low or reverse if it is, and that the rule follows 11.35 and 11.41.
  - `29.248` was also dropped from RS-08 and RS-09, as proposed: it belongs to parallel parking, not a roadside stop, and both rules keep `11.49` and `29.183`.

### M7. A "may have to" is made into a MUST (PARK-OUT-05)
"…MUST return to normal traffic speed by accelerating smoothly…, accelerating moderately in light traffic **and more quickly in heavier traffic**."
- `11.55` / `29.193` / `29.258`: "In light traffic, accelerate moderately. In heavier traffic, **you may have to** accelerate more quickly."

"You may have to" describes what may be needed. It is not a command, so the rule makes it stronger than the handbook does.
- Fix: end the action at "…accelerating moderately in light traffic". Put the heavier-traffic sentence in the note.
- **Triage: fixed as proposed.** The "more quickly" vague term was dropped, and "smoothly" was added (see Vague terms).

### M8. A statement of awareness is made into an ADVICE rule (PARK-GEN-02)
"WHEN choosing where to PARK, the DRIVER SHOULD be aware that not all parking by-laws are posted on signs." This names no behaviour that a driver or the driving model could carry out, so it is information, not a rule. task.md says to leave out text that states no rule. Even read as a rule, "Be aware" is a plain command, which the table maps to INSTRUCTION, not ADVICE.
- `11.1`: "…always watch for and obey signs that say you may not stop or limit stopping, standing or parking. Be aware that not all parking by-laws are posted on signs."
- Fix: delete GEN-02, and move the sentence into GEN-01's note.
- **Triage: fixed as proposed.** GEN-01's note now reads "The same block says not all parking by-laws are posted on signs." The GEN group was renumbered (see the top).

### M9. Fog and whiteout wording merged under one strength and condition (PARK-COND-02)
"WHEN the fog is too dense to continue OR visibility is decreasing rapidly in fog or blowing snow, the DRIVER MUST pull **completely** off the road into a safe parking area if possible, and wait for conditions to improve."
- "Completely" comes only from the fog block `14.27`: "If the fog is too dense to continue, pull completely off the road and **try to** position your vehicle in a safe parking area."
- For blowing snow, the handbook never says "completely", and its wording is softer:
  - `14.81`: "If visibility is decreasing rapidly, do not stop on the road. **Look for an opportunity** to pull off the road into a safe parking area and wait for conditions to improve."
  - `14.73`: "**Try to** get off the road when visibility is **near zero**. Pull into a safe parking area if possible."
- `14.73`'s condition ("near zero") is not in the rule's condition, yet the block is cited.
- The note claims "the stronger command wording from the fog passage and 14.81 is recorded". But 14.81 tells the driver only to *look for an opportunity* to pull off.
- Fix: split the rule in two.
  - Fog (`14.11`, `14.27`, `14.36`): "WHEN driving in fog AND visibility is decreasing rapidly or the fog is too dense to continue, the DRIVER MUST pull off the road into a safe parking area and wait for the fog to lift."
  - Blowing snow and whiteout (`14.73`, `14.81`): "MUST look for an opportunity to pull off the road into a safe parking area and wait for conditions to improve" when visibility is decreasing rapidly. Either add the near-zero case from `14.73` or leave `14.73` out.
- **Triage: fixed as proposed.**
  - **COND-02** is now the fog rule: "WHEN driving in fog AND visibility is decreasing rapidly or the fog is too dense to continue, the DRIVER MUST pull off the road into a safe parking area and wait for the fog to lift." Evidence `14.11`, `14.13`, `14.27`, `14.36`. The note records 14.27's "try to position" wording.
  - New **PARK-COND-05**, "Blowing snow or whiteout: get off the road": "WHEN driving in blowing snow or a whiteout AND visibility is decreasing rapidly or is near zero, the DRIVER MUST look for an opportunity to pull off the road into a safe parking area, and wait for conditions to improve." Evidence `14.63`, `14.73`, `14.81`. The near-zero case from 14.73 is now in the condition, and its "try to … if possible" wording is in the note.

### M10. Rules left out
None of these are in the file. Items 1–3 are clearly inside the topic. Items 4–8 are stopping rules of the same kind as LOC-13, LOC-14 and COND-04, which the file *did* include, so either they belong in or those rules belong out (see Scope below).
1. **Do not stop in a bike box.** This is the only "where stopping is not allowed" rule on the cycling page.
   - `6.44`: "…As a driver, you **must** stop for a traffic signal behind the bike box. Do not stop in the box."
   - **Triage: added** as **PARK-LOC-16**, "Do not stop in a bike box": "WHEN stopping for a traffic signal at an intersection that has a bike box, the DRIVER MUST stop behind the bike box and not stop in the box."
     - REQUIREMENT, citing `6.43` (Diagram 2-13, a car stopped behind the box) and `6.44`.
     - It is written positive phrase first, negated phrase last, as in overtaking a0 M3.
2. **Where to stop for an emergency vehicle.** These are REQUIREMENTs about stopping position.
   - `13.92`: "When bringing your vehicle to a stop, you are **required** to bring your vehicle as near as is practical to the right-hand curb or edge of the roadway. When on a one-way road or divided highway having more than two lanes of traffic, move to the closest curb or edge of the roadway. Your vehicle should be parallel to the roadway and clear of any intersections, including highway on/off ramps…"
   - `13.103`: "Don't drive on or block the shoulder on freeways…"; `13.114`: "Keep roadway shoulders, intersections and highway ramps clear for emergency-vehicle use."
   - Note: for overtaking, pulling over for emergency vehicles was ruled out of scope. Here the rule is about *where the vehicle may stop*, which the topic's situations name directly.
   - **Triage: added** as the new group **PULL**. A full reading of `13.92` showed one more sentence: "Do not move onto or stop on the shoulder of the roadway, as emergency vehicles may be travelling along it."
     - **PULL-01**: "WHEN an emergency vehicle is approaching with its flashing red or red and blue lights, or siren or bell sounding, AND the DRIVER is bringing the vehicle to a stop, the DRIVER MUST stop as near as is practical to the right-hand curb or edge of the roadway, UNLESS the road is a one-way road or a divided highway having more than two lanes of traffic." REQUIREMENT, `13.91`, `13.92`.
     - **PULL-02**: same condition on a one-way road or divided highway with more than two lanes; "MUST stop at the closest curb or edge of the roadway". INSTRUCTION, `13.91`, `13.92`.
     - **PULL-03**: "SHOULD stop parallel to the roadway and clear of any intersections, including highway on and off ramps". ADVICE, `13.92`.
     - **PULL-04**: "MUST NOT move onto, drive on or stop on the shoulder of the roadway". INSTRUCTION, `13.92`, `13.99` (list intro), `13.103`.
     - **PULL-05**: "WHEN approaching an emergency vehicle that is stopped with its lights flashing, the DRIVER MUST keep roadway shoulders, intersections and highway ramps clear for emergency-vehicle use." INSTRUCTION, `13.110` (list intro), `13.114`.
     - No penalty was recorded. The 13.117 fine and demerit points are for failing to stop at all, not for where the vehicle stops.
3. **Stay in the vehicle when stopped to watch an animal.** This is the next item after LOC-12, in the same list, and it is about leaving a parked vehicle.
   - `13.59`: "Stay in your vehicle; getting out increases your chance of being hit by another vehicle."
   - **Triage: rejected.** An autonomous driving model can't act on it.
4. **Stuck gas pedal or failed headlights: stop off the road with hazard lights.**
   - `15.5`: "…turn on your hazard lights, shift to neutral and stop as soon as you safely can, preferably off the road. Turn off the ignition and do not drive away."
   - `15.7`: "If the lights stay out, turn on your hazard lights and bring your vehicle to a safe stop off the road."
   - **Triage: added.**
     - **PARK-COND-06**, "Stuck gas pedal: stop, preferably off the road": "WHEN the gas pedal sticks AND lifting it with the foot has not worked, the DRIVER MUST turn on the HAZARD LIGHTS, shift to neutral, stop as soon as it is safe to do so, preferably off the road, turn off the ignition and not drive away." Citing `15.5`, with vague terms "as soon as it is safe to do so" and "preferably off the road".
     - **PARK-COND-07**, "Headlights out: stop off the road": "WHEN the headlights go out AND they stay out after the switch is checked, the DRIVER MUST turn on the HAZARD LIGHTS and bring the vehicle to a safe stop off the road." Citing `15.7`, with vague term "safe stop". The note records "dangerous and illegal to drive at night without lights".
5. **Pulled over by police: stop on the right or the shoulder.**
   - `5.21`: "When a police officer signals you to pull your vehicle over, you **must** pull over as far to the right as you safely can and come to a complete stop. Stay in your vehicle…"
   - `13.115`: "…bring it to a safe stop on the shoulder of the roadway, away from traffic…"
   - **Triage: added.**
     - **PULL-06**, "Police signal: pull over to the right and stop": "WHEN a police officer signals the DRIVER to pull over, the DRIVER MUST pull over as far to the right as it is safe to do so and come to a complete stop." REQUIREMENT, `5.21`, `22.96`, `22.99`.
       - Penalty: "Seven demerit points (failing to stop for police); not obeying risks a fine, licence suspension or prison."
       - 5.21 itself links the fine, suspension and prison term to this rule. The points come from the table entry 22.99, which names this exact offence, as was done for 22.129 and 22.130 in overtaking a0 C5. This is not the general "Failing to obey signs" entry that overtaking a0 C6 declined to use.
     - **PULL-07**, "Pulled over by police: stop on the shoulder": "WHEN the vehicle is being pulled over by a police officer, the DRIVER MUST stop on the shoulder of the roadway, away from traffic, UNLESS the officer directs the DRIVER to stop elsewhere." INSTRUCTION, `13.97`, `13.110`, `13.115`.
       - The stronger wording of 13.115 is recorded.
       - The note gives 13.97's softer "should … where possible" and its side-street option, and PULL-04's note points here.
     - "Stay in your vehicle" (5.21) was left out, as for item 3.
6. **Stranded in severe weather.**
   - `14.82`: "If you become stuck or stranded in severe weather, stay with your vehicle… Run your motor sparingly. Use your emergency flashers."
   - **Triage: rejected.**
7. **Stopping and parking snowmobiles.**
   - `30.98`: "If you must stop on the trail, always select a location where you will be visible and pull over to the right as far as possible. If you are riding in a group, you should park the snowmobiles in single file and leave the vehicles running so you are visible at night."
   - **Triage: added** as the new group **SNOW**.
     - **PARK-SNOW-01**, "Snowmobile stopped on a trail: visible and to the right": "WHEN a snowmobile must stop on a trail, the DRIVER of a snowmobile MUST select a location where the snowmobile will be visible and pull over to the right as far as possible." INSTRUCTION ("always"), citing `30.98`, with vague term "as far as possible".
     - **PARK-SNOW-02**, "Snowmobiles parked in a group: single file": "WHEN riding snowmobiles in a group AND parking them, the DRIVER of a snowmobile SHOULD park the snowmobiles in single file and leave them running." ADVICE ("should"), citing `30.98`. The note gives the reason, "so the riders are visible at night".
8. *(Low)* **Slowing for a roadside stop in a manual car.** The roadside-stop rules took the rest of `29.175` but not this.
   - `29.175`: "…you may downshift into a lower gear as you slow down. Do not coast with your foot on the clutch pedal."
   - **Triage: rejected.** Not relevant enough.

---

## Minor

### Vocabulary
- **V1. PEDESTRIAN CROSSOVER is defined but never used.** No rule mentions it. LOC-04 uses lowercase "a pedestrian crossing", following `11.5`. Either remove the entry or use the term in LOC-04.
  - **Triage: fixed; entry removed.** LOC-04 keeps the handbook's "pedestrian crossing" from 11.5, and no other rule needs the term.
- **V2. ACCESSIBLE PARKING PERMIT is defined with an entitlement built in**: "…that entitles the vehicle in which the named person is travelling to park, stand or stop in designated disabled areas." That clause is a rule, and ACC-03 states it again. The definition also says "issued to a person with a disability", but `11.23` describes a company permit "issued to companies and non-profit organizations".
  - Fix: define only the permit, for example "A laminated permit, displayed in a vehicle, showing that a person with a disability is travelling in it." Keep the evidence `11.16`.
  - **Triage: fixed as proposed.** This follows the overtaking ruling that a definition defines only the thing itself, not its usage (a0 V2, SOLID LINE).
- **V3. PARALLEL PARK (verb) is used, but only PARALLEL PARKING is in the vocabulary.** PAR-05 says "about to pull over to PARALLEL PARK", and PAR-06 says "getting into position to PARALLEL PARK". The PARK entry spells out its inflected form PARKED; PARALLEL PARKING does not.
  - Fix: reword ("about to pull over for PARALLEL PARKING"), or extend the definition.
  - **Triage: fixed by rewording.** PAR-05 and the new PAR-10 say "about to pull over for PARALLEL PARKING", and PAR-06 says "getting into position for PARALLEL PARKING". This matches the overtaking a1 approach of rewording rather than stretching a term.
- **V4. HAZARD LIGHTS is defined but not used everywhere.** COND-03 writes "turn on the emergency flashers". task.md says that when a handbook word is covered by a vocabulary term, the rule should use the term. OUT-03 already maps `11.53`'s "flashers" to HAZARD LIGHTS.
  - **Triage: fixed.** COND-03 now reads "MUST turn on the HAZARD LIGHTS and keep the low-beam headlights on". The new rules COND-06 and COND-07 use HAZARD LIGHTS too.

### Citations
- **C1. List items are cited without the line that introduces them.** task.md asks for "a list and the line that introduces it", and the earlier goldset ruling applies this to every rule that cites a list item.
  - `11.2` ("Here are some basic parking rules:") is missing for LOC-01 to LOC-11, which cite 11.3–11.9, and for DOOR-01 to DOOR-04, which cite 11.10.
  - `11.30` ("…Follow these steps:") is missing for PAR-08 (11.31–11.34), SEC-01 (11.35), and GEN-03 and DOOR-03 (11.36).
  - `11.44` ("…follow these directions:") is missing for RS-01 (11.45), RS-02 (11.46), RS-03 and RS-05 (11.47), and RS-06 (11.48). The ROADSIDE STOP vocabulary entry cites it, but the rules don't.
  - `11.51` ("When pulling out from a roadside stop, do the following:") is missing for OUT-02 to OUT-06 (11.52–11.56).
  - `13.54` ("If you see an animal:") is missing for LOC-12 (13.58).
  - `14.13` (the fog tips intro) is missing for LOC-15 (14.29, 14.36), COND-02 (14.27, 14.36) and COND-03 (14.27).
  - `14.63` (the whiteout tips intro) is missing for LOC-15 (14.75, 14.81) and COND-02 (14.73, 14.81).
  - `22.96` ("Here are the demerit points for driving offences.") is missing for DOOR-01 (22.133).
  - *(Lower confidence: these are `<p>` blocks under headings, not `<li>`.)* Each road-test task has a lead-in that ends in a colon, which the cited steps follow:
    - `29.169`: RS-01, RS-02, RS-03, RS-04, RS-05, RS-10
    - `29.179`: RS-06 to RS-09
    - `29.185`: OUT-02 to OUT-06
    - `29.232`: PAR-05, PAR-06
    - `29.242`: LOC-01, PAR-07 to PAR-09, SEC-01, RS-08, RS-09
    - `29.250`: OUT-01 to OUT-06
  - **Triage: fixed for the `<li>` lists, as the overtaking ruling requires (a0 C1; allow list: "The block that introduces a list stays cited with each list item"). The road-test lead-ins were not added.** Each intro is placed just before the first item from its list:
    - `11.2`: LOC-01 to LOC-11, DOOR-01 to DOOR-04.
    - `11.30`: PAR-08, SEC-01, GEN-03 (now GEN-02), DOOR-03.
    - `11.44`: RS-01, RS-02, RS-03, RS-05, RS-06; also the new RS-11.
    - `11.51`: OUT-02 to OUT-06.
    - `13.54`: LOC-12.
    - `14.13`: LOC-15, COND-02, COND-03.
    - `14.63`: LOC-15; also the new COND-05.
    - `22.96`: DOOR-01; also the new PULL-06.
    - The new PULL rules also cite `13.99` and `13.110`, the intros of the lists that hold 13.103, 13.114 and 13.115.
    - Road-test `<p>` lead-ins (`29.169`, `29.179`, …) were not added. The overtaking gold set cites road-test steps such as `29.104` without their lead-in (`29.102`), so these are left out for consistency.
- **C2. Evidence is taken from road-test tasks outside the rule's situation.**
  - RS-04 and RS-05 ("making a ROADSIDE STOP") cite `29.272`, which is the *three-point turn* approach (heading `29.261`): "Stop so you are parallel to the curb and not more than 30 centimetres away…".
  - RS-02's `29.236` and `29.268`, and the `29.248` citations, are covered under M5 and M6.
  - **Triage: fixed.** `29.272` was dropped from RS-04 and RS-05. RS-04's evidence is now `29.177`, and RS-05's is `11.44`, `11.47`, `29.177`.
- **C3. ACC-01 cites a penalty block but records no penalty.** It cites `11.24`: "Misuse of an Accessible Parking Permit will result in fines and revoked privileges". The `penalty` field is empty, and the note mentions the fines. Misusing a permit is not the same as parking without one. Either the block states this rule's penalty (fill in `penalty`) or it doesn't (drop `11.24`).
  - **Triage: fixed by dropping `11.24`**, together with the misuse sentence in the note. This follows the overtaking ruling that no penalty is inferred unless the handbook links it to the rule (a0 C6). Permit misuse is a different offence.
- **C4. COND-01's condition depends on a list that isn't cited.** The condition is "any warning sign of serious drowsiness". That phrase and the list come from `13.27`: "Here are eight important warning signs that your drowsiness is serious enough to place you at risk:". `13.36` itself says only "If you have one of these symptoms…". Cite `13.27`.
  - **Triage: fixed.** COND-01's evidence is now `13.27`, `13.36`. This is not the overtaking "mentioned only in a note" case (a0 C2), because the rule's condition rests on 13.27.

### Grammar and wording
- **G1. PAR-07 merges a MUST and a MUST NOT, which leaves the "or" ambiguous.** "MUST NOT start reversing before looking all around the vehicle, checking the mirrors and both blind spots, and before the way is clear or traffic has stopped to let the DRIVER PARK." This can be read as needing *both* a clear way *and* stopped traffic.
  - `29.244`: "Before backing up, look all around the vehicle and check your mirrors and both blind spots. Do not start reversing until the way is clear or traffic has stopped to let you park."
  - Fix: "…MUST NOT start reversing, UNLESS the DRIVER has looked all around the vehicle and checked the mirrors and both blind spots AND the way is clear or traffic has stopped to let the DRIVER PARK."
  - **Triage: fixed as proposed.** This uses the MUST NOT … UNLESS form accepted in overtaking a0 G2, and the lowercase "or" inside an AND chain from overtaking a0 G1.
- **G2. PAR-09 folds a separate prohibition into a MUST**, as "…without hitting the curb or touching another vehicle". In `29.246` this is its own sentence, and it covers the whole entry into the space, not only the final adjustment: "Do not hit the curb or touch another vehicle while entering your parking space."
  - **Triage: fixed by rewording instead of splitting**, following overtaking a0 M3 (positive phrase first, negated phrase last). PAR-09 now reads "WHEN entering a parallel-parking space, the DRIVER MUST move forward or backward once in the space to fit within the pavement markings or to leave room for the vehicles in front and behind to pull out, and not hit the curb or touch another vehicle."
- **G3. PAR-02 builds its UNLESS from the permission sentence and drops that sentence's condition.** "…UNLESS the road is a one-way road". `11.28` says "**Unless there are signs saying otherwise**, you can parallel park on both sides of a one-way road." This is the same pattern as the overtaking ruling that a "may" sentence is not grounds for an UNLESS. At least, the exception should keep "AND no signs say otherwise".
  - **Triage: fixed by keeping the UNLESS and adding its sign condition**: "…, UNLESS the road is a one-way road AND no signs say otherwise."
    - The overtaking ruling (the "may pass on the right" sentence is no UNLESS for SIDE-05) is not followed here. That permission was a general allowance next to an ADVICE rule. Here the one-way sentence is a true exception to a MUST, and without it PAR-02 and PAR-03 would contradict each other on one-way roads.
    - The note now says the exception, with its "unless there are signs saying otherwise", comes from PAR-03's sentence.
- **G4. RS-03 narrows `11.47` to roads with a curb.** RS-04 then uses the road-test wording for roads without one, which says something different.
  - `11.47`: "…stop parallel to the curb **or edge of the road**. You should not be more than about 30 centimetres away from it."
  - `29.177`: "If there is no curb, stop as far as possible off the travelled part of the road."
  - The note mentions the edge only in passing. The difference between the two wordings (30 cm from the edge, or as far off the road as possible) should be stated.
  - **Triage: fixed in the note.** RS-03 stays scoped to roads with a curb. Its note now states that where there is no curb, 11.47 says to stop parallel to the edge of the road within about 30 cm, while the road test says to stop as far as possible off the travelled part of the road (PARK-RS-04).
- **G5. SIGN-01 puts a sign description inside the condition**: "between permissive parking signs (a green circle around a P)". The description belongs in the note, where the sign's other details already are.
  - **Triage: fixed.** This follows the overtaking ruling that a sign may be named by its meaning, with its appearance in the note (allow list, S2-036).
    - The condition is now "in the area between permissive parking signs".
    - The note starts "The sign is a green circle around a P."
- **G6. SEC-01's condition has a non-fact**: "WHEN properly PARKED, **including on a hill**". This is left over from merging `11.41`. "WHEN the vehicle has been properly PARKED" is enough.
  - **Triage: fixed as proposed.** The condition is now "the vehicle has been properly PARKED", with the ROADSIDE STOP exception from M1.
- **G7. Wording dropped from the handbook.** PAR-08 drops "carefully" ("Slowly and carefully reverse…", `11.31`). OUT-06 drops "as soon as" ("Turn off your left-turn signal as soon as you are back on the road", `11.56`).
  - **Triage: fixed.** Unlike overtaking a0 G5 (a close paraphrase), these drop meaning.
    - PAR-08 now says "reverse slowly and carefully".
    - OUT-06 now reads "WHEN pulling out from a ROADSIDE STOP or leaving a parking space, the DRIVER MUST turn off the left-turn signal as soon as the vehicle is back on the road."

### Vague terms not listed
- PAR-08: "slowly" (`11.31`). No speed is given.
- OUT-05: "smoothly", and "heavier traffic" (only "light traffic" is listed). Neither has a rate or density.
- COND-02: "if possible". It doesn't say when pulling off is impossible.
- COND-03: "too dense to continue". It is listed in COND-02 but not here.
- COND-04: "as quickly as possible". No time is given.
- LOC-13: "has trouble". No symptoms are given; COND-04 lists the same idea as "first sign of vehicle trouble".
- RS-03: "about" in "not more than about 30 centimetres" is approximate. PAR-04 lists "about" for the same reason, so the two are inconsistent. RS-03 also has "steadily", with no rate given.
- **Triage: fixed, as in overtaking a0 ("Vague terms not listed"). A vague-term entry was added for each of these:**
  - PAR-08: "slowly", "no speed given"; and, after G7, "carefully", "no criteria given".
  - OUT-05: "smoothly", "no rate given". "Heavier traffic" left the statement under M7.
  - COND-02: "if possible" left the statement in the M9 rewrite, so no entry is needed.
  - COND-03: "too dense to continue", "no visibility threshold given".
  - COND-04: "as quickly as possible", "no time given".
  - LOC-13: "has trouble", "no symptoms given".
  - RS-03: "steadily", "no rate given"; "about", "approximate distance only".

### Scope (borderline inclusions)
Inconsistent with M10.4–8, where similar stopping rules were left out.
- **GEN-05** (`4.68`, "In low light, use your headlights, not parking lights") is a rule about lights while *driving*, not about parking. If it stays: `28.35` says "Some drivers **unlawfully** drive with parking lights only", which would make it a REQUIREMENT under the stronger-wording rule. Low confidence, because it is a test-question answer.
- **LOC-14** ("MUST NOT stop or reverse on the freeway" after a missed exit, `12.27`): the "reverse" half is outside the topic. Stopping in moving traffic is arguably also outside "parking, stopping and standing".
- **GEN-06** (`16.15`, anti-idling) and **COND-01** (`13.36`, drowsiness: "lock the doors, roll up the windows and take a nap") go beyond where and how to park. They need a scope decision, together with M1.
- **Triage:**
  - **GEN-05: removed (out of scope).** It is a rule about headlights while driving. Overtaking likewise kept general rules out of a topic rule set (allow list: "General lane-use advice", a0 M9.5).
  - **LOC-14: narrowed.** The action is now "MUST NOT stop on the freeway". The reverse half is outside the topic, and the note says the same sentence also forbids reversing. This follows the CA ruling on folding in only the parts that belong to the topic (CA a2 S2-048). The stopping half stays, consistent with the stopping rules added under M10.
  - **GEN-06 (now GEN-04) and COND-01: kept.** Both are about where and when to park or stop, of the same kind as the stopping rules accepted under M10. M1 already changed their wording to lowercase "parked"/"park".

### Notes
- **N1. LOC-13's cross-reference is wrong.** It says "…pull over to the nearest shoulder as quickly as possible; see PARK-COND-03." The freeway-trouble rule is **COND-04**; COND-03 is about lights in fog.
  - **Triage: fixed.** The note now says "see PARK-COND-04".
- **N2. SIGN-03 and SIGN-04 notes repeat the vocabulary definitions.** SIGN-03 has "Stopping while loading or unloading passengers is allowed", which is STAND. SIGN-04 has "Stopping to load or unload passengers or merchandise is allowed", which is PARK. Per the earlier goldset decision, vocabulary definitions should not be repeated in notes.
  - **Triage: fixed, as in overtaking a0 N1.**
    - SIGN-03's note is now "Regulatory sign used in pairs or groups."
    - SIGN-04's note is now "Regulatory sign used in pairs or groups: a red circle with a slash over a P."
- **N3. RS-01's vague-term explanation contradicts its own evidence.** "the way is clear": "the road test says a 150-metre gap in both directions is enough, but the handbook gives no required gap". The road test *is* in the handbook: `29.171`, which the rule cites, says "A 150-metre gap in both directions provides enough space to perform the move safely." Move the 150 m gap to the note, and explain the vague term as "150 m is given as enough, not as required".
  - **Triage: fixed as proposed.**
    - The vague-term explanation is now "no gap is required; 150 m is given only as enough".
    - The note is now "The road test (29.171) says a 150-metre gap in both directions provides enough space."

---

## Checked and found correct
- All cited ids exist. The figures show what the notes claim:
  - [18.12](../../../handbooks/mto/images/3-1-6.jpg) is a green circle around a P, "30 min / 9 AM–6 PM / MON–FRI", with arrows.
  - [18.15](../../../handbooks/mto/images/3-1-9.jpg) is a red slashed circle over a stop-sign octagon, with arrows.
  - [18.17](../../../handbooks/mto/images/3-1-11.jpg) is a red slashed circle over a P, with arrows.
  - [18.23](../../../handbooks/mto/images/3-1-17.jpg) is no parking, a wheelchair symbol, and "BY PERMIT ONLY".
  - [18.38](../../../handbooks/mto/images/3-1-31.jpg) is "NO STANDING", a wheelchair symbol, and "BY PERMIT ONLY", with arrows.
  - [Diagram 2-50](../../../handbooks/mto/images/2-40.jpg) shows a door opened into a cyclist's path under a prohibition sign.
  - [Diagram 2-52](../../../handbooks/mto/images/2-42.jpg) shows the parallel-parking sequence.
  - [Diagram 2-53](../../../handbooks/mto/images/2-43.jpg) panels A/B/C match HILL-01 to HILL-03: downhill toward the curb, uphill with a curb toward the road, uphill without a curb to the right.
- The distances in LOC-05 to LOC-10 (3 m, 100 m, 6 m, 9 m, 15 m, 15 m) match `11.6`–`11.8`, including "when it is open to the public" (LOC-07) and "nearest rail of a level railway crossing" (LOC-10).
- SIGN-02 to SIGN-04 are REQUIREMENTs resting on regulatory signs, and ACC-01's REQUIREMENT is supported by "must belong to you" in `11.26` and by the sign.
- DOOR-01's penalty (three demerit points, `22.133` under "Three points") matches the handbook (but see M4 on force).
- The stronger-wording note in RS-03 is correct: `11.47` uses "should not be more than about 30 cm" and `29.177` uses a plain command.
- LOC-03 ("Never park on … a hill") and the HILL rules (how to park on a hill) contradict each other, but this tension is in the handbook itself (`11.4` vs `11.37`–`11.42`). The rules are faithful to it.
