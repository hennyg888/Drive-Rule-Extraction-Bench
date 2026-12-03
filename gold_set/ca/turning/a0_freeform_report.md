# Freeform error check: `gold_set/ca/turning/00_raw_rules.json`

Source: `corpus/ca` · Prompt: `prompts/formal-rules` (system.md, task.md, schema.json) · Topic: turning ("turning (right turns, left turns and U-turns, at intersections and elsewhere)", `drbench/prompts.py`)

Quotations from the handbook are given as `id`: "text", and some are trimmed with "…". Image links point to `handbooks/ca/images/`.

**What was checked**

- The stage-1 script was run on the draft for an early view (`check_format.py 00_raw_rules.json --handbook ca`; the a1 check is the one that counts). It reports 12 errors:
  - check 4, force and modal (2): CTL-01 and BIKE-01 (M4);
  - check 7, capitalized words with no vocabulary entry (4): `DO`, `ENTER`, `WRONG WAY` in UT-13 and `STOP` in YLD-03 (G1);
  - check 8, lowercase vocabulary terms (6): "Yield" in SIGNL-10, "U-Turn" in UT-04 and UT-06, "driver(s)" in USER-05, USER-06 and BIKE-04 (G1, G2, V6).
  - Checks 1–3 and 5–6 pass, so every cited id exists.
- Each rule was read against the text of its cited blocks, and against the blocks around them (list intros, section headings, neighbouring sentences).
- The figures the rules rest on were viewed:
  - the sign chart [12.89](../../../handbooks/ca/images/Sign-Sample-1.png) (SIGNL-07, SIGNL-08, SIGNL-10, UT-06);
  - [10.9](../../../handbooks/ca/images/Double_Solid_Yellow_Lines.png) (UT-02), [10.62](../../../handbooks/ca/images/Center_Left_Turn_Lane.png) (CTL-05), [10.106](../../../handbooks/ca/images/Right_Turn_Road_Dedicated_Lane-1.png) (RT-11);
  - the turn examples [10.144](../../../handbooks/ca/images/Left_Turn_Two_Way_Street.png), [10.151](../../../handbooks/ca/images/Left_Turn_OneWay_Street.png), [10.153](../../../handbooks/ca/images/Right_Turn_OneWay_Street.png), [10.155](../../../handbooks/ca/images/T_Intersection-1.png);
  - the roundabout left turn [12.119](../../../handbooks/ca/images/roundabout-left.png) (RAB-02).
  - The alt text of 13.32, 13.90 and 13.92 is clear enough on its own.
