# Aggregate check (stage 3): gold_set\mto\parking\b2_atomic.json

Judge: openrouter/claude-opus-5.5 · run folder: `runs\20261201-231313-check-aggregate-parking-b3` (request, response, findings.jsonl, triage.csv) · 95 rules, whole corpus · $0.9899

**11 findings** (2 major, 9 minor): 5 coverage, 5 conflict, 1 other.

**Triage:** every finding has a Triage line below it. Fixes were applied to `b3_aggregate.json`, which started as an exact copy of `b2_atomic.json`.
- **Counts:** 6 fixed, 5 rejected. Both major findings were fixed: S3-006 by widening the exceptions, S3-011 by redefining PARK and STAND.
- **Added rules**, at the end of their groups: DOOR-05 (S3-002) and COND-12 (S3-003). Nothing was renumbered.
- **Vocabulary:** PARK and STAND redefined (S3-011).
- **Format check on `b3_aggregate.json`** (94 rules after the reviewer decision below, 13 vocabulary terms): checks 1–6 and 8 pass. Check 7 still reports PARKED, rejected in a1.
- **Reviewer decision after triage:** three earlier splits were merged back (see the last section), and COND and LOC were renumbered.

## Coverage

### S3-001. The stated penalty for misusing an Accessible Parking Permit is not recorded

*missing penalty* · minor · medium confidence · rules: PARK-ACC-01, PARK-ACC-02, PARK-ACC-03

11.24: "Misuse of an Accessible Parking Permit will result in fines and revoked privileges." The accessible-parking rules all have penalty "" and none cites 11.24.

- Fix: In PARK-ACC-01 and PARK-ACC-02, set penalty to "Fines and revoked permit privileges for misuse of an Accessible Parking Permit." and add 11.24 to evidence.

**Triage:** rejected. Settled in a0 C3 and a3 S3-005: permit misuse is a different offence from parking without a permit (overtaking a0 C6).

### S3-002. The advice to leave by the door away from traffic when stopped on a freeway is missing

*missing rule* · minor · medium confidence · rules: PARK-DOOR-01, PARK-DOOR-03

15.10: "Be careful getting out of your vehicle. If possible, leave through the door away from traffic." This is a door-opening rule for a vehicle stopped at the roadside. No rule in the DOOR group states it.

- Fix: Add PARK-DOOR-05, with these fields:
- force: ADVICE
- modal: SHOULD
- actor: DRIVER
- when: "the vehicle is stopped on the shoulder of a freeway because of vehicle trouble AND the DRIVER is getting out"
- action: "leave through the door away from traffic, if possible"
- unless: ""
- vague_terms: "if possible"
- evidence: ["15.10"]

**Triage:** fixed. New **PARK-DOOR-05**: "WHEN getting out of a vehicle stopped on a freeway because of vehicle trouble, the DRIVER MUST leave through the door away from traffic, if possible." INSTRUCTION, a plain command with "if possible" as the vague term; evidence 15.10. Door rules are in scope (DOOR group). The same block's "stay in your vehicle" (15.11) is not added, as a0 M10.3 decided for that kind of instruction.

### S3-003. The instruction to move drivable vehicles off the road after a minor collision is missing

*missing rule* · minor · low confidence · rules: no rule

15.30: "If the vehicles are drivable, move them as far off the road as possible … 'Steer it, Clear it'. If you cannot move the vehicles off the road, set up warning signals or flares…" This says where a stopped vehicle must be left. The set covers similar off-road stops after a blowout or a stuck pedal, but not this one. It is on the boundary of the topic.

- Fix: Add PARK-COND-12, with these fields:
- force: INSTRUCTION
- modal: MUST
- when: "involved in a collision with no injuries AND the vehicles are drivable"
- action: "move the vehicles as far off the road as possible"
- unless: ""
- vague_terms: "as far off the road as possible"
- evidence: ["15.29", "15.30"]

**Triage:** fixed. Off-road stops after vehicle emergencies are in scope (a0 M10.4, a3 S3-003). New **PARK-COND-12**: "WHEN in a collision where no one is injured AND the vehicles are drivable, the DRIVER MUST move the vehicles as far off the road as possible." (15.29 list intro, 15.30).

### S3-004. The bilingual No Standing sign is not cited

*missing citation* · minor · medium confidence · rules: PARK-SIGN-03, PARK-ACC-02

18.133 shows a "NO STANDING / ARRÊT INTERDIT" sign. The caption says to "Read the messages in the language you understand best". A driving model must recognise the French form as the no-standing regulation, but PARK-SIGN-03 cites only 18.16.

- Fix: Add 18.133 and 18.133-c to PARK-SIGN-03's evidence. Add a note that the sign may appear in bilingual form (ARRÊT INTERDIT) in designated bilingual areas.

**Triage:** fixed. SIGN-03 now cites 18.133 and its caption, and the note says the sign may read NO STANDING / ARRÊT INTERDIT in bilingual areas (the image shows it).

### S3-005. The warning that not all parking by-laws are posted is left only in a note

*missing rule* · minor · low confidence · rules: PARK-GEN-01

