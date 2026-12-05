# Error set: confirmed error types

These are the kinds of error that were confirmed and fixed at triage while building the parking gold set,
in steps a0–a3 and b0–b3.

Each example gives the step and the finding id:
- a0 = `a0_freeform_report.md`. M = major; V, C, G, P, VT, N = minor.
- a1 = `a1_format_report.txt`.
- S2 = `a2_atomic_report.md`.
- S3 = `a3_aggregate_report.md`.
- b0 = `b0_freeform_report.md` (m = minor). b2 S2 = `b2_atomic_report.md`. b3 S3 = `b3_aggregate_report.md`.

Rule ids are as they were at that step, without the PARK- prefix. At a0 (M3), the draft's GEN-02 to GEN-05
became GEN-01 to GEN-04. a0 findings use the draft's ids, and later steps use the new ones. New rules were
added at the end of their groups. c0 X = the human-only scope check in `c0_freeform_report.md`, run
after the freeze (2026-12-05). It removed BRK-03 and BRK-04; nothing was renumbered.

The companion list, `allow_list.md`, holds the reported errors that were rejected.

## Faithfulness: the rule says something the handbook does not

- **The stronger of two passages applied beyond the situation it covers.**
  - a0 M4: NPSS-07 applied the light rail table's "dangerous and illegal" (10.171) to every railroad
    track. It was split into NPSS-07 (railroad tracks, INSTRUCTION) and NPSS-10 (light rail tracks,
    REQUIREMENT).
- **A handbook word dropped, which widens or changes the rule.**
  - a0 G2: GEN-04 dropped 8.43's "remotely", so a keyless push-button start fitted the exception.
  - a0 G1: the NPSS exception dropped 8.12's "etc.". It is now "signs, signals or the like", listed as
    vague.
  - a0 G4: ENF-01 dropped 15.50's "move the vehicle safely to the right of the road".
  - S2-003 and 18 more (S2-008 to S2-042, S2-084): the rules built on 8.3's, 8.14's and 8.25's "stand
    idling" dropped "idling". NPSS-01 to NPSS-08, NPS-01 to NPS-05 and HWY-01 now say "allow the
    vehicle to STAND idling".
- **Words added that the handbook does not use.**
  - S2-053: DIS-04's "near an access or curb ramp". 8.36 says only "You may not block an access or curb
    ramp".
  - S2-063: PAR-08 applied the 6-inch minimum to the edge of the road. Only 16.109 gives the minimum,
    and only from the curb.
- **A condition narrower than the handbook's.**
  - a0 VT3 (changed at triage): NP-04's "near the scene of an emergency". 5.67 gives no setting, so the
    condition is now "about to PARK".
- **A defined term whose meaning makes the rule absurd.**
  - S2-085: BIKE-02's STOP ("even momentarily") sent a cyclist off the street at every red light. The
    rule now has the 8.12 exception that the NPSS rules have.

## Strength (force and modal)

- **The same duty at two strengths.**
  - a0 M3: GEN-01 (8.1, INSTRUCTION) repeated the steps of GEN-03 and GEN-04 (8.42, REQUIREMENT).
    GEN-01 was removed, and 8.1 is cited on the requirements.
- **A conditional permission written as MAY ONLY where the handbook does not say "only".**
  - a0 P2: BIKE-01 (8.29). It is now MAY.
- **Advice wording folded into a command.**
  - S2-070: LEAVE-01's "use caution", which says the same as task.md's ADVICE wording "be careful", was
    under MUST. It moved to the note, as 10.158's "Be careful" did in the Texas turning gold set.

## Penalties

- **A penalty on a rule part of which has no stated penalty.** The penalty stays empty, and the note gives
  the fine.
  - a0 P1: DIS-01. 8.31 fines illegal parking, but the rule also bans stopping and standing.

## Grammar and wording

- **A capitalized phrase with no vocabulary entry.**
  - a0 M1: NPSS-09's sign legend EMERGENCY STOPPING ONLY is now the sign's name in quotes, "Emergency
    Stopping Only". PAR-02's PARALLEL PARK is now PARALLEL PARKING.
