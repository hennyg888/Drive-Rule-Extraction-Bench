# Error set: confirmed error types

Kinds of error that were confirmed and fixed at triage while building the CA turning gold set (steps a0–a3 and b0; the frozen set is `gold_set.json`, 85 rules).

Examples give the step and finding id:
- a0 = `a0_freeform_report.md` (M = major; S, V, C, G, N = minor)
- a1 = `a1_format_report.txt` (no errors)
- a2 S2 = `a2_atomic_report.md`, a3 S3 = `a3_aggregate_report.md`
- b0 = `b0_freeform_report.md` (m = minor)

Rule ids are as they were at that step. a0 renumbered old GEN-08 and GEN-09 as GEN-05 and GEN-06, old USER-04 as USER-03, and old BIKE-07 as BIKE-06.

The CA overtaking and MTO turning `error_set.md` list the same kinds of error for those scopes.

The companion list of reported errors that were rejected is `allow_list.md`.

## Faithfulness: the rule says something the handbook does not

- **A step of the handbook's turn list read as an unconditional duty.**
  - a0 M2 (major): RT-05 and LT-04 required a stop before every turn, including on a green light. The stop is now limited to a red light, a red arrow or a stop sign (12.6, 12.11, 12.61).
- **An advice clause folded into a MUST.**
  - a0 M5 (major): SIG-02's "at least 100 feet" came from 9.34's "should". It now says "about 100 feet", as in the command 10.93.
- **Part of a handbook sentence or qualifier left out.**
  - a2 S2-001 (9.38's "around you"), S2-007 (pedestrians between the vehicle and the curb, 10.92), S2-038 ("(far-left lane)", 10.146), S2-078 (10.129's "approaching you").
- **A condition broader than the source.**
  - a2 S2-005, S2-021: the T-intersection exception left out "onto a two-way street" (10.154).
- **A condition narrower than the source.**
  - a2 S2-083: UT-13 required the sign or reflector cues, which 12.70 says only "may" be present.
  - a2 S2-090: YLD-04's "nearby" came from 12.139's rationale; the right-of-way holds "at all times".
- **A clause left without support after a fix moved its block.**
  - a2 S2-033: LT-07's "not turn the steering wheel" lost its citation when a0 M9.1 moved 10.120 to LT-06.

## Strength (force and modal)

- **A force that does not allow its modal (MAY ONLY on a restriction).**
  - a0 M4 (major): CTL-01 (INSTRUCTION / MAY ONLY) became MUST NOT; BIKE-01 (REQUIREMENT / MAY ONLY) became MUST NOT with the turning exception.
- **A plain command recorded as a permission.**
  - a0 M4 (major): CTL-02's "Enter … within 200 feet" (10.114) became INSTRUCTION / MUST.
- **A right-of-way rule recorded as advice.**
  - a0 M6 (major): YLD-04 became REQUIREMENT; "be careful" moved to the note.
- **The stronger of two wordings not recorded.**
  - a3 S3-004 (major): YLD-01 became REQUIREMENT with 12.45 ("must yield") and 12.129 (with or without a crosswalk).
- **A regulatory sign or red-light stop recorded below REQUIREMENT.**
  - a2 S2-014: RT-05 and LT-04 are now REQUIREMENT.
- **Duties written into a permission's action.** Move the preconditions into the condition (MTO turning gold RT-09; no companion rule, by reviewer decision).
  - a0 M3 (major): SIGNL-01, SIGNL-03 and SIGNL-05.
- **The exceptions of a requirement recast as a separate PERMISSION.** Write the requirement with the topic's exceptions (CA overtaking a2 S2-048, PASS-USER-14).
  - a0 M8 (major): BIKE-07 (now BIKE-06).

## Grammar and wording

- **A second, lowercase modal inside the action.**
  - a0 M7 (major): SIGNL-02's "…and must remain stopped" (CA overtaking a0 M3).
- **AND and OR mixed with no grouping.**
  - a0 M8 (major): SIGNL-04, BIKE-07 (CA overtaking a0 M2).
- **A sign legend or sign appearance written into a statement.** This trips stage 1 checks 7 and 8.
  - a0 G1: SIGNL-01, SIGNL-07, SIGNL-08, SIGNL-10, UT-04, UT-06, UT-13, YLD-03.
- **A lowercase vocabulary term where its defined meaning is intended.**
  - a0 G2: BIKE-04's "drivers".
- **An exception not tied to the action it lifts.**
  - a0 G3: MARK-02's "UNLESS there is a designated opening" became "UNLESS the turn is made at a designated opening".
- **An exception that can never apply.**
  - a2 S2-013: RT-05's "no traffic light or sign requiring a stop" under a red-light condition. It now names the light or sign on the right curb (10.105).
- **An incomplete or subjectless fact.**
  - a0 G4: RAB-03's "changing lanes in OR exiting a ROUNDABOUT".
  - a2 S2-066: "AND has yielded…" in SIGNL-01 and SIGNL-03.
- **Emphasis in the action, not an action.**
  - a0 G6: YLD-04's "especially when driving a hybrid or electric vehicle".
- **A title that does not match the statement.**
  - a0 G5 (SIG-03); a2 S2-034 (LT-08), S2-049 (CTL-05), S2-110 (RAB-03).