11.1: "Be aware that not all parking by-laws are posted on signs." 11.59 repeats it: "Basic parking rules that may not appear on posted street signs". This advises the driver that the absence of a sign does not mean parking is allowed. PARK-GEN-01 mentions it only in its note.

- Fix: Add PARK-GEN-05, with these fields:
- force: ADVICE
- modal: SHOULD
- when: "choosing where to PARK AND no sign restricts parking"
- action: "be aware that parking by-laws that are not posted on signs may still apply"
- unless: ""
- evidence: ["11.1"]

**Triage:** rejected. Settled in a0 M8: being aware that not all by-laws are posted is not a behaviour, so it stays in GEN-01's note.

## Conflicts

### S3-006. The shut-down rule's exceptions miss the emergency stops where the handbook says to keep hazard lights on or stay in the vehicle

*contradiction* · major · medium confidence · rules: PARK-GEN-02, PARK-GEN-04, PARK-COND-04, PARK-COND-07, PARK-COND-01

PARK-GEN-02 says "WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights, remove the key and lock the door". Its only exceptions are roadside stops, fog and snowmobile groups. Other stops in the set require lights to stay on:
- Headlight failure (PARK-COND-07): 15.7 "turn on your hazard lights and bring your vehicle to a safe stop off the road".
- Freeway trouble (PARK-COND-04): 15.9 "put on your hazard lights"; 15.11 "stay in your vehicle with the doors locked".
- Stranded in severe weather: 14.82 "Run your motor sparingly. Use your emergency flashers."
In each case GEN-02 would tell the driver to turn the lights off and leave with the key. GEN-04 (turn off the engine after 10 s) also conflicts with 14.82.

- Fix: Add exceptions to PARK-GEN-02: "OR the vehicle is stopped because of a breakdown, a vehicle failure or being stranded in severe weather". Add the same exception to PARK-GEN-04 for being stranded in severe weather. Cite 15.7, 15.9, 15.11 and 14.82 in the notes.

**Triage:** fixed. GEN-02's exception now also covers "the DRIVER has stopped because of vehicle trouble" (citing 15.7 and 15.9: hazard lights on). GEN-04's now also covers "the DRIVER is stranded in severe weather" (citing 14.63 and 14.82: run the motor sparingly). Both notes list the sources. This extends the a3 S3-009 and b2 S2-003 approach.

### S3-007. 'parked' in lowercase is used alongside the defined term PARK

*inconsistent terms* · minor · medium confidence · rules: PARK-GEN-02, PARK-GEN-03, PARK-GEN-04, PARK-SEC-01, PARK-DOOR-01

Several rules use the lowercase "parked" instead of the vocabulary term: PARK-GEN-02 and PARK-GEN-03 ("the vehicle has been parked"), PARK-GEN-04 ("parked for more than 10 seconds") and PARK-DOOR-01 ("the vehicle is parked"). Other rules use PARK/PARKED. This leaves open whether the defined meaning applies. For example, it is unclear whether PARK-GEN-04 requires the engine to be turned off during any stop longer than 10 seconds.

- Fix: Use PARKED consistently in these rules once the PARK definition is fixed. Alternatively, state in each note that the ordinary meaning is intended.

**Triage:** rejected. Lowercase "parked" is the everyday meaning chosen in a0 M1 and kept in b2 S2-022; only the CAPS term is bound by the vocabulary (overtaking a0 V3).

### S3-008. The manual-transmission securing step conflicts with the road-test parallel-park step and the conflict is left unresolved

*contradiction* · minor · medium confidence · rules: PARK-SEC-01

PARK-SEC-01 says to "shift into first or reverse gear if the vehicle has a manual transmission" (11.35, 11.41). For the same parallel-parking situation, 29.248 says: "set the parking brake and shift into neutral if not turning off the engine, or shift into low or reverse if turning off the engine". The note mentions this but does not cite 29.248 and does not reconcile the two. As written, the rule gives a single instruction where the handbook gives two that depend on whether the engine is left running.

- Fix: Add 29.248 to evidence. Scope the gear instruction to when the engine is turned off: "…or, with a manual transmission, shift into first or reverse gear when turning off the engine, or into neutral if not turning off the engine". Note that 29.248 gives the neutral option.

**Triage:** rejected. Settled in a0 M6 and re-raised in a3 S3-011 with no new evidence.

### S3-009. The same 'required' sentence is given different force in two rules

*inconsistent strength* · minor · medium confidence · rules: PARK-PULL-01, PARK-PULL-02

PARK-PULL-01 is REQUIREMENT and PARK-PULL-02 is INSTRUCTION. Both come from 13.92: "you are required to bring your vehicle as near as is practical to the right-hand curb … When on a one-way road or divided highway having more than two lanes of traffic, move to the closest curb…". The second sentence is the exception within the same requirement.

- Fix: Set PARK-PULL-02 force to REQUIREMENT. Alternatively, merge PARK-PULL-02 into PARK-PULL-01 as its alternative action.

**Triage:** fixed. PULL-02 is now REQUIREMENT. The note says its sentence only changes which curb 13.92's 'required' sentence refers to.

### S3-010. The side-street option is stated twice, once as an exception and once as a permission

