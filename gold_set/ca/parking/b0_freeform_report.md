# Freeform error check: `gold_set/ca/parking/a3_aggregate.json`

Source: `corpus/ca` · Prompt: `prompts/formal-rules` (system.md, task.md, schema.json) · Topic: parking · Round b, stage 0

Quotations from the handbook are given as `id`: "text", and some are trimmed with "…".

**What was checked**

- The format check (`check_format.py a3_aggregate.json --handbook ca`) passes with no errors: 62 rules, 6 vocabulary terms and 102 cited ids.
- Each rule was read against its cited blocks and the blocks around them:
  - `9.28`–`9.65`, `10.72`–`10.75`, `10.103` and `10.160`–`10.165`;
  - `11.2`–`11.61` and `11.68`–`11.71`;
  - `12.31`, `12.85`, `12.89`, `12.94`–`12.108` and `12.135`–`12.141`;
  - `13.18`, `13.21`, `13.34`–`13.40` and `13.165`–`13.173`;
  - `15.24`–`15.43`, `15.128`–`15.134`, `15.144`–`15.145`, `16.31`–`16.33` and `17.41`–`17.53`.
- Extra attention went to the rules added in round a: PAR-07, HILL-06, CURB-07, PROH-14, NOSTP-05, NOSTP-06 and EMER-12 to EMER-14. It also went to the rules a3 changed: EMER-01, EMER-05 and EMER-07.
- The figure claims added in notes during round a (HILL-03, CURB-05, CURB-06) match what a0 recorded on viewing 11.21, 11.29 and 11.36.
- Findings were weighed only against the CA parking triage records: the a0–a3 reports, `allow_list.md` and `error_set.md`, and the finished CA overtaking gold set's rulings where those records cite them. Nothing settled there is raised again. That includes:
  - the curb rules as INSTRUCTIONs and the PROH rules as REQUIREMENTs (a0 M4, a2 S2-033, a3 S3-007);
  - park, stop and stand in lowercase (a0 M3);
  - keeping EMER-08 as one rule, with no new evidence (a2 S2-062; M1 gives new evidence);
  - PROH-07 without 11.59 and 11.60 (a2 S2-043, a3 S3-003);
  - the four-hour removal in EMER-06's note (a0 P1, a3 S3-008);
  - scope: stops required by right of way, such as for emergency vehicles, stay out (a3 S3-001), and so does hand-over-hand steering (a3 S3-002).
- I also checked that the conventions decided in round a are applied everywhere:
  - list lead-ins are cited (a0 C1);
  - a fact that leans on another fact's subject gets its own subject (a2 S2-003, S2-006);
  - the handbook's vague words are kept and listed;
  - notes link related rules (a0 N4);
  - inferred exceptions are stated in the note (a0 M8, a3 S3-005);
  - rules shown only by a sign name it by its meaning and cite `12.85` and `12.89` (a0 M9.1, M9.3).

**Result:** 62 rules and 6 vocabulary terms. **2 major and 2 minor findings.** Both majors concern 17.49, the situations on a freeway where it is safer to get out of the vehicle and stay away. The minors are a consistency gap left by a2 S2-009 and a missing link back from a3 S3-005.

**Proposed triage:** each finding has a **Proposed triage** line under its fix. All four are proposed for a fix. The triage was accepted as proposed, including the judgement call. The fixes have been applied to `b0_freeform.json`, which started as an exact copy of `a3_aggregate.json`.
- M1 splits EMER-08. EMER-08 keeps exiting on the right side, and a new EMER-15 takes returning to the vehicle, with 17.49's situations as its exceptions.
- M2 adds EMER-16, an ADVICE rule for 17.49. This is a judgement call: the alternative is to leave 17.49 as exceptions only, as a0 M8 did.
- m1 and m2 change one action (GEN-06) and one note (EMER-09).
- The new rules go at the end of the EMER group, so no rule is renumbered. `b0_freeform.json` has 64 rules and 6 vocabulary terms. Stage 1 on it passes all 8 checks with no format errors.

Severity: **Major** means the rule says something the handbook does not, misstates its strength, breaks the grammar, or conflicts with another rule; a rule left out is major too, as at a0 M9. **Minor** covers citation, wording, vague-term and note issues.

---

## Major

