# Aggregate check (stage 3): gold_set/ca/parking/a2_atomic.json

Judge: anthropic/claude-opus-5-5 · run folder: `runs\20261130-222632-check-aggregate-parking-a3` (request, response, findings.jsonl, triage.csv) · 62 rules, whole corpus · $0.5655

**8 findings** (3 major, 5 minor): 4 coverage, 3 conflict, 1 other.

**Proposed triage:** each finding has a **Proposed triage** line under its fix. The decisions follow the a0–a2 triages and, where the same kind of finding came up, the rulings of the finished CA overtaking gold set. The triage was accepted as proposed, including the judgement call. The fixes have been applied to `a3_aggregate.json`, which started as an exact copy of `a2_atomic.json`: EMER-01, EMER-05 and EMER-07 changed. Stage 1 on `a3_aggregate.json` passes all 8 checks with no format errors (62 rules, 6 vocab terms).
- 2 findings are proposed for a fix, both major:
  - S3-005: EMER-01 gets EMER-12's freeway exception, so it no longer contradicts EMER-09.
  - S3-006: EMER-07 is narrowed to stops for an emergency or vehicle trouble, so it no longer covers a law enforcement stop.
- 6 findings are proposed for rejection. 5 of them re-raise an a0 or a2 decision without new evidence.
- The third major finding, S3-001, is proposed for rejection: stopping for emergency vehicles is a right-of-way stop, which a0 set out of scope.
- Judgement call: S3-002, hand-over-hand steering when parking.
- No rule is added or removed, and no id changes.

## Coverage

### S3-001. Pulling over and stopping for emergency vehicles is not covered

*missing rule* · major · medium confidence · rules: no rule

The set includes pulling over and stopping for law enforcement (PARK-EMER-10), for fog and for high winds, but omits the handbook's instructions to pull over and stop for emergency vehicles. These are:
- 13.44: "Drive to the right edge of the road and stop until the emergency vehicle(s) have passed." (penalty: "Failure to pull over may result in a ticket.")
- 13.48: "If you are in an intersection when you see an emergency vehicle, continue through the intersection. Drive to the right as soon as it is safe and stop."
This is on the boundary of the topic (stopping a vehicle), but it is the same kind of stop as EMER-10.

- Fix: Add PARK-EMER-15: force INSTRUCTION, modal MUST, actor DRIVER.
- when: "an emergency vehicle using a siren and red lights approaches"
- action: "drive to the right edge of the road and stop until the emergency vehicle(s) have passed"
- unless: "the DRIVER is in an INTERSECTION, in which case the DRIVER continues through it before driving to the right and stopping as soon as it is safe" (or make this a separate rule)
- penalty: "A ticket for failure to pull over."
- evidence: ["13.44","13.45","13.48"]
- **Proposed triage: rejected (out of scope).** a0 set stops that right of way requires, such as for emergency vehicles (13.44), out of this scope ("What was checked"). EMER-10 is different: it says where and how the vehicle is stopped for an officer (11.69, 11.70: the right shoulder, a well-lit area). The finished CA overtaking gold set already has this duty (PASS-BEING-08, PASS-BEING-09). Medium confidence.

### S3-002. Hand-over-hand steering instruction for parking is missing

*missing rule* · minor · medium confidence · rules: no rule

9.16 says: "Use this steering wheel method when you turn at low speeds, park, or need to recover from a skid." The steps follow in 9.17–9.20. This plain command is explicitly about parking, and no rule captures it.

- Fix: Add PARK-PAR-08 (or GEN-09): force INSTRUCTION, modal MUST, actor DRIVER.
- when: "parking"
- action: "use hand-over-hand steering: start with the hands at 8 and 4 o'clock, reach across the wheel to grasp the opposite side, let go with the other hand, then reach across the arm still holding the wheel, grip it and pull up"
- evidence: ["9.16","9.17","9.18","9.19","9.20"]
- **Proposed triage: rejected (out of scope).** Hand-over-hand is a steering method for three situations (turning at low speed, parking, recovering from a skid), not a rule on where or how the vehicle is parked or stopped. In parking it would also need 9.22–9.23's one-hand steering when turning while backing up, as in backing into a parallel space. Judgement call, low-medium confidence. The alternative is a new GEN-09 with that exception.

