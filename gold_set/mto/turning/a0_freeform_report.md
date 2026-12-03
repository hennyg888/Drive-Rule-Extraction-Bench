# Freeform error check: `gold_set/mto/turning/00_raw_rules.json`

Source: `corpus/mto` · Prompt: `prompts/formal-rules` (system.md, task.md, schema.json) · Topic: turning ("turning (right turns, left turns and U-turns, at intersections and elsewhere)", `drbench/prompts.py`)

Quotations from the handbook are given as `id`: "text", and some are trimmed with "…". Image links point to `handbooks/mto/images/`.

**What was checked**

- Every cited block id was resolved against the corpus HTML. They all exist, so there are no dangling citations.
- The stage-1 script was run on the draft for an early view (`check_format.py … --handbook mto`; the a1 check is the one that counts). It reports 6 errors: one force/modal mismatch (M4) and five lowercase vocabulary terms (V4). Checks 1–3 and 5–7 pass.
- Each rule was read against the text of its cited blocks, and against the blocks around them (list intros, section headings, the road-test task each block belongs to).
- The cited signs and diagrams were viewed to confirm what the notes say about them:
  - Signs: [18.18](../../../handbooks/mto/images/3-1-12.jpg), [18.21](../../../handbooks/mto/images/3-1-15.jpg), [18.22](../../../handbooks/mto/images/3-1-16.jpg), [18.37](../../../handbooks/mto/images/3-1-30.jpg).
  - Diagrams: [2-30](../../../handbooks/mto/images/2-24.jpg) (9.8), [2-38](../../../handbooks/mto/images/diagram2-37.jpg) (9.42), [2-44](../../../handbooks/mto/images/2-34.jpg) (9.86). Diagram 2-8 (5.7) was checked through its alt text, which spells out the arm positions.
