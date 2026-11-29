# Aggregate check (stage 3): gold_set/tx/parking/b2_atomic.json

Judge: anthropic/claude-opus-5-5 · run folder: `runs\20261128-190003-check-aggregate-parking-b3` (request, response, findings.jsonl, triage.csv) · 61 rules, whole corpus · $0.8603

**9 findings** (3 major, 6 minor): 3 coverage, 4 conflict, 2 other.

**Proposed triage:** each finding has a **Proposed triage** line under its fix. The decisions follow the a0–b2 triages and `allow_list.md`. Where the same kind of finding came up in the finished Texas overtaking and turning gold sets, their rulings are followed.
- All 9 findings are proposed for rejection. Each re-raises an a0–b2 decision without new evidence. No fix is proposed. The triage was accepted as proposed, and `b3_aggregate.json` is an exact copy of `b2_atomic.json` (61 rules, 9 vocab terms).
- The 3 major findings:
  - S3-001 re-raises a0 M5.9: the card rules are out of scope.
  - S3-004 re-raises a0 N2: HILL-01 and HILL-02 are linked by notes.
  - S3-005 re-raises a0 G1 and S2-010 (a2): the 8.12 exception and the crosswalk.
- If the triage is accepted, round b is quiet (§A4). b0 and b1 found no major errors, b2 fixed 1 (S2-045) and b3 none, and every fix was local. The next step is the final freeform check, c0.

## Coverage

### S3-001. Disabled-parking card prohibitions on lending and counterfeiting are not covered

*missing rule* · major · medium confidence · rules: no rule

Under "Texas law specifically states" (8.32), the handbook also lists 8.35: "You may not lend your windshield identification card to someone else." and 8.37: "You may not make, sell, possess, or display a counterfeit disabled parking windshield identification card, or alter a disabled parking windshield identification card." The set turns 8.33, 8.34 and 8.36 into rules but omits 8.35 and 8.37. Displaying a counterfeit or altered card in a parked vehicle is directly a disabled-parking matter. Lending and making are more on the boundary of the topic.

- Fix: Add PARK-DIS-06: force REQUIREMENT, MUST NOT, actor DRIVER, when "the DRIVER has a disabled parking windshield identification card", action "lend the card to someone else", evidence ["8.32","8.35"]. Add PARK-DIS-07: force REQUIREMENT, MUST NOT, actor DRIVER, when "parking a vehicle", action "display a counterfeit or altered disabled parking windshield identification card", evidence ["8.32","8.37"]. Renumber the following DIS rules.
- **Proposed triage: rejected, no change.** This re-raises a0 M5.9 and S3-005 (a3). These rules govern the card, not where a vehicle is parked. DIS-01's exception already needs a state-issued card, which a counterfeit or altered card is not.

### S3-002. Breakdown instruction to get occupants out and off the road is not a rule

*missing rule* · minor · medium confidence · rules: PARK-BRK-01, PARK-BRK-03

10.51: "If you can't get the car off the road, get everyone out of the car and off the road." This plain command about a vehicle left standing on the road appears only in PARK-BRK-01's note. Only the portable-warning-device half of 10.51 became a rule (BRK-03).

- Fix: Add PARK-BRK-05: force INSTRUCTION, MUST, actor DRIVER, when "the vehicle has broken down on a HIGHWAY AND the car cannot be moved off the road", action "get everyone out of the car and off the road", evidence ["10.51"].
- **Proposed triage: rejected, no change.** This re-raises a0 M5.6 and S3-001 (a3). Getting everyone out of the car is about the people, not the vehicle. BRK-01's note gives the sentence.

### S3-003. Prohibition on stopping inside a roundabout circle for emergency vehicles is not covered

*missing rule* · minor · low confidence · rules: no rule

10.97: "do not stop for emergency vehicles in the roundabout circle. Clear the circle first and then pull over for the emergency vehicle." This names a place where stopping is not allowed. It sits on the boundary of the topic, since it is mainly about yielding to emergency vehicles.