- **A vocabulary term written in lowercase.**
  - a1: NPSS-09, NPS-04 ("STOP sign"), HWY-01, PAR-01, PAR-05, LEAVE-03 ("DRIVERS").
- **Emphasis or an "including" clause written into an action or condition.**
  - a0 G3: LEAVE-01's "especially pedestrians or children", now in the note. LEAVE-03's "including
    pulling away from a parking space parallel to the curb" was removed.
- **A reason written into the action.**
  - S2-057: PAR-02's "to alert any DRIVER who may be behind" is now the reason in the note.
- **Two facts in a condition joined by "because" instead of AND.**
  - S2-045: HWY-02, HWY-03 and HWY-04, where 8.25 says "If you cannot park off the road".
- **A condition that assumes the act the rule forbids.**
  - S2-052: DIS-03's "WHEN parking with a disabled parking windshield identification card, … MUST NOT
    use the card". The condition is now "the DRIVER has" a card.
- **A location outside the defined term.**
  - S2-078: BRK-02's "on or beside a HIGHWAY". It now says "broken down on a HIGHWAY", as BRK-03 and
    BRK-04 do.

## Vocabulary and terminology

- **A term defined by itself.**
  - a0 M2: STAND was "To allow a vehicle to stand, …".
- **A definition that changes the handbook's wording of an exclusion.**
  - a0 M2: PARK and STAND said "or traffic" for 8.12's "etc.". They now say "or the like".
- **A definition clause with no source, which widens the rules that use the term.**
  - S2-003 (reopening a0 M2): STAND's "with or without the engine idling". STAND is now "To keep a vehicle
    halted, occupied or not, other than temporarily stopping to obey signs, signals or the like."
- **A definition that builds in a rule.**
  - a0 V1: PARALLEL PARKING had 16.109's "6 to 18 inches from the curb". That is now the rule PAR-08.
- **A definition with words the handbook does not use.**
  - a0 V2: DISABLED PARKING SPACE was "reserved for vehicles carrying individuals with disabilities". The
    handbook reserves it for people.
- **A definition cited to a block that does not define the term.**
  - a0 M2: STAND cited 8.14, the lead-in to a list of rules.

## Citations

- **A section heading cited.** task.md does not list headings as citable blocks.
  - a0 C1: 8.2, 8.13, 8.21, 8.24, 8.30, 8.44, 8.53, 8.57 and 10.50, in 22 rules.
- **A list item cited without its lead-in.**
  - a0 C2: DIS-01's 8.33 without 8.32.
- **A block cited on a rule when another rule states it.**
  - S2-059: PAR-05 cited 8.49 and 16.109, whose rule is PAR-08 (added at a0 M5.1). PAR-05 now cites only
    8.48, and its note keeps the pointer.
  - b2 S2-002: GEN-02 cited 8.43, whose exception is GEN-03's UNLESS. GEN-02 now cites 8.1 and 8.42, and its
    note keeps the remark that 8.43 does not cover the brake.
- **An exception taken from a block that is not cited.**
  - b2 S2-045 (major): BIKE-02 took the 8.12 exception at S2-085 without citing 8.12. It now cites
    ["14.46", "8.12"], as the NPSS rules with the same exception do.

## Vague terms

- **A measure the handbook gives, with its unit, listed as vague.**
  - a0 VT1: PAR-01's "about two feet" and PAR-06's "about six inches".
- **A fact about the place listed as vague.**
  - a0 VT2: DIS-02's "a municipality that prohibits stopping or standing there".
- **A vague word or phrase kept in the statement but not listed.**
  - a0 VT3:
    - PAR-01: "large enough for the car".
    - PAR-03: "will not interfere with oncoming traffic".
    - ENF-01: "slow down", "safely", "as far to the right of the main traffic lane as possible" and
      "well-lighted".
    - DIS-04: "near an access or curb ramp", later removed under S2-053.
  - a0 G1: "or the like" (NPSS-01 to NPSS-06, NPSS-08). S2-085: "or the like" (BIKE-02).
