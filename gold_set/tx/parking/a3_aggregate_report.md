# Aggregate check (stage 3): gold_set/tx/parking/a2_atomic.json

Judge: anthropic/claude-opus-5-5 · run folder: `runs\20261128-183912-check-aggregate-parking-a3` (request, response, findings.jsonl, triage.csv) · 60 rules, whole corpus · $0.8941

**10 findings** (2 major, 8 minor): 5 coverage, 3 conflict, 2 other.

**Proposed triage:** each finding has a **Proposed triage** line under its fix, following the a0–a2 triages and the rulings of the finished Texas overtaking and turning gold sets. The triage was accepted as proposed. The fix has been applied to `a3_aggregate.json`, which started as an exact copy of `a2_atomic.json`: PARK-GEN-05 is added at the end of its group, so no ids change. Stage 1 on `a3_aggregate.json` passes all 8 checks with no format errors (61 rules, 9 vocab terms).
- 1 finding is proposed for a fix: S3-002, a new rule, PARK-GEN-05 (signal before pulling over to the side of the road).
- 9 findings are proposed for rejection, and 8 of them re-raise an a0 or a2 decision.
- Both major findings are rejected:
  - S3-001 re-raises a0 M5.6.
  - S3-006 reads as a conflict two rules that both apply. DIS-01's note already points to DIS-03.

## Coverage

### S3-001. Breakdown rule to get everyone out of a car that cannot be moved off the road is missing

*missing rule* · major · medium confidence · rules: PARK-BRK-01, PARK-BRK-03

10.51 says: "If you can't get the car off the road, get everyone out of the car and off the road." The set has a breakdown group, but this command appears only in the note of PARK-BRK-01; no rule states it. It is a plain instruction about a vehicle left standing on the road.

- Fix: Add PARK-BRK-05: force INSTRUCTION, modal MUST, actor DRIVER, when "the vehicle has broken down on a HIGHWAY AND the car cannot be moved off the road", action "get everyone out of the car and off the road", unless "", statement "WHEN the vehicle has broken down on a HIGHWAY AND the car cannot be moved off the road, the DRIVER MUST get everyone out of the car and off the road.", evidence ["10.51"].
- **Proposed triage: rejected, no change.** This re-raises a0 M5.6. Getting everyone out of the car is about the people, not the vehicle. The set keeps what 10.51 says about the vehicle: BRK-01's exception and BRK-03's warning devices. BRK-01's note gives the sentence. Low confidence.

### S3-002. Signalling before pulling over or stopping is not covered

*missing rule* · minor · low confidence · rules: PARK-PAR-01, PARK-LEAVE-03

7.3 and 7.9 say "Always signal when you are going to: … Pull over to the side of the road", and 7.13 says "Signal continuously for at least 100 feet before turning or stopping". The set takes 7.6 (pulling away from a parking space) into PARK-LEAVE-03, but not the matching rule for pulling over to stop or park. This is on the boundary of the topic.

- Fix: Add PARK-GEN-05: force INSTRUCTION, modal MUST, actor DRIVER, when "about to pull over to the side of the road to STOP or PARK", action "signal, continuously for at least 100 feet before stopping", statement written in the grammar accordingly, evidence ["7.3","7.9","7.13"].
- **Proposed triage: fix, in a changed form.** Added as PARK-GEN-05, at the end of its group: INSTRUCTION, "WHEN about to pull over to the side of the road, the DRIVER MUST signal continuously for at least 100 feet before stopping.", with evidence ["7.3", "7.9", "7.13"].
  - 7.9 is the item in 7.3's list that matches 7.6, which LEAVE-03 already takes for pulling away from a parking space.
  - 7.13 gives the 100 feet for stopping. The Texas turning gold set takes the same block for turning (IND-01).
  - Note: "Stated in the signaling section: 7.3 and 7.9 say to signal when pulling over to the side of the road, and 7.13 says to signal continuously for at least 100 feet before turning or stopping. Signalling when pulling away from a parking space is PARK-LEAVE-03."
  - Low confidence. The alternative is to leave this rule out of the parking set, but LEAVE-03 already takes 7.6.

### S3-003. Ban on stopping inside a roundabout circle for emergency vehicles not covered

