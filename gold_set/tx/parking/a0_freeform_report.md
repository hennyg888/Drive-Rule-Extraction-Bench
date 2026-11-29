# Freeform error check: `gold_set/tx/parking/00_raw_rules.json`

Source: `corpus/tx` · Prompt: `prompts/formal-rules` (system.md, task.md, schema.json) · Topic: parking

Quotations from the handbook are given as `id`: "text", and some are trimmed with "…". Image links point to `handbooks/tx/images/`.

**What was checked**

- Every cited block id was resolved against the corpus HTML. They all exist, so there are no dangling citations.
- The structure was checked by script:
  - With the format script (`check_format.py --handbook tx`), checks 1–6 pass: schema, statement matches fields, ids and numbering, force and modal, evidence, vague terms.
  - Check 7 found 2 capitalized phrases with no vocabulary entry ("EMERGENCY STOPPING" in NPSS-09, "PARALLEL" in PAR-02). They are raised as M1.
  - Check 8 found 11 lowercase vocabulary terms: "park" (HWY-01, PAR-05, ENF-01, BIKE-01), "stop" (NPSS-09, NPS-04's "stop sign", PAR-01, BIKE-01), "stand" (BIKE-01) and "drivers" (PAR-02, LEAVE-03). They are left to the format check a1 and not repeated as findings. A proposed ruling for them is given under "For a1" below, so that a1 can run straight after this triage.
  - A separate script looked for conditions that mix AND and OR, brackets, modal or condition words inside an action, and emphasis words in a condition.
- Each rule was read against the text of its cited blocks, with the blocks around them. The parking chapter (`8.1`–`8.61`) was read block by block. So were the other sections the rules draw on: emergency vehicles (`5.62`–`5.67`), railroad crossings (`5.44`–`5.50`), regulatory signs (`6.114`–`6.146`), signalling (`7.1`–`7.9`), headlights (`10.2`–`10.11`), vehicle breakdown (`10.50`–`10.54`), light rail (`10.167`–`10.172`), being stopped by law enforcement (`15.48`–`15.64`), carbon monoxide (`15.130`–`15.138`), and the glossary.
- The cited diagrams and signs were viewed to confirm what the rules and notes say about them:
  - Diagrams: [8.39](../../../handbooks/tx/images/p049-01.png), [8.50](../../../handbooks/tx/images/p050-01.png), [8.52](../../../handbooks/tx/images/p050-02.png), [8.54](../../../handbooks/tx/images/p050-03.png), [8.55](../../../handbooks/tx/images/p050-04.png), [8.56](../../../handbooks/tx/images/p050-05.png), [8.59](../../../handbooks/tx/images/p050-06.png).
  - Signs: [6.122-f1](../../../handbooks/tx/images/p036-05.png), [6.141-f1](../../../handbooks/tx/images/p037-07.png).
- The whole corpus was searched for "park", "stand", "idling", "unattended", "curb", "hydrant" and "disabled" to find rules that were left out. It was also searched for stopping situations described in other words: shoulders, pulling over or off the road, breakdowns and stalling, hazard and warning lights, bicycles, and getting in and out of cars.
- Stops that traffic control or yielding requires were treated as out of scope: signals, signs, stop lines, railroad crossings (`5.41`), school buses and emergency vehicles (`5.63`, `10.97`). 8.12 sets a temporary stop to obey signs or signals apart from parking and standing, and the topic's "stopping" is the parking chapter's sense, as in "Do Not Park, Stop, or Stand a Vehicle". Rules about the people in a stopped vehicle rather than the vehicle itself were also treated as out of scope, and so were crash duties (`12.19`). The borderline ones are listed under M5.
- This scope has no triage records of its own yet (`allow_list.md`, `error_set.md`); they are written at the end of round a.

**Result:** 56 rules and 9 vocabulary terms. The JSON fits the schema, and every statement matches its fields word for word. Ids, numbering and force/modal pairs are all valid. Two capitalized phrases have no vocabulary entry (M1). The errors found are listed below, grouped by severity.

**Triage:** every finding has been triaged, and its decision is recorded as a Triage line under it. Fixes were applied to `a0_freeform.json`, which started as an exact copy of `00_raw_rules.json`. Each decision is justified from the handbook and task.md. Where the same kind of finding came up in the finished Texas overtaking and turning gold sets, their rulings are followed.
- 24 findings were fixed: 4 major (M1 to M4), M5's 4 rules to add, and 16 minor. One part of VT3, NP-04, was fixed differently from the proposal. M5's 6 borderline candidates were rejected (out of scope).
- Rules added, each at the end of its group: PARK-NPSS-10 (light rail tracks, M4), PARK-PAR-08 (6 to 18 inches, M5.1), PARK-BIKE-02 (M5.2), PARK-BRK-03 and PARK-BRK-04 (M5.3, M5.4).
- Rule removed: GEN-01, merged into GEN-03 and GEN-04 (M3). GEN-02 to GEN-05 are now GEN-01 to GEN-04. No note names a GEN rule. Finding text uses the draft's rule ids.
- `a0_freeform.json` has 60 rules and 9 vocabulary terms. Checks 1 to 7 of `check_format.py --handbook tx` pass on it. Check 8's 6 remaining lowercase uses are left to a1 (see "For a1").

Severity: **Major** means the rule says something the handbook does not, misstates its strength, or breaks the grammar or vocabulary contract. **Minor** covers citation, wording, vague-term or ordering issues.

---

## Major

### M1. Two capitalized phrases have no vocabulary entry (PARK-NPSS-09, PARK-PAR-02)
task.md: "List in `vocabulary` every term written in CAPITALS in your rules". The format check (check 7) flags both phrases.
- NPSS-09: "WHEN an EMERGENCY STOPPING ONLY sign designates the shoulder of the road, …". The capitals are the sign's legend ([sign](../../../handbooks/tx/images/p037-07.png) `6.141-f1`), not a defined term.
- PAR-02: "WHEN approaching a spot to PARALLEL PARK in, the DRIVER MUST signal before passing the spot, to alert drivers behind." The vocabulary has PARALLEL PARKING, not PARALLEL PARK. The action also drops 8.45's "who may be":
  - `8.45`: "… To alert drivers who may be behind you be sure to signal before you pass the spot you want to parallel park in."
- Fix:
  - NPSS-09: write the sign's name in quotes, as the other Texas rules write sign names: "WHEN an "Emergency Stopping Only" sign designates the shoulder of the road, …".
  - PAR-02: "WHEN PARALLEL PARKING AND approaching the chosen space, the DRIVER MUST signal before passing the space, to alert any DRIVER who may be behind."
- Triage: fixed as proposed.

### M2. STAND is defined by itself, and PARK and STAND change 8.12's exclusion (vocabulary)
- STAND: "To allow a vehicle to stand, including standing idling, occupied or not, other than a temporary stop to obey signs, signals or traffic." A term defined by itself has no strict meaning. task.md: "These are non-trivial key terms that must have a strict definition for the rules to be formal."
- PARK and STAND both exclude "a temporary stop to obey signs, signals or traffic". The handbook's exclusion ends in "etc.", and "or traffic" stands in for it:
  - `8.12`: "Special Note: Temporarily stopping to obey signs, signals, etc. is not considered parking or standing."
- STAND also cites `8.14` ("Whether occupied or not, do not park or allow a vehicle to stand idling:"). That block is the lead-in to a list of rules, not a definition.
- The handbook does not say how parking differs from standing, so the two definitions may overlap. task.md: "Do not come up with unfounded definitions for terms from the handbook that have been intentionally left vague." The fix keeps the overlap and invents no difference.
- Fix:
  - PARK: "To leave a vehicle halted, occupied or not, other than temporarily stopping to obey signs, signals or the like.", evidence `["8.12"]`.
  - STAND: "To keep a vehicle halted, occupied or not, with or without the engine idling, other than temporarily stopping to obey signs, signals or the like.", evidence `["8.12"]`. The handbook's phrase is "allow a vehicle to stand idling" (8.3, 8.14, 8.25, 6.122). 8.42 also speaks of a car "standing on any grade".
  - STOP stays as it is.
- Triage: fixed as proposed. Medium confidence on the wording. What matters most is that STAND is no longer defined by itself.

### M3. The same steps for leaving the vehicle are given twice, at two strengths (PARK-GEN-01, PARK-GEN-03, PARK-GEN-04)
- GEN-01 is an INSTRUCTION: "WHEN leaving the vehicle, the DRIVER MUST turn the motor off, set the parking brake and remove the key."
  - `8.1`: "… When you leave your vehicle, turn the motor off, set the parking brake and remove the key. …"
- GEN-03 (the brake) and GEN-04 (the engine, ignition and key) are REQUIREMENTs that give the same steps for a vehicle left unattended:
  - `8.42`: "It is illegal for any driver to permit their car to stand idling unattended without turning off the engine, locking the ignition, removing the key from the ignition, and setting the brake; …"

So the set holds one duty at two strengths. task.md: "When two passages word the same rule differently, record the stronger wording and say so in `note`." GEN-01 also has no exception. 8.43 lifts the engine, ignition and key requirements for an engine started remotely, which is GEN-04's UNLESS. GEN-03 and GEN-04 are split along that exception, and GEN-01 merges them again.
- Fix: remove GEN-01, and cite `8.1` on GEN-03 and GEN-04, before 8.42.
  - Both notes say that 8.1 gives the same steps as a plain command when leaving the vehicle, and that the requirement of 8.42 is recorded.
  - GEN-03 leaves out 8.42's "idling", so its note also says that the brake duty is read as applying whether or not the engine is running.
  - GEN-02 to GEN-05 become GEN-01 to GEN-04.
- Triage: fixed as proposed.

### M4. The light rail table's "illegal" is applied to every railroad track (PARK-NPSS-07)
NPSS-07 is a REQUIREMENT: "WHEN on any railroad or light rail track, the DRIVER MUST NOT PARK, STOP or STAND the vehicle." Its note says "the strongest wording is recorded". Its three passages cover two situations:
- Railroad tracks:
  - `8.10`, under 8.3's "you should not": "On any railroad track"
  - `5.49` (railroad crossings): "Never stop on the tracks. …" This is a plain command, which the table maps to INSTRUCTION.
- Light rail tracks, which run along streets (`10.168`: "these trains move along the streets just like other vehicles"):
  - `10.171` (Table 24: Safety Rules for Light Rail): "… Do not drive, stop, or park your vehicle on the tracks. It's dangerous and illegal."

The stronger wording is recorded only when two passages state the same rule. The handbook calls this illegal only for light rail tracks, so that does not raise the rule for every railroad track.
- Fix: split the rule.
  - NPSS-07 covers railroad tracks only, with force INSTRUCTION: "WHEN on any railroad track, the DRIVER MUST NOT PARK, STOP or STAND the vehicle." Evidence `8.3`, `8.10`, `5.49`. The note says that 8.3 introduces the list with "should not", under the heading "Do Not Park, Stop, or Stand a Vehicle", and that 5.49 says "Never stop on the tracks", so the plain command is recorded. It also says there is no exception for a temporary stop to obey signs or signals (8.12), because 5.49 says never, and that PARK-NPSS-10 covers light rail tracks.
  - New NPSS-10, "Never on light rail tracks", REQUIREMENT / MUST NOT: "WHEN on a street with light rail tracks, the DRIVER MUST NOT drive, STOP or PARK the vehicle on the tracks." Evidence `10.171`. The note says it comes from the light rail safety table ("It's dangerous and illegal."), and that it keeps "drive" from the same sentence, as PARK-NP-03 keeps 5.66's "drive or park". It points to PARK-NPSS-07 for railroad tracks.
- Triage: fixed as proposed. Medium confidence: light rail tracks could be counted as railroad tracks, but the handbook treats them in separate sections. NPSS-07's title becomes "Not on railroad tracks".

### M5. Rules left out
None of these are in the file:
1. **Parallel parking: 6 to 18 inches from the curb.** The glossary states this as a requirement, and the set has it only inside the PARALLEL PARKING definition (V1).
   - `16.109`: "parallel parking – the vehicle lines up parallel or going the same direction as the curb. When parallel parking, the vehicle must be 6 to 18 inches from the curb"
   - `8.49`: "… You should be about six inches from the curb. Do not park more than 18 inches from the curb or edge of the road."
   - PAR-05 covers only the 18-inch limit on a roadway that allows two-way traffic (8.48). No rule has the 6-inch minimum, or the 18-inch limit on a one-way roadway.
   - Suggested: "WHEN PARALLEL PARKING, the DRIVER MUST PARK the vehicle 6 to 18 inches from the curb or edge of the road." REQUIREMENT, citing `8.49`, `16.109`.
     - Its note says that 16.109 has "must be 6 to 18 inches from the curb", that 8.49 gives the 18-inch limit as a plain command and advises about six inches (PARK-PAR-06), and that PARK-PAR-05 states 8.48's rule for the right-hand wheels on a two-way roadway.
     - PAR-05's note points to it.
   - Triage: fixed as proposed. Added as **PARK-PAR-08**.
2. **Bicycles: move off the street to stop or park.** BIKE-01 says when a bicycle may be left on a sidewalk, but no rule says it should be off the street.
   - `14.46` (Bicycle Safety Guidelines): "Move off the street to stop, park, or make repairs to your bicycle." This is a plain command: INSTRUCTION.
   - Suggested: "WHEN about to STOP or PARK the bicycle, or make repairs to it, the CYCLIST MUST move off the street." Cite `14.46`. Notes in BIKE-01 and the new rule link the two.
   - Triage: fixed as proposed. Added as **PARK-BIKE-02**. Making repairs is kept with stopping and parking because it is the same sentence at the same strength.
3. **Breakdown: warn traffic when the car cannot be moved off the road.** BRK-01's exception ("UNLESS the car cannot be moved off the road") leads to 10.51, which the set has only in BRK-01's note.
   - `10.51`: "If you can't get the car off the road, get everyone out of the car and off the road. Portable warning devices should be used to warn oncoming traffic."
   - Suggested: "WHEN the vehicle has broken down on a HIGHWAY AND the car cannot be moved off the road, the DRIVER SHOULD use portable warning devices to warn oncoming traffic." ADVICE, citing `10.51`.
   - 10.51's first sentence is about the people in the car, not the vehicle (see 6 below). BRK-01's note keeps it as context, and points to the new rule.
   - Triage: fixed as proposed. Added as **PARK-BRK-03**.
4. **Breakdown: mark the car with a white cloth or the raised hood.** This is the last item of the breakdown list. The set already takes the others: BRK-01, BRK-02, and 3 above.
   - `10.54`: "Tie a white cloth to your radio antenna, door handle, or some other place where it may be easily seen. If you do not have a white cloth, raise your hood."
   - Suggested: "WHEN the vehicle has broken down on a HIGHWAY, the DRIVER MUST tie a white cloth to the radio antenna, door handle or some other place where it may be easily seen, or raise the hood if there is no white cloth." INSTRUCTION, citing `10.54`, with the vague term "where it may be easily seen" ("no viewing distance given").
   - Triage: fixed as proposed. Added as **PARK-BRK-04**. Medium confidence: the cloth marks the stopped car as disabled, as BRK-02's lights do, but it is also a call for help.
5. *(Borderline)* **What to do during a traffic stop.** ENF-01 and ENF-02 take where to park and how to secure the vehicle (15.50–15.52). The rest of the list is about dealing with the officer, and 15.61 is about the duty to stop:
   - `15.53`: "If at night, turn on the interior dome light."
   - `15.54`: "Remain in the car, lower the driver's window if you feel safe to do so. Keep both hands clearly in sight on top of the steering wheel. …"
   - `15.57`: "If asked to exit the vehicle, check for passing vehicles to exit safely."
   - `15.59`: "At the conclusion of the traffic stop, give the appropriate signals and safely return to the proper lane of traffic when released by the law enforcement officer."
   - `15.61`: "State law requires a driver to immediately stop when approached by an authorized emergency vehicle … you may drive to a nearby well-lighted, populated place to stop. …"
   - Triage: rejected (out of scope).
     - These rules govern dealing with the officer and returning to traffic, not where or how the vehicle is stopped.
     - 15.61's duty to stop for an officer is a stop that traffic law requires, like 5.63. ENF-01 already names a nearby well-lighted place.
     - Low confidence for 15.53. The dome light is a light on the stopped vehicle, but it lights the car for the officer, not for traffic.
6. *(Borderline)* **Getting people away from a vehicle stuck on the road or the tracks.**
   - `10.51`: "If you can't get the car off the road, get everyone out of the car and off the road. …"
   - `5.49`: "… If your car stalls on the tracks and you cannot restart it, get out and try to push the car off the tracks. If you cannot push the car off the tracks, get help. …"
   - Triage: rejected (out of scope). These rules are about the people, not the vehicle. NPSS-07 takes only 5.49's "Never stop on the tracks". Low confidence.
7. *(Borderline)* **Pedestrians getting in and out of cars.**
   - `13.17` (Laws and Safety Tips for Pedestrians): "Get in and out of cars on the curb side of the road when possible."
   - Triage: rejected (out of scope). This is a pedestrian safety tip; it does not say where or how the vehicle is parked. GEN-02 covers the driver opening the door. Low confidence.
8. *(Borderline)* **Coasting**, which is in the parking chapter but is not about parking.
   - `8.61`: "It is illegal to coast on a downgrade with the gears or transmission in neutral."
   - Triage: rejected (out of scope). Coasting is driving. The rule belongs to the all-rules scope.
9. *(Borderline)* **Lending or counterfeiting a windshield card.**
   - `8.35`: "You may not lend your windshield identification card to someone else."
   - `8.37`: "You may not make, sell, possess, or display a counterfeit disabled parking windshield identification card, or alter a disabled parking windshield identification card."
   - Triage: rejected (out of scope). These rules govern the card, not where a vehicle is parked. The set already covers their effect on parking: DIS-01's exception needs a state-issued card, and DIS-03 allows the card's use only when transporting its holder.
10. *(Borderline)* **Pulling off the road for another reason.**
    - `10.49`: "… If you must use a cell phone, safely pull off the road or use a hands-free headset. …"
    - `12.19`: "… you must immediately stop your vehicle at the scene of the crash or as close as possible to the scene of the crash without obstructing traffic more than necessary. …"
    - Triage: rejected (out of scope). These are rules on phone use and crash duties, which belong to the all-rules scope.

---

## Minor

### Vocabulary
- **V1. PARALLEL PARKING builds a rule into its definition.** The entry reads "Parking with the vehicle lined up parallel to and going the same direction as the curb, 6 to 18 inches from the curb." The distance is 16.109's "must be 6 to 18 inches from the curb", which is a rule (M5.1).
  - Fix: "Parking with the vehicle lined up parallel to and going the same direction as the curb." The evidence stays `16.109`.
  - Triage: fixed as proposed.
- **V2. DISABLED PARKING SPACE adds words the handbook does not use.** The entry says the space is "reserved for vehicles carrying individuals with disabilities". The handbook reserves it for people:
  - `8.31`: "… a space reserved for individuals with disabilities …"
  - `6.122`: "… a parking space reserved for disabled individuals …"

  Whether a vehicle may use the space depends on its plate or card (DIS-01) and on transporting the card's holder (DIS-03), not on whom it carries.
  - Fix: "A parking space designated as disabled parking, reserved for individuals with disabilities."
  - Triage: fixed as proposed.

### Citations
- **C1. Section headings are cited, in 22 rules.** task.md names the blocks a rule can cite: text blocks, figures and captions. Headings are not among them, and no rule in the finished Texas gold sets cites one.
  - `8.2` (NPSS-01 to NPSS-06), `8.13` (NPS-01 to NPS-06), `8.21` (NP-01, NP-02), `8.24` (HWY-01), `8.30` (DIS-01), `8.44` (PAR-01), `8.53` (HILL-02 to HILL-04), `8.57` (LEAVE-01), `10.50` (BRK-01).
  - Fix: remove them. The NPSS notes keep the heading's wording, on which their strength rests (see "Checked and found correct").
  - `15.132` ("Don't:") on CO-01 to CO-03 stays. It is tagged as a heading, but it is the line that introduces the list (task.md: "a list and the line that introduces it").
  - Triage: fixed as proposed.
- **C2. DIS-01 cites a list item without its lead-in.** It cites 8.33 but not `8.32` ("Texas law specifically states:"), which DIS-03 and DIS-04 cite with their items.
  - Fix: add `8.32` before 8.33.
  - Triage: fixed as proposed.

### Grammar and wording
- **G1. The NPSS exception leaves out 8.12's "etc.", and extends 8.12 to stopping without saying so (PARK-NPSS-01 to PARK-NPSS-06, PARK-NPSS-08).** The exception reads "UNLESS the DRIVER is stopping temporarily to obey signs or signals".
  - `8.12`: "Special Note: Temporarily stopping to obey signs, signals, etc. is not considered parking or standing."
  - Without "etc.", a driver held in an intersection by traffic ahead, or stopped for a pedestrian, has no exception.
  - 8.12 says such a stop is not parking or standing, but it says nothing about stopping. The exception is read as covering STOP too: the note sits under the do-not-stop list, and without it, stopping for a red light within an intersection would break NPSS-03. The notes do not say this.
  - Fix: write the exception as "UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like", with the vague term "or the like" ("8.12 says 'etc.' and does not say what else counts"). Each note adds: "The exception is from 8.12, which says such a stop is not parking or standing; it is read as covering a stop as well."
  - Triage: fixed as proposed. Medium confidence on "or the like", which paraphrases "etc." because a statement cannot end in "etc.".
- **G2. GEN-04's exception leaves out "remotely".** It reads "UNLESS the engine was started with a remote starter or similar device that starts the engine without the key in the ignition". The handbook names a device that starts the engine remotely:
  - `8.43`: "… a remote starter or other similar device that remotely starts the engine without the key in the ignition. …"

  Without "remotely", a keyless push-button start also fits the exception.
  - Fix: "… a remote starter or other similar device that remotely starts the engine without the key in the ignition".
  - Triage: fixed as proposed.
- **G3. Emphasis written into an action or condition.**
  - LEAVE-01: "… check all mirrors to make sure nothing, especially pedestrians or children, is obstructing the vehicle's path." "especially …" sets an emphasis, not part of the duty.
    - Fix: drop "especially pedestrians or children". The note says that 8.58 names pedestrians and children in particular, and keeps the reason and the figure caption.
  - LEAVE-03: "WHEN leaving a parking space, including pulling away from a parking space parallel to the curb, …". "including …" is not a fact.
    - Fix: "WHEN leaving a parking space, …". The note already quotes 7.6.
  - Triage: fixed as proposed.
- **G4. ENF-01 leaves out 15.50's "move the vehicle safely to the right of the road".** The action keeps "slow down" from 15.50 and takes the rest from 15.51.
  - `15.50`: "Slow down and move the vehicle safely to the right of the road."
  - `15.51`: "Park your vehicle as far to the right of the main traffic lane as possible. If available, park on the right shoulder or, if unavailable, park on a nearby well-lighted side street or parking lot away from high volume traffic."
  - Fix: the action becomes "slow down, move the vehicle safely to the right of the road, and PARK as far to the right of the main traffic lane as possible, on the right shoulder if available, or otherwise on a nearby well-lighted side street or parking lot away from high volume traffic". Its vague terms are listed under VT3.
  - Triage: fixed as proposed.

### Penalty and strength
- **P1. DIS-01's penalty is stated for parking, but the rule also bans stopping and standing.**
  - `8.31`: "It is a violation for a person to park, stand, or stop a vehicle in a parking space designated as disabled parking. Illegally parking in a space reserved for individuals with disabilities is a misdemeanor punishable by a fine of $500 to $750 for the first offense. …"
  - The fine follows "Illegally parking". No fine is stated for stopping or standing, and 8.38 says only that "certain municipalities also prohibit stopping or standing".
  - Fix: penalty `""`. The note gives the fine: "8.31 fines illegal parking in the space: a misdemeanor, $500 to $750 for a first offense, rising to $1,250 for five or more offenses, with community service for further offenses." The alternative is to split DIS-01 into a PARK rule with the penalty and a STOP or STAND rule without it.
  - Triage: fixed as proposed, with the empty penalty, as the finished Texas gold sets do when part of a rule has no stated penalty. Medium confidence. The note also writes the sign's name in quotes, as "Reserved Parking", where the draft had RESERVED PARKING in capitals.
- **P2. BIKE-01 uses MAY ONLY, but the handbook does not say "only".** BIKE-01: "… the CYCLIST MAY ONLY stop, stand or park the bicycle on a sidewalk."
  - `8.29`: "A person may stop, stand, or park a bicycle on a sidewalk if the bicycle does not impede the normal and reasonable movement of pedestrian or other traffic on the sidewalk."
  - task.md: "MAY ONLY means 'allowed when the condition holds, and not otherwise'." The handbook gives a permission with a condition. On the verb, MAY ONLY can also be misread as "only on a sidewalk", which the note has to undo.
  - Fix: modal MAY: "WHEN the bicycle does not impede the normal and reasonable movement of pedestrian or other traffic on the sidewalk, the CYCLIST MAY STOP, STAND or PARK the bicycle on a sidewalk." The note keeps where 8.29 sits, drops the MAY ONLY reading, and points to PARK-BIKE-02 (M5.2).
  - Triage: fixed as proposed.

### Vague terms
- **VT1. Measures with their units are listed as vague.** PAR-01 lists "about two feet" and PAR-06 lists "about six inches". task.md: "Numbers the handbook gives (30 metres, 1 metre) are not vague; keep their units."
  - Fix: remove both entries.
  - Triage: fixed as proposed.
- **VT2. A fact about the place is listed as vague.** DIS-02 lists "a municipality that prohibits stopping or standing there" ("which municipalities is not stated"). Whether a city has such a rule is a fact about the place, not a judgement left to the driver.
  - Fix: remove the entry.
  - Triage: fixed as proposed. Low confidence.
- **VT3. Vague words not listed.**
  - NP-04: "near the scene of an emergency". 5.67 does not have this condition. It keeps the rule from holding everywhere, so it stays, with "no distance given".
  - DIS-04: "near an access or curb ramp", "no distance given".
  - PAR-01: "large enough for the car", "no size or margin given".
  - PAR-03: "will not interfere with oncoming traffic", "no gap or distance given". NP-04 already lists "interferes with".
  - ENF-01, with G4: "slow down" ("no speed given"), "safely" ("no criteria given"), "as far to the right of the main traffic lane as possible" ("no distance given"), "well-lighted" ("no lighting level given").
  - Fix: add these entries.
  - Triage: fixed as proposed for DIS-04, PAR-01, PAR-03 and ENF-01. NP-04 is fixed differently.
    - 5.67 gives no setting, and "near the scene of an emergency" would narrow a ban that holds wherever a parked vehicle interferes with an ambulance.
    - The condition becomes "about to PARK", and the scene moves into the action as 5.67 words it: "WHEN about to PARK, the DRIVER MUST NOT PARK in a location that interferes with the arrival or departure of an ambulance to or from the scene of an emergency."
    - No vague term is added. "interferes with" stays. The note says that 5.67 gives no setting.

### Notes
- **N1. Rules resting on a sign have notes that say only "Regulatory sign" (PARK-NPSS-08, PARK-NPSS-09, PARK-NPS-06, PARK-NP-02).** Each note should say what the handbook's text says, and why the rule is still a requirement.
  - NPSS-08 and NPS-06: their lists are introduced by "you should not" (8.3) and "do not" (8.14). NP-02 is the plain command "Do not park" (8.23).
  - NPSS-09: 6.141 says the shoulder "should only be used by vehicles required to stop …". The [sign](../../../handbooks/tx/images/p037-07.png) is black on white, which 6.39 and 6.40 give as the colors of regulation, and it is in Table 19 of regulatory and warning signs.
  - Fix, for NPSS-09: "6.141 says the shoulder 'should only be used' by such vehicles. The sign is a regulatory sign, black on white (the colors of regulation, 6.39, 6.40), and regulatory signs must be obeyed as traffic laws (6.115), so the rule is recorded as a requirement."
  - Fix, for NP-02 (the others alike): "8.23 is a plain command. A sign that prohibits parking is a regulatory sign, and regulatory signs must be obeyed as traffic laws (6.115), so the rule is recorded as a requirement."
  - Triage: fixed as proposed.
- **N2. Notes do not link related rules.**
  - HILL-01 ↔ HILL-02 to HILL-04. HILL-01 says to turn "the front wheels to the curb or side of the road" (8.42). HILL-02 says to turn "the back of the front wheels to the curb" when facing uphill. Read alone, the two pull different ways.
    - HILL-01's note says that 8.42 does not say which way the wheels point, and that the diagrams give it for each case (PARK-HILL-02 to PARK-HILL-04).
    - HILL-02 to HILL-04 point back to HILL-01, the requirement for a vehicle left unattended.
  - HWY-04 ↔ HWY-05. Both are about lights on a vehicle parked at night: 8.28 on the pavement outside a business or residential district, and 10.11 on any unlighted highway.
  - DIS-01 ↔ DIS-02. 8.31 makes stopping or standing in the space a violation, while 8.38 says that "certain municipalities also prohibit" it. The handbook does not say how the two fit together. DIS-01's note says so, but DIS-02's note is empty. DIS-01's note should also point to PARK-DIS-03 for when the card may be used.
  - Fix: notes in both rules of each pair.
  - Triage: fixed as proposed.
- **N3. PAR-01 and PAR-03 rest partly on figure 8.39, and their notes do not say what it shows.** The [figure](../../../handbooks/tx/images/p049-01.png) `8.39` is filed under Disabled Parking, and its alt text says so. But the image is a strip of the page:
  - Its upper part shows the striped areas (DIS-05).
  - Its lower part shows the first two parallel-parking steps: stopping beside the car parked ahead of the space, then backing in.

  PAR-01's "the car ahead" (8.45: "even with the front of the car") and PAR-03's "stopped beside the car ahead of the space" are read from this figure.
  - Fix: the notes of PAR-01 and PAR-03 say so.
  - Triage: fixed as proposed.

---

## For a1: lowercase vocabulary terms

Check 8 flags 11 lowercase uses (listed under "What was checked"). A proposed ruling, so that a1 can run straight after this triage:
- **PARK, STOP and STAND stay vocabulary terms**, written in CAPS wherever their defined meaning is meant. That covers HWY-01 ("possible to PARK off the road"), PAR-01 ("signal and STOP even with …"), PAR-05 ("MUST PARK with …") and NPSS-09 ("required to STOP because of …"). ENF-01 (G4) and BIKE-01 (P2) are already rewritten that way above.
  - The three verbs are this topic's key terms, and the rules depend on their definitions. 8.12 sets temporary stops apart from parking and standing. The NPS and NP lists ban parking and standing, but not stopping.
  - `--allow-lowercase park stop stand` would let a rule use the verbs without those definitions. The overtaking "pass" ruling does not carry over, because there the vocabulary term is the noun PASS.
- **Other forms of the verbs** (parked, parking, stopped, stopping, standing) stay lowercase, in their ordinary sense. Stage 1 accepts only a term and its plural in CAPS, so "PARKED" would fail check 7.
- **"drivers" becomes DRIVERS** in LEAVE-03. PAR-02 is rewritten under M1.
- **NPS-04's "stop sign" becomes "STOP sign".** The sign is named for the act that STOP defines, and the sign's name in quotes ("Stop") would still fail check 8.
- Triage: accepted as above. It is applied at a1, in `a1_format.json`.

---

## Checked and found correct
- All cited ids exist. The figures cited for diagrams and signs show what the rules and notes claim:
  - [8.54](../../../handbooks/tx/images/p050-03.png): the car faces up the page, with its wheels turned away from the curb on its right (HILL-02).
  - [8.55](../../../handbooks/tx/images/p050-04.png): the car faces down the page, with its wheels turned toward the curb on its right, which is the left of the image (HILL-03).
  - [8.56](../../../handbooks/tx/images/p050-05.png): the car faces up the page, with its wheels turned right, toward a rough road edge (HILL-04).
  - The uphill and downhill readings in the HILL notes fit the arrows, and `18.5` asks about "parking uphill without a curb".
  - [8.39](../../../handbooks/tx/images/p049-01.png): the striped areas beside and in front of disabled spaces (DIS-05), and the first two parallel-parking steps (N3).
  - [8.50](../../../handbooks/tx/images/p050-01.png) and [8.52](../../../handbooks/tx/images/p050-02.png): backing in toward the car behind, then pulling forward to straighten (PAR-04, PAR-07).
  - [8.59](../../../handbooks/tx/images/p050-06.png): a car backing out of a driveway, with children walking behind it (LEAVE-01, LEAVE-02).
  - [6.122-f1](../../../handbooks/tx/images/p036-05.png): a "Reserved Parking" sign with the wheelchair symbol (DIS-01).
- Strength:
  - NPSS-01 to NPSS-06 are INSTRUCTIONs, from the heading "Do Not Park, Stop, or Stand a Vehicle" above 8.3's "you should not". The note records the stronger wording.
  - NPS-01 to NPS-05 (8.14: "do not") and NP-01 (8.22: "Do not") are INSTRUCTIONs. NPSS-08, NPS-06 and NP-02 are REQUIREMENTs through 6.115.
  - DIS-01 to DIS-04 are REQUIREMENTs ("It is a violation", "You may not"). DIS-05 is an INSTRUCTION ("Do not park").
  - PAR-05 is a REQUIREMENT, from 8.48's "must". PAR-06 is ADVICE, from 8.49's "should".
  - ENF-01 and ENF-02 are ADVICE, from 15.49's "it is suggested".
- The NPS and NP rules have no exception for temporary stops, which PARK and STAND exclude by definition. NPSS-07 has none either (5.49: "Never stop on the tracks").
- NPS-05 joins 8.19's two places with OR. 8.19's "and" lists two places, and both are banned.
- GEN-03 and GEN-04 are split along 8.43's exception, which covers the engine, ignition and key but not the brake.
- HILL-01 holds 8.42's requirement for a vehicle left unattended on a grade. HILL-02 to HILL-04 stay INSTRUCTIONs, from the captions: 8.42 covers a wider situation, and it does not give the direction.
- BRK-01 and BRK-02 use HIGHWAY. The breakdown list is in the section "Highway Driving", which defines a highway as any publicly maintained way (10.13), and its advice is not specific to freeways.
- BIKE-01 does not cite 8.25. 8.29 is an item of 8.25's list, but 8.25's lead-in ("If you cannot park off the road:") does not introduce it, and the note says so.
- CO-01 to CO-03 cite 15.131, whose reason the notes give, and 15.132 ("Don't:"), the list's lead-in (C1).
- NP-03 keeps 5.66's "drive or park" in one rule: it is one sentence at one strength.
- DRIVER is defined as "The person operating a motor vehicle." It is not limited to the road, which suits the rules for garages and parking lots (CO-01, the DIS group). The finished Texas overtaking and turning gold sets define it as "A person driving a motor vehicle on the road.", and that wording would leave those rules out. Not raised.
- Rule order within groups is not raised: it does not change any rule's meaning.
