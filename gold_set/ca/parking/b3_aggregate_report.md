# Aggregate check (stage 3): gold_set/ca/parking/b2_atomic.json

Judge: anthropic/claude-opus-5-5 · run folder: `runs\20261130-224900-check-aggregate-parking-b3` (request, response, findings.jsonl, triage.csv) · 64 rules, whole corpus · $0.6017

**12 findings** (1 major, 11 minor): 8 coverage, 3 conflict, 1 other.

**Proposed triage:** each finding has a **Proposed triage** line under its fix. The decisions follow the CA parking triage records: the a0–a3, b0 and b2 reports, `allow_list.md` and `error_set.md`. The triage was accepted as proposed, including the judgement call. The fix has been applied to `b3_aggregate.json`, which started as an exact copy of `b2_atomic.json`: the notes of GEN-04 and PAR-03 changed. Stage 1 on `b3_aggregate.json` passes all 8 checks with no format errors (64 rules, 6 vocab terms).
- 1 finding is proposed for a fix, in the note form: S3-011 links GEN-04 and PAR-03, which overlap but agree.
- 11 findings are proposed for rejection. 8 of them re-raise an a0–a3 decision without new evidence, and 3 propose rules a0 set out of scope (S3-003 crash duties, S3-004 railroad crossing devices) or that are judged out of scope here (S3-008).
- The only major finding, S3-001 (emergency vehicles), re-raises a3 S3-001 and is proposed for rejection.
- Judgement call: S3-008, pulling off the road to make a phone call (17.81).
- No rule is added or removed, and no id changes.

## Coverage

### S3-001. Pulling over and stopping for emergency vehicles is not covered

*missing rule* · major · medium confidence · rules: PARK-EMER-10

The set covers the required pull-over-and-stop for a law enforcement stop (PARK-EMER-10). It has no rule for the parallel required stop for emergency vehicles. 13.44: "Give the right-of-way to any … emergency vehicle using a siren and red lights. Failure to pull over may result in a ticket. Drive to the right edge of the road and stop until the emergency vehicle(s) have passed." 13.48: "If you are in an intersection … continue through the intersection. Drive to the right as soon as it is safe and stop." Both say where and when the driver must stop. This is on the boundary of the topic (it is also a right-of-way rule), but it matches the law-enforcement stop the set already includes.

- Fix: Add PARK-EMER-17: force REQUIREMENT, modal MUST, actor DRIVER, when "an emergency vehicle using a siren and red lights approaches", action "drive to the right edge of the road and stop until the emergency vehicle(s) have passed, first continuing through the INTERSECTION if already in one", unless "", penalty "A ticket for failure to pull over.", evidence ["13.44","13.45","13.48"].
- **Proposed triage: rejected (out of scope).** Re-raises a3 S3-001: stops that right of way requires, such as for emergency vehicles (13.44, 13.48), are out of scope (`allow_list.md`). EMER-10 says where and how the vehicle is stopped for an officer (11.69, 11.70).

### S3-002. Pulling off the road after a tire blowout is not covered

*missing rule* · minor · medium confidence · rules: PARK-EMER-02

The EMER group covers stopping because of vehicle trouble (9.60–9.65) and on a freeway (17.42–17.49). It leaves out 17.23, which says when and where to stop after a blowout: "Once your vehicle has stabilized, continue to slow down and pull off the road where and when it's safe."

- Fix: Add PARK-EMER-18: force ADVICE (17.17 "you should take the following steps"), modal SHOULD, actor DRIVER, when "the vehicle has had a tire blowout AND the vehicle has stabilized", action "continue to slow down and pull off the road where and when it is safe", vague_terms ["where and when it is safe"], evidence ["17.17","17.23"].
- **Proposed triage: rejected.** Re-raises a0 M9.5 and a3 S3-004. A blowout is vehicle trouble, and EMER-02 already says to pull off the road away from all traffic if possible.

### S3-003. Stopping duties after a collision are not covered

*missing rule* · minor · low confidence · rules: no rule

Several passages say where and when to stop after a collision. 19.29: "You must stop." 19.31: "Move your vehicle out of traffic if no one is hurt." 19.34 covers a vehicle that "hits or rolls into a parked car". These are on the boundary of the parking/stopping topic.

- Fix: If in scope, add a REQUIREMENT rule: "WHEN the DRIVER is in a collision, the DRIVER MUST stop." (evidence 19.29). Add an INSTRUCTION rule: "WHEN the DRIVER is in a collision AND no one is hurt, the DRIVER MUST move the vehicle out of traffic." (evidence 19.31).
- **Proposed triage: rejected (out of scope).** Crash duties are out of scope (a0, `allow_list.md`: 19.34). 19.29 and 19.31 are items of the same list, "If you are in a collision:" (19.28).

