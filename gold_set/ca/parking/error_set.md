# Error set: confirmed error types

Kinds of error that were confirmed and fixed at triage while building the CA parking gold set (steps a0–b3).

Examples give the step and finding id:
- a0 = `a0_freeform_report.md` (M = major; C, V, G, P, VT, N = minor)
- a1 = `a1_format_report.txt`
- a2 S2 = `a2_atomic_report.md`, a3 S3 = `a3_aggregate_report.md`
- b0 = `b0_freeform_report.md` (M = major, m = minor)
- b2 S2 = `b2_atomic_report.md`, b3 S3 = `b3_aggregate_report.md`
- c0 X = the human-only scope check in `c0_freeform_report.md`, run after the freeze (2026-12-05)

Rule ids are as they were at that step (see `allow_list.md` for the PAR group's ids at a0).

The companion list of reported errors that were rejected is `allow_list.md`.

## Faithfulness: the rule says something the handbook does not

- **Words added that the handbook does not use.**
  - a0 M3: PARK was defined as stopping "at the side of the road or in a parking space, other than briefly in traffic". With that definition, PROH-12's ban on double parking covered nothing.
  - a0 M8: EMER-07 applied the freeway-only locked doors, seat belt and exceptions (11.57, 17.47, 17.49) to every roadside stop.
  - a2 S2-001: GEN-01's "a bicycle lane runs alongside the DRIVER's lane".
  - a2 S2-055: NOSTP-05's "from an on-ramp".
  - a2 S2-064: EMER-09's "on the freeway shoulder", where 17.42 says "stops working on the freeway".
- **A condition broader than the handbook's rule.**
  - a0 G2: GEN-08 banned leaving children in a vehicle "hot or sitting in the sun". The sun is 16.33's reason, not a second case.
- **A duty kept in situations where the handbook lifts it.**
  - b0 M1: EMER-08 required returning to the vehicle as soon as the DRIVER can, also where 17.49 says it is safer to get out and stay away. EMER-07 already had those situations as exceptions.
- **Part of a handbook phrase left out.**
  - a0 G3: GEN-04 left out how to look (15.25: "out of your side windows. Only turn your head…").
  - a2 S2-009: GEN-06 cited the blind-spot check (15.33) but its action did not have it.
  - b0 m1: GEN-06 then had only the first part of 15.25's method; it now has GEN-04's wording. Since c0 X1, the head-only part of that wording is in both rules' notes.
  - a2 S2-019: PAR-05 dropped 11.10's "Begin turning".
  - a2 S2-021: HILL-02 dropped 11.22's "or in gear for manual transmission".
  - a2 S2-027: CURB-02 tied the duty to a posted limit; 11.31 says "Park for a limited time" and the limit only "may be" posted.
  - a2 S2-031: CURB-04 dropped 11.32's "usually".
- **A trigger reworded away from the handbook's.**
  - a2 S2-002: GEN-01's "about to park", where 10.73 says "Parking".
  - a2 S2-063: EMER-08's "as soon as possible", where 17.46 says "as soon as you can".
  - a2 S2-066: EMER-10's "stopped by a law enforcement officer". The actions are for pulling over.
- **An exception that lifts more of the action than it should.**
  - a0 M6: CURB-05's bus exception also lifted standing and parking. 11.33: "Buses may stop…". It was split into CURB-05 (stopping, with the exception) and CURB-07.
- **A penalty that is not for breaking the rule.**
  - a0 P1: EMER-06's four-hour removal follows from staying on a freeway, not from parking on the pavement. It moved to the note.

## Strength (force and modal)

- **A force and modal pair the table does not allow.**
  - a0 M5: CURB-03 was a REQUIREMENT with MAY ONLY.
- **Plain commands about a road marking recorded as REQUIREMENTs.**
  - a0 M4: the colored-curb rules. 11.28 says only "special parking rules", and the finished CA overtaking gold set records its pavement-marking rules as INSTRUCTIONs.
- **The weaker wording recorded when a stronger one states the same rule.**
  - a0 M7.1: GEN-03's "should signal" (9.33), where 9.28 and the straight-line backing steps (11.16, 11.19) give a plain command.
- **A "should" folded into a MUST action** → a separate ADVICE rule.
  - a0 M7.2: PAR-05's final position, 11.10's "should now be parallel and within 18 inches of the curb" (now PAR-07).
  - a2 S2-024: HILL-04's curb touch, 11.25's "The wheel should gently touch the curb" (now HILL-06).
- **A plain command put under ADVICE's "consider".**
  - a0 M7.4: EMER-11's flashers and waiting in fog (15.145), now EMER-13.
- **"Against the law" applied to a neighbouring command.**
  - a0 M7.3: NOSTP-01 made entering the intersection illegal. 12.100 says that only of stopping or blocking it, and 12.31's "Do not enter" is a different rule.
- **A hedge stacked on ADVICE.**
  - a2 S2-072: EMER-14's "SHOULD consider pulling over". 15.134 says only that "It may be safer to pull over".

## Conditions and exceptions

- **MAY ONLY with the place in its condition, or a condition written inside the action.**
  - a0 M5: CURB-03 ("MAY ONLY stop to load …") and CURB-06 ("MAY ONLY PARK there if …"). CURB-06 became MUST NOT with an UNLESS.
- **Two rules that contradict each other in one situation.**
  - a0 M8: EMER-12 (stay in the vehicle off the freeway) got "UNLESS the vehicle is on a freeway", inferred and stated in the note.
  - a3 S3-005: EMER-01 (flashers required) and EMER-09 (flashers at discretion on a freeway). EMER-01 got the same exception.
  - a3 S3-006: EMER-07's "until help arrives" also covered a law enforcement stop (EMER-10). It now needs an emergency or vehicle trouble.
- **Two cases that overlap, so that one adds nothing.**
  - a0 G1: PROH-10's 20-foot and 15-foot crosswalk distances. The 20-foot case now has "where no curb extension is present", and since a2 S2-046 the note says that this is the reading, not 11.50's words.
- **A fact in a condition or exception with no subject of its own.**
  - a2 S2-003, S2-006: GEN-01's exception, GEN-04's "about to … OR PARALLEL PARK OR …", and EMER-03's "AND cannot get completely off the road".
- **A lowercase modal in a condition.**
  - a2 S2-060: EMER-06's "the DRIVER must stop", now "needs to stop".
  - a2 S2-063: EMER-08's "the DRIVER must get out".
- **A referent that is unclear.**
  - a2 S2-016: PAR-03's "the space to PARALLEL PARK", now "the space in which the DRIVER intends to PARALLEL PARK".
  - a2 S2-057: NOSTP-06's "the INTERSECTION" had no antecedent; the sign is now posted "at an INTERSECTION".
- **An exception narrower than the handbook's.**
  - a2 S2-045: PROH-08's "UNLESS parking is permitted by signs" did not cover leaving the vehicle. 11.48 says "unless permitted by signs".

## Ids, grammar and vocabulary

- **One group with two codes.**
  - a0 M1: PARK-PAR-01 and PARK-PARK-02 to -06 became PAR-01 to PAR-06.
- **A capitalized phrase with no vocabulary entry.**
  - a0 M2: PARALLEL PARKING and PARALLEL PARKED (the term is PARALLEL PARK); HOV (now "high-occupancy vehicle"); NO PARKING (now "a no-parking sign", with the legend in the note).
- **A definition with no source that the handbook leaves undefined.**
  - a0 M3: PARK was removed, so park, stop and stand are all lowercase.
- **A definition that includes details the handbook gives two ways.**
  - a0 V1: SAFETY ZONE's markings (13.18: raised buttons or markers; 13.21: dotted white lines).
- **A vocabulary term in lowercase inside a sign name.**
  - a1: NOSTP-06's "do-not-block-intersection sign" became "do-not-block-INTERSECTION sign".
- **An "or" inside a list of steps that can read as joining the steps.**
  - b2 S2-011: HILL-02's "leave the vehicle in park, or in gear for a manual transmission, and set the parking brake". The alternative to "park" is now in brackets.

## Citations

- **A list item cited without the line that introduces it.**
  - a0 C1: 11.3, 11.22, 11.28, 15.25, 13.35, 12.94, 13.166, 12.103 and 17.42 on the rules citing their items.
  - a2 S2-020: 11.3 on PAR-06.
- **A condition or reading taken from neighbouring steps that are not cited.**
  - a2 S2-015: PAR-03's timing comes from steps 2 and 4 (11.5, 11.8).
  - b2 S2-001: GEN-03's note reads 11.19's "steps 1 and 2" as the traffic check and the signal, so 11.15, the list's first item, is cited.
- **A cited block that does not support the rule.**
  - a0 M7.3: 12.31 on NOSTP-01 (the command not to enter), now named in the note.
  - a2 S2-043: 11.59 and 11.60 (electric vehicle charging) on PROH-07.
  - b2 S2-014: figure 11.21 on HILL-06. It shows the wheels turned away from the curb, not the wheel touching it.

## Vague terms

- **A vague word or phrase kept in the statement but not listed.** This is the most common error.
  - a0 VT2: "safely" (EMER-05), "if needed" (PAR-05).
  - a2 S2-010 "look carefully" (GEN-06), S2-025 "only long enough to pick up or drop off passengers" (CURB-01), S2-027 "a limited time" (CURB-02), S2-031 "usually" (CURB-04).
  - a2 S2-052 "enough room" (NOSTP-02) and "not enough space" (NOSTP-01), S2-059 "where people can see the DRIVER and the vehicle from behind" (EMER-03).
  - a2 S2-063 "as soon as the DRIVER can" (EMER-08), S2-070 "wait for conditions to improve" (EMER-13), S2-072 "when it is safer to do so" (EMER-14).
  - a3 S3-006 "emergency" (EMER-07).
- **A measure with its unit listed as vague.**
  - a0 VT1: "about two feet" (PAR-02), "about a 45-degree angle" (PAR-04).

## Notes

- **The reason for a strength reading left implicit.**
  - a0 N1: the PROH notes now say they are REQUIREMENTs because of the heading "Illegal Parking".
  - a0 M4: the curb notes say 11.3x is a plain command.
- **A note that names the wrong rule, or credits a block with what another rule says.**
  - a0 N2: EMER-01 pointed to EMER-08 for the flashers rule, EMER-09.
  - b2 S2-030: EMER-09's note (from b0 m2) could be read as saying that 9.61 itself excludes the freeway. It is EMER-01's inferred exception that does.
- **An inference or reading not stated in the note.**
  - a0 N3: PROH-12's meaning of double parking.
  - a2 S2-004, S2-005: GEN-03's straight-line backing steps.
  - a2 S2-029: CURB-03's "only". S2-035: CURB-06's sign-marked space, which rests on figure 11.36.
  - a2 S2-046: PROH-10's reading. S2-058: NOSTP-06's "stop in".
  - a2 S2-022: HILL-03's "or", read as the curb and no-curb cases.
  - b2 S2-004: GEN-06 applies 11.12's checks, from the parallel-parking steps, after any parking.
  - b2 S2-031: EMER-10's condition, read from the heading "During a Law Enforcement Stop".
- **A missing link to a related rule.**
  - a0 N4: PROH-13 with EMER-06, HILL-01 with HILL-02.
  - a2 S2-014: PAR-02's signal (PAR-01). S2-061: EMER-06 with EMER-07.
  - a3 S3-006: EMER-05 with EMER-06.
  - b0 m2: EMER-09 back to EMER-01.
  - b3 S3-011: GEN-04 and PAR-03, which both check the blind spots before parallel parking.
- **A reason the handbook gives, left out.**
  - a2 S2-067: EMER-10's signal acknowledges the officer (11.69).
- **A word with no antecedent in the rule.**
  - a2 S2-071: EMER-14's "the storm", which the note ties to 15.129's high winds.

## Granularity

- **A rule whose exception should lift only part of the action** → split.
  - a0 M6: CURB-05 and CURB-07.
  - b0 M1: EMER-08 (exit on the right side) and EMER-15 (return to the vehicle, with 17.49's situations as exceptions).
- **A rule that joins situations with different duties** → split.
  - a0 M8: EMER-07 (on a freeway) and EMER-12 (off it).

## Coverage: rules the set left out

- **A rule shown only by a sign.**
  - a0 M9.1: the EMERGENCY PARKING ONLY sign in figure 12.89, added as PROH-14.
  - a0 M9.3: the DO NOT BLOCK INTERSECTION sign, added as NOSTP-06.
- **A ban on stopping stated outside the parking chapter.**
  - a0 M9.2: "Do not stop unless absolutely necessary" when merging (10.164), added as NOSTP-05.
- **A "safer" statement left out, or used only to lift other duties** → an ADVICE rule.
  - a0 M9.4: pulling over in high winds (15.134), added as EMER-14.
  - b0 M2: getting out and staying away from a vehicle disabled on a freeway (17.49), added as EMER-16.

## Scope: rules a driving model cannot act on

Found after the final check (c0), by reviewer instruction. The gold set guides a driving model, so rules that apply only to a human are out of scope (MTO parking c0 X2, X3 and X6; CA turning a0 S1–S4).
- **A human-only step inside a kept rule.** Move it to the note and keep the rule (CA turning a0 S3, MTO parking c0 X6).
  - c0 X1: GEN-04's and GEN-06's "turning only the head and not the whole body or the steering wheel" (15.25).
