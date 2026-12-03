# Allow list: reported "errors" that are not errors

Kinds of finding that were rejected or ignored at triage while building the parking gold set (steps a0–a3, b0–b3 and the final check c0). A future finding of one of these kinds can be rejected by pointing here.

The frozen gold set is `gold_set.json` (90 rules), a copy of `c0_freeform.json`. c0 renumbered DOOR (DOOR-03 → DOOR-02, DOOR-04 → DOOR-03, DOOR-05 → DOOR-04) and COND (COND-02 … COND-10 → COND-01 … COND-09), and removed the SNOW group. Ids below are as they were at the step cited.

Examples give the step and finding id: a0 = `a0_freeform_report.md` (M = major, other letters minor), a1 = `a1_format_report.txt`, S2 = `a2_atomic_report.md`, S3 = `a3_aggregate_report.md`. The b steps (b0 … b3) use the same naming. Rule ids are as they were at that step. b3 renumbered COND and LOC after the merges (see b3's last section).

The general rulings of the overtaking `gold_set/mto/overtaking/allow_list.md` apply here too and are cited as "overtaking". This file lists the ones that came up for parking, and the parking-specific ones.

The companion list of confirmed error types is `error_set.md`.

## Strength: one rule, the stronger wording, the weaker in the note

- **Two passages state the same rule at different strengths:** keep one rule, record the stronger wording, and say in `note` how the weaker passage words it. A finding that asks to split such a rule by strength, or to lower it to the weaker wording, is rejected. (Reviewer decision, recorded after b3; extraction prompt: "record the stronger wording and say so in note".)
  - Kept as one rule: RS-03 (11.47 "should" vs 29.177's command), PULL-07 (13.97 "should" vs 13.115), COND-02 (14.11 "tips you should follow" vs 14.36), ACC-01 ("never" plus the regulatory sign).
  - Merged back after b3: COND-02 (fog: 14.27's "try to"), COND-05 (whiteout: 14.73's "Try to … if possible") and LOC-17 (8.16). These reverse a2 S2-097, a2 S2-101 and a3 S3-001.
- **It is a split, not a strength question, when the parts differ in action or situation.** Such splits stay.
  - Different actions: PAR-10 vs PAR-05, PAR-11 and RS-11 (what to do in the exception case), RS-12 vs RS-03, PULL-09.
  - Different situations: OUT-06/07, OUT-02/08 and OUT-04/09 (roadside stop vs parallel-parking space), PULL-08 (freeway only), COND-05 (snow) vs COND-02 (fog).
  - One sentence holding a MUST and advice: COND-06 (MUST stop) and COND-08, old COND-10 (SHOULD stop off the road), as in overtaking a0 M6.
- **"Try to …" is a plain command** (INSTRUCTION), with the hedge kept in the action or note.
  - a2 S2-101.

## Writing and grammar

- **A positive and a negated phrase in one MUST action, positive first** ("MUST … PARK, and not PARK on the shoulder"; "MUST stop behind the BIKE BOX and not stop in the BIKE BOX").
  - a2 S2-013 (LOC-12), a2 S2-053 and b2 S2-028 (PAR-09; reworded to this form in a0 G2), b2 S2-010 (LOC-16). Overtaking a0 M3.
- **Alternatives joined by a lowercase "or" inside one fact of an AND chain.**
  - a2 S2-047 (PAR-07), S2-098, S2-107, S2-111; b2 S2-053. Overtaking a0 G1.
- **MUST NOT … UNLESS for a check-then-act step.**
  - a0 G1 (PAR-07 form, accepted in a2).
- **Lowercase "must" in a condition is not an error to keep, but rewording it is cheap.** It was reworded wherever found (a2 S2-008, S2-123; b0 m1), so a new finding of it is fixed, not argued.

## Vocabulary

- **Lowercase forms of vocabulary terms are not bound by the definition.** Lowercase "parked", "parking", "stopping", "standing" and "blind spot" keep their everyday meaning.
  - a0 M1 (the lowercase "parked" in GEN-02 to GEN-04 and DOOR-01 to DOOR-03 is deliberate), a2 S2-036, S2-038, S2-080, b2 S2-002, b3 S3-007. Overtaking a0 V3.
- **PARKED is covered by the PARK entry.** The format check's check 7 cannot see this, and keeps reporting it.
  - a1 check 7, a2 S2-059, S2-083, b2 S2-032.
- **"P" for the gear-selector position.** It avoids confusion with the vocab term PARK.
  - a1 (SEC-01, RS-07), a2 S2-074.
- **The PARK definition itself** (from the no-parking caption 18.17-c, loading and unloading excepted) is settled. A finding is rejected unless it brings new evidence, as b3 S3-011 did.
  - a2 S2-010, b2 S2-009. Reopened with new evidence in b3 S3-011 (stops required by traffic).
- **Loading and unloading at an accessible space is allowed by PARK's meaning.** The 18.23 sign is the no-parking symbol with BY PERMIT ONLY.
  - a2 S2-024 (note added), b2 S2-016.
- **Definitions follow the overtaking ones where the term is shared** (DRIVER, EMERGENCY VEHICLE), and are not stretched to cover every case.
  - b2 S2-066. Overtaking S3-010.
- **A sign may be named by its meaning**, with its appearance in the note; it needs no vocabulary entry.
  - a2 S2-018, S2-019, S2-021, S2-022, S2-027; b2 S2-015, S2-018. Overtaking S2-036.

## Citations

- **The block that introduces a list stays cited with each list item.** This includes 11.30 for 11.35/11.36, 11.2, 11.44, 11.51, 13.54, 13.110 ("Tips to remember"), 14.13, 14.63, 22.96 and 23.35.
  - a2 S2-003, S2-032, S2-121; b2 S2-004, S2-021, S2-060. Overtaking a0 C1, S2-088.
- **Road-test step blocks (29.x) are cited without their `<p>` lead-in** (29.169, 29.232, …), as the overtaking set cites 29.104.
  - a0 C1 triage.
- **A caption mentioned only in a note needs no citation** (Diagram 2-13, 2-53).
  - a2 S2-015, S2-062, S2-063. Overtaking a0 C2.
- **No "stated on two pages" note is needed when a road-test block repeats the page-11 wording.** The citations show both sources.
  - a2 S2-067, S2-070 to S2-076; b2 S2-034 to S2-036.
- **No penalty inferred unless the handbook links it to the rule.** Permit misuse (11.24) is a different offence from parking without a permit. 13.117's penalty is for not stopping at all, not for where the driver stops.
  - a0 C3, a3 S3-004, S3-005, b3 S3-001. Overtaking a0 C6.

## Conditions and exceptions

- **Exceptions that resolve a conflict with another rule stay**, with the other rule's blocks cited and the note saying the exception is inferred. A finding that only says "not stated in the cited block" is answered by adding the citation, not by removing the exception.
  - b2 S2-003, S2-005, S2-006, S2-007, S2-055 (GEN-02, GEN-04, LOC-01, LOC-02, PULL-04; exceptions from a3 S3-007 to S3-010, b0 M1, b3 S3-006).
- **The "right-hand side" frame of 11.30** need not be in the parallel-parking conditions: the steps are relative to the curb.
  - a2 S2-042, S2-045, S2-051, S2-057; b2 S2-023 to S2-025.
- **Intended overlap between a MUST with an exception and a separate rule for the exception case** (RS-02/RS-11, PAR-10/PAR-11, PULL-07/PULL-09).
  - a2 S2-066, S2-082; b2 S2-030; b3 S3-010.
- **The SEC-01 vs 29.248 manual-transmission difference** stays in the note; 29.248 stays uncited.
  - a0 M6, a3 S3-011, b3 S3-008, b2 S2-031.
- **The ROADSIDE STOP exception in SEC-01** stays.
  - a0 M1, a2 S2-058.

## Notes

- **A note may name another rule.**
  - a2 S2-079, b2 S2-013. Overtaking b2 S2-030.
- **The note need not list the other rules in the same block.**
  - a2 S2-029. Overtaking S2-002.
- **A note that already says what the finding asks for.**
  - a2 S2-066, b2 S2-030, S2-057.
- **Vocabulary definitions are not repeated in notes** (STAND's and PARK's loading exceptions in SIGN-03 and SIGN-04).
  - a0 N2, a2 S2-020.

## Duplicates the judge could not see

- **The atomic judge sees one rule at a time.** A finding whose fix would add a rule that already exists is answered with a note link, if useful, not a new rule.
  - a2 S2-005 (LOC-02), S2-012 (LOC-09), S2-031 (DOOR-01), S2-102 (LOC-15); b2 S2-033 (RS-10). CA a2 S2-041.

## Re-raising a settled triage

- **A finding that asks to undo an earlier decision is rejected unless it gives new evidence.**
  - Rejected: a2 S2-034 and b2 S2-022 ("stopped" in DOOR-04, a0 M1); b2 S2-017 (ACC-02 "stop", a2 S2-026); b2 S2-044 (COND-01 rest-stop wording, a2 S2-095); a2 S2-008 and b2 S2-008 (LOC-02 "pull over", a2 S2-007); a3 S3-005 and b3 S3-001 (a0 C3); b3 S3-005 (a0 M8).
  - Accepted, on new evidence: b3 S3-011 (PARK definition), b2 S2-037 (OUT-02 gear wording, reversing b0 m5), b2 S2-005 (GEN-04's fog exception).

## Scope (parking)

The topic is parking, stopping and standing a vehicle, and where each is not allowed.

- **In scope, by reviewer decision in a0 M10:**
  - where to stop for emergency vehicles and police (PULL group);
  - stopping off the road after a vehicle failure (stuck pedal, headlights, blowout, minor collision);
  - the bike box.

  Snowmobile stops on trails were ruled in at a0 M10.7, but ruled out at c0 X1 (see below).
- **Kept by reviewer decision at c0, although close to the human-only test:**
  - getting out through the door away from traffic on the freeway (15.10; c0 X4, DOOR-05, now DOOR-04);
  - not leaving children or animals in a parked vehicle (11.12; c0 X5, GEN-03).

  A finding that calls either out of scope is rejected.
- **In scope, found by the checks:** other "where not to stop" rules: railway tracks (8.16), roundabouts (9.51), missed freeway exit (12.27); and the door away from traffic on the freeway (15.10).
  - a3 S3-001, b0 m4, b3 S3-002, S3-003.
- **Findings that call those rules out of scope are rejected.**
  - b2 S2-011, S2-058, S2-061, S2-065; a2 S2-105 and b2 S2-050 (emergency-handling steps kept with their stop).
- **Out of scope:**
  - **Snowmobiles:** stopping or parking on a trail (30.98).
    - Reviewer decision at c0 X1, reversing a0 M10.7. DRIVER's definition went back to "…on the road".
  - **Human-only rules:** the trigger is a condition that affects only a human driver, or the action is a human body technique. A driving model cannot act on these.
    - Drowsiness (13.27–13.36; c0 X2, COND-01).
    - The Dutch reach, opening the door with the right hand (11.10; c0 X3, DOOR-02).
  - **Human-only steps inside a kept rule** are moved to the note, and the rule stays. A stuck pedal and failed headlights are vehicle failures; lifting the pedal with the foot and checking the switch by hand are human steps.
    - c0 X6 (COND-06, COND-10), c0 X7 (COND-07).
  - **Kept, because the model can do them:** releasing the throttle ("take the foot off the gas pedal"), securing and locking the vehicle, and mirror, blind-spot and look-around checks. LOC-12's "wishes to watch an animal" stays, as a passenger's request.
    - c0, "Screened and kept".
  - **Traffic-control stops:** the duty to stop at all for an emergency vehicle (13.91), a school bus (8.32), or signals and signs.
    - b0, a3 S3-004, b2 S2-051.
  - **Instructions an autonomous driving model cannot act on:** stay in the vehicle (13.59, 5.21, 15.11).
    - a0 M10.3.
  - **Lighting while driving:** parking lights instead of headlights, 4.68.
    - a0 scope (GEN-05 removed).
  - **The rest:** being stranded in severe weather (14.82, a0 M10.6); manual downshifting and coasting (29.175, a0 M10.8); manual gear shifting while accelerating (a2 S2-090, b2 S2-041); the advice not to drive when drowsy (b2 S2-045).

## Too minor to act on (final check)

Ignored at c0 by reviewer decision. A future finding of the same kind can be ignored.
- **A vague phrase left unlisted where a sibling rule lists it:** OUT-04's "the way is clear of vehicles and cyclists" (c0 m1).
- **A MAY rule that overlaps a narrower MUST NOT without a note linking them:** ACC-03's permission to STAND vs ACC-02's pick-up and drop-off limit (c0 m2).
- **A title that names less than the condition does:** PULL-07 and PULL-09 say "police" while the conditions say "police officer or other enforcement officer" (c0 m3).