### S3-003. EV charging space reservation and EV sign not used

*missing citation* · minor · low confidence · rules: PARK-PROH-07

11.59 says "Local authorities can reserve parking spaces on public streets for electric vehicle charging", and figure 11.60 shows the EV charging sign. Neither is cited. PARK-PROH-07 forbids non-zero-emission vehicles in spaces "designated for parking or fueling zero-emission vehicles", and the EV sign is the visual cue the driving model would recognise for such spaces.

- Fix: Add "11.59" and "11.60" to the evidence of PARK-PROH-07. Add a note: "Figure 11.60 shows the EV charging sign marking spaces reserved under 11.59."
- **Proposed triage: rejected.** This re-raises a2 S2-043, which removed these blocks: 11.59 is about electric vehicle charging, and the handbook does not say those spaces are the zero-emission spaces of 11.47. No new evidence.

### S3-004. Pull off the road after a tire blowout is not covered

*missing rule* · minor · low confidence · rules: no rule

17.23 says: "Once your vehicle has stabilized, continue to slow down and pull off the road where and when it's safe." The set covers pulling off for vehicle trouble (9.60–9.65), fog and wind, but not this. It is on the boundary of the topic.

- Fix: Add PARK-EMER-16: force ADVICE (the steps are "recommended"), modal SHOULD, actor DRIVER.
- when: "the vehicle has had a tire blowout AND has stabilized"
- action: "continue to slow down and pull off the road where and when it is safe"
- vague_terms: "where and when it is safe"
- evidence: ["17.17","17.23"]
- **Proposed triage: rejected.** This re-raises a0 M9.5. A blowout is vehicle trouble, and EMER-02 already says to pull off the road away from all traffic if possible. Low confidence.

## Conflicts

### S3-005. Flashers are required and optional for the same freeway breakdown

*contradiction* · major · medium confidence · rules: PARK-EMER-01, PARK-EMER-09

PARK-EMER-01 says "WHEN the DRIVER needs to stop because of vehicle trouble, the DRIVER MUST turn on the emergency flashers…" with no exception, so it covers a breakdown on a freeway. PARK-EMER-09 says "WHEN the vehicle stops working on the freeway, the DRIVER MAY use the emergency flashers at the DRIVER's discretion" (17.48: "Use your emergency flashers at your discretion"). For a freeway breakdown the set therefore gives both MUST and MAY. EMER-01's note admits the clash but leaves it in the rule. The set already settles the parallel stay-in-vehicle clash with an UNLESS in PARK-EMER-12, so this pair is handled inconsistently.

- Fix: Either give PARK-EMER-01 unless: "the vehicle has stopped working on a freeway", with a note that 17.48 leaves flashers to the driver's discretion there (PARK-EMER-09). Or keep EMER-01 unconditional and state in both notes which passage governs. The UNLESS mirrors PARK-EMER-12 and is preferred.
- **Proposed triage: fix as proposed, with EMER-12's wording.** EMER-01 gets "UNLESS the vehicle is on a freeway", as EMER-12 does for the same clash (a0 M8; CA overtaking b3 S3-005). Its note becomes: "On a freeway, 17.48 leaves the flashers to the driver's discretion (PARK-EMER-09); the exception is inferred so that the two rules do not contradict each other." This reverses the a0 "Checked and found correct" item that the two rules do not contradict each other: a driver who does not use the flashers on a freeway breaks EMER-01 but not EMER-09.

### S3-006. Freeway-stop rules overlap the law enforcement stop and the right-shoulder rule with different instructions

*overlapping conditions* · major · medium confidence · rules: PARK-EMER-06, PARK-EMER-07, PARK-EMER-05, PARK-EMER-10

