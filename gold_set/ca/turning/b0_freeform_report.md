# Freeform error check: `gold_set/ca/turning/a3_aggregate.json`

Source: `corpus/ca` · Prompt: `prompts/formal-rules` (system.md, task.md, schema.json) · Topic: turning ("turning (right turns, left turns and U-turns, at intersections and elsewhere)", `drbench/prompts.py`)

Quotations from the handbook are given as `id`: "text", and some are trimmed with "…".

**What was checked**

- Each of the 85 rules was read against the text of its cited blocks. That includes every block round a added: `10.88`, `10.111`, `10.142`, `10.146`, `10.150`, `10.152`, `10.154`, `12.6`, `12.8`, `12.11`, `12.45`, `12.61`, `12.92`, `12.100`, `12.129`, and the list intros added at a0 C1.
- The rule set was read as a whole for conflicts and gaps caused by round a's fixes:
  - a0 M1, a2 S2-035, a3 S3-007: the lane rules and their exceptions (signs or arrows, one-way streets, the T-intersection center lane);
  - a0 M2: the stop limited to a red light, a red arrow or a stop sign (RT-05, LT-04), against SIGNL-01, SIGNL-02, SIGNL-03 and RT-11;
  - a0 M3: the stop and yield steps moved into the conditions of SIGNL-01, SIGNL-03 and SIGNL-05;
  - a0 M4, M8: the restrictions rewritten as MUST or MUST NOT (CTL-01, CTL-02, BIKE-01, BIKE-06);
  - a3 S3-004: YLD-01 widened to every pedestrian crossing the road, against YLD-02, YLD-04, CTL-06 and SIGNL-01.
- Round a's conventions were checked across the whole set. No MAY ONLY remains. No AND and OR are mixed in one clause. Signs are named by their meaning, with their legends in the notes. Every list item is cited with its intro, and no heading is cited. Every rule id named in a note exists. BICYCLIST, LARGE VEHICLE and DRIVER are used in capitals where the defined meaning is meant.
- Rules removed as out of scope at a0 (S1–S5) were not raised again. The a3 findings that asked for them back were rejected.
- Past triages were applied: this scope's a0–a3 reports, the CA overtaking and MTO turning `allow_list.md` and `error_set.md`, and the reviewer principles (add as few rules as possible; one concept stated in two places is one rule, at the stronger wording; actions only a human can carry out are out of scope).
- The stage-1 format check passes on the input (a3).

**Result:** 85 rules in 12 groups and 19 vocabulary terms. There are no major findings and 4 minor ones, all in notes. Round a's fixes are consistent with each other:
- every start-lane and end-lane rule has the exceptions that its general or sibling rule has;
- the red-light stop in RT-05 and LT-04 matches the permissions in SIGNL-01, SIGNL-03 and RT-11;
- every MAY rule's preconditions are in its condition.

No settled finding needed to be raised again.

**Triage:** every finding was triaged by the reviewer, who accepted each proposed triage. Fixes were applied to `b0_freeform.json`, which started as an exact copy of `a3_aggregate.json`.
- Only notes changed (SIGNL-09, LT-14, CTL-01, YLD-02). No rules were added, removed or renumbered: 85 rules and 19 vocabulary terms.
- The stage-1 format check (`check_format.py b0_freeform.json --handbook ca`) passes with no errors.
- By reviewer decision, the refinement ends here: `b0_freeform.json` is frozen as `gold_set.json`, and b1–b3 are not run.

Severity: **Major** means the rule says something the handbook does not, misstates its strength, contradicts another rule, or breaks the grammar or vocabulary contract. **Minor** covers citation, wording, vague-term, consistency or note issues.

---

## Major

None.

---

## Minor

### m1. SIGNL-09's note lists only the four general lane rules (TURN-SIGNL-09)
"Exception to the lane rules TURN-RT-01, TURN-RT-07, TURN-LT-01 and TURN-LT-06." a2 S2-035 gave the same sign and arrow exception to RT-08, LT-09, LT-10, LT-12 and LT-13, so the note now leaves out five of the rules it is an exception to. LT-14's note, by contrast, was updated at a3 S3-007.
- Fix: "Exception to the lane rules TURN-RT-01, TURN-RT-07, TURN-RT-08, TURN-LT-01, TURN-LT-06, TURN-LT-09, TURN-LT-10, TURN-LT-12 and TURN-LT-13."
- Confidence: high.
- **Triage: fixed as proposed** (MTO turning `error_set.md`, "A missing link to a related rule").