### M1. EMER-08 requires returning to the vehicle where 17.49 says it is safer to stay away (PARK-EMER-08)

EMER-08 reads: "WHEN the vehicle is disabled on a freeway AND the DRIVER needs to get out of the vehicle, the DRIVER MUST exit and get back in on the right side, away from traffic, and return to the vehicle as soon as the DRIVER can."
- `17.46`: "Return to your vehicle as soon as you can. Get back into the vehicle from the right side (away from traffic)."
- `17.49`: "There are certain circumstances where it is safer to get out of your vehicle and stay away. These include situations where there is:", followed by `17.50` "Not enough space on the shoulder.", `17.51` "A guardrail." and `17.52` "An area for you to safely stay away from freeway lanes."

EMER-07 already takes 17.49's situations as exceptions (a0 M8). EMER-08 has none. So where there is a guardrail, a driver who gets out and stays away, as 17.49 advises, breaks EMER-08's duty to return as soon as the DRIVER can.

An UNLESS on EMER-08 as it stands would lift too much. Exiting on the right side, away from traffic (`17.44`), still applies in those situations; only returning should be lifted. a0 M6 fixed the same kind of problem by splitting CURB-05 (`error_set.md`: "A rule whose exception should lift only part of the action → split").

a2 S2-062 rejected splitting EMER-08 ("One situation at one strength"). The new evidence is that the two parts need different exceptions. The atomic judge could not see this, because EMER-08 does not cite 17.49.

- Fix: split EMER-08 into two rules.
  - **PARK-EMER-08** keeps the exit, retitled "Exit on the right side": "WHEN the vehicle is disabled on a freeway AND the DRIVER needs to get out of the vehicle, the DRIVER MUST exit on the right side, away from traffic."
    - Evidence `17.42`, `17.44`. No vague terms.
    - Note: "Returning to the vehicle and getting back in on the right side (17.46) is PARK-EMER-15."
  - New **PARK-EMER-15**, "Return to the vehicle and get back in on the right side", INSTRUCTION / MUST, actor DRIVER: "WHEN the vehicle is disabled on a freeway AND the DRIVER is out of the vehicle, the DRIVER MUST return to the vehicle as soon as the DRIVER can and get back in on the right side, away from traffic, UNLESS there is not enough space on the shoulder OR there is a guardrail OR there is an area to safely stay away from the freeway lanes."
    - The exception has EMER-07's wording.
    - Vague terms: "as soon as the DRIVER can" (no time given), moved from EMER-08; "not enough space" (no width given) and "safely stay away" (no distance given), as in EMER-07.
    - Evidence `17.42`, `17.46`, `17.49`, `17.50`, `17.51`, `17.52`.
    - Note: "The exceptions are the situations in 17.49, where it is safer to get out of the vehicle and stay away, as in PARK-EMER-07; its list begins 'These include', so it may not be complete. PARK-EMER-08 covers getting out."
- Confidence: medium.
- **Proposed triage: fix as proposed.**

### M2. 17.49's advice to get out and stay away is not a rule (coverage)

- `17.49`: "There are certain circumstances where it is safer to get out of your vehicle and stay away. These include situations where there is:", followed by 17.50–17.52 (M1).

The set uses 17.49 only to lift duties: EMER-07's exceptions, and EMER-15's after M1. In those situations it says what the driver need not do, but not what the handbook advises doing. a0 M9.4 recorded 15.134's "It may be safer to pull over" as the ADVICE rule EMER-14. 17.49's "it is safer to get out of your vehicle and stay away" is the same kind of statement.

- Fix: add **PARK-EMER-16**, "Get out and stay away when it is safer", ADVICE / SHOULD, actor DRIVER: "WHEN the vehicle is disabled on a freeway AND there is a guardrail, an area to safely stay away from the freeway lanes, or not enough space on the shoulder, the DRIVER SHOULD get out of the vehicle and stay away."
  - The three situations are one fact joined by a lowercase "or", as in CURB-06 (a2 S2-036), because the grammar does not mix AND and OR in one condition. They are listed in a different order from 17.50–17.52, so that "not" cannot be read as applying to all three.
  - Vague terms: "safely stay away" (no distance given), "not enough space" (no width given), "stay away" (no distance or place given).
  - Evidence `17.42`, `17.49`, `17.50`, `17.51`, `17.52`.
  - Note: "17.49 says it is safer to get out of the vehicle and stay away in these situations; recorded as ADVICE, like PARK-EMER-14. Its list begins 'These include', so it may not be complete. PARK-EMER-07 and PARK-EMER-15 do not apply in these situations."