*duplicate* · minor · medium confidence · rules: PARK-PULL-07, PARK-PULL-09

PARK-PULL-07's unless clause already includes "the DRIVER turns and stops on a side street with less traffic in the immediate vicinity". PARK-PULL-09 repeats the same content as a MAY rule from the same block, 13.97.

- Fix: Remove the side-street clause from PARK-PULL-07's unless and keep PARK-PULL-09. Alternatively, keep the clause and delete PARK-PULL-09.

**Triage:** rejected. The overlap is intended, as in the RS-02/RS-11 pair. PULL-07's exception keeps its MUST from forbidding the side street (b2 S2-059), and PULL-09 states the option as a rule.

## Other

### S3-011. PARK is defined so broadly that it covers any stop, including stops at signals and in traffic

*vocabulary definition* · major · high confidence · rules: PARK-LOC-08, PARK-LOC-09, PARK-LOC-10, PARK-LOC-06, PARK-LOC-01, PARK-SIGN-04, PARK-GEN-04

The vocabulary defines PARK as "To stop a vehicle for any purpose other than loading or unloading passengers or merchandise". That definition comes from 18.17-c, which explains what a no-parking sign forbids: "you may not stop your vehicle except to load or unload passengers or merchandise". It is not a general definition of parking. Read literally, a car waiting at a red light, in queued traffic or at a stop line is PARKED. PARK-LOC-08 ("WHEN within 9 metres of an intersection, the DRIVER MUST NOT PARK"), PARK-LOC-09 and PARK-LOC-10 (15 m from a level crossing) would then forbid ordinary stops that other handbook rules require: 8.4/8.6 stop at the stop line; 8.12 "stop at least five metres from the nearest rail". PARK-LOC-06 would forbid stopping in traffic on a bridge. STAND has the same problem.

- Fix: Restrict both definitions to voluntary stops that are not made to obey traffic, a traffic control device or a police officer. PARK: "To stop and leave a vehicle standing, whether occupied or not, for a purpose other than loading or unloading passengers or merchandise, and not because traffic, a traffic control device or a police officer requires the stop." Define STAND in the same way, with only passenger loading excepted. Add a note that the sign captions 18.16-c and 18.17-c are the evidence for which loading exceptions apply.

**Triage:** fixed, reopening a0 M1 on new evidence: with the a0 definition, a car waiting at a signal within 9 m of an intersection (LOC-08), on a bridge (LOC-06) or at a level crossing (LOC-10) is PARKED, which contradicts required stops (8.12). PARK is now "To stop a vehicle, whether occupied or not, for any purpose other than loading or unloading passengers or merchandise, other than a stop required by traffic, a traffic control device or a police officer; PARKED describes a vehicle in that state." STAND likewise. "whether occupied or not" keeps a0 M1's point that the driver may stay in the vehicle.

## Reviewer decision after triage: splits by strength merged back

**Principle (prompt and reviewer):** when two passages state the same rule at different strengths, keep one rule. Record the stronger wording and say in `note` how the weaker passage words it. Do not split the rule by strength.

Three splits made in rounds a and b broke this principle, so they were merged back in `b3_aggregate.json`:
- **COND-08 merged into COND-02 (fog).** This reverses a2 S2-097.
  - COND-02 now reads "WHEN driving in fog AND visibility is decreasing rapidly or the fog is too dense to continue, the DRIVER MUST pull off the road into a safe parking area and wait for the fog to lift."
  - Evidence is 14.11, 14.13, 14.27, 14.36.
  - The note records the plain command of 14.11/14.36 and 14.27's softer "try to position your vehicle in a safe parking area". This is the a0 M9 form.
- **COND-09 merged into COND-05 (blowing snow or whiteout).** This reverses a2 S2-101; the split had given both rules the same force anyway.
  - COND-05 now reads "…AND visibility is decreasing rapidly or is near zero, the DRIVER MUST look for an opportunity to pull off the road into a safe parking area, and wait for conditions to improve."
  - Evidence is 14.63, 14.73, 14.81.
  - The note quotes 14.73's "Try to … if possible".
- **LOC-18 merged into LOC-17 (railway tracks).** a3 S3-001 had split 8.16 by strength, but after b2 S2-012 both halves were ADVICE.
  - LOC-17 ("SHOULD NOT stop in the middle of the tracks") keeps the handbook's main wording.
  - Its note gives 8.16's example: make sure there is enough room to cross completely before starting.
- **Renumbered**, with every note reference updated: LOC-19 → LOC-18; COND-10 → COND-08; COND-11 → COND-09; COND-12 → COND-10.
- **Splits checked and kept**, because they are not the same rule at two strengths:
  - different actions: PAR-10, PAR-11, RS-11, RS-12, PULL-09;
  - different situations: OUT-07, OUT-08, OUT-09, PULL-08, and COND-05 (snow) vs COND-02 (fog);
  - a MUST and advice within one sentence, as in overtaking a0 M6: COND-06 and COND-08 (old COND-10).
- **Result:** 94 rules, 13 vocabulary terms. The principle is recorded in `allow_list.md` and `error_set.md`.