### m2. LT-14's note describes the diagram twice (TURN-LT-14)
The note starts "The diagram shows the center-lane car turning either way while the left lane turns left and the right lane turns right." a2 S2-040 then appended "The diagram 10.155 shows a three-lane one-way street; the center lane is the middle of the three." The two sentences describe the same figure, with the exception sentence between them.
- Fix: "The diagram 10.155 shows a three-lane one-way street: the left lane turns left, the center lane (the middle of the three) turns either way, and the right lane turns right. Exception to the start lanes of TURN-RT-01, TURN-RT-07, TURN-LT-01 and TURN-LT-12."
- Confidence: high.
- **Triage: fixed as proposed.**

### m3. CTL-01's note puts "that description" after an unrelated sentence (TURN-CTL-01)
"10.56 says to use the center left turn lane… it is not a regular traffic lane or passing lane. TURN-CTL-02 limits how far the DRIVER may drive in it. The prohibition is inferred from **that description** of the lane." a2 S2-044 appended the last sentence, so "that description" now follows the CTL-02 sentence. The referent is unclear (MTO turning `error_set.md`, "A referent that is unclear").
- Fix: "10.56 says to use the center left turn lane to prepare for and make a left turn or U-turn, and that it is not a regular traffic lane or passing lane; the prohibition is inferred from that description. TURN-CTL-02 limits how far the DRIVER may drive in it."
- Confidence: high.
- **Triage: fixed as proposed.**

### m4. YLD-02 and YLD-01 now overlap on pedestrians, with no link (TURN-YLD-02, TURN-YLD-01)
Since a3 S3-004, YLD-01 has the DRIVER yield, when turning, to every PEDESTRIAN crossing the road. YLD-02 ("…check for PEDESTRIANS and give the RIGHT-OF-WAY to any PEDESTRIAN, and to any approaching vehicle…") states the pedestrian part again for left turns at an intersection (12.97). The two rules agree, and the overlap is the handbook's own (12.97 vs 10.105, 12.45, 12.129). Neither note mentions the other. The other rules that touch pedestrian yielding (SIGNL-01, CTL-06, RT-11) already point to YLD-01.
- Fix: YLD-02's note adds "TURN-YLD-01 requires yielding to PEDESTRIANS on every turn." No change to either statement.
- Confidence: medium.
- **Triage: fixed as proposed**, by a note only (fewer rules; YLD-02 keeps its approaching-vehicle duty, which YLD-01 does not have).

---

## Checked and found correct
- **The lane rules.** The T-intersection exception reads the same in RT-01, LT-01, RT-07 and LT-12 ("the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street"). Each cites `10.154`.
  - The sign and arrow exception is on every start-lane and end-lane MUST rule: RT-01, LT-01 and LT-06 have it in the action or UNLESS, RT-07 in the action, and RT-08, LT-09, LT-10, LT-12 and LT-13 in the UNLESS. Each cites `10.142`.
  - The one-way permissions (RT-09, LT-11) are excepted by RT-07 and LT-06, and RT-08 still holds the one-way start lane.
- **The red-light rules.**
  - RT-05 and LT-04 require the stop at a red light, a red arrow or a stop sign.
  - SIGNL-01 and SIGNL-03 permit the turn on red only once the DRIVER has stopped and yielded. SIGNL-02 forbids turning at a red arrow until a green light or green arrow appears.
  - RT-05's dedicated-lane exception now applies only where the right curb has no light or sign, which is exactly when RT-11 permits the turn without stopping and RT-12 does not apply.
- **Strength.**
  - Every REQUIREMENT rests on "must", "may not", "illegal", a regulatory sign or a red-light meaning: RT-05, LT-04, RT-12, SIGNL-02, SIGNL-07, SIGNL-08, SIGNL-10, UT-06, YLD-01, YLD-03, YLD-04, YLD-05, BIKE-01, BIKE-04 and BIKE-06.
  - Where two passages differ in strength, the stronger is recorded and the note says so: SIG-01, SIG-02, CTL-02, SIGNL-02 and YLD-01.
- **The out-of-scope removals hold.** No rule prescribes a hand position, hand signal, head movement or a cyclist's own check. The two that mention them (GEN-03, BIKE-04) do so only in the note.
- **Vocabulary.**
  - All 19 terms are used.
  - The shared terms match the CA overtaking gold set: DRIVER, BICYCLIST, CROSSWALK, INTERSECTION, ROUNDABOUT, CENTER LEFT TURN LANE, LIGHT RAIL VEHICLE and LARGE VEHICLE.
  - No definition builds in a rule.
