# Aggregate check (stage 3): gold_set\ca\turning\a2_atomic.json

Judge: openrouter/claude-opus-5.5 · run folder: `runs\20261202-213044-check-aggregate-turning-a3` (request, response, findings.jsonl, triage.csv) · 85 rules, whole corpus · $0.6302

**10 findings** (5 major, 5 minor): 6 coverage, 2 conflict, 2 other.

**Triage:** every finding was triaged by the reviewer, who accepted each proposed triage. Fixes were applied to `a3_aggregate.json`, which started as an exact copy of `a2_atomic.json`. Every statement was rebuilt from its fields.
- No rules were added, removed or renumbered; there are still 85 rules and 19 vocabulary terms.
- Changed: YLD-01 (S3-004), RT-07 and LT-12 (S3-007), and LT-14's note.
- The stage-1 format check (`check_format.py a3_aggregate.json --handbook ca`) passes with no errors.

## Coverage

### S3-001. Hand-and-arm turn signals are not covered

*missing rule* · major · high confidence · rules: TURN-SIG-01, TURN-SIG-02

No rule says when or how to signal a turn by hand. 9.29: "If your signal lights are not functioning, or bright sunlight makes your signal lights hard to see, use the hand-and-arm signals shown in the image below." The table 9.30/9.31 shows LEFT TURN (9.31-f1, left arm straight out) and RIGHT TURN (9.31-f2, left arm bent upward). TURN-SIG-01 only says to "signal the turn" and cites neither the passage nor the figures.

- Fix: Add TURN-SIG-05 "Hand signals for turns": force INSTRUCTION, modal MUST, actor DRIVER, when "preparing to turn AND the vehicle's signal lights are not functioning OR bright sunlight makes the signal lights hard to see", action "signal the turn with the hand-and-arm signal: left arm held straight out for a left turn, left arm bent upward for a right turn", unless "". Evidence ["9.29","9.30","9.31-f1","9.31-f2"]. Add a note that the arm positions rest on the figures.
- **Triage: rejected.** It re-raises a0 S1: hand-and-arm signals are a human body technique a driving model cannot carry out (MTO turning c0 X1; old SIG-05 removed). No new evidence.

### S3-002. Bicyclist turn signals are missing, and TURN-BIKE-04 drops the hand-signal duty

*missing rule* · major · high confidence · rules: TURN-BIKE-04

13.87 requires bicyclists to "Make left and right turns in the same way drivers do, using hand signals and turn lanes." TURN-BIKE-04's action keeps only "using turn lanes" and moves hand signals into the note. 9.32, "Bicyclists may signal a turn with their arm held straight out, pointing in the direction they plan to turn", is not used anywhere in the set.

- Fix: Change the TURN-BIKE-04 action to "make the turn in the same way DRIVERS do, using hand signals and turn lanes". Add TURN-BIKE-07: PERMISSION, MAY, actor BICYCLIST, when "signaling a turn", action "signal with the arm held straight out, pointing in the direction of the turn", evidence ["9.32"].
- **Triage: rejected.** It re-raises a0 S2 and a2 S2-103: cyclists' hand signals are out of scope, and 13.87's hand signals are in BIKE-04's note (old SIG-06 removed).

### S3-003. Bicyclist shoulder check before turning is not covered

*missing rule* · major · high confidence · rules: no rule

13.78/13.81: "As a bicyclist, you must: … Always look over your shoulder to make sure the lane is clear before turning or changing lanes." This is a requirement about turning, and no rule states it.

- Fix: Add TURN-BIKE-08: force REQUIREMENT, modal MUST, actor BICYCLIST, when "about to turn", action "look over the shoulder to make sure the lane is clear", unless "", evidence ["13.78","13.81"].
- **Triage: rejected.** It re-raises a0 S4: the cyclist's own shoulder check tells the driving model nothing it can act on or predict from (old BIKE-06 removed).

### S3-004. Pedestrian yield when turning is narrowed to crosswalks and weakened

*missing condition / strength* · major · medium confidence · rules: TURN-YLD-01

TURN-YLD-01 says only "yield to PEDESTRIANS in a CROSSWALK", with force INSTRUCTION. Other passages are broader and stronger. 12.129: "When there is a pedestrian crossing a roadway with or without a crosswalk, you must use caution, reduce your speed, or stop…". 12.45: "Drivers must yield to pedestrians, even if the Don't Walk light is flashing." 10.114: "Always yield to pedestrians." None of 12.129 or 12.45 is cited.

- Fix: Set force REQUIREMENT. Change the action to "yield to PEDESTRIANS crossing the road, whether or not in a CROSSWALK, including when the Don't Walk signal is flashing". Add 12.129 and 12.45 to the evidence, and note that the stronger wording was recorded.
- **Triage: fixed, without a new rule.** YLD-01 becomes REQUIREMENT, with the action "yield to PEDESTRIANS crossing the road, whether or not in a CROSSWALK". Add `12.45` and `12.129` to the evidence. The note records the stronger wording: "12.45 says drivers must yield to pedestrians, even if the Don't Walk light is flashing; 12.129 says to use caution, reduce speed or stop for a pedestrian crossing with or without a crosswalk; 10.105 and 10.114 give the turning case as a plain command. The stronger wording is recorded." (`error_set.md`, "The stronger of two wordings not recorded".)

### S3-005. Large vehicles swinging wide to turn are not covered

*missing rule* · minor · medium confidence · rules: no rule

13.10: "large vehicles and truck drivers must often swing wide to complete a turn. When you follow a large vehicle, look at its turn signals before you start to pass. It may appear to be turning one direction but instead is swinging wide in the opposite direction in order to turn." No rule covers this. It sits on the boundary with passing, but it is about turning vehicles.

