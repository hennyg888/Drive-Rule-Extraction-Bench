# Freeform error check: `gold_set/mto/parking/b3_aggregate.json`

Source: `corpus/mto` · Prompt: `prompts/formal-rules` (system.md, task.md, schema.json) · Topic: parking

Quotations from the handbook are given as `id`: "text", and some are trimmed with "…". Rule ids are as they stand in `b3_aggregate.json`.

**What was checked**

- **Scope, by reviewer instruction.** Two kinds of rule are out of scope:
  1. snowmobile parking and stopping;
  2. rules whose trigger is a condition that affects only a human driver (such as drowsiness), or whose action only a human occupant can perform. A driving model could not act on these.

  Every rule was screened against both. The second test is the same reasoning as a0 M10.3, which left out "stay in your vehicle".
- **Errors.** Each of the 94 rules was read against the text of its cited blocks. The set was also read as a whole for conflicts, titles, notes and the knock-on effects of b3's changes (the PARK and STAND definitions, the merged COND and LOC rules).
- **Scripted checks.**
  - The format check: checks 1–6 and 8 pass. Check 7 reports PARKED, rejected in a1.
  - Every cited list item has its intro cited.
  - Vague words in the statements were compared against `vague_terms`.
  - Every rule id named in a note exists.
- **Past triages applied:** `allow_list.md` and `error_set.md`, and the a0–b3 reports.

**Result:** 94 rules, 13 vocabulary terms. 7 scope findings (out of scope or human-only), 0 major errors, 4 minor findings.

**Triage:** every finding has a **Triage** line under its proposal. The fixes were applied to `c0_freeform.json`, which started as an exact copy of `b3_aggregate.json`. `gold_set.json` is a frozen copy of `c0_freeform.json`.
- **Decisions:**
  - X1, X2, X3, X6 and X7 were fixed as proposed.
  - X4 (DOOR-05) and X5 (GEN-03) were kept by reviewer decision.
  - m1–m4 were ignored as too minor.
- **Removed:** SNOW-01, SNOW-02, COND-01, DOOR-02, and the vocabulary entries DUTCH REACH and WARNING SIGN OF SERIOUS DROWSINESS.
- **Renumbered**, with note references updated: DOOR-03 → DOOR-02, DOOR-04 → DOOR-03, DOOR-05 → DOOR-04; COND-02 … COND-10 → COND-01 … COND-09. The SNOW group is gone.
- **Format check on `gold_set.json`** (90 rules, 11 vocabulary terms): checks 1–6 and 8 pass. Check 7 still reports PARKED, rejected in a1. Every rule id named in a note exists.

**Record (§A4), 2026-12-01:**
- `gold_set.json`: sha256 `1a522fc7ab8f1d468a1fc17a36da119dd5453deaed1bc5da394ac2d4de8886a6`.
- **Prompts**, as hashed in the runs' `meta.json`:
  - extraction `prompts\formal-rules`, topic parking: `a215f1b78c54d0fde2c6465d12fa07f80632ef41adebc8da414d35520b416827`, the same as `extraction_outputs\anthropic\claude-opus-5.5\mto_parking_full-corpus_2026_11_27.json`;
  - atomic judge: `591c44868d535d78f26669cfaf535ac9ffb47c1484ef6967ac971ec24e4e76b0`;
  - aggregate judge: `e96627bec01a86798e2efb91a1fb8bd24f1b358e0c3c73ef5941e623bc746522`.
- **Models:** extractor `anthropic/claude-opus-5-5`; judges `openrouter/claude-opus-5.5`, effort medium.
- **Findings per step:**

  | Step | Findings | Rules after |
  |---|---|---|
  | 00 raw | — | 65 |
  | a0 | 10 major, 18 minor, plus a vague-term list and a scope list | 78 |
  | a1 | 6 format errors | 78 |
  | a2 | 125 (16 major, 109 minor) | 86 |
  | a3 | 12 (6 major, 6 minor) | 92 |
  | b0 | 6 (1 major, 5 minor) | 93 |
  | b1 | PARKED only | 93 |
  | b2 | 66 (14 major, 52 minor), on 62 rules | 95 |
  | b3 | 11 (2 major, 9 minor); then three strength splits merged back | 94 |
  | c0 | 7 scope findings, 0 major, 4 minor | 90 |