- Fix: If in scope, add PARK-NPSS-11: force INSTRUCTION, MUST NOT, actor DRIVER, when "in a roundabout circle AND an emergency vehicle approaches", action "STOP in the circle", evidence ["10.97"], with a note to clear the circle first and then pull over.
- **Proposed triage: rejected, no change.** This re-raises the a0 scope and S3-003 (a3). Stops that yielding to an emergency vehicle requires are out of scope.

## Conflicts

### S3-004. Unattended-on-grade rule tells the driver to turn the front wheels to the curb, while the uphill-with-curb rule turns them away

*contradiction* · major · medium confidence · rules: PARK-HILL-01, PARK-HILL-02

PARK-HILL-01 says "WHEN leaving the vehicle unattended on any grade, the DRIVER MUST turn the front wheels to the curb or side of the road." For a car facing uphill next to a curb, PARK-HILL-02 says "turn the back of the front wheels to the curb", which means the front of the wheels points away from the curb. 8.54-c reads "Turn back of wheels to curb". A driver leaving a car unattended uphill at a curb therefore gets opposite instructions from the two rules. PARK-HILL-01's note says "the diagrams give it for each case", but one of those diagrams contradicts the rule's own action text.

- Fix: Narrow PARK-HILL-01 so it does not fix a direction, for example action: "turn the front wheels so that the vehicle would roll toward the curb or side of the road (as shown for each case in PARK-HILL-02 to PARK-HILL-04)". Alternatively keep the handbook wording and add an UNLESS clause: "the vehicle faces uphill next to a curb, where the back of the front wheels is turned to the curb (PARK-HILL-02)". Add a note stating that 8.42's wording and diagram 8.54 differ.
- **Proposed triage: rejected, no change.** This re-raises a0 N2, which found that HILL-01 and HILL-02 pull different ways when read alone, and linked them by notes. HILL-01 keeps 8.42's words. Its note says that 8.42 does not say which way the front wheels point, and that the diagrams give it for each case. HILL-02's note says that the wheels are turned away from the curb. Both proposed fixes rewrite 8.42's requirement in words the handbook does not use. Medium confidence.

### S3-005. The 8.12 exception is stretched to cover STOP, which allows stopping on a crosswalk to obey a signal

*exception clash* · major · medium confidence · rules: PARK-NPSS-02, PARK-NPSS-03, PARK-NPSS-07, PARK-NPSS-01, PARK-NPSS-04, PARK-NPSS-05, PARK-NPSS-06, PARK-NPSS-08

8.12 says only that "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." It does not exempt such stops from the ban on stopping. The set nevertheless writes into every NPSS rule except NPSS-07 "UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like", which applies to STOP as well. Read this way, PARK-NPSS-02 allows stopping on a crosswalk when obeying a signal. That contradicts 6.4 "Stop before entering the crosswalk or intersection", 6.203 "you must stop before the crosswalk" and 6.127 "Stop before the crosswalk". The set is also inconsistent: NPSS-07 drops the exception because 5.49 says never, but the crosswalk rules do not take account of the equally explicit stop-before-crosswalk passages.

- Fix: Limit the exception to parking and standing. For example, split each rule's action into two rules: a MUST NOT PARK or allow to STAND rule that keeps the 8.12 note but needs no UNLESS, since such a stop is by definition not parking or standing, and a MUST NOT STOP rule with no exception. At minimum, remove the UNLESS clause from PARK-NPSS-02 and cite 6.4, 6.127 and 6.203 in its note.
- **Proposed triage: rejected, no change.** This re-raises a0 G1 and S2-010 (a2, major). A halt on a crosswalk at a signal is not a stop to obey it, because the signal requires stopping before the crosswalk (6.203). So the exception does not allow it. NPSS-07 has no exception because 5.49 says "Never stop on the tracks", and its note says so.

### S3-006. Municipal disabled-space rule duplicates the statewide rule with a different exception

*duplicate* · minor · medium confidence · rules: PARK-DIS-01, PARK-DIS-02

PARK-DIS-01 already forbids STOP and STAND in a disabled space everywhere, with the exception "the vehicle has a disabled license plate or a state-issued … card". PARK-DIS-02 forbids the same acts only "in a municipality that prohibits stopping or standing there", with the exception "a … card is visible". The two rules overlap fully. A reader cannot tell whether the card must be visible statewide (DIS-01) or only in certain municipalities (DIS-02).