- The whole corpus was searched for "turn", "U-turn", "corner", "swing wide", "one-way", "driveway", "alley", "entering traffic" and "right-of-way" to find rules that were left out.
- The triage records of CA overtaking and MTO turning (`allow_list.md`, `error_set.md`) were applied. Findings of a kind they reject are not raised. Findings that match a confirmed error type cite it as "CA overtaking …" or "MTO turning …".
- The draft was compared with the frozen CA overtaking gold set wherever they share a term or a rule (the plan's reuse and consistency check).
- Every rule was screened for whether a driving model can act on it. Rules a driving model cannot act on are listed under Scope (S1–S5) with a proposed removal.

**Result:** 93 rules in 12 groups (SIG 6, RT 12, LT 15, CTL 6, MARK 2, GEN 9, SIGNL 10, UT 13, YLD 4, USER 6, BIKE 7, RAB 3) and 21 vocabulary terms. The JSON fits the schema, and every statement matches its fields word for word. No penalties are recorded, and that is correct: the CA handbook states none for these rules (19.20 "Improper turns" is a cause of collisions, not a penalty). The errors found are listed below, grouped by severity: 9 major findings and 22 minor ones, plus a list of vague terms that are not listed.

**Triage:** every finding was triaged by the reviewer, and fixes were applied to `a0_freeform.json`, which started as an exact copy of `00_raw_rules.json`. Each decision is recorded under its finding as a **Triage** line. Every statement was rebuilt from its fields.
- Finding text uses the original rule ids. Where an id changed, the current id in `a0_freeform.json` is given as "(now …)".
- Removed: SIG-05, SIG-06, GEN-05, GEN-06, GEN-07 (S1, S2), BIKE-06 (S4), USER-03, USER-05, USER-06 (S5). Renumbered: old GEN-08 and GEN-09 are now GEN-05 and GEN-06; old USER-04 is now USER-03; old BIKE-07 is now BIKE-06. Notes that name a rule use the new ids.
- Added: YLD-05 (M9.3), at the end of its group.
- Vocabulary: HAND-OVER-HAND STEERING, HAND-TO-HAND STEERING and YIELD removed; LARGE VEHICLE added; CYCLIST renamed BICYCLIST.
- After all fixes there are 85 rules in 12 groups (SIG 4, RT 12, LT 15, CTL 6, MARK 2, GEN 6, SIGNL 10, UT 13, YLD 5, USER 3, BIKE 6, RAB 3) and 19 vocabulary terms. The stage-1 format check (`check_format.py a0_freeform.json --handbook ca`) passes with no errors, and every rule id named in a note exists.

Severity: **Major** means the rule says something the handbook does not, misstates its strength, contradicts another rule, or breaks the grammar or vocabulary contract. **Minor** covers scope, citation, wording, vague-term or note issues.

---

## Major

### M1. Lane rules with no exception, which contradict the rules for one-way streets, T intersections and multiple turn lanes (TURN-RT-01, TURN-RT-07, TURN-LT-01, TURN-LT-06; against RT-09, LT-11, LT-14, SIGNL-09)
The general lane rules come from the turn steps (10.88–10.97, 10.111–10.123). The "Examples of Turns" section (10.141–10.155) gives exceptions to them, but none of the general rules has an UNLESS:
- **RT-07**: "…MUST begin and end the turn in the lane closest to the right edge of the road…". RT-09 says "WHEN making a right turn from a one-way street onto a one-way street AND it is safe, the DRIVER MAY end the turn in any lane."
  - `10.152`: "Start the turn in the far-right lane. If safe, you may end the turn in any lane."
- **LT-06**: "…complete the turn in the left lane." LT-11 says that on a one-way street with three or more lanes in the DRIVER's direction, the DRIVER "MAY end the turn in any lane that is open".
  - `10.146`, `10.150`: "If there are three or more lanes in your direction of travel, you may end your turn in any lane that is open."
- **All four** clash with SIGNL-09 (`10.142`: "there may be signs or arrows that indicate you can turn from or end in more than one lane").
- **RT-01** ("drive close to the right edge") and **LT-01** ("drive close to the center divider or into the left turn lane") also clash with LT-14, where the car in the center lane turns either way (`10.154`, figure [10.155](../../../handbooks/ca/images/T_Intersection-1.png)).

This is MTO turning a0 M7: "a general rule with no exception, contradicting a specific rule".

RT-08 ("start the turn in the far-right lane", one-way to one-way) is the start half of RT-07 restated. It is needed only if RT-07 gets the one-way exception.

- Fix: give each general rule the handbook's exceptions. Where an UNLESS would also excuse another part of the action, put the alternative inside the action instead (MTO turning c0 M1):
  - **RT-01**: add "UNLESS signs or arrows indicate that the turn can be made from more than one lane OR the DRIVER is in the center lane at a T INTERSECTION from a one-way street."
  - **LT-01**: the same UNLESS.
  - **RT-07**: the action becomes "begin and end the turn in the lane closest to the right edge of the road, or in a lane that signs or arrows indicate, without turning wide into another lane". Add "UNLESS turning from a one-way street onto a one-way street". The note says that RT-08 and RT-09 cover that case.
  - **LT-06**: the action becomes "proceed into the INTERSECTION while turning and complete the turn in the left lane, or in any open lane when the street being entered is one-way with three or more lanes in the DRIVER's direction of travel, or in a lane that signs or arrows indicate".
  - Add `10.142` to each rule's evidence, and link the rules in the notes: RT-07 with RT-08 and RT-09; LT-06 with LT-09, LT-11 and LT-12; RT-01 and LT-01 with LT-14.
- Confidence: high for RT-07 and LT-06; medium for RT-01 and LT-01.
- **Triage: fixed as proposed.** RT-01 and LT-01 have the UNLESS; RT-07 and LT-06 have the alternatives inside the action, and RT-07 the one-way UNLESS. `10.142` (and `10.154` for RT-01 and LT-01) was added to the evidence, and the notes link RT-07 with RT-08 and RT-09, LT-06 with LT-09, LT-11 and LT-12, RT-01 and LT-01 with LT-14, and SIGNL-09 with all four. RT-08 stays, so ids stay stable. LT-06 was also widened under M9.1.

### M2. RT-05 and LT-04 require a stop before every turn, including on a green light (TURN-RT-05, TURN-LT-04)
- RT-05: "WHEN making a right turn at an INTERSECTION, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK…".
- LT-04: the same for a left turn.

Both come from a step in the handbook's turn lists (`10.95`, `10.117`: "Stop behind the limit line. … If there is no limit line, stop before you enter the crosswalk…"). Read as rules, they make a model stop before every turn at an intersection. That contradicts the signal rules:
- `12.31`: "A green traffic signal light means GO."
- `12.34`: "The green arrow allows you to make a protected turn." (SIGNL-06)
- UT-04 allows a U-turn on a green light.

LT-04's own note says the opposite of its statement: "signals such as a green arrow may allow proceeding without a stop".

The blocks themselves say *where* to stop. The handbook requires the stop itself at a red light (`12.6`: "A red traffic signal light means STOP"; `12.8`: "You stop at the stop or limit line…") and at a stop sign (`12.61`: "Make a full stop before entering the crosswalk or at the limit line. If there is no limit line or crosswalk, stop before entering the intersection."). MTO turning GEN-14 (gold) uses this condition: "…approaching an intersection with a red light or stop sign AND the DRIVER intends to turn…".

- Fix:
  - **RT-05**: "WHEN about to make a right turn at an INTERSECTION AND facing a red light, a red arrow or a stop sign, the DRIVER MUST stop behind the LIMIT LINE, or before entering the CROSSWALK if there is no LIMIT LINE, or before entering the INTERSECTION if there is no CROSSWALK, UNLESS turning from a DEDICATED RIGHT TURN LANE with no traffic light or sign requiring a stop."
  - **LT-04**: the same condition for a left turn, with no UNLESS.
  - Add `12.6`, `12.8`, `12.61` to the evidence.
  - Note: "10.95 (10.117) lists the stop as a step of every turn. A green light or green arrow lets the DRIVER turn without stopping (12.31, 12.34), so the duty is limited to the signals and signs that require a stop."
  - This also gives SIGNL-01 and SIGNL-03 the stop duty they need (M3).
- Alternative: keep the literal step and only fix LT-04's note. The contradiction with SIGNL-06 then stays.
- Confidence: medium. It is a reading of a list step, but the literal rule is wrong for a driving model.
- **Triage: fixed as proposed** (not the alternative). RT-05 and LT-04 now apply when "facing a red light, a red arrow or a stop sign". RT-05's evidence adds `12.6`, `12.8`, `12.11`, `12.61`; LT-04's adds `12.6`, `12.11`, `12.61` (`12.11` for the red arrow). Both notes explain the limit, and LT-04's contradicting note is gone.

### M3. Duties written into permissions (TURN-SIGNL-01, TURN-SIGNL-03, TURN-SIGNL-05)
Three MAY rules carry required steps inside the permitted action. Under MAY these read as optional parts of the permission, not as duties:
- **SIGNL-01**: "…MAY turn right **after making a complete stop** at the stop or LIMIT LINE, **yielding to PEDESTRIANS** and turning when it is safe, UNLESS…"
- **SIGNL-03**: "…MAY turn left **after stopping, yielding to vehicles, PEDESTRIANS and CYCLISTS who have a green light, looking both ways** and turning when it is safe…"
  - `10.125`: "Make sure there is no sign prohibiting the turn. Yield to other vehicles, pedestrians, or bicyclists who have a green light. Look both ways and turn when it is safe."
- **SIGNL-05**: "…MAY turn left **after yielding to oncoming traffic**, proceeding with caution."
  - `12.28`: "You can turn… Proceed to turn left after yielding to oncoming traffic and proceed with caution."

MTO turning settled this form at a2 S2-061 and b0 M1 (`error_set.md`, "A restriction lost when MAY ONLY became MAY"). The permission's preconditions go into the condition, and any duty that would otherwise be lost sits in a companion MUST rule (MTO gold RT-09 with RT-10, LT-15 with LT-16).

- Fix (no new rules):
  - **SIGNL-01**: "WHEN facing a solid red light AND the DRIVER has made a complete stop at the stop or LIMIT LINE AND has yielded to PEDESTRIANS AND it is safe, the DRIVER MAY turn right, UNLESS a sign prohibits turning right on a red light." The note says that the stop is required by RT-05 (as revised under M2), and pedestrians by YLD-01.
  - **SIGNL-03**: "WHEN facing a red light AND turning from a one-way street onto a one-way street AND the DRIVER has stopped AND has yielded to other vehicles, PEDESTRIANS and BICYCLISTS who have a green light AND it is safe, the DRIVER MAY turn left, UNLESS a sign prohibits the turn." The note keeps "inferred stop" and says the stop is required by LT-04 (M2). "Looking both ways" is part of "it is safe"; record 10.125's wording in the note.
  - **SIGNL-05**: "WHEN facing a flashing yellow arrow AND the DRIVER has yielded to oncoming traffic, the DRIVER MAY turn left with caution." The note says 12.28 words the yield as a command, and that the turn is not protected.
- Alternative for SIGNL-03: a companion INSTRUCTION rule, "WHEN turning left against a red light from a one-way street onto a one-way street, the DRIVER MUST yield to other vehicles, PEDESTRIANS and BICYCLISTS who have a green light" (MTO gold LT-16). It is the only one of the three duties that no other rule covers.
- Confidence: high.
- **Triage: fixed as proposed, without the companion rule.** SIGNL-01, SIGNL-03 and SIGNL-05 have the stop and yield steps in their conditions, with the proposed notes. SIGNL-01 and SIGNL-03 now list "it is safe" as the vague term.

### M4. MAY ONLY used for restrictions, with a force that does not allow it (TURN-CTL-01, TURN-BIKE-01, TURN-CTL-02)
Stage 1 check 4 fails on two of these rules. The force table allows only MUST and MUST NOT for INSTRUCTION and REQUIREMENT.
- **CTL-01** (INSTRUCTION / MAY ONLY): "…MAY ONLY use the lane to prepare for and make a left turn or a U-TURN, **not as a regular traffic lane or passing lane**." The note says so itself: "Strictly the force table allows MUST/MUST NOT for INSTRUCTION; read as 'MUST NOT use it for anything else'."
  - `10.56`: "Use the center left turn lane to prepare for and make a left turn or U-turn. It is not a regular traffic lane or passing lane."
- **BIKE-01** (REQUIREMENT / MAY ONLY): "WHEN preparing to turn, the DRIVER MAY ONLY drive in a BIKE LANE within 200 feet of the INTERSECTION or turn."
  - `10.72`: "It is illegal to drive in a bicycle lane unless you are: …" with `10.75`: "Turning (within 200 feet of an intersection)."
  - The handbook states a ban with exceptions. As written, the condition "preparing to turn" makes the rule say nothing about driving in a bike lane at other times.
- **CTL-02** (PERMISSION / MAY ONLY) passes the check, but it records a plain command as a permission:
  - "…MAY ONLY drive in the lane for at most 200 feet, **entering it within 200 feet of the turn**."
  - `10.114`: "**Enter** a two-way center left turn lane within 200 feet of the turn."
  - `10.56`: "You **may only** drive for 200 feet in the center left turn lane."
  - "Enter … within 200 feet" is INSTRUCTION. "May only drive for 200 feet" is a limit, not a permission.

- Fix:
  - **CTL-01**: INSTRUCTION / MUST NOT. "WHEN on a road with a CENTER LEFT TURN LANE, the DRIVER MUST NOT use the CENTER LEFT TURN LANE as a regular traffic lane or passing lane." The note records 10.56's "Use the center left turn lane to prepare for and make a left turn or U-turn". This agrees with CA overtaking PASS-LOC-06 ("MUST NOT use the CENTER LEFT TURN LANE to pass").
  - **BIKE-01**: REQUIREMENT / MUST NOT, written as the CA overtaking ruling for a ban with topic-related exceptions (CA overtaking a2 S2-048, USER-14): "WHEN driving on a road with a BIKE LANE, the DRIVER MUST NOT drive in the BIKE LANE, UNLESS preparing to turn AND within 200 feet of the INTERSECTION or turn." The note names the other exceptions in 10.73–10.74 (parking, entering or leaving the road), which are outside the topic, and records 13.119's "no more than 200 feet before starting a turn".
  - **CTL-02**: INSTRUCTION / MUST. "WHEN using a CENTER LEFT TURN LANE to turn, the DRIVER MUST enter the CENTER LEFT TURN LANE within 200 feet of the turn and not drive in it for more than 200 feet." The note records 10.56's "may only drive for 200 feet".
- Confidence: high.
- **Triage: fixed as proposed.** CTL-01 is INSTRUCTION / MUST NOT, BIKE-01 is REQUIREMENT / MUST NOT with the turning exception, and CTL-02 is INSTRUCTION / MUST. Stage 1 check 4 passes.

### M5. Strength raised: the "at least" of a "should" folded into a MUST (TURN-SIG-02)
SIG-02 is INSTRUCTION / MUST: "…MUST start signaling **at least** 100 feet before the turn."
- `9.33`–`9.34`: "You **should** signal: At least 100 feet before you turn." (ADVICE)
- `10.93`: "Start signaling **about** 100 feet before the turn." (right turns, a command)
- `10.115`: "Start signaling 100 feet before the turn." (left turns, a command)

The commands give "about 100 feet" or "100 feet". Only the advice says "at least". As written, the MUST forbids starting the signal at 90 feet before a right turn, which no command says. The note does mention all three passages, but it says "The stronger instruction is recorded", and that is not what the statement does. This is MTO turning a0 M5 ("an advice clause folded into a MUST").
- Fix: action "start signaling about 100 feet before the turn". Note: "10.93 says 'about 100 feet' (right turns) and 10.115 says '100 feet' (left turns), both as commands; 9.33–9.34 advise signaling at least 100 feet ('should')." Add `10.88` and `10.111` (C1).
- Confidence: medium.
- **Triage: fixed as proposed.** SIG-02 reads "start signaling about 100 feet before the turn", with the proposed note, and cites `10.88` and `10.111`.

### M6. Strength lowered: a right-of-way rule recorded as advice (TURN-YLD-04)
YLD-04 is ADVICE / SHOULD: "…SHOULD be careful and give the PEDESTRIAN the RIGHT-OF-WAY, especially when driving a hybrid or electric vehicle."
- `12.139`: "Pedestrians using guide dogs or white canes **have the right-of-way at all times**. … **Be careful** when you are turning or backing up."

"Be careful" is ADVICE. The right-of-way is stated as a fact of law, and the draft itself records the same kind of statement as REQUIREMENT in YLD-03: "Through traffic has the right-of-way (12.96, 10.154); 12.92 says others must wait for the person who has the right-of-way." Folding the right-of-way into the "be careful" advice lowers it to SHOULD. MTO turning a0 M6 (LT-09) took the action from the plain command and moved "be careful" to the note.
- Fix: REQUIREMENT / MUST. "WHEN turning AND a PEDESTRIAN using a guide dog or white cane is nearby, the DRIVER MUST give the PEDESTRIAN the RIGHT-OF-WAY." Add `12.92` to the evidence. The note records "Be careful when you are turning or backing up" and the hybrid and electric vehicle remark (G6). Drop the vague term "be careful".
- Confidence: medium.
- **Triage: fixed as proposed.** YLD-04 is REQUIREMENT / MUST, titled "Blind pedestrians: right-of-way when turning", with evidence `12.92`, `12.139` and the vague term "nearby" only.

### M7. A second, lowercase modal inside the action (TURN-SIGNL-02)
"WHEN facing a red arrow, the DRIVER MUST NOT turn, **and must remain stopped** until a green light or green arrow appears."

The grammar has one MODAL. The lowercase "must" adds a second duty outside it. This is CA overtaking a0 M3 (`error_set.md`, "A second, lowercase modal inside the action").
- `12.11`: "A red arrow means STOP. Do not turn at a red arrow. Remain stopped until a green traffic signal light or green arrow appears."
- Fix: "WHEN facing a red arrow, the DRIVER MUST NOT turn until a green light or green arrow appears." One modal, with the same meaning. See also N1 for the force note.
- Confidence: high.
- **Triage: fixed as proposed**, with the N1 note.

### M8. AND and OR mixed with no grouping (TURN-SIGNL-04, TURN-BIKE-07)
- **SIGNL-04**: "WHEN facing a yellow arrow AND the DRIVER cannot stop safely OR is already in the INTERSECTION, …MUST cautiously complete the turn…". It can be read as (A AND B) OR C, which makes any driver already in an intersection complete a turn. Only the first reading is in `12.20` ("If you cannot stop safely or you are already in the intersection, cautiously complete your turn").
- **BIKE-07**: "WHEN traveling slower than the flow of traffic AND preparing to make a left turn OR approaching a right turn, the CYCLIST MAY ride away from the right curb…". It has the same ambiguity.
  - BIKE-07 also turns the exceptions of a requirement into a separate PERMISSION. CA overtaking fixed the same block this way (`error_set.md`, "An exception to a requirement recast as a separate PERMISSION", a2 S2-048). The gold PASS-USER-14 is "WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS passing…", with the other exceptions in its note.

CA overtaking a0 M2 ruled that alternatives inside an AND chain are joined by a lowercase "or" in one fact.
- Fix:
  - **SIGNL-04**: "WHEN facing a yellow arrow AND the DRIVER cannot stop safely or is already in the INTERSECTION, …".
  - **BIKE-07**: adopt the gold form with this topic's exceptions. REQUIREMENT / MUST: "WHEN travelling slower than the flow of traffic, the BICYCLIST MUST ride as close as possible to the right curb or edge of the road, UNLESS preparing to make a left turn OR approaching a right turn." Evidence `13.101`, `13.103`, `13.106`. The note names the other exceptions in 13.102–13.107, which are outside the topic.
- Confidence: high.
- **Triage: fixed as proposed.** BIKE-07 (now BIKE-06) is titled "Slower bicyclists keep right, except to turn".

### M9. Rules left out
None of these are in the file. Items 1–2 are clearly inside the topic. Item 3 depends on a scope call. Items 4–5 are low priority.
1. **Turning the wheel too soon on a left turn.** LT-07 cites `10.120` but uses only `10.121` (keep the wheels straight while waiting). 10.120 is a separate step, about cutting into the oncoming lane during the turn:
   - `10.120`: "Do not turn the steering wheel too soon and enter the lane of oncoming vehicles."
   - **Triage: fixed as proposed.** LT-06 is widened (with its M1 wording); `10.120` moved from LT-07 to LT-06, and "too soon" is listed as a vague term.
2. **The lane for a left turn at a multi-lane roundabout.** `12.111` says "choose your entry or exit lane based on your destination. This is shown in the image below." For a left turn, the lane is shown only in [12.119](../../../handbooks/ca/images/roundabout-left.png), where the blue car enters in the left lane and circles on the inner lane. RAB-02's note describes this, but its statement leaves the lane out, while RAB-01 states the lane for a right turn.
   - **Triage: fixed as proposed.** RAB-02 reads "…MUST enter in the left lane and continue driving counter-clockwise…", and its note says the lane rests on the image.
3. **Entering a road from a driveway or alley** (a turn "elsewhere"). MTO turning added this by reviewer decision (a0 M8.3, from 7.22).
   - `12.100`: "Entering traffic: When entering traffic, you **must** proceed with caution and yield to the traffic already occupying the lanes." This is an item of 12.94's list of right-of-way rules at intersections.
   - `13.164`: "You may drive on or cross a sidewalk to enter or exit a driveway or alley."
   - **Triage: added as proposed**, as **YLD-05**, "Entering a road from a driveway or alley" (REQUIREMENT, evidence `12.94`, `12.100`, `13.164`, vague term "with caution").
4. *(Low)* **The left-turn / U-turn lane-use sign** in the sign chart [12.89](../../../handbooks/ca/images/Sign-Sample-1.png) (bottom left: a left arrow with a U-turn arrow). SIGNL-08 covers only the "ONLY" sign.
   - **Triage: fixed by a note only.** SIGNL-08's note mentions the left-turn / U-turn lane-use sign.
5. *(Low)* **The gap needed to enter traffic from a stop** (`10.178`–`10.180`: half a block, about 150 feet, on city streets). This is a general merging rule.
   - **Triage: ignored.**

Left out on purpose (outside the topic, by earlier scope rulings):
- entering and circulating in a roundabout (12.104–12.106, 12.110; MTO turning a0 M8.4);
- going straight at a roundabout (12.113);
- the blocked-intersection rule (12.100.2; MTO turning a0 M8.8);
- passing a vehicle that is turning left (10.200–10.204), which is in the CA overtaking gold set (see S5).

---

## Minor

### Scope: rules a driving model cannot act on
- **S1. Human body techniques: steering hand positions and hand-and-arm signals.** A driving model cannot carry them out. MTO turning ruled out steering technique (a0 S1, old GEN-08 to GEN-11) and hand and arm signals (c0 X1, old GEN-03).
  - **SIG-05**: "…MUST signal with hand-and-arm positions: the left arm extended straight out…" (`9.29`–`9.31`).
  - **GEN-05**: "WHEN turning at low speeds, the DRIVER MUST use HAND-OVER-HAND STEERING." (`9.16`–`9.20`)
  - **GEN-06**: "…MUST keep the hands at 9 and 3 o'clock or 8 and 4 o'clock without crossing them over the middle of the steering wheel." (`9.11`–`9.14`)
  - **GEN-07**: "…MUST place the steering hand at the 12 o'clock position on the steering wheel." (`9.22`, `9.23`)
  - The vocabulary terms HAND-OVER-HAND STEERING and HAND-TO-HAND STEERING are used only by GEN-05 and GEN-06.
  - **Triage: fixed as proposed.** SIG-05, GEN-05, GEN-06 and GEN-07 were removed, with both steering vocabulary terms. GEN-08 and GEN-09 are now GEN-05 and GEN-06.
- **S2. Cyclists' hand signals.** These are another human's arm signals. MTO turning left out recognising cyclists' hand signals (a0 M8.9), and the reviewer has asked for human hand signals to be removed.
  - **SIG-06**: "WHEN planning to turn, the CYCLIST MAY signal the turn with an arm held straight out…" (`9.32`).
  - **BIKE-04**: "…MUST make the turn in the same way drivers do, **using hand signals** and turn lanes." The rest of the rule (cyclists use the turn lanes) tells the model where a turning cyclist will be. MTO turning kept a CYCLIST-actor rule for this reason (a0 S3, LT-18).
  - **Triage: fixed as proposed.** SIG-06 was removed. BIKE-04 reads "…in the same way DRIVERS do, using turn lanes", and its note records 13.87's hand signals.
- **S3. GEN-03 prescribes head movement**: "…check the BLIND SPOTS by looking over the right and left shoulders, **turning only the head**." `15.25` says "Only turn your head when you look. Do not turn your whole body or steering wheel." The blind-spot check is kept, because a driving model can do the equivalent (MTO turning c0 screen). How the head and body move is a human body technique.
  - **Triage: fixed as proposed; the rule is kept.** GEN-03's action ends at "…looking over the right and left shoulders", and the note records 15.25's head-only instruction.
- **S4. BIKE-06 is a cyclist's own shoulder check**: "WHEN about to turn, the CYCLIST MUST look over the shoulder to make sure the lane is clear." (`13.81`) Unlike BIKE-04, BIKE-05 and BIKE-07, it says nothing about where a cyclist will be or what the cyclist may do, so the driving model can neither act on it nor use it to predict the cyclist.
  - **Triage: fixed; BIKE-06 removed.** Old BIKE-07 is now BIKE-06.
- **S5. Overtaking rules, already in the CA overtaking gold set.** MTO turning left out passing a left-turning vehicle as an overtaking rule (a0, "left out on purpose", 10.38).
  - **USER-03**: look at a large vehicle's turn signals before passing it. This is PASS-USER-01 (`13.10`).
  - **USER-05**: do not pass a driver signaling a left turn on the left. This is PASS-SIDE-02 (`10.202`).
  - **USER-06**: pass a left-turning driver on the right when safe. This is case 2 of PASS-SIDE-01 (`10.200`, `10.202`).
  - If they are kept instead, they should adopt the gold wording, and USER-05 and USER-06 need DRIVER for "the driver ahead" (stage 1 check 8).
  - **Triage: fixed as proposed; USER-03, USER-05 and USER-06 removed.** Old USER-04 is now USER-03.
- **S6. Borderline rules a driving model can act on.**
  - LT-07 (keep the wheels straight while waiting) and LT-08 ("allow the steering wheel to straighten in the new lane") are about wheel position, which MTO turning kept (c0 screen).
  - GEN-04 ("…by turning the head") is a check behind, which MTO kept as a mirror and shoulder check.
  - UT-13 (back out or turn around when going the wrong way) is a turning-around manoeuvre.
  - GEN-08 and GEN-09 are turns and changes of direction on slippery or wet roads.
  - BIKE-04, BIKE-05 and BIKE-07 have a cyclist as actor (MTO turning a0 S3).
  - No rule in the draft depends on a driver-only state such as blood alcohol or drowsiness.
  - **Triage: kept all, as proposed.**

### Vocabulary
- **V1. CYCLIST is "A person riding a bicycle on the road."** The CA handbook and the CA overtaking gold set use BICYCLIST, "A person riding a bicycle." (CA overtaking a0 V4), with empty evidence. "On the road" is also narrower than some uses. CTL-06 has cyclists in a center lane, which fits, but BIKE-02 and BIKE-03 have cyclists in a bike lane, which a separated bikeway (10.81) may not be.
  - **Triage: fixed as proposed.** BICYCLIST, "A person riding a bicycle.", with empty evidence, in every statement and note. "motorcyclist(s)" stays lowercase.
- **V2. Shared terms worded differently from the CA overtaking gold set.** Shared terms follow the gold set of the same handbook (MTO turning allow list, "Shared terms follow the overtaking and parking gold sets"; MTO a0 M1).
  - CENTER LEFT TURN LANE adds its use ("…used to prepare for and make left turns or U-turns"). The gold has "A lane in the middle of a two-way street, marked on each side by two painted lines, the inner broken and the outer solid." (CA overtaking a2 S2-018: defined by its markings, without its use; the use is CTL-01.)
  - CROSSWALK: the gold has "The part of the road set aside for pedestrians to cross, often marked with white (or yellow at schools) lines, which may also be unmarked."
  - LIGHT RAIL VEHICLE leaves out trolleys. The gold has "A rail vehicle, such as a light rail train, streetcar or trolley, operating on tracks on public roads."
  - **Triage: fixed as proposed.** CENTER LEFT TURN LANE, CROSSWALK and LIGHT RAIL VEHICLE now have the CA overtaking gold wording and evidence.
- **V3. "large vehicle" is lowercase and listed as vague** in USER-03 and USER-04 ("no size given"). The CA overtaking gold set defines LARGE VEHICLE, "A truck or other vehicle much larger than a passenger vehicle; the handbook gives no size threshold."
  - **Triage: fixed as proposed.** LARGE VEHICLE was added with the gold wording. USER-04 (now USER-03) reads as proposed, with "near" as its only vague term (see Vague terms).
- **V4. DEDICATED RIGHT TURN LANE builds a rule into its definition**: "…and allows a right turn without stopping". That permission is RT-11. A definition defines only the thing itself (CA overtaking a0 V5; MTO turning a0 V2–V3).
  - Lower confidence: the heading and the caption describe the turn as made *onto* a road with a dedicated lane (`10.104`: "Right Turn onto a Road with a Dedicated Lane"; `10.107`: "Example of a Right Turn into a Dedicated Lane"), while RT-05, RT-11 and RT-12 say "turning right **from** a DEDICATED RIGHT TURN LANE". `10.105` itself ("If there is a traffic light or sign on the right curb of the right turn lane…") fits either reading.
  - **Triage: fixed as proposed.** The definition is "A right turn lane that does not merge into another lane." "From" is kept; RT-11's note records the heading 10.104 and caption 10.107.
- **V5. RIGHT-OF-WAY is defined as "The rules that determine who is allowed to go first…"**, but every rule uses it as something given or respected. CTL-06 has "respect the RIGHT-OF-WAY of any vehicle", and YLD-02 and YLD-04 have "give the RIGHT-OF-WAY to". With the definition filled in, these read "give the rules … to a PEDESTRIAN". `23.6` ("Helps determine who is allowed to go first…") is a description, not a definition of the right itself.
  - **Triage: fixed as proposed.**
- **V6. YIELD is a vocabulary term.** As a term it clashes with sign names: "'Left Turn Yield on Green'" in SIGNL-10 fails stage 1 check 8, and "STOP or YIELD signs" in YLD-03 uses the term as a sign legend. MTO turning has no entry for YIELD (allow list: "No entry for everyday handbook words … YIELD (RIGHT-OF-WAY covers it)"), and the CA overtaking gold set has none either.
  - **Triage: fixed as proposed.** YIELD was removed, and "yield" is lowercase in every statement that used it (CTL-06, SIGNL-10, YLD-01, YLD-03, and the rewritten SIGNL-01, SIGNL-03, SIGNL-05 and YLD-05).

### Citations
- **C1. List items cited without the line that introduces them.** task.md asks for "a list and the line that introduces it", and the CA and MTO rulings apply this to every rule that cites a list item (CA overtaking a0 C2; MTO turning a0 C1).
  - `10.88` ("To make a right turn:") is missing for RT-02, RT-03, RT-04, RT-05, RT-06, RT-07, SIG-02, BIKE-01 and BIKE-02.
  - `10.111` ("To turn left:") is missing for LT-02 to LT-08, CTL-02, CTL-06, YLD-01 and SIG-02.
  - `10.56` (whose last sentence is "To turn left from this lane:") is missing for CTL-04 and CTL-05.
  - `10.127` ("You may make a U-turn:") is missing for UT-02, UT-03, UT-04 and UT-05.
  - `10.132` ("Never make a U-turn:") is missing for MARK-02 (which cites 10.135).
  - `10.32` ("Here are some tips for choosing a lane:") is missing for LT-01 (10.33).
  - `10.142` (the intro of the turn examples) is missing for LT-09 (10.143). It is also added under M1.
  - `12.94` ("Here are some right-of-way rules at intersections:") is missing for RT-03 (12.98), YLD-02 (12.97) and YLD-03 (12.96).
  - `12.103` ("How to use a roundabout:") is missing for RAB-02 (12.108) and RAB-03 (12.109).
  - `13.27` ("To safely share the road with light rail vehicles:") is missing for USER-01 (13.29) and USER-02 (13.31).
  - `13.115` (which ends "Remember to:") is missing for BIKE-01 (13.119), BIKE-02 (13.117) and BIKE-03 (13.118).
  - USER-05 is missing `10.200`, but it is removed under S5.
  - **Triage: fixed as proposed.** Each intro was added to the evidence of the rules listed (for the M4 rewrites, in their new evidence lists). UT-02 also got `10.8`, the intro of its `10.12`, which the list above missed.

### Grammar and wording
- **G1. Sign legends and sign appearance written into statements.** Name the sign by its meaning and put its appearance in the note (MTO turning a0 G1; CA overtaking a3 S3-001, "a do-not-pass sign"). This also fixes stage 1 checks 7 and 8.
  - SIGNL-01: "UNLESS a 'No Turn on Red' sign is posted" → "UNLESS a sign prohibits turning right on a red light" (as MTO gold RT-09).
  - SIGNL-07: "WHEN a regulatory sign prohibits a turn, such as 'No Left Turn', 'No Right Turn', 'No Turns' or a red circle with a red line through a turn arrow" → "WHEN a regulatory sign prohibits a turn"; the sign names go in the note.
  - SIGNL-08: "WHEN a white regulatory sign shows a turn arrow with the word 'ONLY' for the DRIVER's lane" → "WHEN a lane-use sign shows that the DRIVER's lane is for turning only".
  - SIGNL-10: "a 'Left Turn Yield on Green' sign is posted" → "a left-turn-yield-on-green sign is posted" (with V6).
  - UT-04: "UNLESS a 'No U-Turn' sign is posted" → "UNLESS a sign prohibits U-TURNS". UT-06: "WHEN a 'No U-Turn' sign is posted" → "WHEN a sign prohibits U-TURNS".
  - UT-13: "…shown by DO NOT ENTER or WRONG WAY signs or by road reflectors shining red in the headlights at night" → "…shown by do-not-enter or wrong-way signs or by road reflectors shining red in the headlights at night"; the note keeps the legends.
  - YLD-03: "without STOP or YIELD signs" → "without stop or yield signs" (with V6).
  - **Triage: fixed as proposed.** SIGNL-08's action is now "turn in the direction the sign shows", since the statement no longer names the arrow. The sign names and legends are in the notes. Stage 1 checks 7 and 8 pass.
- **G2. A lowercase vocabulary term where its meaning is intended** (stage 1 check 8): BIKE-04's "the same way drivers do" → "the same way DRIVERS do". USER-05 and USER-06 ("the driver ahead") go under S5.
  - **Triage: fixed as proposed.**
- **G3. MARK-02's exception does not tie the opening to the turn**: "…MUST NOT make a left turn or a U-TURN across the BARRIER, UNLESS **there is a designated opening** in the BARRIER." Read literally, an opening anywhere in the barrier lifts the ban. `10.13`: "…except at designated openings."
  - **Triage: fixed as proposed.** MARK-02 also cites `10.132` (C1), and its note links UT-05 and UT-08.
- **G4. RAB-03's first fact is incomplete**: "WHEN changing lanes in OR exiting a ROUNDABOUT". "Changing lanes in" has no object.
  - **Triage: fixed as proposed.**
- **G5. SIG-03's title does not match its statement.** The title is "Turn just beyond an intersection", but the rule is about when to signal. MTO turning `error_set.md`, "A title that does not match the statement".
  - **Triage: fixed as proposed.**
- **G6. YLD-04's action contains emphasis, not an action**: "…especially when driving a hybrid or electric vehicle." This is the kind of non-fact MTO turning a0 G4 removed ("especially when turning left").
  - **Triage: fixed as proposed** (with M6).

### Vague terms not listed
- USER-01: "approaching" ("a LIGHT RAIL VEHICLE is approaching"). No distance or time is given. CA overtaking listed "approaching" in the same way (b0 m4).
- USER-04: "near" ("driving near a LARGE VEHICLE"). No distance is given.
- SIG-04: "no longer needed". It doesn't say when the signal stops being needed. *(Low.)*
- **Triage: fixed as proposed**, including SIG-04 ("does not say when the signal stops being needed"). USER-04 is now USER-03.

### Notes
- **N1. SIGNL-02 applies a right-turn "may not" to every turn without saying so.** REQUIREMENT rests on `10.101` ("You may not turn **right** if you are stopped at a red arrow light"). For other turns, `12.11` gives a plain command ("Do not turn at a red arrow"). Recording the stronger wording for one concept is right (reviewer principle), but the note should say that is what was done.
  - **Triage: fixed as proposed.**
- **N2. Missing links between related rules.** These are in addition to the links already proposed under M1.
  - RT-11 (no stop in a dedicated lane) with RT-12 (obey the curb light or sign) and YLD-01 (`10.105`: "Always yield to pedestrians in a crosswalk when turning").
  - The U-turn permissions UT-02 (across double yellow lines), UT-03 and UT-04 with the bans in UT-07 to UT-12. Read alone, UT-02 allows a U-turn across double yellow lines in a BUSINESS DISTRICT, which UT-12 forbids (MTO turning a3 S3-007, fixed by a note link).
  - UT-05 and UT-08 with MARK-02 (the same divided-highway and barrier openings).
  - CTL-01 with CTL-02, and BIKE-01 with BIKE-02.
  - **Triage: fixed as proposed.**

---

## Checked and found correct
- Every cited id exists (stage 1 check 5). The figures show what the notes claim:
  - [12.89](../../../handbooks/ca/images/Sign-Sample-1.png) shows No U-Turn, No Left Turn and No Right Turn under "Red and White Regulatory Signs", and NO TURNS, LEFT TURN YIELD ON GREEN and a left-arrow ONLY sign under "White Regulatory Signs". This matches SIGNL-07, SIGNL-08 and SIGNL-10. Their REQUIREMENT force is supported by 12.67 ("Follow the sign's instruction", for the red and white signs in SIGNL-07) and by 12.85 ("rules you must obey", for the white signs in SIGNL-08 and SIGNL-10, as in CA overtaking PASS-LOC-07).
  - [10.9](../../../handbooks/ca/images/Double_Solid_Yellow_Lines.png) shows a U-turn where the double yellow lines end, with END DIVIDED ROAD and U-TURN OK signs (UT-02's note).
  - [10.155](../../../handbooks/ca/images/T_Intersection-1.png) shows the center-lane car turning either way, the left lane turning left and the right lane turning right (LT-14).
  - [10.151](../../../handbooks/ca/images/Left_Turn_OneWay_Street.png) and [10.153](../../../handbooks/ca/images/Right_Turn_OneWay_Street.png) show the turn ending in any of the three lanes (LT-11, RT-09).
  - [12.119](../../../handbooks/ca/images/roundabout-left.png) shows the blue car entering in the left lane and exiting to the left (RAB-02's note; see M9.2).
- The numbers match the handbook: 100 feet (SIG-02), 200 feet (CTL-02 `10.56`, `10.114`; BIKE-01 `10.75`, `10.91`, `13.119`; UT-03 `10.129`; UT-09 `10.136`), and three or more lanes (LT-11).
- These strengths are right:
  - RT-12 ("you must obey that light or sign", `10.105`), UT-06 (a regulatory sign), and BIKE-04 and BIKE-06 ("As a bicyclist, you must", `13.78`) are REQUIREMENT.
  - YLD-03 is REQUIREMENT, through 12.92's "must wait for the person who has the right-of-way".
  - SIG-03 is ADVICE (an item of the "You should signal" list) and GEN-08 is ADVICE ("Avoid fast turns").
  - SIG-01 records 9.28's "Always signal" over 9.38's "should", and says so.
  - The U-turn bans (UT-07 to UT-12) are INSTRUCTION from "Never make a U-turn".
- MARK-01 and UT-02 (crossing a single set of double yellow lines to turn left into a driveway or make a U-turn) agree with the third exception of CA overtaking PASS-MARK-02 (`10.12`).
- USER-04 agrees with the lane-change part of CA overtaking PASS-USER-21 (`13.13`). In the turning set it applies to any driver near a large vehicle, not only one who has just passed it. It belongs here, under "turning near particular road users".
- UT-12's exception ("at an INTERSECTION OR on a divided highway where an opening has been provided") reads `10.140` as belonging to the business-district item, which is the natural reading of the list.
- TURN-SIGNL-04's note correctly lists the possible next signals (`12.21`, `12.22`).