- **Judge cost (OpenRouter, billed):** $5.30 (a2 $1.78, a3 $0.98, b2 $1.48, b3 $0.99, and $0.07 for the 2-rule caching test).

- If every proposal is accepted, the result is 88 rules and 11 vocabulary terms.
- GEN, DOOR and COND would then be renumbered:
  - GEN-04 → GEN-03; DOOR-03 → DOOR-02; DOOR-04 → DOOR-03;
  - COND-02 … COND-10 → COND-01 … COND-09.
- The SNOW group would be removed.

---

## Scope: rules out of scope

### X1. Snowmobile rules (PARK-SNOW-01, PARK-SNOW-02)
Snowmobile parking is out of scope by reviewer instruction. Both rules rest only on the off-road chapter:
- `30.98`: "If you must stop on the trail, always select a location where you will be visible and pull over to the right as far as possible. If you are riding in a group, you should park the snowmobiles in single file and leave the vehicles running so you are visible at night."

**Knock-on edits:**
- GEN-02 and GEN-04 carry the exception "OR the vehicle is a snowmobile stopped on a trail in a group", cite `30.98`, and name PARK-SNOW-02 in their notes.
- DRIVER was widened to "…on a road or trail" only for these rules (a3 S3-012).
- The a0 M10.7 triage line and the scope section of `allow_list.md` list snowmobile stops as in scope.
- Fix: remove SNOW-01 and SNOW-02. Remove the snowmobile clause, the `30.98` citation and the SNOW-02 mention from GEN-02 and GEN-04. Set DRIVER back to the overtaking definition, "A person driving a motor vehicle on the road." Update `allow_list.md`, and record the reversal of a0 M10.7.
- **Proposed triage:** fix as proposed (reviewer instruction 1).
**Triage: fixed as proposed** (reviewer instruction 1). SNOW-01 and SNOW-02 were removed. The snowmobile clause, `30.98` and the SNOW-02 mention were removed from GEN-02 and GEN-04. DRIVER is again "A person driving a motor vehicle on the road." This reverses a0 M10.7 and a3 S3-012.

### X2. Drowsiness (PARK-COND-01)
"WHEN the DRIVER has any WARNING SIGN OF SERIOUS DROWSINESS, the DRIVER MUST pull off the road, PARK in a safe, secure place, using a well-lit rest stop or truck stop on a busy road, lock the doors, roll up the windows and take a nap."
- The trigger is a condition of a human driver (`13.27`–`13.36`). The action ("take a nap") is human too.

**Knock-on edits:**
- The vocabulary entry WARNING SIGN OF SERIOUS DROWSINESS would be unused.
- LOC-02's exception includes "the DRIVER is stopping because of drowsiness", cites `13.36`, and names PARK-COND-01 in its note.
- Fix: remove COND-01 and the vocabulary entry. In LOC-02, change the exception to "…OR the DRIVER is stopping because of fog, blowing snow or a whiteout", drop `13.36` and update the note.
- **Proposed triage:** fix as proposed (reviewer instruction 2).
**Triage: fixed as proposed** (reviewer instruction 2). COND-01 and WARNING SIGN OF SERIOUS DROWSINESS were removed. LOC-02's exception is now "…OR the DRIVER is stopping because of fog, blowing snow or a whiteout", with `13.36` dropped and the note updated.

### X3. The Dutch reach (PARK-DOOR-02)
"WHEN opening the DRIVER's door of a parked vehicle, the DRIVER SHOULD use the DUTCH REACH."
- `11.10`: "…the Dutch reach method, meaning you open the driver's door with your right hand as this will force a shoulder check at the same time."
- This is a human body technique: which hand opens the door, and the shoulder check it forces. The safety outcome is already required by DOOR-01 (do not endanger anyone or interfere with traffic) and DOOR-03 (check for cyclists).
- Fix: remove DOOR-02 and the vocabulary entry DUTCH REACH, which would be unused.
- **Proposed triage:** fix as proposed (reviewer instruction 2).
**Triage: fixed as proposed.** DOOR-02 and DUTCH REACH were removed.

