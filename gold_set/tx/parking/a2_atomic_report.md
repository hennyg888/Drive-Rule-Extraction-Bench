# Atomic check (stage 2): gold_set/tx/parking/a1_format.json

Judge: anthropic/claude-opus-5-5 · run folder: `runs\20261128-182429-check-atomic-parking-a2` (requests, responses, findings.jsonl, triage.csv) · 60 rules checked, 0 failed calls · $1.4734

**85 findings** (12 major, 73 minor) in 50 rules.

**Proposed triage:** each finding has a **Proposed triage** line at its end. The decisions follow the a0 and a1 triages. Where the same kind of finding came up in the finished Texas overtaking and turning gold sets, their rulings are followed. The triage was accepted as proposed, including the two judgement calls (S2-007 and S2-070). All proposed fixes have been applied to `a2_atomic.json`, which started as an exact copy of `a1_format.json`: 29 rules changed and 1 vocabulary entry (STAND), with every touched statement rebuilt from its fields. Stage 1 on `a2_atomic.json` passes all 8 checks with no format errors (60 rules, 9 vocab terms).
- 33 findings are proposed for a fix, some partly or in a changed form. 52 are proposed as not an error or rejected; most re-raise an a0 or a1 decision without new evidence.
- **STAND idling (19 findings in 17 rules, 4 of them major).** This reopens part of a0 M2. STAND's "with or without the engine idling" has no source, and it lets the rules built on 8.3's, 8.14's and 8.25's "stand idling" drop the word. STAND becomes "To keep a vehicle halted, occupied or not, other than temporarily stopping to obey signs, signals or the like." NPSS-01 to NPSS-08, NPS-01 to NPS-05 and HWY-01 then say "allow the vehicle to STAND idling" (S2-003).
- Of the 12 major findings, 5 are proposed for a fix: S2-013, S2-029, S2-032 and S2-035 (STAND idling), and S2-085 (BIKE-02's STOP gets the 8.12 exception).
- The other 7 major findings are proposed for rejection:
  - S2-007, S2-012 and S2-021 re-raise the a0 ruling that NPSS-01 to NPSS-06 take the heading's "Do Not". This is the one call where the alternative, ADVICE / SHOULD NOT, is also defensible.
  - S2-010 re-raises a0 G1.
  - In S2-044 and S2-046, the lead-in "If you cannot park off the road:" names parking only.
  - S2-067 re-raises the a0 check of the hill diagrams.
- Four a0 decisions are reopened, each for the reason given under its finding:
  - a0 M2: STAND's idling clause (S2-003).
  - a0 VT3: DIS-04's "near an access or curb ramp" (S2-053).
  - a0 M5.1: PAR-08's 6-inch minimum from the edge of the road (S2-063).
  - a0 M1: PAR-02's reason moves to the note (S2-057).
- Some fixes apply beyond the rule named:
  - HWY-03 and HWY-04 get HWY-02's AND for "because" (S2-045).
  - The GEN-02 and GEN-03 notes are both reworded (S2-002, S2-004, S2-005).
- No rule is added or removed, so no id changes. One vocabulary entry changes: STAND.

## PARK-GEN-02: Unattended vehicle: set the brake

> WHEN leaving the vehicle unattended, the DRIVER MUST NOT permit the vehicle to STAND without setting the brake.

### S2-001. Idling-only legal requirement is extended to every unattended vehicle

*scope* · minor · medium confidence

8.42 makes it illegal only to "permit their car to stand idling unattended without … setting the brake". The rule's condition "leaving the vehicle unattended" drops "idling", so the REQUIREMENT force now covers engine-off vehicles too. For that wider case the only support is 8.1: "When you leave your vehicle, turn the motor off, set the parking brake…". That is a plain command (INSTRUCTION), not a legal prohibition. The modal (MUST/MUST NOT) is the same either way, and the note discloses the reading. However, the recorded force and the 'Stated as illegal' note misstate the strength for the non-idling case.

- Fix: Change the note to: "8.42 makes it illegal to leave a car standing idling unattended without setting the brake; 8.1 gives the general command to set the parking brake whenever leaving the vehicle (INSTRUCTION). The rule combines both: it is a legal requirement for an idling vehicle and an instruction otherwise." Alternatively, split the rule into a REQUIREMENT rule with when = "leaving the vehicle unattended AND the engine is idling" (evidence 8.42) and an INSTRUCTION rule for leaving the vehicle (evidence 8.1).
- **Proposed triage: rejected, no change.** Re-raises a0 M3. 8.42 lists what a driver must do before leaving a car standing idling unattended, starting with turning off the engine. So "idling" is the car's state as the driver leaves it, and the brake must still be set once the engine is off. GEN-02's note gives this reading.

### S2-002. One statutory requirement split into a brake-only piece

*completeness* · minor · low confidence

8.42 states one compound duty: "without turning off the engine, locking the ignition, removing the key from the ignition, and setting the brake; and when standing on any grade, without turning the front wheels to the curb". 8.43 then excepts the first three for remote starters. This rule keeps only the brake element. If no sibling rules cover the engine, ignition, key and wheel-turning elements, those duties are lost. If sibling rules do cover them, this is a split of one rule into pieces, which the instructions discourage.

- Fix: Make sure the engine-off, ignition-lock, key-removal and curb-wheel elements of 8.42 are captured, with the 8.43 remote-starter exception attached to the engine, ignition and key elements. Otherwise, mention in the note which rules hold the remaining elements of 8.42.
- **Proposed triage: fix, in a changed form.** The split along 8.43's exception was checked at a0 and stays. GEN-02's note names the other parts of 8.42: the engine, ignition and key are PARK-GEN-03, and turning the front wheels on a grade is PARK-HILL-01.

### S2-003. STAND definition goes beyond its cited evidence

*vocabulary* · minor · medium confidence

The vocabulary entry defines STAND as "To keep a vehicle halted, occupied or not, with or without the engine idling…". Its only evidence is 8.12: "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." That block supports only the exclusion. Nothing shown supports "occupied or not" or "with or without the engine idling". The "with or without the engine idling" part is exactly what lets this rule drop the 'idling' condition of 8.42.

- Fix: Limit the STAND definition to what 8.12 supports. Alternatively, cite the block that defines standing, or leave the evidence empty and mark the definition as self-defined. Do not use the definition to widen 8.42 beyond idling vehicles.
- **Proposed triage: fix, in a changed form.** This reopens part of a0 M2, on new evidence. No block supports "with or without the engine idling": 8.12 does not mention the engine. The clause is also what lets the rules built on "stand idling" drop the word: 19 findings in 17 rules (S2-003, 008, 011, 013, 016, 020, 022, 024, 026, 028 to 030, 032, 034 to 037, 042 and 084). STAND becomes "To keep a vehicle halted, occupied or not, other than temporarily stopping to obey signs, signals or the like.", with evidence ["8.12"]. a0 M2's main point stands: STAND is not defined by itself. Where the handbook says "stand idling", the rule now says it too:
  - NPSS-01 to NPSS-08 (8.3): "PARK, STOP or allow the vehicle to STAND idling" (NPSS-08: "STOP, PARK or allow the vehicle to STAND idling").
  - NPS-01 to NPS-05 (8.14): "PARK the vehicle or allow it to STAND idling, whether occupied or not".
  - HWY-01 (8.25): "PARK or leave the vehicle to STAND idling on the paved part of the HIGHWAY".
  - Unchanged: GEN-02 (S2-001), GEN-03 (already "STAND idling"), NPS-06 (S2-037), DIS-01 (8.31: "park, stand, or stop"), DIS-02 (8.38) and BIKE-01 (8.29).

## PARK-GEN-03: Unattended vehicle: engine off, ignition locked, key removed

> WHEN leaving the vehicle unattended, the DRIVER MUST NOT permit the vehicle to STAND idling without turning off the engine, locking the ignition and removing the key from the ignition, UNLESS the engine was started with a remote starter or other similar device that remotely starts the engine without the key in the ignition.

### S2-004. Setting the brake is dropped from the 8.42 requirement without explanation

*completeness* · minor · medium confidence

8.42 lists four steps: "…without turning off the engine, locking the ignition, removing the key from the ignition, and setting the brake". The rule keeps only the first three. Leaving the brake out may be deliberate, because the remote-start exception in 8.43 covers only "turning off the engine, locking the ignition, and removing the key" and not the brake. But neither the rule nor its note says the brake requirement is recorded elsewhere. A reader using this rule alone could think the brake is not required for an unattended idling vehicle.

- Fix: Add to note: "8.42 also requires setting the brake (and turning the wheels to the curb on a grade); these are not covered by the 8.43 remote-starter exception and are recorded as separate rules." Make sure such rules exist.
- **Proposed triage: fix, in a changed form.** GEN-03's note names the other parts of 8.42: "Setting the brake, which 8.43 does not lift, is PARK-GEN-02; turning the front wheels on a grade is PARK-HILL-01."

### S2-005. Note misstates what 8.1 says

*note* · minor · high confidence

The note says "8.1 gives the same steps as a plain command". 8.1 says "turn the motor off, set the parking brake and remove the key". It does not mention locking the ignition, and it includes the parking brake, which this rule leaves out. 8.1 also applies whenever "you leave your vehicle", not only to a vehicle left idling unattended.

- Fix: Change note to: "Stated as illegal in 8.42. 8.1 gives a related plain command when leaving the vehicle (turn the motor off, set the parking brake, remove the key); the stronger wording of 8.42 is recorded."
- **Proposed triage: fix, in a changed form.** a0 M3's "the same steps" is not exact: 8.1 does not mention locking the ignition. GEN-03's note says "8.1 also says, as a plain command, to turn the motor off and remove the key when leaving the vehicle; the requirement of 8.42 is recorded." GEN-02's note likewise says "8.1 also says, as a plain command, to set the parking brake when leaving the vehicle".

### S2-006. "unattended" is not listed as vague or defined

*vague_terms* · minor · low confidence

The condition "leaving the vehicle unattended" depends on what counts as unattended, for example how far away the driver is or for how long. The cited blocks do not define it, and it is not listed in vague_terms.

- Fix: Add a vague_terms entry: {"term": "unattended", "explanation": "no distance or time given for when a vehicle is unattended"}.
- **Proposed triage: rejected, no change.** Whether anyone is with the vehicle is a fact, not a judgement left to the driver, and the rule keeps 8.42's word. This follows the Texas turning ruling that a fact about the place is not vague. Low confidence. The same applies to HILL-01 (S2-065).

## PARK-NPSS-01: No double parking

> WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER MUST NOT PARK, STOP or STAND the vehicle, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.

### S2-007. Strength raised from the list's 'should not' to MUST NOT

*strength* · major · medium confidence

The sentence that introduces the list item says 8.3: "you should not park, stop, or allow a vehicle to stand idling:". That is ADVICE wording, so the modal should be SHOULD NOT. The rule instead uses force INSTRUCTION and modal MUST NOT, based on the section heading "Do Not Park, Stop, or Stand a Vehicle". A heading is a title, not a second passage stating the rule. It is also not cited, so the stronger wording has no support in the evidence. The only cited text that states the rule is 8.3 with 8.4, and it says "should not". Raising the strength turns advice into an obligation.

- Fix: Set force "ADVICE" and modal "SHOULD NOT". Statement: "WHEN on the road side of any vehicle stopped or parked at the edge or curb of a street, the DRIVER SHOULD NOT PARK, STOP or STAND the vehicle, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like." Note: "The list is introduced with 'you should not' (8.3); the section heading reads 'Do Not Park, Stop, or Stand a Vehicle'." If you keep MUST NOT, cite the heading block and justify it explicitly.
- **Proposed triage: rejected, no change.** This re-raises the a0 ruling (checked and found correct). The section heading "Do Not Park, Stop, or Stand a Vehicle" words the list as a plain command. The stronger wording is recorded (task.md), and the note says so. Headings are not cited (a0 C1). The Texas overtaking gold set rules that what is taken from the heading above a cited block rests on that heading. Medium confidence. The alternative is ADVICE / SHOULD NOT for NPSS-01 to NPSS-06.

### S2-008. STAND drops the handbook's 'idling' qualifier

*vocabulary* · minor · medium confidence

The handbook prohibits allowing a vehicle "to stand idling" (8.3). The rule uses STAND, which the vocabulary defines as halted "with or without the engine idling". This widens the 'stand' part beyond the handbook's wording. The STAND entry also cites 8.12, which does not mention the engine.

- Fix: Change the action to "PARK, STOP or allow the vehicle to STAND idling", or limit the STAND definition to a halted vehicle with the engine idling. Update the statement to match.
- **Proposed triage: fix, in a changed form.** Under S2-003: STAND loses "with or without the engine idling", and the action keeps 8.3's words: "PARK, STOP or allow the vehicle to STAND idling".

### S2-009. Exception extended to STOP without support

*faithfulness* · minor · low confidence

8.12 says: "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." It says nothing about stopping. The rule's UNLESS clause also covers STOP, which the vocabulary defines as halting "even momentarily". The note discloses this as a reading, but the citation does not support it. For PARK and STAND the exception merely repeats their definitions.

- Fix: Keep the note, and state more plainly that 8.12 covers only parking and standing. Applying it to STOP is an inference made so that the rule does not forbid stopping in traffic for a signal.
- **Proposed triage: not an error, no change.** The note already says that 8.12 names parking and standing, and that the exception is read as covering a stop (a0 G1).

## PARK-NPSS-02: Not on a sidewalk or crosswalk

> WHEN on a sidewalk or CROSSWALK, the DRIVER MUST NOT PARK, STOP or STAND the vehicle, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.

### S2-010. Exception is stretched from parking/standing to stopping

*faithfulness* · major · medium confidence

The rule gives the UNLESS exception to all three actions, including STOP. Block 8.12 only says: "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." It does not exempt stopping. Since PARK and STAND are already defined to exclude such temporary stops, the UNLESS clause only has an effect on STOP. That is exactly the part the handbook does not support. As written, the rule lets a driver halt on a crosswalk to obey a signal. The handbook elsewhere (6.203) says to "stop before the crosswalk". The note admits the exception "is read as covering a stop as well", but this is the extractor's reading, not the handbook's.

- Fix: Drop the exception and leave the PARK/STAND definitions to carry the 8.12 carve-out: unless = ""; statement = "WHEN on a sidewalk or CROSSWALK, the DRIVER MUST NOT PARK, STOP or STAND the vehicle." Change the note to: "Per 8.12, temporarily stopping to obey signs or signals is not parking or standing (built into the PARK and STAND definitions); 8.12 does not exempt stopping." Keep 8.12 in the evidence only if the note cites it.
- **Proposed triage: rejected, no change.** This re-raises a0 G1. Without the exception, NPSS-03 would forbid a stop within an intersection to obey a signal. The exception does not let a driver halt on a crosswalk at a signal. Obeying the signal means stopping before the crosswalk (6.203), so a halt on it is not a stop to obey the signal.

### S2-011. STAND definition goes beyond the handbook's 'stand idling'

*vocabulary* · minor · low confidence

Block 8.3 prohibits allowing "a vehicle to stand idling". The STAND entry used here is defined as halting "with or without the engine idling", which widens the prohibition to non-idling standing. The cited blocks do not support that wider meaning.

- Fix: Make the action match the source: action = "PARK, STOP or allow the vehicle to STAND idling". Alternatively, add a note that 8.3 speaks of standing idling, so the wider STAND definition is not taken from this block.
- **Proposed triage: fix, in a changed form.** Under S2-003: STAND loses "with or without the engine idling", and the action keeps 8.3's words: "PARK, STOP or allow the vehicle to STAND idling".

## PARK-NPSS-03: Not within an intersection

> WHEN within an intersection, the DRIVER MUST NOT PARK, STOP or STAND the vehicle, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.

### S2-012. Advice wording turned into an obligation

*strength* · major · medium confidence

The only cited rule text is advice: 8.3: "In the following situations, you should not park, stop, or allow a vehicle to stand idling:". Under the extractor's table, "should not" is ADVICE with modal SHOULD NOT. The rule uses INSTRUCTION / MUST NOT and relies on the section heading "Do Not Park, Stop, or Stand a Vehicle". That heading is a title, not a second passage stating the rule, and it is not cited. Raising the strength on that basis changes the rule's force.

- Fix: Set force to ADVICE and modal to SHOULD NOT. Statement: "WHEN within an intersection, the DRIVER SHOULD NOT PARK, STOP or STAND the vehicle, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like." In the note, say that the section heading reads "Do Not Park, Stop, or Stand a Vehicle" but the rule text itself says "should not".
- **Proposed triage: rejected, no change.** Same as S2-007.

### S2-013. STAND broadens 'stand idling' to standing with the engine off

*vocabulary* · major · medium confidence

8.3 advises against allowing a vehicle "to stand idling". The rule uses STAND, which the vocabulary defines as keeping a vehicle halted "with or without the engine idling". That widens the cited text to standing with the engine off, which 8.3 does not mention.

- Fix: Change the action to "PARK, STOP or allow the vehicle to STAND idling". Alternatively, redefine STAND for this rule so it matches the handbook's "stand idling".
- **Proposed triage: fix, in a changed form.** Under S2-003: STAND loses "with or without the engine idling", and the action keeps 8.3's words: "PARK, STOP or allow the vehicle to STAND idling".

### S2-014. 'temporarily' not listed as vague

*vague_terms* · minor · medium confidence

The exception says "stopping temporarily", but the cited blocks give no limit on how long such a stop may last. The term is not in vague_terms.

- Fix: Add to vague_terms: {"term": "temporarily", "explanation": "no duration given"}.
- **Proposed triage: rejected, no change.** How long the stop lasts is set by the sign, signal or the like, not left to the driver. "or the like" is listed (a0 G1).

## PARK-NPSS-04: Not at a safety zone

> WHEN between a safety zone and the adjacent curb OR within 30 feet of a place on the curb immediately opposite the end of a safety zone, the DRIVER MUST NOT PARK, STOP or STAND the vehicle, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.

### S2-015. The heading that supports the stronger wording is not cited

*citation* · minor · medium confidence

The rule's text, 8.3, says only "you should not park, stop, or allow a vehicle to stand idling", which is ADVICE wording. The rule takes INSTRUCTION / MUST NOT from the section heading "Do Not Park, Stop, or Stand a Vehicle", as its note says. That heading is not in the evidence, so the cited blocks support only SHOULD NOT.

- Fix: Add the id of the section heading "Do Not Park, Stop, or Stand a Vehicle" to `evidence`. If the heading is not accepted as a separate passage, change `force` to ADVICE and `modal` to SHOULD NOT.
- **Proposed triage: rejected, no change.** Same as S2-007: headings are not cited (a0 C1).

### S2-016. STAND is wider than the handbook's "stand idling"

*vocabulary* · minor · low confidence

8.3 forbids allowing a vehicle "to stand idling". The rule uses STAND, defined as halting "with or without the engine idling", which goes beyond what 8.3 says. In practice PARK already covers halting without idling, so the rule's effect barely changes, but the term does not match the source.

- Fix: Write the action as "PARK, STOP, or allow the vehicle to STAND idling", or add a note that the handbook's wording is "stand idling".
- **Proposed triage: fix, in a changed form.** Under S2-003: STAND loses "with or without the engine idling", and the action keeps 8.3's words: "PARK, STOP or allow the vehicle to STAND idling".

### S2-017. The exception uses lowercase "stopping" next to the defined STOP

*vocabulary* · minor · low confidence

The action uses the vocabulary term STOP ("to bring the vehicle to a halt, even momentarily"). The exception then uses lowercase "stopping temporarily" for the same kind of act. A reader may not see that the exception is meant to carve temporary halts out of STOP. 8.12 itself only says such stops are "not considered parking or standing".

- Fix: Set `unless` to "the DRIVER is STOPping temporarily to obey signs, signals or the like", or reword the action so the carve-out applies explicitly to STOP. Keep the note explaining that 8.12 is extended to stopping.
- **Proposed triage: rejected, no change.** This follows the a1 ruling: other forms of the verbs stay lowercase in their ordinary sense, and stage 1 accepts only a term and its plural in capitals. The note says that the exception is read as covering a stop.

## PARK-NPSS-05: Not alongside an excavation or obstruction

> WHEN alongside or opposite any street excavation or obstruction AND stopping, standing or parking there would obstruct traffic, the DRIVER MUST NOT PARK, STOP or STAND the vehicle, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.

### S2-018. Exception for temporary stops is extended to STOP without support

*faithfulness* · minor · medium confidence

8.12 says only: "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." It removes such stops from PARK and STAND, not from STOP. The vocabulary defines STOP as "To bring the vehicle to a halt, even momentarily", so a stop to obey a signal is still a STOP under that definition. The UNLESS clause therefore gives an exemption from the STOP prohibition that the cited blocks do not state. The note admits this is an inference. The clause also repeats what the PARK and STAND definitions already exclude.

- Fix: Keep the exception but word it as an inference in the note, e.g. note: "8.12 exempts temporary stops to obey signs and signals only from parking and standing; applying it to STOP is an inference." Alternatively drop the UNLESS clause and rely on the PARK and STAND definitions, adding a note that 8.12 does not exempt STOP.
- **Proposed triage: not an error, no change.** Same as S2-009.

### S2-019. Defined terms written in lowercase in the condition

*vocabulary* · minor · medium confidence

The condition reads "stopping, standing or parking there would obstruct traffic". These words name the defined terms STOP, STAND and PARK but are written in lowercase, while the action uses the capitalised terms. A reader cannot tell whether the condition uses the defined meanings.

- Fix: when: "alongside or opposite any street excavation or obstruction AND to STOP, STAND or PARK there would obstruct traffic", and update the statement to match.
- **Proposed triage: rejected, no change.** This follows the a1 ruling that other forms of the verbs stay lowercase. The condition keeps 8.8's words.

### S2-020. STAND broadens the handbook's 'stand idling'

*faithfulness* · minor · low confidence

8.3 says "you should not park, stop, or allow a vehicle to stand idling". The rule's STAND is defined as "with or without the engine idling", which covers more than the intro sentence does. 8.8 itself says "stopping, standing, or parking", so the broader reading is defensible, but the difference is not mentioned.

- Fix: Add to the note: "8.3 says 'allow a vehicle to stand idling'; 8.8 says 'standing'; STAND is used in its general sense."
- **Proposed triage: fix, in a changed form.** Under S2-003: STAND loses "with or without the engine idling", and the action keeps 8.3's words: "PARK, STOP or allow the vehicle to STAND idling". With the action in 8.3's words, no note is needed.

## PARK-NPSS-06: Not on a bridge, elevated structure or in a tunnel

> WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER MUST NOT PARK, STOP or STAND the vehicle, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.

### S2-021. Advice wording raised to an instruction from an uncited heading

*strength* · major · medium confidence

The only cited text that frames this list is 8.3: "…you should not park, stop, or allow a vehicle to stand idling:". That is ADVICE wording, which calls for SHOULD NOT. The rule instead uses force INSTRUCTION and MUST NOT. Its note says it took the stronger wording from the section heading "Do Not Park, Stop, or Stand a Vehicle". That heading block is not among the citations, so the stronger strength has no cited support. A heading is also a title rather than a passage stating the rule, so treating it as the rule's wording is doubtful.

- Fix: Either set force to "ADVICE", modal to "SHOULD NOT" and the statement to "WHEN on a bridge or other elevated structure on a HIGHWAY OR within a HIGHWAY tunnel, the DRIVER SHOULD NOT PARK, STOP or STAND the vehicle, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like." Or keep INSTRUCTION / MUST NOT, add the heading block's id to evidence, and keep the note explaining that the heading's wording was recorded.
- **Proposed triage: rejected, no change.** Same as S2-007.

### S2-022. STAND covers more than the handbook's 'stand idling'

*vocabulary* · minor · low confidence

8.3 prohibits allowing "a vehicle to stand idling". The rule uses STAND, which the vocabulary defines as keeping a vehicle halted "with or without the engine idling". As written, the rule extends this item to a non-idling standing vehicle, which the cited block does not say. In practice PARK largely covers that case, so the effect on the rule is small.

- Fix: Change the action to "PARK, STOP, or allow the vehicle to STAND idling", or add a note saying that 8.3 words the standing part as "stand idling".
- **Proposed triage: fix, in a changed form.** Under S2-003: STAND loses "with or without the engine idling", and the action keeps 8.3's words: "PARK, STOP or allow the vehicle to STAND idling".

## PARK-NPSS-07: Not on railroad tracks

> WHEN on any railroad track, the DRIVER MUST NOT PARK, STOP or STAND the vehicle.

### S2-023. MUST NOT for PARK and STAND rests on a passage that only says 'stop'

*strength* · minor · low confidence

The obligation comes from 5.49: "Never stop on the tracks." The list passage for this situation is softer, 8.3: "you should not park, stop, or allow a vehicle to stand idling" (8.10: "On any railroad track"). The rule applies MUST NOT to PARK and STAND as well. That follows logically, since parking or standing on the tracks requires stopping there. However, the note says only that 'the plain command is recorded', not that MUST NOT for PARK and STAND is inferred from the ban on stopping. A checker cannot see this step.

- Fix: Add to note: "5.49 states the prohibition only for stopping ('Never stop on the tracks'); MUST NOT for PARK and STAND is inferred because both require stopping on the tracks. 8.3/8.10 alone would give SHOULD NOT."
- **Proposed triage: not an error, no change.** The heading "Do Not Park, Stop, or Stand a Vehicle" words all three acts as a plain command, as for NPSS-01 to NPSS-06 (S2-007). 5.49 adds "Never stop on the tracks". Both give INSTRUCTION, and the note names both.

### S2-024. STAND covers more than the handbook's 'stand idling'

*vocabulary* · minor · medium confidence

8.3 says "allow a vehicle to stand idling". The STAND entry defines the term as keeping a vehicle halted "with or without the engine idling", which goes beyond the cited wording. In this rule the extra breadth changes nothing, because STOP already covers any halt on the tracks. Still, the vocabulary meaning of STAND is not what this rule's cited source says.

- Fix: Add to note: "8.3 says 'stand idling'; STAND as defined is broader, but any halt on the tracks is already covered by STOP and by 5.49." Alternatively, revise the STAND definition to match the handbook's wording.
- **Proposed triage: fix, in a changed form.** Under S2-003: STAND loses "with or without the engine idling", and the action keeps 8.3's words: "PARK, STOP or allow the vehicle to STAND idling".

## PARK-NPSS-08: Sign prohibits stopping

> WHEN at any place where an official sign prohibits stopping, the DRIVER MUST NOT STOP, PARK or STAND the vehicle, UNLESS the DRIVER is stopping temporarily to obey signs, signals or the like.

### S2-025. Exception from 8.12 is stretched to cover STOP

*faithfulness* · minor · low confidence

8.12 says only: "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." It does not say such a stop is outside the prohibition on stopping. The rule's `unless` ("the DRIVER is stopping temporarily to obey signs, signals or the like") also exempts STOP. The note admits this is the extractor's reading ("it is read as covering a stop as well"). The reading is sensible, but the cited blocks do not state it. For PARK and STAND the exception adds nothing, because the vocabulary definitions already exclude this case.

- Fix: Keep the exception, but make the note say plainly that 8.12 exempts such stops only from parking and standing. Change the note to: "The exception is from 8.12, which says temporarily stopping to obey signs, signals, etc. is not parking or standing; 8.12 does not mention stopping, so applying the exception to STOP is an inference so that the rule does not forbid obeying a signal inside a no-stopping zone."
- **Proposed triage: not an error, no change.** Same as S2-009.

### S2-026. STAND as defined is broader than the handbook's 'stand idling'

*vocabulary* · minor · medium confidence

8.3 lists "park, stop, or allow a vehicle to stand idling". The STAND entry used in this rule defines it as keeping a vehicle halted "with or without the engine idling". That goes beyond the cited handbook wording and is not supported by 8.12, the entry's only evidence. In this rule the effect is small, because STOP already covers every halt. Even so, the rule's "STAND" does not mean what the handbook's "stand idling" means.

- Fix: Change the STAND definition to follow the handbook: "To allow a vehicle to stand idling (halted with the engine running), other than temporarily stopping to obey signs, signals or the like." Add 8.3 to the entry's evidence. Alternatively, in this rule, write the action as "STOP, PARK or allow the vehicle to stand idling".
- **Proposed triage: fix, in a changed form.** Under S2-003: STAND loses "with or without the engine idling", and the action keeps 8.3's words: "STOP, PARK or allow the vehicle to STAND idling". STAND is not redefined as idling only, because 8.31 and 8.29 use "stand" without "idling".

## PARK-NPSS-09: Emergency stopping only shoulder

> WHEN an "Emergency Stopping Only" sign designates the shoulder of the road, the DRIVER MUST NOT STOP on that shoulder, UNLESS the vehicle is required to STOP because of mechanical breakdown, tire trouble, lack of fuel or other emergencies.

### S2-027. Note relies on blocks 6.39 and 6.40, which are not cited

*citation* · minor · medium confidence

The handbook wording is advisory: 6.141: "…should only be used by vehicles required to stop…". The rule is raised to REQUIREMENT on the ground that the sign is regulatory. The note supports this with "black on white (the colors of regulation, 6.39, 6.40)", but 6.39 and 6.40 are not in `evidence`. Among the cited blocks, the only link between this sign and regulatory status is that it sits in a table of "common regulatory and warning signs" (6.115). That table mixes regulatory and warning signs, so it does not by itself show the sign is regulatory. The colour argument that settles the strength therefore rests on uncited blocks.

- Fix: Add the blocks that state black-on-white means a regulatory sign to the evidence: "evidence": ["6.141", "6.141-f1", "6.115", "6.39", "6.40"]. If those blocks do not say this, record the rule as ADVICE / SHOULD NOT and note that the handbook words it as 'should only be used'.
- **Proposed triage: rejected, no change.** Something mentioned only in a note needs no citation. In the Texas turning gold set, a rule resting on a regulatory sign cites 6.115 and names the sign as regulatory, without the sign-shape table (SIG-10's 6.52). 6.39 and 6.40 are rows of the matching sign-color table.

## PARK-NPS-01: Not in front of a driveway

> WHEN in front of a public or private driveway, the DRIVER MUST NOT PARK or STAND the vehicle, whether occupied or not.

### S2-028. "stand idling" becomes STAND, defined as "with or without the engine idling"

*faithfulness* · minor · medium confidence

8.14 says: "do not park or allow a vehicle to stand idling". The rule writes "PARK or STAND the vehicle". The STAND entry defines it as halting "with or without the engine idling", but its only evidence, 8.12 ("Temporarily stopping to obey signs, signals, etc. is not considered parking or standing"), says nothing about idling. So the rule drops the handbook's word "idling" and leans on a definition its citation does not support. A halted vehicle with the engine off is already covered by PARK ("occupied or not"), so the practical effect is small, but the wording no longer follows the handbook.

- Fix: Change action to "PARK the vehicle or allow it to STAND idling, whether occupied or not" and statement to "WHEN in front of a public or private driveway, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not." Alternatively, add a note: "Handbook 8.14 says 'park or allow a vehicle to stand idling'; STAND is used here to cover standing idling."
- **Proposed triage: fix, in a changed form.** Under S2-003: STAND loses "with or without the engine idling", and the action keeps 8.14's words: "PARK the vehicle or allow it to STAND idling, whether occupied or not".

## PARK-NPS-02: 15 feet from a fire hydrant

> WHEN within 15 feet of a fire hydrant, the DRIVER MUST NOT PARK or STAND the vehicle, whether occupied or not.

### S2-029. "Stand idling" is broadened to any standing

*faithfulness* · major · medium confidence

The cited lead-in says 8.14: "Whether occupied or not, do not park or allow a vehicle to stand idling:". The rule uses the term STAND, which the vocabulary defines as halting "with or without the engine idling". As a result, the rule also forbids standing with the engine off. The cited blocks forbid only standing while idling. Parking is forbidden either way, so the extra coverage comes from STAND, not from the handbook text.

- Fix: Set action to "PARK the vehicle or allow it to STAND idling, whether occupied or not". Update the statement to match: "WHEN within 15 feet of a fire hydrant, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not." Alternatively, remove "with or without the engine idling" from the STAND definition and write "STAND idling" in this rule.
- **Proposed triage: fix, in a changed form.** Under S2-003: STAND loses "with or without the engine idling", and the action keeps 8.14's words: "PARK the vehicle or allow it to STAND idling, whether occupied or not".

### S2-030. STAND definition is not supported by its evidence

*vocabulary* · minor · medium confidence

The STAND entry cites only 8.12: "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." That block does not say standing may be "with or without the engine idling". It also does not say "occupied or not". The definition adds detail its citation does not support, and that added detail is what widens this rule.

- Fix: Redefine STAND as "To keep a vehicle halted, other than temporarily stopping to obey signs, signals or the like." Keep the citation to 8.12. State the idling condition explicitly in the rules that need it.
- **Proposed triage: partly fixed.** Under S2-003, the idling clause is removed. The rest is rejected. "occupied or not" is the handbook's own wording for parking and standing (8.14: "Whether occupied or not, do not park or allow a vehicle to stand idling"; 8.22). a0 M2 kept 8.12 as the one block that says what parking and standing are.

### S2-031. "whether occupied or not" repeats the vocabulary definitions

*clarity* · minor · low confidence

The PARK and STAND definitions already include "occupied or not". The action repeats "whether occupied or not". This is harmless, but it is redundant.

- Fix: Keep the phrase, since it mirrors 8.14, and remove "occupied or not" from the PARK and STAND definitions. Or keep the definitions and drop the phrase from the action.
- **Proposed triage: not an error, no change.** The action keeps 8.14's "whether occupied or not". Repeating a definition's words is harmless.

## PARK-NPS-03: 20 feet from a crosswalk at an intersection

> WHEN within 20 feet of a CROSSWALK at an intersection, the DRIVER MUST NOT PARK or STAND the vehicle, whether occupied or not.

### S2-032. "Stand idling" is broadened to any standing

*faithfulness* · major · medium confidence

The handbook does not ban all standing here. It says 8.14: "Whether occupied or not, do not park or allow a vehicle to stand idling:", and 8.17 adds "Within 20 feet of a crosswalk at an intersection". The rule instead uses the vocabulary term STAND, defined as halting "with or without the engine idling". As written, the rule also forbids standing with the engine off, which these blocks do not prohibit.

- Fix: Set action to "PARK the vehicle or allow it to STAND idling, whether occupied or not". The statement then reads: "WHEN within 20 feet of a CROSSWALK at an intersection, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not." Alternatively, narrow the STAND definition so it matches 8.14's "stand idling".
- **Proposed triage: fix, in a changed form.** Under S2-003: STAND loses "with or without the engine idling", and the action keeps 8.14's words: "PARK the vehicle or allow it to STAND idling, whether occupied or not".

## PARK-NPS-04: 30 feet before a roadside signal or sign

> WHEN within 30 feet upon the approach to any flashing signal, STOP sign, yield sign or other traffic control signal located at the side of a road, the DRIVER MUST NOT PARK or STAND the vehicle, whether occupied or not.

### S2-033. STOP in "STOP sign" clashes with the STOP vocabulary term

*vocabulary* · minor · high confidence

The statement writes "STOP sign" in capitals, but STOP is a vocabulary term defined as "To bring the vehicle to a halt, even momentarily." Here the word names a sign, not that action, so the capitals invite misreading. The handbook writes it in lowercase: 8.18: "…any flashing signal, stop sign, yield sign…". The rule also writes "yield sign" in lowercase, which makes the capitals inconsistent.

- Fix: Write "stop sign" in lowercase in both `when` and `statement`: "WHEN within 30 feet upon the approach to any flashing signal, stop sign, yield sign or other traffic control signal located at the side of a road, the DRIVER MUST NOT PARK or STAND the vehicle, whether occupied or not."
- **Proposed triage: rejected, no change.** This re-raises the a1 ruling. The sign is named for the act that STOP defines, and a vocabulary term is written in capitals, as in the Texas turning gold set's "no-U-TURN sign". "yield sign" stays lowercase because YIELD is not a term of this set.

### S2-034. "Stand idling" is generalised to STAND without a note

*faithfulness* · minor · medium confidence

8.14 says "do not park or allow a vehicle to stand idling". The rule says "PARK or STAND the vehicle". STAND is defined "with or without the engine idling", so the handbook's specific wording is broadened. The practical effect is small, because PARK already covers a vehicle left halted whether occupied or not. Still, the change from the handbook's wording is not recorded anywhere.

- Fix: Change `action` to "PARK the vehicle or allow it to STAND idling, whether occupied or not" and update `statement` to match. Alternatively, keep the action and add the note: "Handbook says 'park or allow a vehicle to stand idling' (8.14); STAND used to cover standing."
- **Proposed triage: fix, in a changed form.** Under S2-003: STAND loses "with or without the engine idling", and the action keeps 8.14's words: "PARK the vehicle or allow it to STAND idling, whether occupied or not".

## PARK-NPS-05: Near a fire station entrance

> WHEN within 20 feet of the driveway entrance to any fire station OR on the side of a street opposite the entrance to any fire station within 75 feet of the entrance, the DRIVER MUST NOT PARK or STAND the vehicle, whether occupied or not.

### S2-035. Rule drops the handbook's "idling" qualifier, so it bans all standing

*faithfulness* · major · medium confidence

The cited lead-in says 8.14: "Whether occupied or not, do not park or allow a vehicle to stand idling:". The handbook restricts the second prohibition to a vehicle standing idling. The rule's action instead reads "PARK or STAND the vehicle". STAND is defined in the vocabulary as "with or without the engine idling", so the rule also forbids standing with the engine off, which the blocks shown do not say. Nothing in the STAND entry's evidence supports the "with or without the engine idling" part either: 8.12 says only that "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing."

- Fix: Set action to "PARK the vehicle or allow it to STAND idling, whether occupied or not". Set statement to "WHEN within 20 feet of the driveway entrance to any fire station OR on the side of a street opposite the entrance to any fire station within 75 feet of the entrance, the DRIVER MUST NOT PARK the vehicle or allow it to STAND idling, whether occupied or not." Alternatively, remove "with or without the engine idling" from the STAND definition and keep "idling" explicit in the rule.
- **Proposed triage: fix, in a changed form.** Under S2-003: STAND loses "with or without the engine idling", and the action keeps 8.14's words: "PARK the vehicle or allow it to STAND idling, whether occupied or not".

### S2-036. "allow" a vehicle to stand is reduced to the driver standing it

*faithfulness* · minor · low confidence

8.14 reads "do not park or allow a vehicle to stand idling". This covers a driver who lets the vehicle stand, even when someone else is in it or it is unattended. The rule's "STAND the vehicle" narrows this slightly, and it does not fit well with "whether occupied or not".

- Fix: Use the wording "allow it to STAND idling", as in the fix above.
- **Proposed triage: fix.** Fixed under S2-035: the action now says "allow it to STAND idling", as 8.14 does.

## PARK-NPS-06: Sign prohibits parking or standing

> WHEN at any place where an official sign prohibits parking or standing, the DRIVER MUST NOT PARK or STAND the vehicle, whether occupied or not.

### S2-037. STAND broadens the handbook's 'stand idling' without support

*vocabulary* · minor · medium confidence

The action uses STAND, defined as keeping a vehicle halted "with or without the engine idling". The cited list intro is narrower: 8.14: "Whether occupied or not, do not park or allow a vehicle to stand idling:". The vocabulary evidence does not support the broader definition either. 8.12 only says "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." The sign wording in 8.20 ("prohibits parking or standing") may justify the broader reading, but nothing in these blocks says so.

- Fix: Add to note: "8.14 words the prohibition as 'park or allow a vehicle to stand idling'; the sign in 8.20 prohibits 'standing', read here as STAND in any form." Alternatively, state in the STAND vocabulary entry that the 'with or without idling' part is self-defined and not taken from 8.12.
- **Proposed triage: fix, in a changed form.** The action stays "PARK or STAND the vehicle". The rule's force rests on the sign (6.115), and 8.20's sign prohibits standing, not only standing idling. The note adds: "8.14 says 'allow a vehicle to stand idling'; the sign prohibits standing, and the sign's ban is recorded." STAND changes under S2-003.

### S2-038. Condition uses lowercase 'parking or standing' beside the defined PARK/STAND

*vocabulary* · minor · low confidence

The condition says "an official sign prohibits parking or standing" in lowercase, while the action uses the defined terms PARK and STAND. A reader may wonder whether the sign's prohibition has the same meaning as the defined terms. The phrase "whether occupied or not" is also redundant, because both definitions already say "occupied or not".

- Fix: when: "at any place where an official sign prohibits PARKING or STANDING"; action: "PARK or STAND the vehicle"; statement: "WHEN at any place where an official sign prohibits PARKING or STANDING, the DRIVER MUST NOT PARK or STAND the vehicle."
- **Proposed triage: rejected, no change.** This follows the a1 ruling that other forms of the verbs stay lowercase. The condition keeps 8.20's words. For "whether occupied or not", see S2-031.

## PARK-NP-02: Sign prohibits parking

> WHEN at any place where an official sign prohibits parking, the DRIVER MUST NOT PARK the vehicle.

### S2-039. PARK definition goes beyond its cited evidence

*vocabulary* · minor · medium confidence

The rule uses PARK, defined as "To leave a vehicle halted, occupied or not, other than temporarily stopping to obey signs, signals or the like." The only cited evidence, 8.12, says just: "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." That block gives the exception only. It does not support the core meaning ("leave a vehicle halted") or the "occupied or not" clause. Read only against its citation, the term's scope is unsupported. That matters here because the rule's whole prohibition rests on what counts as parking.

- Fix: Cite the handbook block that defines parking, if there is one, alongside 8.12. Otherwise, reduce the definition to what 8.12 supports and note that the rest is self-defined, e.g. "To leave a vehicle halted; temporarily stopping to obey signs, signals, etc. is not parking (8.12)."
- **Proposed triage: rejected, no change.** This re-raises a0 M2. The handbook does not define parking. 8.12 is the one block that says what parking and standing are, by saying what they leave out. "occupied or not" is the handbook's own wording for parking (8.22: "Do not park a vehicle, occupied or not"; 8.14). In the Texas turning gold set, a vocabulary entry cites only a block that defines the term.

## PARK-NP-03: Not on a street where a fire truck answered an alarm

> WHEN a fire truck has answered an alarm on a street, the DRIVER MUST NOT drive or PARK on that street.

### S2-040. PARK definition is only partly supported by its cited block

*vocabulary* · minor · low confidence

The rule uses PARK, defined as "To leave a vehicle halted, occupied or not, other than temporarily stopping to obey signs, signals or the like." The only evidence cited for this definition is 8.12: "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." That block supports the exclusion. It does not support the core meaning "leave a vehicle halted, occupied or not". Without support, the scope of PARK in this rule (for example, whether an occupied, briefly halted car counts) rests on the extractor's own wording.

- Fix: Cite the handbook block that defines parking, if there is one. Otherwise state in the vocabulary entry that only the exclusion comes from 8.12 and the rest is self-defined, e.g. definition: "To leave a vehicle halted (self-defined); temporarily stopping to obey signs, signals or the like is not parking (8.12)."
- **Proposed triage: rejected, no change.** Same as S2-039.

## PARK-NP-04: Do not block an ambulance

> WHEN about to PARK, the DRIVER MUST NOT PARK in a location that interferes with the arrival or departure of an ambulance to or from the scene of an emergency.

### S2-041. PARK definition is not supported by 8.12 and blurs parking with standing

*vocabulary* · minor · low confidence

The rule uses PARK twice, once in the condition and once in the action. Its vocabulary entry defines PARK as "To leave a vehicle halted, occupied or not, other than temporarily stopping…". The cited block 8.12 supports only the exclusion: "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." It does not say that parking means leaving a vehicle halted "occupied or not". The chapter treats parking and standing as separate acts ("Do Not Park, Stop, or Stand a Vehicle"). An "occupied" halt reads like standing, so this definition may stretch 5.67's "Do not park" to cover standing, which the block does not say.

- Fix: Narrow the vocabulary entry so it does not take in standing, and leave evidence empty unless a block that actually defines parking is cited. For example: {"term": "PARK", "definition": "To leave a vehicle halted, other than temporarily stopping to obey signs, signals or the like (8.12).", "evidence": ["8.12"]}. Alternatively, cite the handbook block that defines parking, if one exists.
- **Proposed triage: rejected, no change.** Same as S2-039. The handbook does not say how parking differs from standing, and a0 M2 kept the overlap rather than invent a difference.

## PARK-HWY-01: Park off the road outside business or residential districts

> WHEN on a HIGHWAY outside a business or residential district AND it is possible to PARK off the road, the DRIVER MUST NOT PARK or leave the vehicle to STAND on the paved part of the HIGHWAY.

### S2-042. "idling" is dropped from the standing prohibition

*faithfulness* · minor · medium confidence

8.25 says: "Never park or leave a vehicle to stand idling on the paved part of any highway…". The rule's action reads "leave the vehicle to STAND", and the vocabulary defines STAND as "with or without the engine idling". As written, the rule forbids standing with the engine off, which the handbook's phrase "stand idling" does not plainly cover. In practice the standing case is still forbidden, because an unattended halted vehicle falls under PARK, so this mainly loses the handbook's wording.

- Fix: Set action to "PARK or leave the vehicle to STAND idling on the paved part of the HIGHWAY" and update the statement to match. Alternatively, add a note: "Handbook says 'stand idling'; STAND is used in its general sense."
- **Proposed triage: fix, in a changed form.** Under S2-003: STAND loses "with or without the engine idling", and the action keeps 8.25's words: "PARK or leave the vehicle to STAND idling on the paved part of the HIGHWAY".

### S2-043. Vague condition "possible to PARK off the road" not listed

*vague terms* · minor · medium confidence

The handbook's "when you can park off the road" (8.25) leaves it to the driver to judge whether off-road parking is feasible. It gives no criteria such as shoulder width or surface. The rule keeps this judgement in "it is possible to PARK off the road" but leaves vague_terms empty.

- Fix: Add to vague_terms: {"term": "it is possible to PARK off the road", "explanation": "no criteria given for when off-road parking is possible"}.
- **Proposed triage: rejected, no change.** Whether there is room to park off the road is a fact about the place, not a judgement left to the driver (Texas turning ruling). Low confidence.

## PARK-HWY-02: On the pavement: leave room to pass

> WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district because it cannot be parked off the road, the DRIVER MUST leave plenty of room for others to pass.

### S2-044. Rule omits leaving a vehicle standing idling

*scope* · major · medium confidence

8.25 covers two acts: "Never park or leave a vehicle to stand idling on the paved part of any highway… If you cannot park off the road:" followed by 8.26 "Leave plenty of room for others to pass". The rule's condition covers only a vehicle that "is parked". It leaves out a vehicle left standing idling on the pavement, so the instruction would not apply to standing.

- Fix: when: "the vehicle is parked or left standing idling on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road"; update statement accordingly: "WHEN the vehicle is parked or left standing idling on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road, the DRIVER MUST leave plenty of room for others to pass."
- **Proposed triage: rejected, no change.** The list's lead-in is "If you cannot park off the road:" (8.25), which names parking only, and the rule keeps its word.

### S2-045. Causal 'because' used instead of a grammar conjunction

*grammar* · minor · medium confidence

The CONDITION is meant to be FACTs joined by AND/OR. The rule instead writes "…district because it cannot be parked off the road". 8.25 states this as a plain condition, "If you cannot park off the road", not as a cause. The causal wording is not in the grammar and is harder for a program to check.

- Fix: Replace "because it cannot be parked off the road" with "AND the vehicle cannot be parked off the road".
- **Proposed triage: fix.** 8.25's "If you cannot park off the road" is a condition, not a cause, and the grammar joins facts with AND. HWY-02, HWY-03 and HWY-04 all have the clause, so all three change to "…outside a business or residential district AND the vehicle cannot be parked off the road".

## PARK-HWY-03: On the pavement: visible for 200 feet

> WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district because it cannot be parked off the road, the DRIVER MUST make sure the vehicle can be seen for at least 200 feet from each direction.

### S2-046. Rule covers only parking and leaves out standing vehicles

*completeness* · major · medium confidence

The handbook rule applies to parking and to standing. 8.25 says: "Never park or leave a vehicle to stand idling on the paved part of any highway … If you cannot park off the road:". 8.27 then gives the visibility requirement for that situation. The rule's condition says only "the vehicle is parked on the paved part of a HIGHWAY". A vehicle left standing (idling) on the pavement is therefore not covered, though the topic explicitly includes standing.

- Fix: when: "the vehicle is parked or left standing on the paved part of a HIGHWAY outside a business or residential district because it cannot be parked off the road"; update the statement to match.
- **Proposed triage: rejected, no change.** Same as S2-044.

### S2-047. Undefined 'business or residential district' not flagged as vague

*vague_terms* · minor · low confidence

The condition depends on "outside a business or residential district". The term is neither in the vocabulary nor defined in the cited blocks, so the model cannot tell where the boundary lies. "cannot be parked off the road" is likewise left to judgement. Yet `vague_terms` is empty.

- Fix: Add vague_terms: {"term": "business or residential district", "explanation": "boundaries not defined in the cited text"} and {"term": "cannot be parked off the road", "explanation": "does not say when off-road parking is impossible"}. Alternatively, define the district as a vocabulary term if the handbook defines it elsewhere.
- **Proposed triage: rejected, no change.** Whether a place is in a business or residential district is a fact about the place. So is whether there is room to park off the road (S2-043). Low confidence.

## PARK-HWY-04: On the pavement at night: lights on

> WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district because it cannot be parked off the road AND it is night, the DRIVER MUST use the parking lights or leave the headlights on dim.

### S2-048. Vehicles left standing are left out of the condition

*completeness* · minor · medium confidence

The handbook's situation covers more than a parked vehicle. 8.25 says: "Never park or leave a vehicle to stand idling on the paved part of any highway … If you cannot park off the road:", and the lights advice in 8.28 is a step in that list. The rule's condition says only "the vehicle is parked on the paved part of a HIGHWAY…". A vehicle left standing (idling) on the pavement at night is therefore not clearly covered.

- Fix: when: "the vehicle is parked or left standing on the paved part of a HIGHWAY outside a business or residential district because it cannot be parked off the road AND it is night"; update the statement to match.
- **Proposed triage: rejected, no change.** Same as S2-044.

## PARK-HWY-05: Parked on an unlighted highway at night

> WHEN the vehicle is parked on an unlighted HIGHWAY at night, the DRIVER MUST leave the parking lights or low beam headlights on.

### S2-049. "unlighted" and "at night" not listed as vague terms

*vague terms* · minor · medium confidence

The rule keeps the handbook's words "unlighted HIGHWAY at night" (10.11: "If you must park on an unlighted highway at night…"), but `vague_terms` is empty. Block 10.11 does not say how dark a stretch of road must be to count as "unlighted" (no street lights at all, or too few to see the vehicle). It also does not say when "night" begins or ends. A driving model therefore cannot tell exactly when the rule applies.

- Fix: Set vague_terms to [{"term": "unlighted", "explanation": "does not say what level of street lighting counts as unlighted"}, {"term": "at night", "explanation": "no start or end time given in the cited block"}]. Alternatively, if the handbook defines night-time hours elsewhere, use a defined vocabulary term for night instead.
- **Proposed triage: rejected, no change.** Whether a highway has lights is a fact about the place. Night is a time of day, as a season is in the Texas turning gold set (COND-01's "in winter").

## PARK-DIS-01: Disabled parking space

> WHEN at a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK, STOP or STAND the vehicle in the space, UNLESS the vehicle has a disabled license plate or a state-issued disabled parking windshield identification card.

### S2-050. Stated penalty is left out of the penalty field

*penalty* · minor · high confidence

The rule has "penalty": "", but a cited block states a penalty for this exact violation. 8.31: "Illegally parking in a space reserved for individuals with disabilities is a misdemeanor punishable by a fine of $500 to $750 for the first offense. This fine increases with additional offenses up to $1,250 for five or more offenses. Additional offenses also include community service." The instructions say `penalty` must be filled when the handbook states one for the rule. Here the penalty appears only in the note, so a program reading the penalty field would conclude there is none.

- Fix: Set "penalty": "Misdemeanor: fine of $500 to $750 for a first offense, rising to $1,250 for five or more offenses; additional offenses include community service." Then remove the penalty sentence from the note.
- **Proposed triage: rejected, no change.** This re-raises a0 P1. 8.31 states the fine for parking, but the rule also bans stopping and standing. So the penalty stays empty and the note gives the fine, as in the finished Texas gold sets.

## PARK-DIS-02: Municipal ban on stopping or standing in disabled spaces

> WHEN at a DISABLED PARKING SPACE in a municipality that prohibits stopping or standing there, the DRIVER MUST NOT STOP or STAND the vehicle in the space, UNLESS a disabled parking windshield identification card is visible OR the vehicle has a disabled license plate.

### S2-051. Unrecognizable municipal condition not flagged as left open

*vague terms* · minor · medium confidence

The condition "in a municipality that prohibits stopping or standing there" comes from 8.38: "Certain municipalities also prohibit stopping or standing…". The handbook does not name these municipalities, and a driving model cannot tell from the road whether it is in one. The rule leaves this open, but `vague_terms` is empty and the note does not say it either.

- Fix: Add to vague_terms: {"term": "in a municipality that prohibits stopping or standing there", "explanation": "handbook does not say which municipalities; not recognizable from the road"}. Optionally add to the note: "8.31 already prohibits stopping or standing in any designated disabled space, so a driver should not rely on being outside such a municipality."
- **Proposed triage: rejected, no change.** This re-raises a0 VT2 (a fact about the place). The note already says that 8.31 makes stopping or standing in the space a violation (PARK-DIS-01).

## PARK-DIS-03: Windshield card only when transporting its holder

> WHEN parking with a disabled parking windshield identification card, the DRIVER MUST NOT use the card, UNLESS the DRIVER is transporting the disabled person to whom it was issued.

### S2-052. Condition and action are circular: 'parking with the card' already is using it

*clarity* · minor · medium confidence

The rule reads "WHEN parking with a disabled parking windshield identification card, the DRIVER MUST NOT use the card". Parking with the card is itself a use of the card, so the condition assumes the very act the rule forbids. A driving model cannot tell when the rule applies or what it should avoid. The handbook states the prohibition plainly: 8.34: "You may not use a disabled parking windshield identification card unless transporting the disabled person to whom it was issued." The rule should apply whenever the driver has such a card. The forbidden act should be displaying or using it to park.

- Fix: when: "the DRIVER has a disabled parking windshield identification card"; action: "use the card to park"; statement: "WHEN the DRIVER has a disabled parking windshield identification card, the DRIVER MUST NOT use the card to park, UNLESS the DRIVER is transporting the disabled person to whom it was issued."
- **Proposed triage: fix.** The condition assumes the act the rule forbids. The condition becomes "the DRIVER has a disabled parking windshield identification card", and the action stays 8.34's "use the card". Statement: "WHEN the DRIVER has a disabled parking windshield identification card, the DRIVER MUST NOT use the card, UNLESS the DRIVER is transporting the disabled person to whom it was issued."

## PARK-DIS-04: Do not block an access or curb ramp

> WHEN parking, stopping or standing near an access or curb ramp, the DRIVER MUST NOT block the access or curb ramp.

### S2-053. Condition 'near an access or curb ramp' is not in the handbook and adds a needless vague term

*faithfulness* · minor · medium confidence

8.36 says without qualification: "You may not block an access or curb ramp." The rule adds the condition "near an access or curb ramp" and then lists it as a vague term ("no distance given"). This vagueness is the extractor's own, not the handbook's. It also suggests the ban depends on a proximity threshold, when the handbook's only test is whether the ramp is blocked.

- Fix: Set when: "parking, stopping or standing a vehicle". Statement: "WHEN parking, stopping or standing a vehicle, the DRIVER MUST NOT block an access or curb ramp." Action: "block an access or curb ramp". Set vague_terms to [].
- **Proposed triage: fix, in a changed form.** This reopens the DIS-04 part of a0 VT3. 8.36 has no "near", so the vague term listed the extractor's own word. Condition: "parking, stopping or standing the vehicle"; action: "block an access or curb ramp"; vague terms: none. Statement: "WHEN parking, stopping or standing the vehicle, the DRIVER MUST NOT block an access or curb ramp."

### S2-054. Extension to stopping and standing is not explained in the note

*note* · minor · low confidence

The cited blocks sit under "Do Not Park a Vehicle > Disabled Parking". 8.36 says only "block", without naming parking, stopping or standing. Applying the ban to stopping and standing as well as parking is a reasonable reading of the general wording, but the note is empty. A checker cannot tell that this is an interpretation, or that the source is in the disabled parking section.

- Fix: Set note: "Stated in the Disabled Parking list of Texas law (8.32 introduces the list). 8.36 says 'You may not block an access or curb ramp' without limiting it to parking, so it is applied to parking, stopping and standing."
- **Proposed triage: fix.** DIS-04's note: "8.36 does not say how a ramp is blocked; it is read as blocking it with the vehicle, whether parked, stopped or standing."

## PARK-DIS-05: Not in striped wheelchair-lift areas

> WHEN at a striped area adjacent to a DISABLED PARKING SPACE OR a striped area in front of a business entrance adjacent to a DISABLED PARKING SPACE, the DRIVER MUST NOT PARK in the striped area.

### S2-055. PARK definition adds 'occupied or not', which its cited block does not support

*vocabulary* · minor · low confidence

The rule's action is "PARK in the striped area". The vocabulary defines PARK as "To leave a vehicle halted, occupied or not, other than temporarily stopping to obey signs, signals or the like", citing only 8.12. That block says only: 8.12: "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." It does not say that an occupied halted vehicle is parked. The handbook keeps parking, standing and stopping apart (8.31: "park, stand, or stop"). Read through this definition, the rule's ban stretches to an occupied vehicle that is only standing in the striped area. 8.40 bans only parking: "Do not park in striped areas…". The rule's wording itself is faithful, so the risk comes only from the definition.

- Fix: Change the PARK definition to what 8.12 supports: "To leave a vehicle halted, not counting temporarily stopping to obey signs, signals or the like." Or cite a handbook block that actually defines parking as including occupied vehicles.
- **Proposed triage: rejected, no change.** Same as S2-039. The rule keeps 8.40's "Do not park".

## PARK-PAR-01: Parallel parking: choose space and position

> WHEN PARALLEL PARKING, the DRIVER MUST choose a space large enough for the car, then signal and STOP even with the front of the car ahead about two feet out from the space.

### S2-056. Signal timing stated in the same block is left out

*completeness* · minor · medium confidence

The rule says the driver must "signal and STOP even with the front of the car ahead". That reads as if signalling is only needed when reaching the stopping point. The cited block also says when to signal: 8.45: "To alert drivers who may be behind you be sure to signal before you pass the spot you want to parallel park in." The rule cites this block but drops that timing, and the note does not say it is covered elsewhere. A model reading only this rule could signal too late, after following drivers have already closed up behind it.

- Fix: Either add the timing to the action, or note that it is a separate rule. Option 1: set action to "choose a space large enough for the car, signal before passing the space, then STOP even with the front of the car ahead about two feet out from the space", and update the statement to match. Option 2: keep the action and add to the note: "8.45 also requires signalling before passing the chosen space to alert drivers behind; this is a separate rule (PARK-PAR-xx)."
- **Proposed triage: rejected, no change.** Signalling before passing the space is PARK-PAR-02. In the Texas turning gold set, a note need not point to every rule from the same block.

## PARK-PAR-02: Parallel parking: signal before passing the spot

> WHEN PARALLEL PARKING AND approaching the chosen space, the DRIVER MUST signal before passing the space, to alert any DRIVER who may be behind.

### S2-057. Purpose clause placed in the action instead of the note

*format* · minor · medium confidence

The action reads "signal before passing the space, to alert any DRIVER who may be behind". The words "to alert any DRIVER who may be behind" give the handbook's reason for the rule. They do not describe something the driver must do. 8.45 says: "To alert drivers who may be behind you be sure to signal before you pass the spot…". The instructions say a reason the handbook gives belongs in `note`. Leaving it in the action makes the duty unclear: it could be read as applying only when a driver is behind.

- Fix: action: "signal before passing the space"; statement: "WHEN PARALLEL PARKING AND approaching the chosen space, the DRIVER MUST signal before passing the space."; note: "The handbook gives the reason: to alert drivers who may be behind. 'Be sure to' is read as an instruction."
- **Proposed triage: fix.** task.md puts a reason the handbook gives in the note. This changes the action that a0 M1 set. Action: "signal before passing the space". Note: "Reason given: to alert drivers who may be behind." Statement: "WHEN PARALLEL PARKING AND approaching the chosen space, the DRIVER MUST signal before passing the space."

### S2-058. PARALLEL PARKING definition changes the glossary's 'or' to 'and'

*vocabulary* · minor · low confidence

The vocabulary defines PARALLEL PARKING as "lined up parallel to and going the same direction as the curb". The glossary 16.109 says: "the vehicle lines up parallel or going the same direction as the curb". The definition has quietly reworded the source's 'or' as 'and'.

- Fix: Define PARALLEL PARKING as: "Parking with the vehicle lined up parallel to, or going the same direction as, the curb." Alternatively, add a vocabulary note that 'and' is used because the glossary's 'or' is read as describing one alignment.
- **Proposed triage: rejected, no change.** The glossary's "lines up parallel or going the same direction as the curb" uses "or" to restate "parallel". Read as a choice, it would count a vehicle that is not parallel to the curb as parallel parking. "and" keeps the meaning, and a0 V1 kept this wording. Medium confidence.

## PARK-PAR-05: Within 18 inches of the curb

> WHEN PARALLEL PARKING on a roadway that allows two-way traffic, the DRIVER MUST PARK with the vehicle's right-hand wheels within 18 inches of the right-hand curb or edge of the roadway.

### S2-059. Cites 8.49 and 16.109, which belong to a different rule

*citation* · minor · medium confidence

The rule's specific content is the two-way-roadway condition and the right-hand-wheels requirement. Only 8.48 states it: "On a roadway that allows two-way traffic, the driver must park with the vehicle‛s right-hand wheels within 18 inches of the right-hand curb or edge of the roadway." The other two cited blocks support a general rule for any parallel parking. 8.49 says "…Do not park more than 18 inches from the curb or edge of the road." 16.109 says "…the vehicle must be 6 to 18 inches from the curb". Neither mentions two-way traffic or right-hand wheels. The rule's own note says this general rule is PARK-PAR-08. Citing these blocks here blurs which block supports which rule. 16.109 is properly cited as evidence for the PARALLEL PARKING vocabulary entry, not for this rule's evidence.

- Fix: Set evidence to ["8.48"]. Keep the note as a cross-reference: "8.49 and the glossary (16.109) state a general 18-inch (6 to 18 inches in the glossary) limit for all parallel parking; that rule is PARK-PAR-08."
- **Proposed triage: fix.** Since a0 M5.1, PAR-08 states the rule of 8.49 and 16.109, so those blocks are not directly relevant to PAR-05 (task.md: "Cite only the materials directly relevant to the rule"). Evidence becomes ["8.48"]. The note keeps its pointer, because something mentioned only in a note needs no citation.

## PARK-PAR-06: About six inches from the curb

> WHEN PARALLEL PARKING, the DRIVER SHOULD end up about six inches from the curb.

### S2-060. "about six inches" is not listed as a vague term

*vague terms* · minor · medium confidence

The statement keeps the handbook's hedge "about six inches". 8.49 says only: "You should be about six inches from the curb." The number is given, but "about" leaves the allowed tolerance open, so a checking program cannot tell what counts as compliant. Yet `vague_terms` is empty.

- Fix: Set vague_terms to [{"term": "about six inches", "explanation": "approximate; no tolerance given"}].
- **Proposed triage: rejected, no change.** This re-raises a0 VT1. A measure the handbook gives, with its unit, is not vague (task.md).

### S2-061. Glossary's 6–18 inch requirement is not mentioned in the note

*note* · minor · low confidence

The vocabulary block for PARALLEL PARKING says 16.109: "When parallel parking, the vehicle must be 6 to 18 inches from the curb". That glossary text makes 6 inches a required minimum, not only an advised target. The rule cites only the advisory wording in 8.49 and leaves `note` empty. A checker reading this rule alone will not see how the advised six inches relates to the 6–18 inch range the glossary requires.

- Fix: Set note to: "8.49 advises about six inches from the curb. The glossary (16.109) separately requires 6 to 18 inches; that requirement is a separate REQUIREMENT rule. This rule records only the advised target."
- **Proposed triage: fix, in a changed form.** PAR-06's note: "The required range, 6 to 18 inches from the curb, is PARK-PAR-08." PAR-08's note already points to PAR-06, so the two are linked both ways, as a0 N2 links its pairs.

## PARK-PAR-07: Straighten and center

> WHEN PARALLEL PARKING AND the vehicle has backed into the space, the DRIVER MUST straighten the front wheels, pull into the final parking position and center the car in the space.

### S2-062. "Backed into the space" condition is not supported by the cited blocks

*citation* · minor · medium confidence

The condition "the vehicle has backed into the space" does not appear in either cited block. 8.51 says only: "Straighten your front wheels and pull into the final parking position. Center your car in the space." The figure 8.52 shows an angled vehicle moving between two parked vehicles, with no text. The condition presumably comes from an earlier step in the same numbered list, but that step is not cited. The note is empty, so a checker cannot tell where the step order comes from.

- Fix: Add the id of the preceding list item that describes backing into the space to `evidence`. Set note to: "Final step of the handbook's numbered parallel-parking procedure; the condition reflects the preceding step (backing into the space). The figure 8.52 illustrates the manoeuvre."
- **Proposed triage: rejected, no change.** 8.51 is step 4 of a numbered list (8.45, 8.46, 8.49, 8.51). So the condition names the end of step 3 (8.49), as PAR-03 and PAR-04 name the end of the steps before them. Figure 8.52 shows the step.

## PARK-PAR-08: 6 to 18 inches from the curb

> WHEN PARALLEL PARKING, the DRIVER MUST PARK the vehicle 6 to 18 inches from the curb or edge of the road.

### S2-063. 6-inch minimum is extended to the edge of the road without support

*faithfulness* · minor · medium confidence

The action "PARK the vehicle 6 to 18 inches from the curb or edge of the road" joins two sources. The 6-to-18-inch band comes only from the glossary, and it mentions only the curb: 16.109: "the vehicle must be 6 to 18 inches from the curb". The phrase "or edge of the road" comes from 8.49, which states only the upper limit: 8.49: "Do not park more than 18 inches from the curb or edge of the road." No cited block sets a 6-inch minimum from the edge of a road without a curb, so the merged rule adds that minimum for curbless roads.

- Fix: Limit the band to the curb, and add a note: action "PARK the vehicle 6 to 18 inches from the curb"; statement "WHEN PARALLEL PARKING, the DRIVER MUST PARK the vehicle 6 to 18 inches from the curb."; note to add: "8.49 separately forbids parking more than 18 inches from the curb or edge of the road; the 6-inch minimum (16.109) is stated only for the curb." Alternatively, leave the 18-inch limit from the curb or edge of the road to a separate rule cited to 8.49.
- **Proposed triage: fix.** This changes the wording that a0 M5.1 set. Only 16.109 gives the 6-inch minimum, and only from the curb. Action: "PARK the vehicle 6 to 18 inches from the curb". Statement: "WHEN PARALLEL PARKING, the DRIVER MUST PARK the vehicle 6 to 18 inches from the curb." The note says that 8.49 gives the 18-inch limit as a plain command, from the curb or edge of the road.

### S2-064. PARALLEL PARKING definition changes the glossary's "or" to "and"

*vocabulary* · minor · medium confidence

The rule's condition depends on the vocabulary entry PARALLEL PARKING: "Parking with the vehicle lined up parallel to and going the same direction as the curb." The cited glossary says 16.109: "the vehicle lines up parallel or going the same direction as the curb". The entry turns the handbook's "or" into "and", making the definition narrower than the source.

- Fix: Change the definition to: "Parking with the vehicle lined up parallel to, or going the same direction as, the curb."
- **Proposed triage: rejected, no change.** Same as S2-058.

## PARK-HILL-01: Unattended on a grade: turn wheels

> WHEN leaving the vehicle unattended on any grade, the DRIVER MUST turn the front wheels to the curb or side of the road.

### S2-065. 'unattended' is neither defined nor listed as vague

*vague terms* · minor · low confidence

The rule turns on "leaving the vehicle unattended". Block 8.42 ("permit their car to stand idling unattended") does not say what counts as unattended, for example how far away the driver is or for how long. The rule's `vague_terms` is empty, so the driving model is not told this is left to judgement.

- Fix: Add to vague_terms: {"term": "unattended", "explanation": "no distance or time given for when a vehicle counts as unattended"}.
- **Proposed triage: rejected, no change.** Same as S2-006.

## PARK-HILL-02: Uphill with a curb

> WHEN parking facing uphill next to a curb, the DRIVER MUST turn the back of the front wheels to the curb.

### S2-066. Action does not say which way to steer, though the diagram shows it

*clarity* · minor · low confidence

The action "turn the back of the front wheels to the curb" copies the caption 8.54-c: "Turn back of wheels to curb". On its own, this phrase does not plainly tell a driving model which way to steer. The figure 8.54, as the rule's own note describes it, shows the front wheels turned away from the curb on the right. That steering direction is in the diagram but not in the rule's action, so a model reading only the statement may misread it.

- Fix: Set action to "turn the front wheels away from the curb, so that the back of the front wheels faces the curb". Set statement to "WHEN parking facing uphill next to a curb, the DRIVER MUST turn the front wheels away from the curb, so that the back of the front wheels faces the curb."
- **Proposed triage: rejected, no change.** The action keeps the caption's words. The note already says what the diagram shows: the front wheels turned away from the curb. In the Texas turning gold set, a finding that asks for what the note already says is rejected.

## PARK-HILL-04: Uphill without a curb

> WHEN parking facing uphill where there is no curb, the DRIVER MUST turn the front wheels to the right.

### S2-067. Uphill condition is not supported by the cited diagram

*faithfulness* · major · medium confidence

The rule applies only "WHEN parking facing uphill where there is no curb". The cited figure 8.56 shows a vehicle with an arrow pointing up the page, a rough road edge on the right with no curb, and the front wheels turned right. Its caption 8.56-c reads only: "Turn wheels to right no curb". Neither says uphill. The arrow most plausibly shows the vehicle's facing direction, not the slope. The caption makes no-curb parking on a hill the condition, which may cover both uphill and downhill. The note admits the uphill reading is "inferred from the arrow". As written, the rule may leave a driver parked downhill without a curb with no guidance. It may also wrongly suggest that this case differs.

- Fix: Set when to "parking on a hill where there is no curb". Set statement to "WHEN parking on a hill where there is no curb, the DRIVER MUST turn the front wheels to the right." Change title to "Hill without a curb". Update the note: "Rests on a diagram under 'Parking on Hills' showing a vehicle beside a rough road edge without curb, wheels turned right, captioned 'Turn wheels to right no curb'; the diagram does not show whether the slope is up or down." If the uphill restriction is kept, cite the block that supports it.
- **Proposed triage: rejected, no change.** This re-raises the a0 check of the hill diagrams. The arrows tell uphill from downhill: 8.54's points up the page (uphill, with a curb) and 8.55's points down (downhill). 8.56's points up, as 8.54's does. 18.5 asks "In what direction should you turn your wheels when parking uphill without a curb?". The handbook gives no rule for downhill without a curb, so none is added.

### S2-068. Note relies on an uncited block 18.5

*citation* · minor · medium confidence

The note supports the uphill reading with "18.5 asks about parking uphill without a curb", but 18.5 is not in evidence. It cannot be checked from the cited blocks. A quiz question is also not a statement of the rule.

- Fix: Remove the reference to 18.5 from the note. If it is relied on, add 18.5 to evidence and explain in the note that it is a review question.
- **Proposed triage: rejected, no change.** Something mentioned only in a note needs no citation (Texas turning ruling). 18.5 supports the note's reading, not the rule.

## PARK-LEAVE-01: Leaving a space: check mirrors for pedestrians and children

> WHEN leaving any parking space, the DRIVER MUST use caution and check all mirrors to make sure nothing is obstructing the vehicle's path.

### S2-069. Emphasis on pedestrians and children is left out of the statement

*completeness* · minor · medium confidence

The handbook says 8.58: "check all of your mirrors to make sure nothing is obstructing your vehicle’s path, especially pedestrians or children." The figure caption adds 8.59-c: "Watch for children in residential areas". The rule's title promises "check mirrors for pedestrians and children". However, the action reads only "make sure nothing is obstructing the vehicle's path", and the special attention to pedestrians and children appears only in the note. A model reading the statement alone loses the handbook's explicit focus. Citing 8.59 and 8.59-c is also only justified by this dropped detail.

- Fix: Set action to "use caution and check all mirrors to make sure nothing is obstructing the vehicle's path, especially pedestrians or children". Update the statement to match: "WHEN leaving any parking space, the DRIVER MUST use caution and check all mirrors to make sure nothing is obstructing the vehicle's path, especially pedestrians or children."
- **Proposed triage: rejected, no change.** This re-raises a0 G3. Emphasis stays in the note, as in the Texas overtaking gold set. 8.59 and 8.59-c show the situation the rule covers.

### S2-070. "Use caution" is advice-style wording bundled under MUST

*strength* · minor · low confidence

The force table lists "be careful" as ADVICE wording. "Use caution" in 8.58 is close to "be careful": it is a general exhortation and not a checkable action. The rule nevertheless makes it a MUST alongside the concrete instruction "check all of your mirrors". Merging the two gives a vague exhortation obligation strength.

- Fix: Drop "use caution" from the MUST rule: action = "check all mirrors to make sure nothing is obstructing the vehicle's path, especially pedestrians or children" (INSTRUCTION, MUST). If kept, state the caution part as a separate ADVICE/SHOULD rule, with "use caution" listed as a vague term.
- **Proposed triage: fix.** task.md's force table reads "be careful" as ADVICE, and "use caution" says the same. The Texas turning gold set keeps 10.158's "Be careful" in USER-02's note. The action becomes "check all mirrors to make sure nothing is obstructing the vehicle's path", and the vague term "use caution" is removed. The note begins "8.58 also says to use caution when leaving any parking space." The title becomes "Leaving a space: check all mirrors". Low confidence. The alternative is a separate ADVICE rule, "SHOULD use caution".

## PARK-LEAVE-02: Look back when backing out

> WHEN backing out of a parking space, the DRIVER MUST look back before and while backing up.

### S2-071. Figure 8.59 does not support the look-back rule

*citation* · minor · medium confidence

The rule's only support is the sentence in 8.58: "Look back before and while you're backing up." Figure 8.59 shows a vehicle backing out of a driveway toward pedestrians, captioned 8.59-c: "Watch for children in residential areas". That figure supports a separate rule about watching for children (also in 8.58: "…especially pedestrians or children. Children often play between parked cars."). It does not show or state looking back before and while backing. Citing it here attaches unrelated material to this rule.

- Fix: Change evidence to ["8.58"]. Cite 8.59 and 8.59-c in the separate rule about watching for pedestrians and children when leaving a parking space.
- **Proposed triage: rejected, no change.** Figure 8.59 shows a car backing out of a driveway with children walking behind it (a0, checked). That is the situation in which the rule tells the driver to look back.

## PARK-ENF-01: Stopped by law enforcement: where to park

> WHEN stopped by law enforcement, the DRIVER SHOULD slow down, move the vehicle safely to the right of the road, and PARK as far to the right of the main traffic lane as possible, on the right shoulder if available, or otherwise on a nearby well-lighted side street or parking lot away from high volume traffic.

### S2-072. Condition 'stopped by law enforcement' does not cover the moment the actions apply

*clarity* · minor · medium confidence

The rule's condition is "WHEN stopped by law enforcement", but its first actions, "slow down, move the vehicle safely to the right of the road", happen before the vehicle has stopped. They apply once an officer signals the driver to pull over. Read literally, a driving model would only act after it had already stopped, so the slow-down and pull-right steps would never trigger. The handbook's own wording, 15.49: "If you are stopped by law enforcement, it is suggested you:", is idiomatic for being pulled over. The rule should make the trigger recognisable.

- Fix: Change `when` to "law enforcement signals the DRIVER to stop" and the statement to: "WHEN law enforcement signals the DRIVER to stop, the DRIVER SHOULD slow down, move the vehicle safely to the right of the road, and PARK as far to the right of the main traffic lane as possible, on the right shoulder if available, or otherwise on a nearby well-lighted side street or parking lot away from high volume traffic." Add to `note`: "Handbook says 'stopped by law enforcement', read as being signalled to pull over."
- **Proposed triage: rejected, no change.** The condition keeps 15.49's "If you are stopped by law enforcement", which means being pulled over. The list then gives the steps from slowing down to securing the vehicle.

## PARK-ENF-02: Stopped by law enforcement: secure the vehicle

> WHEN stopped by law enforcement AND the vehicle has been pulled over, the DRIVER SHOULD place the vehicle in a parking position, set the emergency brake, turn the engine off and activate the hazard warning lights.

### S2-073. Condition 'the vehicle has been pulled over' is not supported by the cited blocks

*citation* · minor · medium confidence

The rule's condition adds "AND the vehicle has been pulled over". The cited blocks only say 15.49: "If you are stopped by law enforcement, it is suggested you:" and 15.52: "Place the vehicle in a parking position, set the emergency brake, turn the engine off, and activate the hazard warning lights." Neither block mentions pulling over. The added condition is a reasonable reading of the sequence, and a neighbouring list item may well say to pull over, but nothing in the evidence shown supports it.

- Fix: Either cite the list item that tells the driver to pull over, if one exists, and note that the condition is inferred from the order of the list, or drop the extra condition: when = "stopped by law enforcement"; statement = "WHEN stopped by law enforcement, the DRIVER SHOULD place the vehicle in a parking position, set the emergency brake, turn the engine off and activate the hazard warning lights."
- **Proposed triage: rejected, no change.** 15.50 to 15.52 are a numbered list: slow down and move right, park, then secure the vehicle. The condition names the step before, as in S2-062.

## PARK-BRK-01: Breakdown: move off the pavement

> WHEN the vehicle breaks down on a HIGHWAY, the DRIVER MUST move the car off the pavement to the side of the road, UNLESS the car cannot be moved off the road.

### S2-074. Vehicle/car wording and pavement/road scope are inconsistent

*clarity* · minor · medium confidence

The rule says "the vehicle breaks down" but then "move the car" and "the car cannot be moved". The action also says "off the pavement to the side of the road", while the exception says "off the road". 10.52 reads "Move your car off the pavement to the side of the road", and 10.51 reads "If you can't get the car off the road…". Because the rule mixes these terms, a reader cannot tell whether the exception applies when the car can leave the pavement but cannot leave the road.

- Fix: Use one word for the vehicle throughout. Make the exception match the action:
- action: "move the vehicle off the pavement to the side of the road"
- unless: "the vehicle cannot be moved off the pavement"
Alternatively, add a note that 10.51 speaks of "off the road" while 10.52 speaks of "off the pavement".
- **Proposed triage: rejected, no change.** The rule keeps the handbook's words: 10.52's "Move your car off the pavement to the side of the road" and 10.51's "If you can't get the car off the road".

### S2-075. HIGHWAY widens the rule beyond the freeway section it comes from

*vocabulary* · minor · low confidence

HIGHWAY is defined as any publicly maintained way open to vehicles, which covers every public road. The cited blocks sit under the section "Highway Driving > Vehicle Breakdown", which 10.13 introduces with "Freeways, toll-roads, throughways, turnpikes, and expressways…". Applying the rule to every public road may be intended, but nothing in the rule records that choice.

- Fix: Add to note: "Stated in the Highway Driving section (freeways and expressways). HIGHWAY is used in its legal sense of any public way."
- **Proposed triage: rejected, no change.** This re-raises the a0 check. The breakdown list is under "Highway Driving", which defines a highway as any publicly maintained way (10.13), and its advice is not specific to freeways.

## PARK-BRK-02: Breakdown: warning lights

> WHEN the vehicle is stopped on or beside a HIGHWAY because of a breakdown, the DRIVER MUST turn on the emergency warning lights, or the taillights if there are no warning lights, and at night also turn on the lights inside the car.

### S2-076. Breakdown condition not supported by the cited block

*citation* · minor · medium confidence

The `when` clause "the vehicle is stopped on or beside a HIGHWAY because of a breakdown" is not supported by the only cited block. 10.53 is a bare list item: "Turn on your emergency warning lights. If you do not have warning lights, use your taillights. At night…". It does not mention a breakdown, stopping, or a location on or beside a highway. The situation comes only from the section heading "Highway Driving > Vehicle Breakdown" and presumably from an introducing block that is not cited. As cited, the rule's situation has no textual support.

- Fix: Add the block that introduces the breakdown list (the lead-in sentence of the Vehicle Breakdown list) to `evidence`. Add a note: "Condition taken from the Vehicle Breakdown section that introduces list item 10.53."
- **Proposed triage: rejected, no change.** The condition comes from the heading "Vehicle Breakdown" above 10.53. Headings are not cited (a0 C1). The Texas overtaking gold set rules that what is taken from the heading above a cited block rests on that heading.

### S2-077. At-night lighting reduced to interior lights only

*faithfulness* · minor · medium confidence

10.53 says "At night, in addition to your taillights and warning lights, turn the lights on inside of the car." This means that at night the taillights and the warning lights should both be on, plus the interior lights. The rule's action, "turn on the emergency warning lights, or the taillights if there are no warning lights, and at night also turn on the lights inside the car", keeps the either/or choice at night. A reader may therefore think that at night warning lights alone, plus interior lights, are enough.

- Fix: Set action to: "turn on the emergency warning lights, or the taillights if there are no warning lights, and at night have both the taillights and the warning lights on and also turn on the lights inside the car". Update the statement to match.
- **Proposed triage: rejected, no change.** 10.53's third sentence adds the lights inside the car "in addition to" the lights already named. It does not change the first two sentences' choice of warning lights or taillights. Low confidence.

### S2-078. Location uses the broad legal HIGHWAY definition and adds 'beside'

*vocabulary* · minor · low confidence

HIGHWAY is defined as "the width between the boundary lines of a publicly maintained way", which covers any public road. The rule adds "or beside" a HIGHWAY, which is not in the cited block. A location beside the boundary lines falls outside the defined term, so the condition reaches past what the vocabulary entry covers. The cited text itself names no location at all.

- Fix: Set when to: "the vehicle has broken down on a HIGHWAY". Alternatively, keep the current wording and add a note saying the location comes from the section heading, not from block 10.53.
- **Proposed triage: fix.** The condition becomes "the vehicle has broken down on a HIGHWAY", the wording of BRK-03 and BRK-04. HIGHWAY spans the whole width between the boundary lines (10.13). That includes the side of the road where BRK-01 moves the car, so "beside" is not needed.

## PARK-BRK-03: Breakdown: portable warning devices

> WHEN the vehicle has broken down on a HIGHWAY AND the car cannot be moved off the road, the DRIVER SHOULD use portable warning devices to warn oncoming traffic.

### S2-079. Inconsistent naming of the vehicle and road in the condition

*clarity* · minor · medium confidence

The condition reads "the vehicle has broken down on a HIGHWAY AND the car cannot be moved off the road". It switches from "vehicle" to "car" and from the defined term HIGHWAY to a lowercase "road". A reader cannot be sure these name the same vehicle and the same roadway, or whether the rule covers only cars. The source, 10.51, says "If you can't get the car off the road…", but the rule already generalises to "the vehicle" and should do so consistently.

- Fix: when: "the vehicle has broken down on a HIGHWAY AND the vehicle cannot be moved off the HIGHWAY"; statement: "WHEN the vehicle has broken down on a HIGHWAY AND the vehicle cannot be moved off the HIGHWAY, the DRIVER SHOULD use portable warning devices to warn oncoming traffic."
- **Proposed triage: rejected, no change.** Same as S2-074. "the car cannot be moved off the road" is 10.51's wording, and BRK-01's exception uses it too.

## PARK-CO-01: No motor running in a garage

> WHEN the vehicle is in a garage, the DRIVER MUST NOT leave the motor running.

### S2-080. Carbon-monoxide safety tip is outside the parking topic

*scope* · minor · low confidence

The task limits extraction to "parking (parking, stopping and standing a vehicle, and where each is not allowed)". The cited blocks are a carbon-monoxide safety tip from "Chapter 14: Additional Safety Tips". 15.131 reads: "Beware of carbon monoxide poisoning… Make sure you are getting plenty of fresh air." 15.133 reads: "Leave the motor running in a garage". The tip is about avoiding exhaust poisoning. It does not say where a vehicle may be parked, stopped or left standing. Including it in a ground-truth parking set may penalise extractions that correctly leave it out. The rule itself is faithful to the handbook, and its force and modal are correct.

- Fix: Either drop PARK-CO-01 from the parking ground truth, or keep it and add to `note`: "Safety tip from the carbon-monoxide section, included because it concerns a vehicle standing in a garage; borderline for the parking topic."
- **Proposed triage: rejected, no change.** CO-01 names a place where a vehicle must not be left with the motor running, which is a vehicle left standing idling. Low confidence.

## PARK-CO-03: Heater or air conditioner in an enclosed space

> WHEN the car is parked in an enclosed space with the windows closed, the DRIVER MUST NOT use the heater or air conditioner.

### S2-081. Carbon-monoxide safety tip is arguably outside the parking topic

*scope* · minor · low confidence

The topic covers parking, stopping and standing a vehicle, and where each is not allowed. This rule comes from the 'Carbon Monoxide' list in 'Chapter 14: Additional Safety Tips'. 15.137 reads: "Use the heater or air conditioner in a parked car with the windows closed in an enclosed space". It governs use of the climate controls in a car that is already parked, for occupant safety. It says nothing about how, where or when to park, stop or stand. The rule is faithful to its source, but it may not belong in a parking rule set.

- Fix: Confirm whether the parking topic is meant to include occupant-safety advice about parked cars. If it is not, drop PARK-CO-03 (and the CO group) from the parking set. If it is kept, add a note: "Included because it applies to a parked vehicle; it is an occupant-safety rule rather than a parking-location rule."
- **Proposed triage: rejected, no change.** CO-03 is about a car parked in an enclosed space, from the same "Don't" list (15.132) as CO-01 and CO-02. The danger is exhaust from the parked car (15.131). Low confidence.

## PARK-BIKE-01: Bicycle parking on a sidewalk

> WHEN the bicycle does not impede the normal and reasonable movement of pedestrian or other traffic on the sidewalk, the CYCLIST MAY STOP, STAND or PARK the bicycle on a sidewalk.

### S2-082. CYCLIST (a person riding a bicycle) does not match the handbook's actor

*actor* · minor · medium confidence

The rule's actor is "CYCLIST", defined in the vocabulary as "A person riding a bicycle." The handbook gives the permission to anyone: 8.29: "A person may stop, stand, or park a bicycle on a sidewalk…". A person parking or leaving a bicycle on a sidewalk is not riding it, so the defined term does not strictly describe the actor in this situation.

- Fix: Set actor to "person in charge of a bicycle", or add a vocabulary term such as BICYCLE OPERATOR ("a person riding or in charge of a bicycle"). Update the statement to match, e.g. "…, the person in charge of a bicycle MAY STOP, STAND or PARK the bicycle on a sidewalk."
- **Proposed triage: rejected, no change.** The person who stops, stands or parks the bicycle is the one who has been riding it. CYCLIST keeps the definition it has in the Texas turning gold set.

### S2-083. Conditional permission should use MAY ONLY

*modal* · minor · low confidence

8.29 grants the permission only "if the bicycle does not impede the normal and reasonable movement of pedestrian or other traffic on the sidewalk". The condition limits the permission, so a bicycle that impedes is not covered by it. The instructions define MAY ONLY as "allowed when the condition holds, and not otherwise". Plain MAY leaves open whether stopping, standing or parking a bicycle that impedes sidewalk traffic is allowed.

- Fix: Change modal to "MAY ONLY" and the statement to: "WHEN the bicycle does not impede the normal and reasonable movement of pedestrian or other traffic on the sidewalk, the CYCLIST MAY ONLY STOP, STAND or PARK the bicycle on a sidewalk." Alternatively, keep MAY and add a note that the permission is limited to that condition.
- **Proposed triage: rejected, no change.** This re-raises a0 P2. 8.29 gives a permission with a condition and does not say "only".

### S2-084. PARK and STAND definitions are not supported by their cited block

*vocabulary* · minor · low confidence

The rule uses PARK and STAND, and both vocabulary entries cite 8.12. That block only says "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." It does not support the rest of either definition: "occupied or not" for PARK and STAND, or "with or without the engine idling" for STAND. The idling wording also has no meaning for a bicycle.

- Fix: Cite the handbook block that actually defines parking and standing, if one exists. Otherwise, trim each definition to what 8.12 supports, or mark the rest as self-defined with empty evidence and a note.
- **Proposed triage: partly fixed.** Under S2-003, STAND no longer mentions the engine. The rest is rejected, as in S2-030. BIKE-01 keeps 8.29's "stop, stand, or park".

## PARK-BIKE-02: Bicycle: move off the street to stop or park

> WHEN about to STOP or PARK the bicycle, or make repairs to it, the CYCLIST MUST move off the street.

### S2-085. STOP's 'even momentarily' meaning makes cyclists leave the street at every halt

*vocabulary* · major · medium confidence

The rule uses the defined term STOP, whose vocabulary entry reads "To bring the vehicle to a halt, even momentarily." Read with that meaning, "WHEN about to STOP … the bicycle, … the CYCLIST MUST move off the street" would require a cyclist to leave the street even to halt at a stop sign, a red light or for traffic. The handbook does not mean that. 14.46: "Move off the street to stop, park, or make repairs to your bicycle" refers to stopping the bicycle for a time, alongside parking and repairs. The handbook also separates halts made to obey traffic controls: 8.12: "Temporarily stopping to obey signs, signals, etc. is not considered parking or standing." The defined term therefore widens the rule to situations where following it would be absurd and unsafe.

- Fix: Do not use the momentary-halt term STOP here. Rewrite the condition with a lowercase phrase and record the reading in the note. Set when: "about to stop the bicycle for a time (not a halt to obey traffic signs, signals or traffic), PARK it, or make repairs to it". Set statement: "WHEN about to stop the bicycle for a time (not a halt to obey traffic signs, signals or traffic), PARK it, or make repairs to it, the CYCLIST MUST move off the street." Add to vague_terms: {"term": "stop the bicycle for a time", "explanation": "no duration given"}. Add to the note: "'stop' in 14.46 is read as stopping for a while, not halting for traffic control; compare 8.12."
- **Proposed triage: fix, in a changed form.** With STOP's "even momentarily", the rule would send a cyclist off the street at every red light. BIKE-02 takes the exception that the NPSS rules take from 8.12 (a0 G1). The exception is "the CYCLIST is stopping temporarily to obey signs, signals or the like", with the vague term "or the like" ("8.12 says 'etc.' and does not say what else counts"). The note adds: "14.46 is not read as covering a halt to obey traffic controls; the exception is from 8.12, which sets such stops apart from parking and standing, and is read as covering a stop as well, as in PARK-NPSS-01." The judge's lowercase "stop" would fail stage 1 under the a1 ruling.

## No findings (10 rules)

PARK-GEN-01, PARK-GEN-04, PARK-NPSS-10, PARK-NP-01, PARK-PAR-03, PARK-PAR-04, PARK-HILL-03, PARK-LEAVE-03, PARK-BRK-04, PARK-CO-02