*missing rule* · minor · low confidence · rules: no rule

10.97 says: "do not stop for emergency vehicles in the roundabout circle. Clear the circle first and then pull over for the emergency vehicle." This names a place where stopping is not allowed. It is on the boundary of the topic, between parking/stopping and right-of-way.

- Fix: If it is in scope, add a rule: "WHEN in a roundabout circle AND an emergency vehicle approaches, the DRIVER MUST NOT STOP in the circle" (INSTRUCTION, evidence ["10.97"]). Note that the driver should clear the circle and then pull over.
- **Proposed triage: rejected, no change.** This re-raises the a0 scope. Stops that yielding to an emergency vehicle requires are out of scope, and 10.97 was named there.

### S3-004. Where to stop or move the vehicle after a crash is not covered

*missing rule* · minor · low confidence · rules: no rule

12.9 and 12.19 require stopping "at the scene of the crash (or as close as possible …) without obstructing traffic more than necessary". 12.19 adds that if the crash is on "a main lane, ramp, shoulder, median…" and the vehicles can be driven, "drivers must move their vehicle as soon as possible to a designated crash investigation site … frontage road, the nearest suitable cross street". These are rules about where a vehicle may stop or stand, but they sit on the boundary with the crash topic.

- Fix: If it is in scope, add REQUIREMENT rules for (a) stopping at the crash scene without obstructing traffic more than necessary [12.9, 12.19], and (b) moving drivable vehicles off main lanes and shoulders to a suitable location [12.19].
- **Proposed triage: rejected, no change.** This re-raises a0 M5.10: crash duties (12.19) belong to the all-rules scope.

### S3-005. Other disabled-parking card prohibitions listed with DIS-03 are omitted

*missing rule* · minor · low confidence · rules: PARK-DIS-03

The set includes 8.34 (card use) as PARK-DIS-03 but not its siblings in the same list under "Texas law specifically states". These are 8.35 "You may not lend your windshield identification card to someone else" and 8.37 "You may not make, sell, possess, or display a counterfeit … or alter a disabled parking windshield identification card". Displaying a counterfeit or altered card bears directly on whether parking in the space is lawful.

- Fix: Add PARK-DIS-06 (MUST NOT display a counterfeit or altered disabled parking windshield identification card, REQUIREMENT, [8.32, 8.37]). Optionally add a rule for lending the card [8.35], or note why it is out of scope.
- **Proposed triage: rejected, no change.** This re-raises a0 M5.9. These rules govern the card, not where a vehicle is parked. DIS-01's exception already needs a state-issued card, which a counterfeit or altered card is not.

## Conflicts

### S3-006. Disabled-space exception allows any card holder to park, which DIS-03 forbids

*exception clash* · major · medium confidence · rules: PARK-DIS-01, PARK-DIS-03, PARK-DIS-02

PARK-DIS-01 lets the driver park in a disabled space "UNLESS the vehicle has a disabled license plate or a state-issued disabled parking windshield identification card". Under that wording, a driver who has the card but is not carrying its holder may park. PARK-DIS-03, from 8.34, says "You may not use a disabled parking windshield identification card unless transporting the disabled person to whom it was issued." Read alone, DIS-01 permits what DIS-03 forbids. The card condition is also worded three ways across the rules: "has" a card (DIS-01), a card "is visible" (DIS-02, from 8.38), and "use the card" (DIS-03).

- Fix: Change PARK-DIS-01 unless to: "the vehicle has a disabled license plate OR a state-issued disabled parking windshield identification card is displayed AND the DRIVER is transporting the disabled person to whom the card was issued". Add a note that the card condition comes from 8.33 together with 8.34, and cite 8.34. Align the card wording in PARK-DIS-02 with this.
- **Proposed triage: rejected, no change.** The two rules keep 8.33's and 8.34's own words, and both apply. A driver who parks in the space with the card while not transporting its holder is using the card, which DIS-03 forbids. DIS-01's note already points to PARK-DIS-03 (a0 N2). Each rule keeps its block's wording of the card: "has" in 8.33, "is visible" in 8.38, "use" in 8.34. In the Texas turning gold set, a situation that a sibling rule covers is linked by a note, not merged into the first rule. Medium confidence.

