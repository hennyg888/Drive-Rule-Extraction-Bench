# Aggregate check (stage 3): gold_set/tx/turning/a2_atomic.json

Judge: anthropic/claude-opus-5-5 · run folder: `runs\20261128-173123-check-aggregate-turning-a3` (request, response, findings.jsonl, triage.csv) · 65 rules, whole corpus · $0.861

**9 findings** (3 major, 6 minor): 5 coverage, 3 conflict, 1 other.

**Proposed triage:** each finding has a **Proposed triage** line under its fix. The decisions follow the rulings from the a0, a1 and a2 triages. All proposed fixes have been applied to `a3_aggregate.json`, which started as an exact copy of `a2_atomic.json`: 3 rules changed (SIG-04 and SIGN-09 in their notes only; LT-01's statement rebuilt from its fields). Stage 1 on `a3_aggregate.json` passes all 8 checks with no format errors (65 rules, 10 vocab terms).
- 3 findings are proposed as partly fixed: S3-006 narrows LT-01 to a two-way street (the one real conflict), and S3-001 and S3-007 change only a note (SIG-04, SIG-09). No rule is added, so no ids change.
- 6 findings are proposed as not an error or rejected. Five re-raise settled triages: a0 M7.3, M7.4 and M7.6 (scope), a2 S2-004 with a0 M3 (S3-008), and a0 V3 (S3-009). S3-002's stop line is a general stopping rule outside the turning scope.

## Coverage

### S3-001. Duty to yield to pedestrians when turning on green is not captured

*missing rule* · major · medium confidence · rules: TURN-SIG-04

TURN-SIG-04 only permits turning on a steady green "when it is safe". 6.18 says "Watch for cars and pedestrians in the intersection"; this is relegated to a note. 5.89–5.91 say drivers must give the right-of-way to pedestrians "If the pedestrian has a WALK signal", "If there is not a pedestrian control signal, give the pedestrian the right-of-way on a green light", and "If the light changes after the pedestrian has entered the crosswalk, still give the pedestrian the right-of-way." A driver turning on green crosses those crosswalks. No rule tells the turning driver to yield to them.

- Fix: Add TURN-SIG-11: "WHEN turning on a steady green light AND a PEDESTRIAN is in or entering the crosswalk being crossed with a WALK signal, with a green light where there is no pedestrian signal, or after the light has changed, the DRIVER MUST YIELD the RIGHT-OF-WAY to the PEDESTRIAN." Use force REQUIREMENT and cite 5.87, 5.89, 5.90, 5.91 and 6.18. Also add an INSTRUCTION rule from 6.18 to watch for cars and pedestrians in the intersection when turning on green.
- **Proposed triage: partly fixed.** No new rule. 5.87–5.91 give pedestrians the right-of-way at crosswalks without mentioning turning, and 6.18's "Watch for cars and pedestrians in the intersection" applies to every driver on a green light, not only to one turning: both belong to the all-rules scope, as with 5.21 in a0 M7.4. SIG-04's note misstated the strength of 6.18's plain commands ("advises"); it now reads: "The same block also tells drivers to watch for cars and pedestrians in the intersection and to be aware of drivers racing to beat a red light; these apply to every driver on a green light, not only to one turning." Medium confidence.

### S3-002. Turn-on-red stopping position ignores the stop-line requirement

*missing condition* · minor · medium confidence · rules: TURN-SIG-01, TURN-SIG-02

TURN-SIG-01 and TURN-SIG-02 only require having "stopped before entering the crosswalk or intersection". 6.206 says white stop lines are painted at signals and "Where these lines are present, you are required to stop behind the stop line." 16.138, which TURN-SIG-01 cites, says turning right on red comes "after stopping behind the intersection guides".

- Fix: Change the condition to "having stopped behind the stop line, or where there is none, before entering the crosswalk or intersection" and cite 6.206 in both rules.
- **Proposed triage: not an error, no change.** The condition follows 6.4, the block the permission rests on ("Stop before entering the crosswalk or intersection"). Stopping behind a stop line (6.206) applies to every stop at a sign or signal, not to turning, and belongs to the all-rules scope. Low confidence.

### S3-003. 'Never cut in front of a truck to reach your turn' is not covered

*missing rule* · minor · low confidence · rules: no rule

The section headed 10.128 is "Cutting Off a Vehicle to Reach Your Exit or Turn". Its text, 10.129, says: "Never cut in front of a truck. … Either slow down and exit or stay behind the truck." The heading ties the prohibition to reaching a turn, but no rule states it. This is on the boundary of the topic.

- Fix: Add TURN-USER-10: "WHEN moving over to reach a turn or exit AND a truck is in the target lane, the DRIVER MUST NOT cut into the open space in front of the truck." Use force INSTRUCTION, modal MUST NOT, cite 10.128 and 10.129, and add a note on the reason (it removes the truck driver's cushion of safety).
- **Proposed triage: rejected, no change.** This re-raises a0 M7.3 (out of scope), with no new evidence: 10.129 bans cutting in front of a truck whatever the driver is heading for.

### S3-004. Entering a road from a driveway or alley not covered, though the T-intersection analogue is

*missing rule* · minor · low confidence · rules: TURN-SIGN-12

The set includes TURN-SIGN-12 (stop and yield at a T intersection) on the reasoning that the driver must turn there. 5.21 is the same kind of situation: "When entering or crossing a road, street, or highway from a private road, alley, building, or driveway, you must stop prior to the sidewalk and yield the right-of-way to all approaching vehicles and pedestrians." Entering a road from a driveway normally means turning onto it, yet it has no rule. Placing TURN-SIGN-12, which is not a sign rule, in group SIGN after TURN-SIGN-11 also breaks the grouping and the handbook order.

- Fix: Add a rule: "WHEN entering a road from a private road, alley, building or driveway, the DRIVER MUST stop before the sidewalk and YIELD the RIGHT-OF-WAY to all approaching vehicles and PEDESTRIANS." Use force REQUIREMENT, cite 5.21, and attach the Table 14 penalty. Move it and TURN-SIGN-12 into a right-of-way group such as YLD.
- **Proposed triage: rejected, no change.** This re-raises a0 M7.4 (out of scope) and, for the group, a2 S2-030. The T-intersection analogy does not hold: 5.23 covers only drivers on a street that ends, who must turn (6.90), while 5.21 covers entering or crossing a road, which includes going straight across.

### S3-005. Sign instructions against sudden or sharp turns on slippery surfaces are not captured

*missing rule* · minor · low confidence · rules: TURN-COND-01

Several warning-sign entries restrict turning manoeuvres: 6.76 (slippery when wet) says "Do not suddenly turn, speed up, or stop"; 6.86 (loose gravel) says "Do not apply brakes suddenly or make sharp turns"; 6.96 (ice on bridge) says "avoid … making sharp or sudden movements". The set includes the similar winter turn advice (TURN-COND-01) but omits these. They are on the boundary of the topic, since 'turn' here is a steering manoeuvre.

- Fix: Add rules to the COND group. One example: "WHEN a Slippery When Wet sign is posted AND the road is wet, the DRIVER MUST NOT turn suddenly." Use force INSTRUCTION and cite 6.76 and 6.76-f1, together with 6.266 for the violation. Write parallel rules for 6.86 (MUST NOT make sharp turns on loose gravel) and 6.96 (SHOULD avoid sharp or sudden movements on an icy bridge, ADVICE).
- **Proposed triage: rejected, no change.** This re-raises a0 M7.6 (out of scope): in 6.76 and 6.86 "turn" means steering, and 6.96 speaks of "sharp or sudden movements".

## Conflicts

### S3-006. Left-turn lane rule requires the 'center lane' even when turning left from a one-way street

*contradiction* · major · high confidence · rules: TURN-LT-01, TURN-PROC-06, TURN-LT-07

TURN-LT-01 applies to every left turn: "WHEN preparing to turn left, the DRIVER MUST … move into the center lane." On a one-way road, TURN-PROC-06 requires the "lane closest to the turn", and TURN-LT-07 requires turning "from the left lane". For a left turn from a one-way street these are the leftmost lane, not a center lane. 6.190: "When turning from a one-way road, make sure you move into the lane closest to the turn…"; 7.80: "If you are turning left from a one-way street you should turn from the left lane…". 7.73 and its diagram 7.78 describe a two-way street. Read as written, the rules give incompatible lane positions for the same manoeuvre.

- Fix: Narrow TURN-LT-01's condition to "preparing to turn left from a two-way road". Add a note that left turns from a one-way road are covered by TURN-PROC-06 and TURN-LT-07. Also define or replace "center lane" with "the lane nearest the center line" so it is not confused with the SHARED LEFT-TURN LANE.
- **Proposed triage: partly fixed.** The left-turn steps (7.73–7.77) are shown on a two-way street ([7.78](../../../handbooks/tx/images/p046-02.png)), and the one-way cases have their own rules. LT-01's condition becomes "preparing to turn left from a two-way street", and its note reads: "The left-turn steps are shown on a two-way street (diagram 7.78). From a one-way street, the DRIVER moves into the lane closest to the turn (TURN-PROC-06); TURN-LT-07 gives the left lane." "center lane" stays, with the vague-term explanation set in a0 (vague terms), which names both readings.

### S3-007. Same 'should' wording on the same sign given different strengths

*inconsistent strength* · major · medium confidence · rules: TURN-SIGN-08, TURN-SIGN-09

6.149 (CENTER LANE ONLY sign) says the center lane "should never be used for passing or moving through traffic" and "The only time a vehicle should enter the center lane is at a point…". TURN-SIGN-08 upgrades the first sentence to MUST NOT (REQUIREMENT), reasoning that the sign is regulatory (6.115). TURN-SIGN-09 keeps the second sentence from the same block and the same sign as SHOULD (ADVICE). Either the regulatory-sign argument raises both or it raises neither. The instructions say to keep the handbook's strength, and 6.195 also says "should never".

- Fix: Make the two consistent. The preferred fix is to record TURN-SIGN-08 as ADVICE / SHOULD NOT, keeping the handbook's "should never" wording, and note that the sign is regulatory. Otherwise, raise TURN-SIGN-09 as well and explain the choice in both notes.
- **Proposed triage: partly fixed.** No change of strength; this re-raises a2 S2-024, and the two rules differ for a reason. The CENTER LANE ONLY sign shows what the lane is for (left turns only); using it to pass or drive through goes against the sign, so SIGN-08 records the requirement (6.115). The sign says nothing about where to enter the lane, so SIGN-09 keeps the text's "should". SIGN-09's note now says so: "Stated in two places with the same wording. The CENTER LANE ONLY sign shows what the lane is for, which TURN-SIGN-08 records as a requirement; where to enter the lane is the handbook's advice, which the sign does not show." Medium confidence.

### S3-008. Failure-to-yield penalty and yield duty applied inconsistently across signal rules

*inconsistent modelling* · minor · medium confidence · rules: TURN-SIG-03, TURN-SIG-05, TURN-SIG-06, TURN-SIG-07, TURN-SIG-12, TURN-LT-04

TURN-SIG-05, TURN-SIG-06, TURN-SIG-12 and TURN-LT-04 attach the Table 14 penalty (5.4: "failure to yield the right-of-way to another vehicle … causes bodily injury"). TURN-SIG-03 requires yielding to "PEDESTRIANS and other traffic", which includes vehicles, but leaves the penalty empty. TURN-SIG-07 (6.21: "after yielding the right-of-way to other vehicles and pedestrians") turns the yield duty into a condition of a permission. As a result there is no MUST-yield rule for green-arrow turns and no penalty for them, unlike the parallel signal rules.

- Fix: Add the Table 14 penalty to TURN-SIG-03, worded as applying to failure to yield to vehicles. Add a REQUIREMENT rule: "WHEN turning on a green arrow displayed with a red light, the DRIVER MUST YIELD the RIGHT-OF-WAY to other vehicles and PEDESTRIANS." Cite 6.21, 6.22, 5.2, 5.4 and 5.5.
- **Proposed triage: rejected, no change.** The SIG-03 penalty re-raises a2 S2-004 (no penalty where part of what the rule covers, yielding to pedestrians, has none; the note gives the fine). The green-arrow yield re-raises a0 M3: 6.21 states yielding as the condition of the permission ("can proceed … after yielding"), with no "must", so a MUST rule would raise the handbook's strength.

## Other

### S3-009. U-TURN self-defined though the handbook's glossary defines related terms

*vocabulary* · minor · low confidence · rules: TURN-SIGN-03

The vocabulary defines U-TURN with empty evidence. The glossary defines "turn – vehicle maneuver to change direction to the left or right" (16.164) and "turnabout" (16.165); these are not referenced. No rule addresses U-turns outside the no-U-turn sign, and the set does not note that the handbook gives no other U-turn rule.

- Fix: Add a vocabulary entry for TURN citing 16.164. Add a note to TURN-SIGN-03 that 6.124 is the handbook's only U-turn provision.
- **Proposed triage: not an error, no change.** 16.165's "turnabout" is the manoeuvre for turning into or out of a road or driveway using reference points, not a U-turn; the glossary has no U-turn entry (a0 V3). "turn" is a plain word that task.md does not ask to define, and SIGN-03's note need not say that the handbook has no other U-turn rule.