- Confidence: medium-low.
- **Proposed triage: fix as proposed (judgement call).** The alternative is to leave 17.49 as exceptions only, as a0 M8 did, which records what the driver need not do but not what the handbook advises.

---

## Minor

**m1. GEN-06 gives only part of 15.25's method for checking the blind spots (PARK-GEN-06).**
- GEN-06: "…the DRIVER MUST check the blind spots by looking over the right and left shoulders, look carefully for passing vehicles, bicycles and motorcycles, and exit only when safe."
- GEN-04: "…the DRIVER MUST check the blind spots by looking over the right and left shoulders out of the side windows, turning only the head and not the whole body or the steering wheel."
- `15.25`: "To check your blind spots, look over your right and left shoulders out of your side windows. Only turn your head when you look. Do not turn your whole body or steering wheel. Check your blind spots before you:", with `15.33`: "Open your car door."

a0 G3 gave GEN-04 the whole method. a2 S2-009 then added the blind-spot check to GEN-06 with only its first part. The same check, from the same block, is now described in two ways.
- Fix: GEN-06's action becomes "check the blind spots by looking over the right and left shoulders out of the side windows, turning only the head and not the whole body or the steering wheel, look carefully for passing vehicles, bicycles and motorcycles, and exit only when safe".
- Confidence: medium.
- **Proposed triage: fix as proposed.**

**m2. EMER-09's note does not name EMER-01 (PARK-EMER-09).**
- EMER-09's note: "Handbook notes they help other vehicles see you at night and in different weather. Softer than the general instruction in 9.61."

Since a3 S3-005, EMER-01 (9.61) has "UNLESS the vehicle is on a freeway", and its note points to EMER-09. EMER-09 does not point back (`error_set.md`: "A missing link to a related rule", a0 N4, a3 S3-006).
- Fix: the note's last sentence becomes "Softer than the general instruction in 9.61 (PARK-EMER-01), which does not apply on a freeway."
- Confidence: medium.
- **Proposed triage: fix as proposed.**

---

## Considered and not raised

- **Rules added or changed in round a, apart from M1 and m1, were found sound:** PAR-07, HILL-06, CURB-07, PROH-14, NOSTP-05, NOSTP-06, EMER-12, EMER-13 and EMER-14, and EMER-01, EMER-05 and EMER-07 as a3 left them. Each matches its handbook wording, strength and notes, and none conflicts with another rule.
- **GEN-02 and CURB-05 for a bus driver.** GEN-02 bans stopping in an area signed for public transit buses only, and CURB-05's exception lets a bus stop at a red zone marked for buses only. The two rules do not contradict each other. CURB-05's exception only lifts CURB-05's own ban and permits nothing, so both rules can be kept. 10.103 is written for other vehicles' drivers ("you may cross a bus lane to make a right turn"). An exception for buses would be inferred with no conflict to resolve.
- **EMER-11's "SHOULD consider pulling off the road".** "consider" is 15.145's own word, and a0 M7.4 kept it. a2 S2-072 removed it from EMER-14 because 15.134 does not use it.
- **Conditions with no subject, such as GEN-05's "stopping to pull into a parking space OR pulling up to or away from the curb".** Each fact stands on its own, as PROH-03's do (a2 S2-041). a2 S2-003 and S2-006 gave subjects only to facts that leaned on another fact's subject or on "about to".
- **"approaching" in PAR-03's action** ("look … for approaching vehicles and pedestrians"). It is 11.7's wording, and it says what to look for, not when the rule applies.
- **"on a freeway" in EMER-05, "on the freeway" in EMER-09, and "disabled on a freeway" in EMER-08.** These are the same situation, in 17.42's and the heading 17.41's words. The difference does not change any rule.
- **NOSTP-03 cites 12.140 without 12.139.** 12.139 does not introduce the list, and a0 accepted NOSTP-03 as general.
- **EMER-06 ("completely off the pavement") and EMER-10 ("completely onto the right shoulder").** a3 S3-006 settled this: a driver can do both.