- The whole corpus was searched for "turn", "U-turn", "left-turn", "right-turn", "corner", "one-way", "centre line", "bike box", "streetcar", "yield sign" and "stop sign" to find rules that were left out.
- The draft was compared with the frozen overtaking and parking gold sets wherever they share a term or a rule (the plan's reuse and consistency check).

**Result:** 101 rules in 10 groups (GEN 31, RT 13, LT 18, LTL 6, SIG 11, SIGN 5, RBT 2, USER 1, UT 12, TOW 2) and 14 vocabulary terms. The JSON fits the schema, and every statement matches its fields word for word. Ids and numbering are valid, every listed vague term appears in its statement, and every vocabulary term is used. The errors found are listed below, grouped by severity: 8 major findings and 26 minor ones, plus a list of vague terms that are not listed.

**Triage:** every finding was triaged, and fixes were applied to `a0_freeform.json`, which started as an exact copy of `00_raw_rules.json`. Each decision is recorded under its finding as a **Triage** line. Two reviewer principles were applied throughout: add as few new rules as possible, and when the handbook states the same rule in two places, record the stronger wording and put the weaker one in the note.
- Finding text uses the original rule ids. Where an id changed, the current id in `a0_freeform.json` is given as "(now …)".
- Removed: GEN-08 to GEN-12 and GEN-23 (S1, S2), and SIGN-05 (merged into SIGN-04, M4). The GEN group was renumbered: old GEN-13 to GEN-22 are now GEN-08 to GEN-17, and old GEN-24 to GEN-31 are now GEN-18 to GEN-25. Notes that name a GEN rule use the new ids.
- New rules were added at the end of their groups: GEN-26 and RT-14 and SIG-12 (M2), GEN-27 (M8.3), RBT-03 and RBT-04 (M8.4).
- After all fixes there are 100 rules in 10 groups (GEN 27, RT 14, LT 18, LTL 6, SIG 12, SIGN 4, RBT 4, USER 1, UT 12, TOW 2) and 14 vocabulary terms. The stage-1 format check passes with no errors, and every rule id named in a note exists.

Severity: **Major** means the rule says something the handbook does not, misstates its strength, contradicts another rule, or breaks the grammar or vocabulary contract. **Minor** covers citation, wording, vague-term, scope or note issues.

---

## Major

### M1. The DRIVER definition is limited to a driver who is turning, which breaks RT-13 and LT-17 (DRIVER, TURN-RT-13, TURN-LT-17, TURN-GEN-02, TURN-GEN-23)
The vocabulary entry is "A person driving a motor vehicle **who is making, or preparing to make, a turn**." Every CAPS use of DRIVER is bound to this definition, so a rule whose DRIVER is not turning stops applying:
- **RT-13**: "WHEN a LARGE VEHICLE in front is making a right turn, the DRIVER MUST stay well back … and not move up into the space that opens up in the right lane." In `6.57` the driver behind the truck is not necessarily turning:
  - `6.57`: "If a large vehicle in front of you is making a right turn, do not move up into the space that opens up in the right lane… Stay well back until the truck has completely cleared the lane."
- **LT-17** has the same problem, for a truck turning left from one of two left-turn lanes (`6.58`).
- The narrow definition also forces lowercase "drivers" for the other road users in GEN-02 ("so that other drivers can see the signal") and GEN-23 ("nearby drivers"). Stage 1 flags both (V4).

The overtaking and parking gold sets both define DRIVER as "A person driving a motor vehicle on the road." Parking's allow list says shared terms follow the overtaking definitions and are not stretched or narrowed (b2 S2-066, overtaking S3-010).
- Fix: use "A person driving a motor vehicle on the road." Where a rule needs a turning driver, its condition already says so ("WHEN turning right", "WHEN preparing to turn left").
- **Triage: fixed as proposed.** DRIVER is now "A person driving a motor vehicle on the road." with empty evidence, as in the overtaking and parking gold sets.

### M2. Actions inside the exception (TURN-GEN-14, TURN-RT-07, TURN-SIG-06)
The grammar has `EXCEPTION := FACT {AND|OR FACT}`, but three UNLESS clauses end in an instruction:
- **GEN-14**: "…MUST turn on the signal before slowing down for the turn, UNLESS there are vehicles waiting to enter the road … between the DRIVER and the intersection, **in which case the signal is turned on only after passing those entrances**."
  - `29.26`: "Turn on your signal before slowing down for the turn, unless there are vehicles waiting to enter the road from side roads or driveways between you and the intersection. Wait until you have passed these entrances…"
- **RT-07**: "…MUST turn into the right-hand lane of the road being entered, UNLESS that lane is blocked by parked vehicles or cannot be used for other reasons, **in which case the DRIVER moves directly to the next available lane**."
  - `29.56`: "If you are turning right onto a road where the right lane is blocked with parked vehicles or cannot be used for other reasons, move directly to the next available lane."
- **SIG-06**: "…MUST stop, UNLESS the DRIVER cannot stop safely, **in which case the DRIVER completes the turn with caution**."
  - `19.23`: "Do not start your left turn. Stop if you can do so safely; otherwise, complete your turn with caution."

This is the error that parking a0 M5 fixed (RS-02), and the parking error set lists it ("an exception that lifts a duty the handbook only delays": add a companion rule for the exception case).
- Fix: end each exception at its fact, and add a companion rule for what to do in the exception case:
  - **GEN-14**: the exception ends "…between the DRIVER and the intersection." New GEN rule: "WHEN approaching a turn AND vehicles are waiting to enter the road from side roads or driveways between the DRIVER and the intersection, the DRIVER MUST wait until past those entrances before signalling." Evidence `29.26`; the note gives the reason.
  - **RT-07**: the exception ends "…or cannot be used for other reasons." New RT rule: "WHEN completing a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons, the DRIVER MUST move directly to the next available lane." Evidence `29.56`.
  - **SIG-06**: "…the DRIVER MUST stop, UNLESS the DRIVER cannot stop safely." New SIG rule: "WHEN a yellow arrow appears after the left-turn green arrow AND the DRIVER cannot stop safely, the DRIVER MUST complete the turn with caution." Evidence `19.23`, `19.24`. Vague terms: "cannot stop safely" and "with caution".
- **Triage: fixed as proposed** (parking a0 M5).
  - **GEN-14 (now GEN-09)**: the exception ends at its fact. The companion is the new **GEN-26**, "Signal after passing waiting vehicles". Under M8.1 both were widened to cover the stopping point for a THREE-POINT TURN.
  - **RT-07**: the exception ends "…or cannot be used for other reasons." The companion is the new **RT-14**, "Right lane blocked: next available lane".
  - **SIG-06**: "…MUST stop, UNLESS the DRIVER cannot stop safely." The companion is the new **SIG-12**, "Yellow arrow: complete the turn if unable to stop", with vague terms "cannot stop safely" and "with caution".
  - Each MUST and its companion name each other in their notes.

### M3. Stated penalties with INSTRUCTION force (TURN-GEN-02, TURN-RT-01, TURN-LT-01)
These three rules have a penalty from the offence table but record INSTRUCTION. task.md's force table lists "a stated penalty" under REQUIREMENT.
- GEN-02: "Two demerit points for failing to signal." (`22.142`)
- RT-01: "Two demerit points for an improper right turn." (`22.140`)
- LT-01: "Two demerit points for an improper left turn." (`22.141`)

GEN-05 and the SIGN rules, which cite `22.116` and `22.136`, correctly record REQUIREMENT.
- Fix: force `REQUIREMENT`; the modals stay MUST.
- **Triage: fixed as proposed.** GEN-02, RT-01 and LT-01 are now REQUIREMENT. The penalties stand.

### M4. A REQUIREMENT with MAY ONLY, and a split by strength (TURN-SIGN-05, TURN-SIGN-04)
SIGN-05 records `force: REQUIREMENT` with `modal: MAY ONLY`. The force table allows only MUST or MUST NOT for REQUIREMENT, and stage 1 check 4 fails on it.
- `21.14`: "A white arrow painted on a lane means you may move only in the direction of the arrow."

The same rule is stated more strongly by the lane-use sign that SIGN-04 rests on, which covers arrows "on the pavement" as well:
- `18.34`: "These signs, above the road **or on the pavement** before an intersection, tell drivers the direction they **must** travel…"

So SIGN-04 and SIGN-05 state one rule at two strengths.
- Fix: merge SIGN-05 into SIGN-04. Keep SIGN-04's REQUIREMENT/MUST wording, add `21.14`, `21.15` and `29.18` to its evidence, and record 21.14's "may move only in the direction of the arrow" in the note. If the two are kept apart, SIGN-05's force must at least become PERMISSION.
- **Triage: fixed by merging, as proposed.** SIGN-05 was removed. SIGN-04's evidence is now `18.34`, `18.34-c`, `21.14`, `21.15`, `29.18`, and its note records 21.14's weaker "may move only" wording and says the stronger 18.34 wording is recorded.

### M5. Strength raised: a "may have to" and a "should" folded into MUST (TURN-GEN-30, TURN-GEN-06)
- **GEN-30**: "…MUST accelerate smoothly to blend with the surrounding traffic, moderately in light traffic **and more quickly in heavier traffic**."
  - `29.60`: "In light traffic, accelerate moderately. In heavier traffic, **you may have to** accelerate more quickly."
  - "You may have to" describes what may be needed. It is not a command. This is the same sentence that parking a0 M7 fixed in OUT-05 (from `11.55`, `29.193` and `29.258`).
- **GEN-06**: "…MUST slow down before entering the turn, **going slower the sharper the turn is**."
  - `9.4`: "Slow down before you enter the turn; the sharper the turn, the slower you **should** go."
  - The first half is a plain command. The second half is advice, and it asks for something different: speed matched to the sharpness of the turn.
- Fix:
  - GEN-30's action ends at "…moderately in light traffic". The heavier-traffic sentence goes in the note. The vague term "more quickly" is dropped, and "smoothly" and "light traffic" are added (see Vague terms).
  - GEN-06's action ends at "slow down before entering the turn". Either add a new ADVICE rule at the end of GEN ("WHEN about to turn, the DRIVER SHOULD go slower the sharper the turn is"), or record the second half in the note.
- **Triage: fixed; GEN-30 as proposed, GEN-06 by a note (no new rule).**
  - **GEN-30 (now GEN-24)**: the action ends "…moderately in light traffic". The note records 29.60's "may have to accelerate more quickly" for heavier traffic. Its vague terms are now "smoothly", "moderately" and "light traffic".
  - **GEN-06**: the action is "slow down before entering the turn". The "going slower the sharper the turn is" vague term was dropped, and the note now reads "Block 9.4 adds, as advice, that the sharper the turn, the slower the DRIVER should go." 

### M6. Strength lowered: commands recorded as advice, and a "not to be used" as an instruction (TURN-LT-09, TURN-USER-01, TURN-LTL-05, TURN-GEN-23)
- **LT-09** is ADVICE/SHOULD: "…SHOULD make sure the motorcyclist is actually turning before turning."
  - `6.50`: "…be careful when turning left in front of an oncoming motorcycle with its turn signal on. **Make sure** the motorcyclist is actually turning…"
  - "Be careful" is ADVICE, but the rule's action comes from "Make sure", which is a plain command. task.md says to record the stronger wording.
- **USER-01** is ADVICE/SHOULD: "…SHOULD watch for PEDESTRIANS crossing."
  - `6.22`: "**Watch** during turns – Safer, signaled crosswalks aren't immune to vehicle-pedestrian collisions…"
  - task.md's force table names "watch" as an example of a plain command (INSTRUCTION).
- **LTL-05** is INSTRUCTION: "MUST NOT use that lane for passing."
  - `9.36`: "These left-turn lanes are **not to be used** for passing."
  - The overtaking gold set states the same rule from the same block as REQUIREMENT (PASS-LOC-05, citing `9.36`, `9.31`). "Not to be used" is close to the table's "not allowed".
- **GEN-23** is ADVICE/SHOULD for "try to make eye contact" (`29.44`: "If there is any doubt about the right-of-way, **try to** make eye contact…"). The parking allow list treats "try to …" as a plain command (INSTRUCTION), with the hedge kept in the action (a2 S2-101). But see S2: this rule may be out of scope altogether.
- Fix: LT-09 and USER-01 become INSTRUCTION/MUST, with "be careful" recorded in LT-09's note. LTL-05 becomes REQUIREMENT. If GEN-23 is kept, it becomes INSTRUCTION/MUST with the action "try to make eye contact…".
- **Triage: fixed as proposed for LT-09, USER-01 and LTL-05.**
  - LT-09 and USER-01 are INSTRUCTION/MUST. LT-09's note records 6.50's "be careful" wording.
  - LTL-05 is REQUIREMENT, matching PASS-LOC-05.
  - GEN-23 was removed under S2, so its strength is moot.

### M7. GEN-28 has no exception, so it contradicts RT-07; its note points to exceptions it does not have (TURN-GEN-28, TURN-RT-07)
- GEN-28: "WHEN making a turn, the DRIVER MUST turn into the lane on the intersecting road that corresponds to the lane turned from…" There is no UNLESS.
- RT-07 (and the RT companion rule from M2): when the right lane of the road being entered is blocked, move directly to the next available lane.

With the right lane blocked, GEN-28 requires the corresponding (blocked) lane, while RT-07 requires the next lane. GEN-28's note says "Exceptions for turning onto multi-lane roads or into blocked lanes are in TURN-LT-14 and TURN-RT-07", but a note does not change the statement. LT-14 is not an exception in any case: it is a lane change *after* the turn ends in the corresponding lane.
- `29.56`: "End your turn in the lane that corresponds to the lane you turned from. If you are turning left onto a multi-lane road, return to normal traffic speed and move into the curb lane when it is safe to do so. If you are turning right onto a road where the right lane is blocked…, move directly to the next available lane."
- Fix: "…without going over any lane markings or curbs, UNLESS the turn is a right turn AND the right-hand lane of the road being entered is blocked by parked vehicles or cannot be used for other reasons." The note becomes: "The blocked-lane case is TURN-RT-07. After a left turn onto a multi-lane road, TURN-LT-14 has the DRIVER move to the curb lane."
- **Triage: fixed as proposed.** GEN-28 (now GEN-22) has the UNLESS above. Its note now points to RT-07 and RT-14 for the blocked lane, and to LT-14 for the curb lane after a left turn.

### M8. Rules left out
None of these are in the file. Items 1–3 are clearly inside the topic. Items 4–6 depend on how far the topic reaches into roundabouts, driveways and road conditions. Items 7–9 are low priority.
1. **The three-point-turn approach.** The UT rules cover the turn itself but not the road-test approach. GEN-13 to GEN-15 cover the same steps, but only for a turn at an intersection ("…between the DRIVER and the intersection"). Parking a0 C2 dropped `29.268` from a roadside-stop rule because it belongs to the three-point turn, so it is in neither set now.
   - `29.266`: "Before slowing down, check traffic in front and behind you. If necessary, check your blind spot before pulling over to the right side of the road to stop."
   - `29.268`: "Turn on your signal before slowing down unless there are vehicles waiting to enter the road from sideroads or driveways between you and your stopping point. Wait until you have passed these entrances…"
   - `29.270`: "Steadily reduce speed…"
   - **Triage: fixed, differently: no new rules.** The intersection approach and the three-point-turn approach state the same steps, so the existing rules were widened to cover both, as the reviewer prefers (fewer rules; one rule for one concept stated in two places).
     - **GEN-13 (now GEN-08)**: "WHEN approaching an intersection to make a turn or approaching the stopping point for a THREE-POINT TURN, the DRIVER MUST look all around and check the rearview and side mirrors before slowing down, and check the BLIND SPOT by looking over the shoulder if changing lanes or pulling over." Evidence `29.22`, `29.266`.
     - **GEN-14 (now GEN-09)** and its companion **GEN-26**: the condition is "approaching a turn or the stopping point for a THREE-POINT TURN", and the exception names "the intersection or stopping point". Evidence `29.26`, `29.268`.
     - **GEN-15 (now GEN-10)**: the same condition, and `29.270` was added.
2. **Checking the mirrors before speeding up after a three-point turn.** UT-12 cites `29.284` but does not state it (C2).
   - `29.284`: "Check your mirrors before increasing speed."
   - **Triage: fixed as proposed.** GEN-29 (now GEN-23) cites `29.58`, `29.284`; GEN-30 (now GEN-24) cites `29.60`, `29.286`. Both notes say they cover resuming after a THREE-POINT TURN. UT-12 now cites only `29.276`.
3. **Entering a road from a private road or driveway.** This is a turn "elsewhere" than an intersection, and the handbook words it as a REQUIREMENT.
   - `7.22`: "When entering a road from a private road or driveway, you must yield to vehicles on the road and pedestrians on the sidewalk (Diagram 2-21)."
   - **Triage: added as proposed**, as **GEN-27**, "Entering a road from a driveway: yield". REQUIREMENT, evidence `7.21`, `7.22`.
4. **Exiting a roundabout.** The draft took only the lane choice from the roundabout section (RBT-01, RBT-02). The exit is a right turn out of the circle, with its own signalling and lane rules.
   - `9.54`: "Signal: Be sure to signal your exit and watch for pedestrians."
   - `9.57`: "Signal intent to exit: Once you have passed the exit before the one you want, use your right-turn signal."
   - `9.55`: "Maintain your lane: Stay to the left if you entered from the left lane, or stay to the right if you entered from the right lane."
   - **Triage: added.**
     - **RBT-03**, "Roundabout exit: signal and watch for pedestrians": "WHEN in a roundabout AND the DRIVER has passed the exit before the one the DRIVER wants, the DRIVER MUST use the right-turn signal and watch for PEDESTRIANS at the exit." INSTRUCTION, evidence `9.54`, `9.57`.
     - **RBT-04**, "Roundabout exit: keep the lane": "WHEN exiting a roundabout, the DRIVER MUST stay to the left if the DRIVER entered from the left lane, or stay to the right if the DRIVER entered from the right lane." INSTRUCTION, evidence `9.55`.
     - Entering and circulating (`9.47`–`9.51`) stay out.
5. **Turns on slippery roads.**
   - `14.48`: "…It's essential that the vehicle's speed be maintained at a safe level and that turns be made gently."
   - **Triage: fixed by a note only (no new rule).** GEN-27 (now GEN-21, steady speed in the turn) has the note "Block 14.48 adds that on a slippery road it is essential that turns be made gently." 
6. **Large vehicles swinging wide at a roundabout.** This is the roundabout counterpart of RT-13 and LT-17 ("turning near particular road users").
   - `9.62`: "Allow extra room alongside large vehicles… Large vehicles may have to swing wide on the approach or within the roundabout. Give them plenty of room."
   - **Triage: fixed by a note only (no new rule).** RT-13's note now adds: "Block 9.62 adds that large vehicles may swing wide on the approach to or within a roundabout, and to give them plenty of room." 
7. *(Low)* **Moving forward when traffic allows.** GEN-17's note recasts it as a permission ("the DRIVER may move forward"). The handbook gives a plain command.
   - `29.34`: "When traffic conditions allow, move forward to check that the way is clear or to start the turn."
   - **Triage: fixed by a note only**, as proposed (see N1).
8. *(Low)* **The blocked-intersection exception for turning drivers.**
   - `7.8`: "…the intersection is blocked with traffic, stop before entering the intersection… This does not apply if you are turning left or right."
   - **Triage: ignored.**
9. *(Low)* **Recognising cyclists' right-turn hand signals** (`5.10`, `6.41`: a cyclist may signal a right turn with the right arm).
   - **Triage: ignored.**

Left out on purpose (outside the topic, by earlier scope rulings):
- the right shoulder used to pass a left-turning vehicle (`10.38`, overtaking PASS-LOC-07);
- pulling over for an emergency vehicle in a roundabout (`9.64`, parking PULL);
- pedestrians not crossing on a left-turn arrow (`19.27`, `20.6`, a pedestrian rule).

---

## Minor

### Scope (borderline inclusions)
- **S1. Rules that prescribe a human body technique.** The parking gold set ruled these out of scope: a driving model cannot carry them out (parking c0 X3, the Dutch reach). Manual gear shifting and clutch use were also ruled out (parking a0 M10.8 for `29.175`; a2 S2-090).
  - **GEN-08**: hand-over-hand steering (`9.5`).
  - **GEN-09**: "MUST NOT turn it with one finger or the flat palm of a hand" (`9.5`).
  - **GEN-10**: "relax the grip and let the steering wheel slip or feed it gently through the hands…". Its last part, "gradually increase speed", is a vehicle action, but GEN-27 already says "increasing speed as the turn is completed" and cites `9.5`.
  - **GEN-11**: both hands on the wheel, except for a disability (`29.46`).
  - **GEN-12**: no manual gear shifting during the turn (`29.48`).
  - **GEN-15**: "…and not coast with a foot on the clutch pedal" (`29.28`). The rest of the rule ("steadily reduce speed") is a vehicle action.
  - **Triage: fixed as proposed.** GEN-08 to GEN-12 were removed. GEN-27 (now GEN-21) reads "…increasing speed gradually as the turn is completed", with the vague term "gradually". GEN-15 (now GEN-10) keeps only "steadily reduce speed"; its note records the downshift and clutch sentences.
- **S2. GEN-23: eye contact.** A driving model cannot make eye contact. This is the same kind of instruction as "stay in your vehicle", which was rejected for parking because an autonomous model cannot act on it (parking a0 M10.3).
  - **Triage: fixed as proposed; GEN-23 removed.**
- **S3. LT-18 has a CYCLIST as its actor** ("the CYCLIST MAY make the left turn from the left-turn lane", `6.30`). task.md allows other road users as actors, and the rule tells the driving model that a cyclist in a left-turn lane is where it is allowed to be.
  - **Triage: rejected; kept.**
- **S4. General intersection rules carried in from the road-test turn task.** GEN-20 (where to stop at a red light or stop sign: `29.38`, also `8.6`, `21.10`, `29.78`) and GEN-16 (two- to three-second following distance while slowing, `29.30`) apply to every stop or approach, not only to turns.
  - **Triage: rejected; kept.**
- **S5. GEN-25 is inferred from a grading criterion.** `29.44` says "You have not properly checked traffic if another vehicle or pedestrian has the right-of-way and must take action to avoid your vehicle." This defines a failed traffic check. It does not state a rule, and GEN-05 already requires yielding.
  - **Triage: rejected; kept** (now GEN-19).

### Vocabulary
- **V1. CYCLIST is "a person riding a bicycle on the road"**, but RT-04 has the driver check for "CYCLISTS … including in a bike lane, **on a sidewalk or on a trail**" (`7.20`). By the definition, a cyclist on a sidewalk is not a CYCLIST. The overtaking gold set defines CYCLIST as "A person riding a bicycle."
  - **Triage: fixed as proposed.** CYCLIST is "A person riding a bicycle." 
- **V2. BLIND SPOT's definition builds in how it is checked**: "…that cannot be seen in the mirrors and can only be checked by turning the head" (citing `4.24`, `4.25`). The overtaking ruling is that a definition defines only the thing itself (a0 V2, SOLID LINE). The overtaking gold set has "The area on each side of the vehicle that the driver cannot see." (`4.24`).
  - **Triage: fixed as proposed.** BLIND SPOT is "The area on each side of the vehicle that the driver cannot see.", evidence `4.24`.
- **V3. THREE-POINT TURN and TWO-WAY LEFT-TURN LANE carry usage in their definitions.**
  - THREE-POINT TURN: "A manoeuvre to change direction **on a narrow road** by…". Where the turn is used is a rule (`9.84`), not part of what the turn is.
  - TWO-WAY LEFT-TURN LANE: "…**marked by signs and pavement markings**…". The overtaking gold set has "A centre lane used by left-turning vehicles from both directions to wait for a chance to turn." (`9.32`, `18.37-c`).
  - **Triage: fixed as proposed.**
    - THREE-POINT TURN: "A manoeuvre to turn a vehicle around by driving forward across the road, reversing, and then driving forward in the new direction." The evidence stays `9.84`–`9.86`.
    - TWO-WAY LEFT-TURN LANE: the overtaking wording, evidence `9.32`, `18.37-c`.
- **V4. Lowercase vocabulary terms (stage 1 check 8).**
  - GEN-02: "so that other drivers can see the signal".
  - GEN-23: "nearby drivers".
  - USER-01: "a crosswalk, including a signalled crosswalk".
  - UT-03: "a U-turn arrow".
  - **Triage: fixed.** GEN-02 was reworded under G3, GEN-23 was removed under S2, USER-01 now uses CROSSWALK, and UT-03 was reworded under G1 ("a sign prohibits U-TURNS"). Stage 1 check 8 now passes.

### Citations
- **C1. List items are cited without the line that introduces them.** task.md asks for "a list and the line that introduces it", and the overtaking ruling applies this to every rule that cites a list item (a0 C1; allow list: "The block that introduces a list stays cited with each list item").
  - `6.34` ("Intersections – To avoid collisions with bicyclists at intersections, remember the following:") is missing for RT-04 (6.35) and LT-04 (6.36).
  - `9.32` ("…To use a two-way, left-turn lane, follow these steps:") is missing for LTL-02 (9.33), LTL-03 (9.34) and LTL-04 (9.35).
  - `22.96` ("Here are the demerit points for driving offences.") is missing for GEN-02, GEN-05, RT-01, LT-01, SIGN-01, SIGN-02, SIGN-03 and UT-03.
  - `16.31` (the heading of the "10 ways…" list) is missing for GEN-22 (16.41). The overtaking gold set cites 16.31 with 16.40 in PASS-PROC-01.
  - *(Lower confidence: a `<p>` lead-in to figures, not a `<li>` list.)* `9.19` ("The following diagrams show you the correct way to turn left on different types of roads:") introduces the diagrams that LT-10 to LT-13 rest on.
  - **Triage: fixed as proposed.** Each intro is placed just before the first item from its list:
    - `6.34`: RT-04, LT-04.
    - `9.32`: LTL-02, LTL-03, LTL-04.
    - `22.96`: GEN-02, GEN-05, RT-01, LT-01, SIGN-01, SIGN-02, SIGN-03, UT-03.
    - `16.31`: GEN-22 (now GEN-17).
    - `9.19`: LT-10 to LT-13, first in their evidence.
- **C2. UT-12 cites `29.284`, but its statement doesn't use it.** 29.284 is the first step of the "Resume" task, after the turn ("Check your mirrors before increasing speed"). UT-12's mirror check is "just before starting", from `29.276`.
  - **Triage: fixed as proposed** (see M8.2).
- **C3. UT-02 cites the sample test question `28.27`/`28.28`** ("your first consideration should be to check: Traffic regulations."). That answer is broader than "no sign prohibiting it", and the note already describes it.
  - **Triage: fixed as proposed.** UT-02 now cites only `9.80`; the note is unchanged.
- **C4. GEN-03 cites the caption `5.7-c`, which holds only the label "Diagram 2-8".** task.md says to cite a caption when its words are directly relevant. The arm positions are in the figure's alt text (`5.7`).
  - **Triage: ignored.**

### Grammar and wording
- **G1. Sign appearance written into the condition.**
  - SIGN-01: "a sign shows a left arrow inside a red circle with a line through it".
  - SIGN-03: "a sign showing a crossed-out right arrow above a red signal".
  - UT-03: "a sign shows a U-turn arrow inside a red circle with a line through it".
  - SIGN-02 already names its sign by meaning ("a no-left-turn sign").
  - **Triage: fixed.**
    - SIGN-01: "WHEN at an intersection with a no-left-turn sign".
    - SIGN-03: "WHEN facing a red light at an intersection with a no-right-turn-on-red sign".
    - UT-03: "WHEN a sign prohibits U-TURNS". This differs from the proposed "no-U-turn sign", which would have tripped stage 1's lowercase check on "U-turn".
    - Each note now starts "Regulatory sign: …" and describes the sign.
- **G2. GEN-17's condition repeats its action**: "WHEN **stopped** while waiting to turn, the DRIVER MUST **come to a complete stop**…". The road-test task says when the step applies:
  - `29.32`: "…if you cannot complete your turn without stopping, either because the way is not clear or you face a stop sign or red traffic light."
  - **Triage: fixed as proposed** (now GEN-12). Its evidence is `29.32`, `29.34`, and "the way is not clear" was listed as a vague term.
- **G3. GEN-02 turns 5.9's duty into a purpose clause.** `5.9` says "Give the correct signal well before taking the action **and make sure** other drivers can see it". The rule says "…well before the turn **so that** other drivers can see the signal".
  - **Triage: fixed as proposed.**
- **G4. Non-facts and awkward wording in conditions.**
  - USER-01's condition contains "**especially when turning left**", which is emphasis, not a fact.
  - UT-02: "WHEN **before** making a U-TURN".
  - GEN-20: "WHEN **the DRIVER is the first vehicle** approaching…" (a person, not a vehicle).
  - **Triage: fixed as proposed.** GEN-20 is now GEN-15.
- **G5. RT-07 drops 9.10's "When it is safe".** `9.10`: "When it is safe, complete your turn into the right-hand lane of the road you are entering."
  - **Triage: fixed as proposed.**
- **G6. TOW-01 holds two situations**: every right turn, and a sharp one ("…signal and slow down, **and for a sharp turn** move ahead until the front wheels are well ahead of the curb before turning right").
  - **Triage: fixed differently: not split.** Following the reviewer's preference for fewer rules, TOW-01 stays one rule. "a sharp turn" was added as a vague term next to "well ahead of the curb".
- **G7. MAY ONLY on the action can be read as "this is the only movement allowed".**
  - RT-09: "WHEN facing a red light AND having come to a complete stop AND the way is clear, the DRIVER MAY ONLY turn right…".
  - LT-15: "…the DRIVER MAY ONLY turn left."
  - Read that way, RT-09 forbids the left turn on red that LT-15 allows, and the reverse. task.md defines MAY ONLY as "allowed when the condition holds, and not otherwise", and the overtaking allow list accepts MAY ONLY on the action when the note explains it (a0 G6, LOC-07).
  - **Triage: fixed as proposed.** RT-09 and LT-15 have the matching notes.
- **G8. GEN-10 times the speed increase wrongly** ("WHEN the turn is completed … gradually increase speed"). `9.5` says "Gradually increase speed **as** you complete the turn."
  - **Triage: fixed by S1.**

### Vague terms not listed
- GEN-26: "it is safe to start the turn". No criteria are given.
- GEN-30: "smoothly" and "light traffic". Only "moderately" and "more quickly" are listed, and "more quickly" leaves under M5.
- RT-02: "as far to the right of the road as possible". No distance is given.
- RT-11: "there is a risk of being pushed into PEDESTRIANS". No criteria are given.
- LTL-03: "carefully". No criteria are given.
- SIG-11: "with caution". It doesn't say what caution means here. The same phrase goes into the new SIG rule from M2.
- UT-09: "as far as possible off the travelled part of the road". No distance is given.
- UT-10: "slowly" (backing up). No speed is given.
- UT-12: "the way is clear". No gap is given; every other rule with this phrase lists it.
- TOW-01: "a sharp turn" (GEN-08 lists "sharp turn"). TOW-02: "slowly". Neither gives a figure.
- **Triage: fixed as proposed.** An entry was added for each, with the explanations given above. GEN-26 is now GEN-20; GEN-30 is now GEN-24 (see M5).

### Notes
- **N1. GEN-17's note turns a command into a permission**: "When traffic allows, the DRIVER **may** move forward…". `29.34` says "When traffic conditions allow, move forward to check that the way is clear or to start the turn."
  - **Triage: fixed as proposed** (GEN-17, now GEN-12).
- **N2. GEN-07's note calls 9.6 "advice"** ("…adds the advice to try not to brake and steer at the same time"). The parking allow list treats "try not to" as a plain command.
  - **Triage: fixed as proposed.**
- **N3. Missing links between overlapping rules.**
  - LT-14 (move to the curb lane after a left turn onto a multi-lane road) overlaps the "then move into the right curb lane when possible" of LT-10 and LT-12.
  - SIG-02 (yield to pedestrians on a green) overlaps RT-06 and LT-03.
  - **Triage: fixed.** LT-10, LT-12 and LT-14 now link to each other, and SIG-02's note links to RT-06 and LT-03.

### Consistency with the overtaking gold set
- **D1. LT-08 states PASS-USER-06's rule in different words.**
  - LT-08: "MUST wait for that vehicle to move right before passing it".
  - PASS-USER-06: "…and is still behind it, the DRIVER MUST NOT pass the smaller vehicle, UNLESS the smaller vehicle has moved right".
  - They mean the same thing. LT-07 is already word for word PASS-USER-05.
  - **Triage: fixed as proposed.** LT-08 now reads as PASS-USER-06 (MUST NOT … UNLESS the smaller vehicle has moved right), and its note says so.
- **D2. LTL-05 and PASS-LOC-05 differ in force.** This is covered by M6.
  - **Triage: fixed under M6.**

---

## Checked and found correct
- All cited ids exist. The figures show what the notes claim:
  - [18.18](../../../handbooks/mto/images/3-1-12.jpg) is a red slashed circle over a left arrow.
  - [18.21](../../../handbooks/mto/images/3-1-15.jpg) is a red slashed circle over a right arrow, above a signal with its red lamp lit.
  - [18.22](../../../handbooks/mto/images/3-1-16.jpg) is the no-left-turn symbol with "7 AM–9 AM / 4 PM–6 PM / MON–FRI", which matches SIGN-02's note.
  - [18.37](../../../handbooks/mto/images/3-1-30.jpg) is two opposing curved left arrows, which matches LTL-06's note.
  - [Diagram 2-30](../../../handbooks/mto/images/2-24.jpg) shows a car turning right close to the curb at a red light (RT-01, RT-09).
  - [Diagram 2-44](../../../handbooks/mto/images/2-34.jpg) shows the three numbered movements of UT-10.
  - Diagram 2-8's alt text gives exactly the arm positions in GEN-03.
- The numbers match the handbook: 150 metres (UT-04, `9.81`), 30 centimetres (UT-09, `29.272`), two to three seconds (GEN-16, `29.30`), four to five seconds (GEN-26, `29.50`), and an intersection wider than four lanes (GEN-12, `29.48`).
- The penalties come from the right point levels: `22.116` is under "Three points" (`22.112`), and `22.136` and `22.140`–`22.142` are under "Two points" (`22.134`). "Prohibited turns", "Improper right/left turn" and "Failing to signal" name these exact offences, so they are not the general "Failing to obey signs" entry of overtaking a0 C6.
- The strengths are right where the handbook says "must", "may not" or "illegal": GEN-04 (`7.25`), GEN-05, RT-06 and LT-03 (`7.20`), LT-04 (`6.36`), SIG-02 (`19.3`), SIG-10 (`19.39`), UT-04 (`9.81`) and UT-05 ("It is illegal", `9.81`).
- The stronger-wording note in RT-04 is correct: `7.20` says "should", while `6.35` and `9.10` give a plain command.
- GEN-31 (SHOULD abandon the turn and go straight for an emergency vehicle) can clash with a turn-only lane (SIGN-04). The tension is in the handbook itself (`13.94` vs `18.34`), and the rules are faithful to it.
- RT-13 and LT-17 (not moving up beside a turning large vehicle) were ruled out of the overtaking scope (overtaking S3-004). They belong here, under "turning near particular road users".