- Fix: Add TURN-USER-04: INSTRUCTION, MUST, actor DRIVER, when "following a LARGE VEHICLE that may be turning", action "look at its turn signals before starting to pass, expecting it may swing wide in the opposite direction to turn", evidence ["13.10"].
- **Triage: rejected.** It re-raises a0 S5: looking at a large vehicle's turn signals before passing is the CA overtaking gold rule PASS-USER-01 (old USER-03 removed).

### S3-006. Steering technique for turns is not covered

*missing rule* · minor · low confidence · rules: no rule

9.14: "Keep your hands in these positions, even when making turns" (push/pull steering). 9.16: "Use this steering wheel method [hand-over-hand] when you turn at low speeds…". 9.23: one-hand steering "When you are turning while backing up… Place your hand at the 12 o'clock position." These are turning instructions on the boundary of the topic.

- Fix: Add TURN-GEN rules: (a) ADVICE or INSTRUCTION, MUST, when "turning at low speed", action "use hand-over-hand steering", evidence ["9.16"]; (b) when "turning while backing up", action "steer with one hand at the 12 o'clock position", evidence ["9.22","9.23"].
- **Triage: rejected.** It re-raises a0 S1: steering hand positions are a human body technique (old GEN-05 to GEN-07 removed).

## Conflicts

### S3-007. The T-intersection center-lane permission clashes with other start-lane rules

*contradiction* · major · high confidence · rules: TURN-LT-14, TURN-RT-07, TURN-LT-12

TURN-LT-14 allows a driver at a T intersection to turn right or left "from the center lane" when turning from a one-way street onto a two-way street (10.154). TURN-RT-07 requires every right turn to "begin and end the turn in the lane closest to the right edge of the road", and its exception covers only one-way to one-way turns. TURN-LT-12 requires a left turn from a one-way street onto a two-way street to "start the turn from the far-left lane". Neither rule excepts the T-intersection case. TURN-LT-14's note names only TURN-RT-01 and TURN-LT-01 as the rules it overrides.

- Fix: Add to the unless of TURN-RT-07 and TURN-LT-12: "OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street". Update TURN-LT-14's note to say it is an exception to TURN-RT-01, TURN-RT-07, TURN-LT-01 and TURN-LT-12.
- **Triage: fixed as proposed.** RT-07's UNLESS becomes "turning from a one-way street onto a one-way street OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street", and LT-12's becomes "signs or arrows indicate that the turn can be made from or end in more than one lane OR the DRIVER is in the center lane at a T INTERSECTION turning from a one-way street onto a two-way street". Add `10.154` to both. LT-14's note names RT-01, RT-07, LT-01 and LT-12. This is the same kind of error as a2 S2-035 (`error_set.md`, "A sibling rule missing the exception its pair has").

### S3-008. Signal distance is worded as 'about' although the handbook says 'at least'

*inconsistent strength/wording* · minor · medium confidence · rules: TURN-SIG-02

TURN-SIG-02 says "start signaling about 100 feet before the turn" and lists "about 100 feet" as vague. 9.34 says "At least 100 feet before you turn", and 10.115 says "100 feet before the turn". Only 10.93 says "about". The rule records the loosest of the three wordings and treats as vague a distance the handbook quantifies as a minimum.

- Fix: Change the action to "start signaling at least 100 feet before the turn" and remove the vague term. Note that 10.93 says "about".
- **Triage: rejected.** It re-raises a0 M5 and a2 S2-003: the commands give "about 100 feet" (10.93) and "100 feet" (10.115), and 9.34's "at least" is advice, recorded in the note. No new evidence.

## Other

### S3-009. Driveway and alley rule extends a general passage and cites its source only in the note

*unsupported inference / missing citation* · minor · medium confidence · rules: TURN-YLD-05

TURN-YLD-05 applies 12.100 ("Entering traffic: … you must proceed with caution and yield to the traffic already occupying the lanes") specifically to driveways, alleys and private roads. The handbook does not say this. The note relies on 13.164, but 13.164 is not in the evidence.

- Fix: Reword the condition to "entering traffic" to match 12.100, or add 13.164 to the evidence and mark the driveway scope as inferred. Consider adding a separate PERMISSION rule from 13.164: "MAY drive on or cross a sidewalk to enter or exit a driveway or alley".
- **Triage: rejected.** It re-raises a0 M9.3 and a2 S2-091, S2-092: the reviewer kept the driveway condition, the note says it applies 12.100's general duty, and 13.164 is named only in the note, which needs no citation (MTO turning allow list).

### S3-010. Self-defined vocabulary ignores handbook definitions

*vocabulary* · minor · medium confidence · rules: TURN-YLD-03, TURN-LT-14, TURN-RT-01

T INTERSECTION is self-defined with empty evidence, although 12.96 describes the through road ("continuing to go straight"). RIGHT-OF-WAY cites only 12.92, but the glossary defines it at 23.6. LIGHT RAIL VEHICLE lumps trolleys with light rail, while the handbook groups trolleys with buses (13.17) and treats light rail separately (13.26).

- Fix: Add 12.96 as evidence for T INTERSECTION and 23.6 for RIGHT-OF-WAY. Narrow LIGHT RAIL VEHICLE to "a light rail vehicle or streetcar running on tracks on public roads", citing 13.22 and 13.27.
- **Triage: rejected.** It re-raises a0 V2 and V5 and a2 S2-088, S2-094: T INTERSECTION is self-defined because no block defines it; RIGHT-OF-WAY cites 12.92 because 23.6 does not define the right itself; LIGHT RAIL VEHICLE follows the CA overtaking gold set.