- **A referent that is unclear.**
  - a2 S2-018 (RT-09's "any lane"), S2-097 (BIKE-01's "the INTERSECTION"); b0 m3 (CTL-01's note, "that description").
- **A condition whose timing is wrong for the action.**
  - a2 S2-042: LT-15's "turning left" became "preparing to turn left".

## Conflicts between rules

- **A general lane rule with no exception, contradicting the specific turn examples.** Add the handbook's exceptions, inside the action where an UNLESS would excuse too much (MTO turning a0 M7, c0 M1).
  - a0 M1 (major): RT-01, RT-07, LT-01 and LT-06 against RT-09, LT-11, LT-14 and SIGNL-09.
- **A sibling rule missing the exception its pair has.**
  - a2 S2-035 (major): the sign and arrow exception for RT-08, LT-09, LT-10, LT-12 and LT-13.
  - a3 S3-007 (major): the T-intersection exception for RT-07 and LT-12.

## Vocabulary and terminology

- **A shared term defined differently from the CA overtaking gold set.**
  - a0 V1: CYCLIST "on the road" became BICYCLIST, "A person riding a bicycle."
  - a0 V2: CENTER LEFT TURN LANE (which also built in its use), CROSSWALK and LIGHT RAIL VEHICLE.
- **A key term left lowercase and listed as vague, although the CA overtaking gold set defines it.**
  - a0 V3: LARGE VEHICLE.
- **A definition that builds in a rule.**
  - a0 V4: DEDICATED RIGHT TURN LANE's "…and allows a right turn without stopping" (that is RT-11).
- **A definition that does not fit the term's use.**
  - a0 V5: RIGHT-OF-WAY was "The rules that determine…", but every rule gives or respects it as a right.
- **A vocabulary term that clashes with sign names.**
  - a0 V6: YIELD (in "Left Turn Yield on Green" and "STOP or YIELD signs") was removed, as in MTO turning.

## Citations

- **A list item cited without the line that introduces it.**
  - a0 C1, applied to every rule: 10.88, 10.111, 10.56, 10.127, 10.132, 10.32, 10.142, 12.94, 12.103, 13.27, 13.115, and 10.8 for UT-02 (caught while applying C1).
- **The block that states an exception not cited.**
  - a2 S2-016 (major): 10.152 for RT-07's one-way exception.
  - a2 S2-028 (major): 10.146 and 10.150 for LT-06's one-way, three-or-more-lane case.
- **A cited block that does not support the rule.**
  - a2 S2-043: figure 10.62 on CTL-01.
  - a2 S2-054: 10.135 (and its intro 10.132) on MARK-02, a different ban with no opening exception.
  - a2 S2-092: 13.164 on YLD-05.

## Vague terms

- **A vague word kept in the statement but not listed.** As in the other scopes, this is the most common error.
  - a0 ("Vague terms not listed": USER-01, USER-04, SIG-04).
  - a0 M9.1 ("too soon" in LT-06).
  - a2 S2-004 ("about 100 feet"), S2-039 ("any lane that is open"), S2-058 ("another slippery surface"), S2-102 ("in the path toward the turn"), S2-106 ("as close as possible").

## Notes

- **The stronger of two wordings recorded without saying so, or with strength confused for scope.**
  - a0 N1 (SIGNL-02); a2 S2-002 (SIG-01), S2-045 (CTL-02), S2-063 (SIGNL-02).
- **An inference not stated in the note.**
  - a2 S2-023 (RT-01 and LT-01's exceptions), S2-036 (LT-09), S2-044 (CTL-01), S2-047 (CTL-04), S2-060 (GEN-06), S2-071 (SIGNL-08), S2-075 (SIGNL-10), S2-091 (YLD-05), S2-104 (BIKE-05).
- **A note that attributes words to the wrong block.**
  - a2 S2-081: UT-06's "Never" is in 10.132, not 10.133.
- **A diagram's content not described.**
  - a2 S2-037 (LT-09), S2-040 (LT-14), S2-109 (RAB-02).
- **A missing link to a related rule.**
  - a0 N2 and the links added under a0 M1.
  - a2 S2-012, S2-050, S2-052, S2-061, S2-062, S2-070, S2-093.
  - b0 m1 (SIGNL-09, after a2 S2-035 widened the exception), b0 m4 (YLD-02 and YLD-01, after a3 S3-004).
- **A note that repeats itself after an appended fix.**
  - b0 m2: LT-14 described the diagram twice.

## Coverage: rules the set left out

- **A separate step folded into another rule's citation.** Fixed by widening an existing rule, not by a new rule.
  - a0 M9.1: 10.120 (turning the wheel too soon on a left turn) moved from LT-07 to LT-06.
- **A detail shown only in a diagram.**
  - a0 M9.2: the left entry lane for a left turn at a multi-lane roundabout (12.119), added to RAB-02.
- **Entering a road from a driveway, alley or private road.**
  - a0 M9.3: added as YLD-05 (12.100), as MTO turning a0 M8.3.

## Scope: rules a driving model cannot act on

- **A rule that prescribes a human body technique.**
  - a0 S1: steering hand positions (old GEN-05, GEN-06, GEN-07) and hand-and-arm signals (old SIG-05).
- **Another road user's hand signals.**
  - a0 S2: bicyclists' arm signals (old SIG-06).
- **A human-only step inside a kept rule.** Move it to the note and keep the rule (MTO parking c0 X6).
  - a0 S2: BIKE-04's hand signals; a0 S3: GEN-03's "turning only the head".
- **A road user's own action that the model can neither take nor predict from.**
  - a0 S4: the bicyclist's shoulder check (old BIKE-06).
- **A rule from another scope's gold set.**
  - a0 S5: the passing rules USER-03, USER-05 and USER-06 (CA overtaking PASS-USER-01, PASS-SIDE-01, PASS-SIDE-02).

## Consistency with the CA overtaking gold set

- **A matched rule written in a different form from the verified gold rule.** Adopt the gold form (plan: reuse across scopes).
  - a0 M8: BIKE-07 now has PASS-USER-14's form, with the turning exceptions.
  - a0 M4: CTL-01 agrees with PASS-LOC-06 (MUST NOT use the CENTER LEFT TURN LANE to pass).