### X4. Getting out on the side away from traffic (PARK-DOOR-05)
"WHEN getting out of a vehicle stopped on a freeway because of vehicle trouble, the DRIVER MUST leave through the door away from traffic, if possible."
- `15.10`: "Be careful getting out of your vehicle. If possible, leave through the door away from traffic."
- Getting out of the vehicle is something an occupant does, not something the driving model can carry out. It is the same kind as "stay in your vehicle" (`13.59`, `15.11`), which a0 M10.3 and b3 S3-002 left out because an autonomous driving model can't act on it.
- Fix: remove DOOR-05, and record that this reverses b3 S3-002.
- **Proposed triage:** fix as proposed (reviewer instruction 2).
**Triage: rejected — reviewer decision, kept.** DOOR-05 stays (now DOOR-04).

### X5. Children or animals left in the vehicle (PARK-GEN-03) — borderline
"WHEN the vehicle has been parked, the DRIVER MUST NOT leave children or animals in the vehicle."
- `11.12`: "Do not leave children or animals in the vehicle."
- The trigger is not a condition of the driver, but the duty is about supervising occupants, which a driving model does not do. It is close to X4.
- Against removal: the rule is a stated duty on the parking page, and a vehicle could at least warn about it.
- Fix: remove GEN-03, or keep it and say in the note that it concerns occupant supervision.
- **Proposed triage:** remove, as occupant supervision (reviewer instruction 2, by the a0 M10.3 reasoning). **Reviewer's call.**
**Triage: rejected — reviewer decision, kept.** GEN-03 stays.