### S3-004. Required stopping distance from a railroad track is not covered

*missing rule* · minor · low confidence · rules: PARK-NOSTP-02

PARK-NOSTP-02 forbids stopping on the tracks. 13.168 also gives where to stop: "When the crossing devices or a person warns you a train is coming, stop at least 15 feet from the nearest track." No rule states this stopping position.

- Fix: Add PARK-NOSTP-07: force INSTRUCTION, modal MUST, actor DRIVER, when "at a railroad crossing AND crossing devices or a person warn that a train is coming", action "stop at least 15 feet from the nearest track", evidence ["13.166","13.168"].
- **Proposed triage: rejected (out of scope).** Stopping for a railroad crossing's warning devices is a stop that traffic control requires; a0 set 13.167 and 13.168 out of scope (`allow_list.md`). NOSTP-02 is about not stopping on the tracks.

### S3-005. Four-hour freeway removal consequence not recorded as a penalty

*missing penalty* · minor · medium confidence · rules: PARK-PROH-13, PARK-EMER-06

11.57: "A vehicle that is stopped, parked, or left standing on a freeway for more than four hours may be removed." This consequence appears only in PARK-EMER-06's note. The penalty field of PARK-PROH-13 and PARK-EMER-06 is empty.

- Fix: Set penalty to "Vehicle may be removed if stopped, parked, or left standing on a freeway for more than four hours." on PARK-EMER-06. Add 11.57 to PARK-PROH-13's evidence with the same penalty.
- **Proposed triage: rejected.** Re-raises a0 P1 and a3 S3-008. The removal follows from staying on a freeway for more than four hours, not from breaking EMER-06 or PROH-13. EMER-06's note keeps the sentence.

### S3-006. EV charging reserved-space passage and sign not cited

*missing citation* · minor · medium confidence · rules: PARK-PROH-07

11.59 ("Local authorities can reserve parking spaces on public streets for electric vehicle charging") and the EV sign in figure 11.60 show how such reserved spaces are marked. PARK-PROH-07 covers spaces for zero-emission vehicles but cites neither.

- Fix: Add 11.59 and 11.60 to PARK-PROH-07's evidence. Add a note that figure 11.60 shows the EV charging sign marking such spaces.
- **Proposed triage: rejected.** Re-raises a2 S2-043 and a3 S3-003: the handbook does not say electric vehicle charging spaces (11.59) are the zero-emission spaces of 11.47.

### S3-007. Related green-light passage not cited

*missing citation* · minor · medium confidence · rules: PARK-NOSTP-01

PARK-NOSTP-01's note relies on 12.31 ("Do not enter the intersection if you cannot get completely across before the traffic signal light turns red"), but its evidence lists only 12.94 and 12.100.

- Fix: Add 12.31 to PARK-NOSTP-01's evidence.
- **Proposed triage: rejected.** Re-raises a0 M7.3, which removed 12.31 from the evidence and named it in the note: 12.31's "Do not enter" is a different rule from 12.100's ban on stopping in or blocking the intersection (`error_set.md`: "A cited block that does not support the rule").

### S3-008. Pulling off the road to make a phone call is not covered

*missing rule* · minor · low confidence · rules: no rule

17.81: "If you must return or make a call, pull safely off the road." This is a stopping instruction on the boundary of the topic, and no rule states it.

- Fix: If in scope, add an INSTRUCTION rule: "WHEN the DRIVER must return or make a cell phone call, the DRIVER MUST pull safely off the road." Evidence ["17.81"], vague term "safely".
- **Proposed triage: rejected (out of scope; judgement call).** 17.81 is an item under "Cell Phones and Texting": the rule is about phone use, and pulling off the road is how to avoid using the phone while driving (`allow_list.md`: out of scope, other driving rules). The weather rules EMER-11, EMER-13 and EMER-14 are different: the stop itself is the safety measure. Low confidence. The alternative is a new INSTRUCTION rule, "WHEN the DRIVER needs to return or make a call, the DRIVER MUST pull safely off the road.", with the vague term "safely" and evidence 17.79, 17.81.

## Conflicts

### S3-009. Freeway stopping position differs between rules (right shoulder vs completely off the pavement)

*overlapping conditions* · minor · medium confidence · rules: PARK-EMER-05, PARK-EMER-06, PARK-EMER-10