- Fix: Either drop STOP and STAND from PARK-DIS-01 (8.33 covers only parking; 8.31 and 6.122 cover all three), or merge PARK-DIS-02 into PARK-DIS-01 as a note saying that certain municipalities add the condition that the card be visible.
- **Proposed triage: rejected, no change.** This re-raises a0 N2. DIS-01 keeps 8.31's ban with 8.33's exception, and DIS-02 keeps 8.38's. DIS-02's note says that the handbook does not say how the two fit together. Two rules that both apply are not a conflict (S3-006, a3).

### S3-007. Two curb-distance requirements overlap and differ in minimum and reference edge

*duplicate* · minor · low confidence · rules: PARK-PAR-05, PARK-PAR-08

PARK-PAR-05 requires the right-hand wheels to be "within 18 inches of the right-hand curb or edge of the roadway" (8.48), which allows any distance under 18 inches and allows a road edge. PARK-PAR-08 requires the vehicle to be "6 to 18 inches from the curb", taking a 6-inch minimum from the glossary only (16.109) and dropping 8.49's "or edge of the road". On a two-way road both rules apply, and they disagree on whether 3 inches is lawful and on whether a road edge counts.

- Fix: Make PARK-PAR-08 action "PARK the vehicle no more than 18 inches from the curb or edge of the road, and not closer than 6 inches to the curb". Note that the 6-inch minimum comes only from the glossary, and cross-reference PARK-PAR-05 as the specific case for two-way roadways.
- **Proposed triage: rejected, no change.** This re-raises S3-008 (a3) and S2-038 (b2). Both rules apply on a two-way roadway, and a vehicle 6 to 18 inches from the curb meets both. Two rules that both apply are not a conflict (S3-006, a3).

## Other

### S3-008. Stated penalty for illegal disabled parking is left out of the penalty field

*missing penalty* · minor · high confidence · rules: PARK-DIS-01

8.31: "Illegally parking in a space reserved for individuals with disabilities is a misdemeanor punishable by a fine of $500 to $750 for the first offense … up to $1,250 for five or more offenses. Additional offenses also include community service." PARK-DIS-01 gives this only in its note and has "penalty": "". The instructions require the penalty field whenever the handbook states one.

- Fix: Set PARK-DIS-01 penalty to "Misdemeanor; $500–$750 fine for a first offense, rising to $1,250 for five or more offenses; community service for additional offenses."
- **Proposed triage: rejected, no change.** This re-raises a0 P1, S2-050 (a2), S3-009 (a3) and S2-031 (b2).

### S3-009. PARK and STAND are given effectively identical definitions

*inconsistent terms* · minor · medium confidence · rules: PARK-NPS-01, PARK-NPS-06, PARK-HWY-01, PARK-GEN-02

The vocabulary defines PARK as "To leave a vehicle halted, occupied or not, other than temporarily stopping…" and STAND as "To keep a vehicle halted, occupied or not, other than temporarily stopping…". Nothing distinguishes the two, yet the rules treat them as distinct prohibitions, for example "PARK … or allow it to STAND idling". The handbook's wording, "allow a vehicle to stand idling" (8.3, 8.14, 8.42), suggests that standing means halted with the engine running. Some rules also use lowercase "parking, stopping or standing" (PARK-NPSS-05, PARK-DIS-04) instead of the defined terms.

- Fix: Redefine STAND as "To keep a vehicle halted, with or without the engine idling, for a period, other than temporarily stopping to obey signs or signals", and PARK as "To leave a vehicle halted for a period, occupied or not, …". Do not cite 8.12 as a definition, or note that the definitions are self-made. Use the capitalised terms consistently.
- **Proposed triage: rejected, no change.** This re-raises a0 M2, S3-010 (a3) and S2-018 (b2). The proposed STAND would bring back "with or without the engine idling", which S2-003 (a2) removed because no block supports it. The lowercase forms follow the a1 ruling.
