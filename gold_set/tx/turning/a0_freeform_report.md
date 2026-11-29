# Freeform error check: `gold_set/tx/turning/00_raw_rules.json`

Source: `corpus/tx` · Prompt: `prompts/formal-rules` (system.md, task.md, schema.json) · Topic: turning

Quotations from the handbook are given as `id`: "text", and some are trimmed with "…". Image links point to `handbooks/tx/images/`.

**What was checked**

- Every cited block id was resolved against the corpus HTML. They all exist, so there are no dangling citations.
- The structure was checked by script:
  - With the format script (`check_format.py --handbook tx`), checks 1–7 pass: schema, statement matches fields, ids and numbering, force and modal, evidence, vague terms, vocabulary.
  - Check 8 found 1 lowercase vocabulary term ("U-turn" in SIGN-03's "no-U-turn sign"). It is left to the format check a1 and not repeated below.
  - A separate script looked for conditions that mix AND and OR, brackets, and modal or condition words inside an action.
- Each rule was read against the text of its cited blocks, with the blocks around them. The turning section (`7.55`–`7.88`) and the signaling section (`7.1`–`7.14`) were read block by block.
- The cited diagrams and signs were viewed to confirm what the rules and notes say about them:
  - Diagrams: [7.71](../../../handbooks/tx/images/p046-01.png), [7.78](../../../handbooks/tx/images/p046-02.png), [7.81](../../../handbooks/tx/images/p046-03.png), [7.84](../../../handbooks/tx/images/p047-01.png), [7.14](../../../handbooks/tx/images/p044-01.png), [5.19](../../../handbooks/tx/images/p026-03.png), [6.191](../../../handbooks/tx/images/p039-03.png), [6.194](../../../handbooks/tx/images/p039-04.png), [6.212](../../../handbooks/tx/images/p040-05.png), [10.190](../../../handbooks/tx/images/p060-01.png), [10.191](../../../handbooks/tx/images/p060-02.png), and the uncited [5.24](../../../handbooks/tx/images/p026-04.png).
  - Signs: [6.25](../../../handbooks/tx/images/p031-07.png), [6.90-f1](../../../handbooks/tx/images/p034-09.png), [6.118-f1](../../../handbooks/tx/images/p036-01.png), [6.121-f1](../../../handbooks/tx/images/p036-04.png), [6.139-f1](../../../handbooks/tx/images/p037-05.png), [6.140-f1](../../../handbooks/tx/images/p037-06.png), [6.149-f1](../../../handbooks/tx/images/p037-14.png), [6.150-f1](../../../handbooks/tx/images/p037-15.png), [6.151-f1](../../../handbooks/tx/images/p037-16.png), and the uncited [6.145-f1](../../../handbooks/tx/images/p037-10.png) and [6.135-f1](../../../handbooks/tx/images/p037-01.png).
- The whole corpus was searched for "turn" and "U-turn" to find rules that were left out. It was also searched for turning situations described in other words: right-of-way at intersections, T-intersections, private roads, driveways and alleys, median crossovers, roundabouts, trucks' wide turns, cyclists and motorcycles, and the signal, sign and pavement-marking tables.
- Where the handbook uses "turn" for a bend in the road (`6.73`, `6.95`, `6.128`, `6.152`), it was treated as out of scope.
- This scope has no triage records of its own yet (`allow_list.md`, `error_set.md`); they are written at the end of round a.

**Result:** 61 rules and 10 vocabulary terms. The JSON fits the schema, and every statement matches its fields word for word. Ids, numbering and force/modal pairs are all valid. The errors found are listed below, grouped by severity.

**Triage:** every finding has been triaged, and its decision is recorded as a Triage line under it. Fixes were applied to `a0_freeform.json`, which started as an exact copy of `00_raw_rules.json`.

Severity: **Major** means the rule says something the handbook does not, misstates its strength, or breaks the grammar or vocabulary contract. **Minor** covers citation, wording, vague-term or ordering issues.

---

## Major

### M1. A MUST NOT action carries a second modal, "and must …" (TURN-PROC-05)
The grammar allows one MODAL per rule. A lowercase "must" inside a MUST NOT action adds a duty. As written, "MUST NOT (make the turn, and must continue straight ahead)" can be read as forbidding the very way out that the handbook orders.
- PROC-05: "the DRIVER MUST NOT make the turn, and must continue straight ahead instead."
  - `7.60`: "If you cannot get into the proper lane within one-half block before turning, do not turn, and continue straight ahead."
- Fix: use MUST, with the positive phrase first and the negated phrase last, so that the lowercase "not" covers only the last phrase: "…the DRIVER MUST continue straight ahead, and not make the turn."
- Triage: fixed as proposed.

### M2. DRIVER is defined as a turning driver, but four rules use it for drivers who are not turning (vocabulary; TURN-SIGN-05, TURN-SIGN-08, TURN-USER-03, TURN-USER-07)
The vocabulary defines DRIVER as "The person operating a motor vehicle who is making, or preparing to make, a turn." Several rules use DRIVER for someone who is not turning:
- SIGN-05: "the DRIVER MAY either turn left or go straight". A DRIVER who goes straight is not turning.
- SIGN-08: "the DRIVER MUST NOT use the SHARED LEFT-TURN LANE for passing or as a through-traffic lane". This DRIVER is passing or driving through.
- USER-07: "the DRIVER MUST NOT pass the truck on the right". This DRIVER is passing a truck that may turn.
- USER-03: the DRIVER waits for a MOTORCYCLE that may turn, and need not be turning.

With the definition as written, SIGN-08 and USER-07 bind no one they are meant for. task.md: "For every rule that they appear in, the same key term should have the same meaning as they are defined in the vocabulary section."
- Fix: "A person driving a motor vehicle.", with empty evidence. The glossary does not define driver. Each rule's condition already says when the DRIVER is turning.
- Triage: rejected, no change.

### M3. A permission covers the duty to yield: "MAY YIELD … and then proceed" (TURN-SIG-07)
The MAY covers the whole action, so yielding reads as optional:
- SIG-07: "the DRIVER MAY YIELD the RIGHT-OF-WAY to other vehicles and PEDESTRIANS and then proceed carefully in the direction of the arrow."
  - `6.21`: "A green arrow displayed at the same time as a red light means the driver can proceed carefully in the direction of the arrow after yielding the right-of-way to other vehicles and pedestrians."

The handbook makes yielding the condition of the permission.
- Fix: move the yielding into the condition. "WHEN a green arrow is displayed at the same time as a red light AND the DRIVER has given the RIGHT-OF-WAY to other vehicles and PEDESTRIANS, the DRIVER MAY proceed carefully in the direction of the arrow." The note says that proceeding before yielding is not permitted.
- Triage: fixed as proposed.

### M4. Yielding to oncoming traffic on a left turn: the weaker wording is recorded, the same duty is held at two strengths, and a penalty sits on an INSTRUCTION (TURN-LT-04, TURN-SIG-05, TURN-SIG-06)
LT-04 is INSTRUCTION, from `5.18` ("When turning left, always yield the right-of-way to any vehicle coming straight through from the other direction.") and `7.75` ("Yield the right-of-way to any vehicle approaching from the opposite direction."). The handbook states the same duty more strongly elsewhere:
- `6.24`: "You can turn left on a green light. However, **you must yield** the right-of-way to all traffic that is approaching from the opposite direction before turning."
- `6.16`: "A flashing yellow arrow allows a driver to turn left, but **the driver must yield** the right-of-way to oncoming traffic."

LT-04 also carries the penalty of Table 14, which the force table maps to REQUIREMENT ("a stated penalty"):
- `5.2`: "Table 14: Penalties for Failure to Yield Right-of-Way"
- `5.4`: "Driver commits any traffic offense of which failure to yield the right-of-way to another vehicle is an element and causes bodily injury to another. A fine of $500 to $2,000."
- `5.5`: "Driver causes serious bodily injury to another. A fine of $1,000 to $4,000."

SIG-05 (steady green, from 6.24) and SIG-06 (flashing yellow arrow, from 6.16) state the same duty as REQUIREMENT, without the penalty. So the set holds one duty at two strengths, and gives the penalty for it only once.
- Fix:
  - LT-04: force REQUIREMENT (modal stays MUST). Add `6.24` and `6.16` to the evidence. The note says the stronger "must yield" of 6.24 and 6.16 is recorded, and that 5.18 says "always yield".
  - The Table 14 penalty: apply it the same way to every rule whose duty is yielding to another vehicle (SIG-03, SIG-05, SIG-06, LT-04, and M7.1 if added), or remove it from LT-04. Table 14 is specific to failure to yield, so it is stated for these rules, not inferred from a general offence table. Its fines apply only when the failure to yield injures someone, and the penalty text should say so.
  - Keep SIG-05 and SIG-06, which name the signal, with notes pointing to LT-04. Wording: see V4.
- Triage: fixed as proposed. The penalty is applied to SIG-03, SIG-05, SIG-06, LT-04 and SIGN-12 (M7.1), with 5.4 and 5.5 added to their evidence. On all five its text names failure to yield to another vehicle, as 5.4 does, so LT-04's penalty text is reworded to match; SIG-03's note says Table 14 does not cover pedestrians. The notes of SIG-05 and SIG-06 point to LT-04.

### M5. A plain command is recorded as advice: "do not cut across the path of a bicycle" (TURN-USER-05)
USER-05 is ADVICE / SHOULD NOT, from `10.179`: "**Avoid** turning directly across the path of bicycle traffic." The diagram it cites gives the same rule as a command:
- `10.191-c`: "Wrong way · (**do not cut across** the path of a bicycle)"

task.md: "When two passages word the same rule differently, record the stronger wording and say so in `note`."
- Fix: force INSTRUCTION, modal MUST NOT. The note says that 10.179 says "avoid", and that the diagram's caption says "do not cut across", which is recorded as the stronger wording.
- Triage: fixed as proposed.

### M6. A plain command is recorded as advice, and part of the action is inferred from a crash description (TURN-USER-06)
USER-06: "WHEN turning left at an intersection, the DRIVER SHOULD look out for oncoming CYCLISTS and judge their speed before turning in front of them."
- `10.186`: "**Be on the lookout** for cyclists on the road, especially at intersections. The most common car-bicycle crashes caused by a motorist are:" This is a plain command, which the table maps to INSTRUCTION / MUST.
- `10.187`: "A motorist turns left in front of oncoming bicycle traffic. Oncoming bicycle traffic is often overlooked or its speed misjudged." This describes a crash. It gives the reason for the rule, and "judge their speed" is inferred from "speed misjudged".
- Fix: "WHEN turning left at an intersection, the DRIVER MUST look out for oncoming CYCLISTS." with force INSTRUCTION. The note gives the reason from 10.187: oncoming cyclists are often overlooked or their speed misjudged. *(Medium confidence: 10.186's command covers cyclists on the road in general, "especially at intersections", and the rule applies it to left turns through the crash list.)*
- Triage: fixed as proposed.

### M7. Rules left out
None of these are in the file:
1. **T-intersection: stop and yield to vehicles on the through street.** A driver on the street that ends must turn left or right (`6.90`). The right-of-way chapter states the duty there as a requirement:
   - `5.23`: "When approaching an intersection of a through street traveling from a street that ends at the intersection, you must stop and yield the right-of-way to vehicles on the through street."
   - The [diagram](../../../handbooks/tx/images/p026-04.png) `5.24` shows a car stopped at the end of the ending street, with traffic on the through street.
   - SIGN-10 covers the same place only through the warning sign, and only as "be prepared to YIELD the RIGHT-OF-WAY at the intersection if necessary".
   - Suggested: "WHEN approaching a T intersection on the street that ends there, the DRIVER MUST stop and YIELD the RIGHT-OF-WAY to vehicles on the through street." Force REQUIREMENT, citing `5.23`, `5.24`, with the Table 14 penalty if M4 applies it. Placed at the end of SIGN, next to SIGN-10, with notes linking the two. *(5.23 does not say "turn", but every driver it covers has to turn.)*
   - Triage: fixed as proposed. Added as **TURN-SIGN-12**; SIGN-10's note points to it.
2. **CROSSOVER sign: a driver may cross over to the other side of a divided highway.** This is a PERMISSION. Crossing over means turning left through the median, usually to reverse direction.
   - `6.145` ([sign](../../../handbooks/tx/images/p037-10.png), green, "CROSSOVER" with a left arrow): "This sign marks a place where you may cross over to the other side of the divided highway."
   - Suggested: "WHEN a CROSSOVER sign marks a place on a divided highway, the DRIVER MAY cross over to the other side of the divided highway there." Cite `6.145`, `6.145-f1`. *(Medium confidence: the handbook does not call the crossing a turn.)*
   - Triage: fixed as proposed. Added as **TURN-SIGN-13**, with the sign's name in quotes as "Crossover", as the other rules write sign names.
3. *(Borderline)* **Do not cut in front of a truck to reach an exit or a turn.** The heading names turns; the text names an exit and a construction zone.
   - `10.128` (heading): "Cutting Off a Vehicle to Reach Your Exit or Turn"
   - `10.129`: "Never cut in front of a truck. Cutting into the open space in front of a truck or bus removes the driver's cushion of safety. … Either slow down and exit or stay behind the truck."
   - If in scope: INSTRUCTION, "WHEN trying to reach an exit or a turn near a truck or bus, the DRIVER MUST stay behind the truck or bus or slow down, and not cut into the open space in front of it." Cite `10.129`.
   - Triage: rejected (out of scope). The rule is about cutting in front of a truck, and it is the same whatever the driver is heading for. Low confidence.
4. *(Borderline)* **Entering a road from a private road, alley or driveway.** Turning onto a road from a driveway is a turn "elsewhere", but the text covers entering or crossing in general and does not mention turning.
   - `5.21`: "When entering or crossing a road, street, or highway from a private road, alley, building, or driveway, you must stop prior to the sidewalk and yield the right-of-way to all approaching vehicles and pedestrians."
   - Triage: rejected (out of scope). The rule belongs to the all-rules scope.
5. *(Borderline)* **Roundabouts: direction of travel and entry lane.** IND-08 already takes the exit turn from these blocks.
   - `10.92`: "…enter the circle and follow the loop in a counter clockwise direction, and then make a right turn to exit the roundabout."
   - `10.96`: "When approaching a multi-lane roundabout, observe the advance lane movement sign for choosing the correct entry lane. Also, do not change lanes while driving in the circle."
   - Triage: rejected (out of scope). Circulating and choosing an entry lane are not turns, and 10.96 does not tie the entry lane to a turn.
6. *(Borderline)* **No sudden or sharp turns on a wet or gravel road** (warning signs). Here "turn" means steering, not a turn at an intersection.
   - `6.76`: "Slow down on wet road. Do not suddenly turn, speed up, or stop."
   - `6.86`: "The surface of the road is covered with loose gravel. … Do not apply brakes suddenly or make sharp turns."
   - Triage: rejected (out of scope).

---

## Minor

### Vocabulary
- **V1. SHARED LEFT-TURN LANE builds a rule into its definition.** The entry reads "The center lane of a street, marked with left-turn arrows in both directions, that is used only by vehicles from either direction making left turns."
  - "used only by vehicles … making left turns" is SIGN-08's rule (`6.149`).
  - "marked with left-turn arrows in both directions" describes the CENTER LANE ONLY [sign](../../../handbooks/tx/images/p037-14.png) `6.149-f1`. The pavement [diagram](../../../handbooks/tx/images/p039-04.png) `6.194` shows the lane between solid and broken yellow lines, with no arrows painted on it.
  - The glossary defines the term: `16.146`: "shared left-turn lane – the lane on a busy street helping drivers make safe mid-block left turns into business areas from a center lane"
  - Fix: "A center lane of a busy street from which drivers in either direction make mid-block left turns.", with evidence `["16.146"]`. 6.149 and 6.194 stay on SIGN-08 and SIGN-09.
  - Triage: fixed as proposed.
- **V2. CYCLIST cites a legal status.** `10.176` ("A bicycle is a vehicle. Any person riding a bicycle has all of the rights and responsibilities as a driver of a vehicle.") is a statement about bicycles, not a definition.
  - Fix: drop 10.176. Keep `16.14`, which defines the bicycle part of the entry.
  - Triage: fixed as proposed.
- **V3. U-TURN points to a sign in its definition**: "A turn reversing the direction of travel, as shown by the U-shaped arrow on the no-U-turn sign."
  - Fix: "A turn that reverses the direction of travel." The glossary defines turn (`16.164`: "turn – vehicle maneuver to change direction to the left or right") but not U-turn, so the evidence stays empty.
  - Triage: fixed as proposed.
- **V4. ONCOMING TRAFFIC is defined, but two rules that mean it say it in other words.**
  - SIG-06 uses the term.
  - SIG-05 says "all traffic approaching from the opposite direction".
  - LT-04 says "any vehicle coming straight through or approaching from the opposite direction". Without 5.18's "from the other direction", "coming straight through" can be read as including cross traffic.
  - Fix: use ONCOMING TRAFFIC in SIG-05 and LT-04. Its definition already includes vehicles coming straight through the intersection.
  - Triage: fixed as proposed.

### Citations
- **C1. Rules resting on a regulatory sign do not cite 6.115.**
  - SIGN-08's note says "regulatory signs must be obeyed (6.115)", but 6.115 is not in its evidence.
  - SIGN-01 is a REQUIREMENT with the note "Regulatory sign.". Its text, `6.118`, is a plain command ("do so only in the direction indicated by the arrow"), so the REQUIREMENT also rests on 6.115.
  - `6.115`: "Drivers must obey all regulatory signs in the same manner as traffic laws."
  - Fix: add 6.115 to SIGN-01 and SIGN-08.
  - Triage: fixed as proposed.
- **C2. Cited blocks that do not support the rule.**
  - PROC-06 (move into the lane closest to the turn) cites the [diagram](../../../handbooks/tx/images/p039-03.png) `6.191`. It shows three cars on a three-lane one-way road and no turn. It illustrates 6.190's first sentence ("you may drive in any lane"), not the turning rule.
  - *(Low confidence)* USER-01 cites `10.143` ("The most common crash between cars and motorcycles is at an intersection when the driver of a car is making a left turn in front of a motorcycle."). This is a statistic, which task.md leaves out of the rules. The note already gives it as background.
  - Triage: partly fixed. 6.191 is removed from PROC-06. 10.143 stays on USER-01: it is the reason for the left-turn emphasis that the note records (see G1).
- **C3. Supporting blocks not cited.**
  - LT-04: `6.24` and `6.16` (M4).
  - SIGN-10: `6.266` and `6.267` (P1).
  - Triage: fixed under M4 and P1.

### Grammar and wording
- **G1. Conditions or emphasis written inside the action.**
  - SIG-10: "the DRIVER MAY ONLY turn left when the green signal indicates the left turn." With the "when" clause inside the action, MAY ONLY can be misread as "may turn only left".
    - `6.150`: "A green signal will indicate when you may turn left."
    - Fix: "WHEN a 'Left Turn Signal' sign is posted at the intersection, the DRIVER MAY ONLY turn left on a green signal for the left turn." The note gives the reading: at such an intersection, left turns are allowed on the green left-turn signal and not otherwise, and other movements are not restricted.
  - USER-01: "…MUST take a second look for a MOTORCYCLE before turning, particularly when making a left turn." "particularly when …" sets an emphasis, not a condition.
    - Fix: drop it from the action. The note reads: The handbook adds "particularly when making left turns" (10.156).
  - Triage: fixed as proposed.
- **G2. A condition the handbook does not state (TURN-PROC-04)**: "WHEN preparing to turn AND traffic is moving fast". `7.60`: "The faster the traffic is moving, the sooner you should move into the proper lane." The handbook gives a sliding scale with no threshold, and "traffic is moving fast" adds an unlisted threshold.
  - Fix: "WHEN preparing to turn, the DRIVER SHOULD move into the proper lane sooner the faster the traffic is moving."
  - Triage: fixed as proposed.
- **G3. Brackets in conditions (TURN-SIGN-02, TURN-SIGN-03, TURN-SIGN-04, TURN-SIGN-05).** The grammar has no brackets. Here they describe the sign and do not group AND/OR, so the meaning is clear.
  - Fix: set the description off with commas, or move it to the note. For example, SIGN-02: "WHEN at an intersection where a no-left-turn sign, a left-turn arrow in a red circle with a red slash, is posted, …".
  - Triage: fixed, with commas.
- **G4. SIG-08 drops the handbook's "safely".** `6.140`: "Vehicles facing the signal with the green arrow may proceed **safely** into the intersection."
  - Fix: "…the DRIVER MAY proceed safely into the intersection and turn left.", with the vague term "safely" ("no criteria given").
  - Triage: fixed as proposed.

### Penalty and strength
- **P1. The T-intersection rule comes from a warning sign, and the handbook makes disobeying one a violation with a fine (TURN-SIGN-10).**
  - `6.90` is in the Warning Signs table: "You are approaching a 'T' intersection and must turn left or right. Be prepared to yield the right-of-way at the intersection if necessary."
  - SIGN-10 joins a "must" (REQUIREMENT) and a plain command (INSTRUCTION) under one MUST.
  - The handbook makes the whole instruction a requirement and gives the fine:
    - `6.266`: "It is a violation to disobey the instructions, signals, warnings, or markings of a warning sign, or to drive around a barricade."
    - `6.267`: "The offense is a misdemeanor punishable by a fine of $1 to $200. Fines double in a construction or maintenance work zone when workers are present anywhere in the construction zone."
  - Fix: keep REQUIREMENT. Add `6.266` and `6.267` to the evidence. Penalty: "A fine of $1 to $200, doubled in a work zone with workers present." The note gives the source and points to M7.1.
  - Triage: fixed as proposed.
- **P2. A permission takes in advice (TURN-USER-08).** "the CYCLIST MAY leave the right side of the road, change lanes and take the full lane, following the same path any other vehicle would take." The last phrase is `10.178`'s "The bicyclists **should** follow the same path any other vehicle would take traveling in the same direction". That is ADVICE, which the MAY makes optional.
  - Fix: drop "following the same path any other vehicle would take" from the action. Add it as an ADVICE rule at the end of USER: "WHEN changing lanes to make a left turn, the CYCLIST SHOULD follow the same path any other vehicle would take traveling in the same direction.", citing `10.178`.
  - Triage: fixed as proposed. Added as **TURN-USER-09**.

### Vague terms not listed
- USER-02: "carefully" ("look carefully in all directions"). SIG-07 lists the same word.
- SIG-08: "safely", once restored (G4).
- LT-01's entry for "center lane" says "not defined; the diagram shows the lane nearest the center line". The handbook also uses "the center lane" for the shared left-turn lane (`6.149`, `6.193`, `6.195`), which the explanation should say.
- Fix: add "carefully" ("no criteria given") to USER-02 and "safely" to SIG-08. LT-01's explanation becomes "can mean the lane next to the center line, as in the diagram, or a center left-turn lane".
- Triage: fixed as proposed.

### Scope
- **S1. COND-01's "turn" may mean a bend in the road.** It rests on the winter-driving table:
  - `10.83`: "Watch for danger spots ahead: There may be ice on bridges when the rest of the pavement is clear. Snow melts more slowly in shady areas. Take precautions when approaching turns."
  - `10.84`: "…Start slowing down before you come to a turn."

  Next to ice on bridges and shady areas, "turns" may mean bends, as in `6.73` ("Road ahead makes a sharp turn") and `6.152` ("around the turn ahead"). *(Low confidence: it can also be read as a turn the driver makes.)*
  - Fix: keep the rule, and say in the note that "turn" may mean a bend in the road. Or remove it as out of scope.
  - Triage: kept, with the note.

### Notes
- **N1. USER-02's note holds advice of its own.** "The same block also advises being careful in this situation." `10.158`: "Be careful when making left turns across lanes of approaching traffic." This is ADVICE for the same situation as USER-02, and it adds no behaviour beyond the rule's "look carefully".
  - Triage: ignored (too minor).

---

## Checked and found correct
- All cited ids exist. The figures cited for diagrams and signs show what the rules and notes claim:
  - [7.71](../../../handbooks/tx/images/p046-01.png): the "Incorrect right turn" path swings out and ends in a far lane of the cross street (RT-03).
  - [7.78](../../../handbooks/tx/images/p046-02.png): the car moves to the lane next to the center line, enters the intersection right of the center line, and may finish in either lane (LT-01, LT-03, LT-05).
  - [7.81](../../../handbooks/tx/images/p046-03.png) and [7.84](../../../handbooks/tx/images/p047-01.png): the left turns from a one-way onto a two-way street and from a two-way onto a one-way street, as the notes of LT-07 and LT-08 say.
  - [7.14](../../../handbooks/tx/images/p044-01.png): the left arm held out for a left turn and bent upward for a right turn (IND-04).
  - [5.19](../../../handbooks/tx/images/p026-03.png): a left-turning car and an oncoming car going straight (LT-04).
  - [6.121-f1](../../../handbooks/tx/images/p036-04.png): a left arrow marked ONLY, and a left-and-straight arrow (SIGN-04, SIGN-05).
  - [6.25](../../../handbooks/tx/images/p031-07.png): LEFT TURN YIELD ON GREEN with a green ball (SIG-05's note).
  - [10.190](../../../handbooks/tx/images/p060-01.png) and [10.191](../../../handbooks/tx/images/p060-02.png): the car merges right behind the bicycle; the car turns right across the bicycle's path.
- The seven turning steps (`7.58`–`7.64`) and the right-turn, left-turn and one-way procedures (`7.66`–`7.84`) are all covered, with the handbook's strengths: plain commands as INSTRUCTION, "should" (7.76, 7.80) as ADVICE, "may" (7.77) as PERMISSION.
- SIG-01 to SIG-04 match 6.4 and 6.18, including "unless prohibited by law" and "unless prohibited by another sign or signal".
- SIGN-02, SIGN-03, SIGN-04 and SIGN-06 are REQUIREMENTs on the handbook's own "prohibited" or "must". SIGN-07's REQUIREMENT rests on 6.211's "Crossing is prohibited", and its note gives the sign's softer "should not".
- IND-09's REQUIREMENT matches 14.11's "Bicyclists must signal a turn".
- RT-01 and LT-01 keep "when it is safe" in the action. It governs only the lane change, not the signal before it, so it is not raised.
- Rule order within groups is not raised: it does not change any rule's meaning.