PARK-EMER-06 applies whenever "the DRIVER needs to stop on a freeway" and requires parking "completely off the pavement" (11.57). PARK-EMER-05 tells a freeway breakdown to "pull over to the right shoulder" (17.43). PARK-EMER-10 tells a driver stopped by law enforcement to "move completely onto the right shoulder" (11.70). Shoulders are often paved, so the rules can give different positions for the same freeway stop. The rules do not say how they relate.

- Fix: Add a note to PARK-EMER-05, PARK-EMER-06 and PARK-EMER-10 saying that on a freeway 11.57 asks for a position completely off the pavement, and that a stop on the right shoulder meets PARK-EMER-06 only if the shoulder is off the pavement. Alternatively, narrow PARK-EMER-06's condition to stops other than a law enforcement stop.
- **Proposed triage: rejected.** Re-raises a3 S3-006. Pulling onto the right shoulder (EMER-05, EMER-10) and parking completely off the pavement (EMER-06) do not conflict: a driver can do both. EMER-05's note already says that 11.57 asks for a position completely off the pavement.

### S3-010. Painted-curb restrictions given a different force from the illegal-parking list

*inconsistent strength* · minor · low confidence · rules: PARK-CURB-01, PARK-CURB-02, PARK-CURB-03, PARK-CURB-05, PARK-CURB-06, PARK-CURB-07, PARK-PROH-02

The PROH rules are recorded as REQUIREMENT because they are "listed under the heading 'Illegal Parking'". The colored-curb prohibitions, such as red "No stopping, standing, or parking" (11.33) and blue disabled parking (11.34), are recorded as INSTRUCTION. Yet painted curbs are regulatory markings with "special parking rules" (11.28). PARK-CURB-04 from the same list is REQUIREMENT. Comparable prohibitions thus get different strength labels.

- Fix: Record the colored-curb prohibitions (PARK-CURB-05, PARK-CURB-06, PARK-CURB-07 and the limits in PARK-CURB-01, PARK-CURB-02 and PARK-CURB-03) as REQUIREMENT, treating painted curbs as regulatory markings. Otherwise, add a note explaining why they differ from the PROH group.
- **Proposed triage: rejected.** Re-raises a0 M4, a2 S2-033 and a3 S3-007. The notes give the reason: the PROH rules are under the heading "Illegal Parking", while 11.28 says only that painted curbs have "special parking rules". CURB-04 is a REQUIREMENT because 11.32 says "required" (a0).

### S3-011. Blind-spot check before parallel parking stated twice

*duplicate* · minor · medium confidence · rules: PARK-GEN-04, PARK-PAR-03

PARK-GEN-04 requires checking blind spots when "the DRIVER is about to PARALLEL PARK" (15.31). PARK-PAR-03 requires looking "in the rearview mirror and over the shoulder" before backing into a parallel space (11.7). The two describe the same check, with no cross-reference between them.

- Fix: Add 15.31 to PARK-PAR-03's evidence and drop "OR the DRIVER is about to PARALLEL PARK" from PARK-GEN-04. Alternatively, add notes cross-referencing the two rules.
- **Proposed triage: fix, in the note form.** The two rules overlap but agree: GEN-04 gives 15.25's check before parallel parking (15.31), and PAR-03 gives step 3 of the parallel-parking steps (11.7). Each is the handbook's own rule, so neither is dropped. The notes link them (`error_set.md`: "A missing link to a related rule"). GEN-04's note: "Before backing into a parallel space, PARK-PAR-03 gives step 3 of parallel parking (11.7), which also checks the blind spots." PAR-03's note adds: "PARK-GEN-04 gives the blind-spot check before parallel parking from 15.25 and 15.31."

## Other

### S3-012. SAFETY ZONE definition omits how the zone is marked

*incomplete definition* · minor · medium confidence · rules: PARK-PROH-11

The vocabulary defines SAFETY ZONE from 13.18 only. The handbook also says how one is recognized: 13.18 "marked by raised buttons or markers on a road" and 13.21 "Safe Zones are marked by dotted white lines." A driving model needs these cues to apply PARK-PROH-11. They appear only in that rule's note.

- Fix: Change the definition to "A space set aside for pedestrians waiting for buses, streetcars, and trolleys, marked by raised buttons or markers on the road or by dotted white lines." with evidence ["13.18","13.21"].
- **Proposed triage: rejected.** Re-raises a0 V1, which took the markings out of the definition because the handbook gives them two ways (13.18: raised buttons or markers; 13.21: dotted white lines). PROH-11's note gives both.