PARK-EMER-06 ("WHEN the DRIVER needs to stop on a freeway, the DRIVER MUST park completely off the pavement") and PARK-EMER-07 ("WHEN the vehicle is stopped on a freeway, the DRIVER MUST stay inside the vehicle with the doors locked and the seat belt on until help arrives") have conditions broad enough to cover a law enforcement stop on a freeway.

For that stop, PARK-EMER-10 requires the driver to "move completely onto the right shoulder". 11.72 says "Remain inside your vehicle unless directed to get out by the officer", and 11.78 says the officer can require the driver to exit. "Until help arrives" makes no sense in that case.

PARK-EMER-05 likewise requires a broken-down vehicle only to "pull over to the right shoulder", while EMER-06 requires it to be "completely off the pavement", and shoulders are often paved.

11.57 ("If you must stop on a freeway, park completely off the pavement and stay in your vehicle…until help arrives") is about stops needing help, i.e. breakdowns and emergencies.

- Fix: Narrow the conditions of PARK-EMER-06 and PARK-EMER-07 to "the DRIVER must stop on a freeway because of an emergency or vehicle trouble". Add to PARK-EMER-07 the unless "OR a law enforcement officer directs the DRIVER to get out". Note in PARK-EMER-05 and PARK-EMER-06 that 11.57 asks for a position completely off the pavement, beyond merely reaching the right shoulder.
- **Proposed triage: fix, in a changed form.** EMER-07's "until help arrives" only fits a stop that needs help. 11.57 follows the freeway exceptions of 11.53–11.56, and a law enforcement stop is EMER-10.
  - EMER-07's condition becomes "the vehicle is stopped on a freeway because of an emergency or vehicle trouble", with the vague term "emergency" ("not defined"), as in PROH-13. The note says the condition is read from "until help arrives" and points to PARK-EMER-10 for a law enforcement stop. No exception for an officer is needed then.
  - EMER-06 keeps 11.57's own condition ("needs to stop on a freeway"). Pulling onto the right shoulder (EMER-05, EMER-10) and parking completely off the pavement do not conflict: a driver can do both.
  - EMER-05's note adds: "11.57 asks for a position completely off the pavement (PARK-EMER-06)."
  - Medium confidence.

### S3-007. Red-curb prohibitions graded INSTRUCTION while parallel parking prohibitions are REQUIREMENT

*inconsistent strength* · minor · low confidence · rules: PARK-CURB-05, PARK-CURB-07, PARK-PROH-01

PARK-CURB-05 and PARK-CURB-07 record 11.33 ("Red: No stopping, standing, or parking") as INSTRUCTION. The Illegal Parking list rules, such as PARK-PROH-01 with a plain "Never park", are recorded as REQUIREMENT. The colored curb is a regulatory marking with a categorical prohibition, so the two sets of prohibitions get different forces with no stated reason.

- Fix: Set force to REQUIREMENT in PARK-CURB-05 and PARK-CURB-07, noting that a painted red curb is a regulatory marking. Or explain the distinction in the notes.
- **Proposed triage: rejected.** This re-raises a0 M4 and a2 S2-033. The reason for the difference is stated in the notes: the PROH rules are under the heading "Illegal Parking", while 11.28 says only that painted curbs have "special parking rules", worded as plain commands.

## Other

### S3-008. Four-hour removal of vehicles on a freeway is only in a note

*missing penalty* · minor · low confidence · rules: PARK-EMER-06, PARK-PROH-13

11.57 says: "A vehicle that is stopped, parked, or left standing on a freeway for more than four hours may be removed." This consequence is mentioned only in the note of PARK-EMER-06. The penalty field of the rules about stopping and parking on a freeway is empty.

- Fix: Set penalty to "Vehicle may be removed if stopped, parked or left standing on a freeway for more than four hours." in PARK-EMER-06, and add "11.57" to PARK-PROH-13 with the same penalty. Alternatively, add a separate rule stating the four-hour limit.
- **Proposed triage: rejected.** This re-raises a0 P1. The removal follows from staying on a freeway for more than four hours, not from breaking EMER-06 or PROH-13. EMER-06's note keeps the sentence. Low confidence.