- **A vague term listed for the extractor's own word.**
  - S2-053 (reopening a0 VT3): DIS-04's "near". The word and the entry were both removed.
- **An explanation about a word outside the entry's term.**
  - b2 S2-044: BIKE-01's "normal and reasonable movement" was explained as "what counts as impeding". The
    term is now "impede the normal and reasonable movement".

## Notes

- **A note that says only "Regulatory sign".** The note should say what the handbook's text says, and that
  6.115 makes the rule a requirement.
  - a0 N1: NPSS-08, NPSS-09, NPS-06 and NP-02.
- **An inference or reading not stated in the note.**
  - a0 G1: the 8.12 exception, which names parking and standing, is read as covering a stop as well.
  - a0 N3: PAR-01's "the car ahead" and PAR-03's position are read from the lower part of figure 8.39.
  - S2-037: NPS-06 keeps the sign's ban on standing, though 8.14 says "stand idling".
  - S2-054: DIS-04 reads 8.36's "block" as blocking the ramp with the vehicle.
  - S2-085: BIKE-02 reads 14.46's "stop" as not covering a halt to obey traffic controls.
- **A note that misstates what a block says.**
  - S2-005: GEN-03's note said that 8.1 gives "the same steps". 8.1 does not mention locking the ignition,
    and it includes the brake, which GEN-03 leaves out.
- **A note left out of date by a fix to another rule.**
  - b0 m1: after S2-063, PAR-05's note still called PAR-08 the rule "from the curb or edge of the road". It
    now calls PAR-08 the glossary's rule.
- **A missing link to a related rule.**
  - a0 N2:
    - HILL-01 ↔ HILL-02 to HILL-04: 8.42 does not say which way the wheels point; the diagrams do.
    - HWY-04 ↔ HWY-05: the same lights, from 8.28 and 10.11.
    - DIS-01 → DIS-03: when the card may be used.
  - a0 M4: NPSS-07 ↔ NPSS-10. a0 M5.1: PAR-05 → PAR-08. a0 M5.2: BIKE-01 ↔ BIKE-02. a0 M5.3: BRK-01 →
    BRK-03.
  - S2-002, S2-004: GEN-02 ↔ GEN-03, and both → HILL-01 (the parts of 8.42).
  - S2-061: PAR-06 ↔ PAR-08.
- **Two rules that pull different ways, without notes linking them**, where the handbook does not say how
  they fit.
  - a0 N2: DIS-01 (8.31: stopping or standing in the space is a violation) and DIS-02 (8.38: "certain
    municipalities also prohibit" it).

## Coverage: rules the set left out

- **A rule the handbook states only inside a vocabulary definition.**
  - a0 M5.1: 6 to 18 inches from the curb (16.109). Added as PAR-08.
- **A rule from another chapter that is about stopping or parking.**
  - a0 M5.2: move off the street to stop or park a bicycle (14.46). Added as BIKE-02.
- **The rest of a list that the set already takes.**
  - a0 M5.3, M5.4: the breakdown list (10.51, 10.54). Added as BRK-03 and BRK-04. Both were removed
    after c0 as human-only (c0 X1, X2).
  - S3-002: signal before pulling over to the side of the road (7.3, 7.9, 7.13), the counterpart of 7.6
    that LEAVE-03 takes. Added as GEN-05.
- **A rule split off where one passage was stretched over two situations.**
  - a0 M4: light rail tracks (10.171). Added as NPSS-10.

## Scope: rules a driving model cannot act on

Found after the final check (c0), by reviewer instruction. The gold set guides a driving model, so rules
that apply only to a human are out of scope (MTO parking c0 X2 and X3, MTO and CA turning).
- **A physical task that only a person outside the vehicle can do.**
  - c0 X1: a white cloth on the antenna or door handle, or the hood raised (old BRK-04).
  - c0 X2: portable warning devices (old BRK-03). Mentioned in BRK-01's note, which had named BRK-03.