### X6. A human-only step in the stuck-pedal conditions (PARK-COND-06, PARK-COND-10)
Both rules read "WHEN the gas pedal sticks AND lifting it with the foot has not worked, …".
- `15.5`: "First try to lift the pedal by slipping your foot under it. Do not reach down with your hands while the vehicle is moving. If this does not work, turn on your hazard lights, shift to neutral and stop…"
- A stuck accelerator is a vehicle failure that applies to a driving model, but the foot remedy applies only to a human.
- Fix: in both rules, set the condition to "the gas pedal sticks". COND-06's note records that 15.5's first steps (lift the pedal with the foot; don't reach down with the hands) apply only to a human driver and are left out.
- **Proposed triage:** fix as proposed (reviewer instruction 2).
**Triage: fixed as proposed.** COND-06 and COND-10 (now COND-05 and COND-07) read "WHEN the gas pedal sticks, …". COND-05's note records the human-only steps of 15.5.

### X7. A manual check in the headlight condition (PARK-COND-07)
"WHEN the headlights go out AND they stay out after the switch is checked, …".
- `15.7`: "Check the switch immediately. If the lights stay out, turn on your hazard lights and bring your vehicle to a safe stop off the road."
- Checking the switch by hand is the same kind of human step as X6.
- Fix: set the condition to "the headlights go out and stay out". The note keeps "check the switch immediately".
- **Proposed triage:** fix as proposed, for consistency with X6. Minor.
**Triage: fixed as proposed.** COND-07 (now COND-06) reads "WHEN the headlights go out and stay out, …". The switch check is in the note.

### Screened and kept
- **Releasing the throttle** (COND-04 "take the foot off the gas pedal", COND-11): this is a vehicle control action the model performs. The handbook's wording is kept.
- **Securing the vehicle** (GEN-02 "remove the key and lock the door"; SEC-01; RS-07, RS-08).
- **Perception checks** (mirrors, blind spots, "look all around", "look behind"): kept, as in the overtaking set (PROC-01's blind-spot check). A driving model does them with its sensors.
- **LOC-12, "WHEN the DRIVER wishes to watch an animal"**: a passenger can ask for this stop, and the rule is about where to stop.
- **Police and emergency-vehicle pull-overs (PULL), and the vehicle-failure stops (COND)**: these apply to a driving model. They were ruled in scope in a0 M10.

---

## Major

None found.
- **b3's PARK and STAND definitions** ("…other than a stop required by traffic, a traffic control device or a police officer") remove the conflicts S3-011 found. Checked against the LOC distances, SIGN-02 to SIGN-04 and LOC-14.
- **The merged rules** COND-02, COND-05 and LOC-17 now follow the strength principle in `allow_list.md`, and the notes that point to them are correct.
- **No rule contradicts another in the same situation.** The pairs checked include LOC-02 vs the PULL, LOC-12 and COND rules; GEN-02/GEN-04 vs RS-06, RS-08 and COND-03; PULL-04 vs PULL-07; LOC-19 vs PULL-10.

---

## Minor

- **m1. OUT-04's "the way is clear" is not listed as vague.** "…check the mirrors and blind spot to make sure the way is clear of vehicles and cyclists." RS-01 and PAR-07 list the same phrase ("the way is clear", "no gap given"), so the three are inconsistent.
  - Fix: add {"term": "the way is clear of vehicles and cyclists", "explanation": "no gap given"}.
  - **Proposed triage:** fix (vague term not listed, the most common error type in `error_set.md`).
  - **Triage: ignored** — reviewer decision: too minor to act on.
- **m2. ACC-03's permission reaches the curb areas that ACC-02 limits to pick-up and drop-off.**
  - ACC-03: "…the DRIVER MAY PARK, STAND or stop in designated disabled parking, standing and stopping areas." With b3's definition, STAND covers a non-loading stop.
  - ACC-02 allows a stop at a reserved curb area only "…AND the stop is to pick up or drop off passengers with disabilities".
  - `18.38`: "This sign reserves curb area for vehicles displaying a valid Accessible Person Parking Permit picking up and dropping off passengers with disabilities."
  - `11.16`: "The permit entitles the vehicle … to park in designated disabled parking, standing and stopping areas."

  So a permit vehicle may STAND at the reserved curb under ACC-03 but not under ACC-02. Both rest on handbook text: 11.16 is general, and 18.38 is specific to the curb area.
  - Fix: add to ACC-03's unless "the area is a curb area reserved for picking up and dropping off passengers with disabilities AND the stop is not to pick up or drop off such passengers". Or link the rules in both notes, as overtaking b3 S3-004 did for a MAY and a MUST that both rest on the handbook.
  - **Proposed triage:** fix by linking the notes. ACC-03's note gets "At curb areas reserved for pick-up and drop-off, the stop is limited to picking up or dropping off passengers with disabilities (PARK-ACC-02)", and ACC-02's note points back.
  - **Triage: ignored** — reviewer decision: too minor to act on.
- **m3. PULL-07 and PULL-09's titles still say only "police".** Since b2 S2-063, both conditions read "a police officer or other enforcement officer".
  - Fix: titles "Pulled over by an officer: stop on the shoulder" and "Pulled over by an officer: may stop on a nearby side street".
  - **Proposed triage:** fix (title that does not match the statement, `error_set.md`).
  - **Triage: ignored** — reviewer decision: too minor to act on.
- **m4. allow_list.md and error_set.md will need updating if the scope findings are accepted.**
  - `allow_list.md`'s scope section lists snowmobile trail stops and the freeway door (15.10) as in scope.
  - The strength section uses the b3 ids COND-06 and COND-08, which X1–X5 would renumber to COND-05 and COND-07.
  - Fix:
    - Move snowmobiles and DOOR-05 to "Out of scope".
    - Add the human-only test with its examples (X2–X7).
    - Note the c0 renumbering.
  - **Proposed triage:** fix, together with the accepted scope findings.
  - **Triage: ignored** — reviewer decision: too minor to act on.

---

## Checked and found correct
- Every cited id exists, every cited list item has its intro cited, and every rule id named in a note exists.
- The penalties match the handbook: DOOR-01 (22.133, three points) and PULL-06 (22.99, 23.36; its note records 30.70's condition).
- The stronger-wording notes are correct: RS-03, PULL-07, COND-02, COND-05, LOC-17, ACC-01.
- The exceptions added in a3–b3 cite their support, and their notes say they are inferred (GEN-02, GEN-04, LOC-01, LOC-02, PULL-04).