### S3-007. Vocabulary verb STOP used as part of the noun "stop sign"

*inconsistent terms* · minor · high confidence · rules: PARK-NPS-04

STOP is defined as "To bring the vehicle to a halt, even momentarily." PARK-NPS-04 writes "any flashing signal, STOP sign, yield sign". That uses the defined verb as part of a sign's name, which its definition does not fit.

- Fix: Write "stop sign" in lower case in PARK-NPS-04's when and statement.
- **Proposed triage: rejected, no change.** Same as S2-033 (a2), following the a1 ruling.

### S3-008. Overlapping curb-distance rules; PAR-08 drops "or edge of the road"

*duplicate* · minor · medium confidence · rules: PARK-PAR-05, PARK-PAR-08, PARK-PAR-06

PARK-PAR-08 ("PARK the vehicle 6 to 18 inches from the curb" for any parallel parking) covers most of PARK-PAR-05 (right-hand wheels within 18 inches on a two-way roadway). PAR-08 measures from "the curb" only, although 8.49 says "Do not park more than 18 inches from the curb or edge of the road". As a result, PAR-08 says nothing where there is no curb. Also, 8.48 states the 18-inch rule for any parking on a two-way roadway, but PAR-05 limits it to "WHEN PARALLEL PARKING".

- Fix: Change PAR-08's action to "PARK the vehicle no more than 18 inches from the curb or edge of the road, and at least 6 inches from a curb". Keep PAR-05 for the two-way right-hand-wheels case with when "PARKING on a roadway that allows two-way traffic". Add notes explaining how the two rules relate.
- **Proposed triage: rejected, no change.** This re-raises S2-063 (a2), decided this round. Only 16.109 gives the 6-inch minimum, and it defines PARALLEL PARKING against the curb. PAR-05 holds 8.48's limit from the edge of a two-way roadway, and PAR-08's note gives 8.49's "curb or edge of the road". PAR-05's condition comes from the heading "Parallel Parking" above 8.48. The Texas overtaking gold set rules that what is taken from the heading above a cited block rests on that heading. The two rules' notes already link them.

## Other

### S3-009. Stated penalty for disabled parking is left out of the penalty field

*missing penalty* · minor · high confidence · rules: PARK-DIS-01

8.31 states a penalty: "Illegally parking in a space reserved for individuals with disabilities is a misdemeanor punishable by a fine of $500 to $750 for the first offense … up to $1,250 for five or more offenses." PARK-DIS-01 repeats this only in its note and has "penalty": "". The instructions require the penalty field whenever the handbook states one.

- Fix: Set PARK-DIS-01 penalty to "Misdemeanor: $500–$750 fine for a first offense, rising to $1,250 for five or more offenses; community service for additional offenses."
- **Proposed triage: rejected, no change.** This re-raises a0 P1 and S2-050 (a2).

### S3-010. PARK and STAND are given the same definition

*inconsistent terms* · minor · medium confidence · rules: PARK-NPSS-01, PARK-NPS-01, PARK-HWY-01, PARK-DIS-01

In the vocabulary, PARK is "To leave a vehicle halted, occupied or not, other than temporarily stopping…" and STAND is "To keep a vehicle halted, occupied or not, other than temporarily stopping…". The two definitions are the same in substance. Yet the rules treat the terms as different bans: 8.13 lists places for "park or stand", while 8.21 lists places for "park" only. Several rules also write "STAND idling", which suggests standing means an occupied, engine-running halt, but the definition does not say so.

- Fix: Make the two definitions distinct. For example, STAND: "To halt a vehicle, occupied or not, with the engine idling, other than temporarily to obey signs or signals". PARK: "To leave a vehicle halted, occupied or not, other than temporarily stopping to obey signs or signals." Or note that the handbook does not distinguish them.
- **Proposed triage: rejected, no change.** This re-raises a0 M2 and S2-026 (a2). The handbook does not say how parking differs from standing, so the definitions overlap rather than invent a difference. "stand idling" is the handbook's phrase. 8.31, 8.29 and 8.38 use "stand" without "idling", so STAND cannot mean idling only.
