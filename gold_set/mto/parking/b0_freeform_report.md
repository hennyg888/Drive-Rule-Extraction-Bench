# Freeform error check: `gold_set/mto/parking/a3_aggregate.json`

Source: `corpus/mto` · Prompt: `prompts/formal-rules` (system.md, task.md, schema.json) · Topic: parking

Quotations from the handbook are given as `id`: "text", and some are trimmed with "…".

**What was checked**

- Each of the 92 rules was read against the text of its cited blocks.
- The rule set was read as a whole for conflicts between rules. Most of round a's fixes added exceptions and new rules (LOC-02, GEN-02, GEN-04, PULL-04, COND, PULL), so the check looked again at every pair of rules that tells the DRIVER where to stop.
- Round a's conventions were checked for consistency across the whole set:
  - lowercase "must" kept out of conditions (a2 S2-008, S2-123);
  - "parking space" narrowed to "parallel-parking space" where the source is the road test (a2 S2-085);
  - EMERGENCY VEHICLE in CAPITALS (a2 S2-109);
  - vague terms listed for hills and curves (a2 S2-009, S2-078).
- The corpus was searched again for "do not stop", "don't stop", "never stop", "block" and "stop in/on" to find rules that were left out.
- Past triages were applied: this scope's a0–a3 reports, and the overtaking `allow_list.md` and `error_set.md`.

**Result:** 92 rules and 12 vocabulary terms. 1 major and 5 minor findings.

**Triage:** every finding was triaged, and fixes were applied to `b0_freeform.json`, which started as an exact copy of `a3_aggregate.json`.
- One rule was added at the end of its group: **PARK-LOC-19**. Nothing was renumbered.
- After the fixes there are 93 rules and 12 vocabulary terms.
- Format check: checks 1–6 and 8 pass. Check 7 still reports PARKED, rejected in a1.

Severity: **Major** means the rule says something the handbook does not, misstates its strength, contradicts another rule, or breaks the grammar or vocabulary contract. **Minor** covers citation, wording, vague-term, coverage of borderline rules, or note issues.

---

## Major

### M1. LOC-02's shoulder duty still conflicts with the drowsiness and poor-visibility rules (PARK-LOC-02 vs COND-01, COND-02, COND-05, COND-08, COND-09)
After a3 S3-007, LOC-02 reads "WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal." Its condition still takes in a driver pulling over because of drowsiness or poor visibility. For those cases, other rules require something other than the shoulder:
- `13.36` (COND-01): "Pull off the road and park your vehicle in a safe, secure place. Use well-lit rest stops or truck stops on busy roads."
- `14.27` (COND-08): "If the fog is too dense to continue, pull completely off the road and try to position your vehicle in a safe parking area."
- `14.36` (COND-02) and `14.81` (COND-05): "…pull off the road into a safe parking area…".

The handbook treats the shoulder as *not* completely off the road (`13.58`: "find a safe place to pull completely off the road and park first. Do not park on the shoulder of the road"). So on a road with a shoulder, LOC-02 sends the drowsy or fog-bound driver to the shoulder, while the COND rules send them completely off the road or into a parking area. This is the same kind of conflict as a3 S3-007.
- Fix: widen LOC-02's exception: "…UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal OR the DRIVER is stopping because of drowsiness, fog, blowing snow or a whiteout". Name the COND rules in the note.
- **Triage: fixed as proposed.** The note now names COND-01, COND-02, COND-05, COND-08 and COND-09.

---

## Minor

- **m1. Lowercase "must" in DOOR-04's condition.** "WHEN a door of the stopped vehicle must be opened next to traffic, the DRIVER MUST…" is the pattern a2 fixed in LOC-02 (S2-008) and SNOW-01 (S2-123), but this instance was missed.
  - `11.10`: "When you must open a door next to traffic, keep it open only long enough to load or unload passengers."
  - **Triage: fixed**, applying the a2 convention: "WHEN a door of the stopped vehicle needs to be opened next to traffic…".
- **m2. PULL-11's condition holds almost everywhere.** "WHEN the DRIVER has not yet entered a roundabout AND an EMERGENCY VEHICLE approaches…" is true for any driver not in a roundabout. The case in `9.64` ("If you have not entered the roundabout yet…") is a driver approaching one.
  - **Triage: fixed.** Now "WHEN approaching a roundabout that the DRIVER has not yet entered AND an EMERGENCY VEHICLE approaches…".
- **m3. PULL-06's five-year suspension is stated without the condition another block gives.** a3 S3-006 added "a licence suspension of at least five years" from `23.36`: "If you fail to stop for a police officer (a minimum of five years)". But `30.70` says "If you are convicted of failing to stop for a police officer and the court believes you wilfully avoided police during pursuit… your licence will be suspended for a minimum of five years."
  - **Triage: fixed in the note.** It now says that 30.70 (in the snowmobile section) ties the five-year minimum to wilfully avoiding police, while 23.36 states it with no condition and is the wording recorded. 30.70 is about snowmobiles, so it is not cited.
- **m4. "Do not stop in a roundabout" is left out.** It is a "where stopping is not allowed" rule of the same kind as LOC-14 (missed freeway exit), LOC-16 (bike box) and LOC-17 (railway tracks).
  - `9.51`: "Keep moving: Once you are in the roundabout, do not stop except to avoid a collision; you have the right-of-way over entering traffic."
  - **Triage: added** as **PARK-LOC-19**, "Do not stop in a roundabout": "WHEN in a roundabout, the DRIVER MUST NOT stop, UNLESS stopping is needed to avoid a collision." INSTRUCTION, evidence `9.51`. 9.51 sits under the heading "Entering:", with no lead-in paragraph to cite. The note gives the reason and points to PULL-10 for emergency vehicles.
- **m5. OUT-02's gear wording for a parallel-parking space is not in its road-test source.** "move the gear selector to drive or shift into first gear" comes from the roadside-stop list (`11.52`). For leaving a parallel-parking space, `29.252` says only "Release the parking brake and select the correct gear to move back onto the road."
  - **Triage: fixed in the note**, which now quotes 29.252's wording. The action stays: pulling out of a parallel-parking space is a forward move, so drive or first gear is the correct gear. Splitting the rule (as a2 S2-085 considered) would add a near-duplicate.

---

## Checked and found correct
- **Round a's fixes are consistent with each other:**
  - GEN-02 and GEN-04's exceptions match the rules that keep the engine or lights on (RS-06, RS-08, COND-03, SNOW-02).
  - PULL-04's police exception agrees with PULL-07 and PULL-09.
  - LOC-01's curb exception agrees with PAR-01 to PAR-03.
  - Every "see PARK-…" pointer in the notes names an existing rule.
- **Scope, left out on purpose:** the general duty to stop for an approaching emergency vehicle (`13.91`, penalty `13.117`) and for a stopped school bus (`8.32`) are traffic-control stops. LOC-02's note already excludes those, and a3 S3-004 kept 13.117's penalty off the location rule PULL-01. The rule set covers where and how to pull over, park, stand or stop, not when traffic law requires a stop.
- **No new kinds of error were found** in the 86 rules that round a's atomic check already covered, or in its changes.
