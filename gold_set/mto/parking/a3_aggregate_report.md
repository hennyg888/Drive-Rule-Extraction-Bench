# Aggregate check (stage 3): gold_set\mto\parking\a2_atomic.json

Judge: openrouter/claude-opus-5.5 · run folder: `runs\20261201-225447-check-aggregate-parking-a3` (request, response, findings.jsonl, triage.csv) · 86 rules, whole corpus · $0.9843

**12 findings** (6 major, 6 minor): 6 coverage, 5 conflict, 1 other.

**Triage:** every finding has a Triage line below it. Fixes were applied to `a3_aggregate.json`, which started as an exact copy of `a2_atomic.json`.
- **Counts:** 9 fixed, 3 rejected. All 6 major findings were fixed. The rejected ones re-raise earlier decisions without new evidence: S3-004 (a0 M10.2), S3-005 (a0 C3), S3-011 (a0 M6).
- **Added rules**, appended at the end of their groups, so nothing was renumbered: LOC-17 and LOC-18 (S3-001), COND-11 (S3-003), PULL-10 to PULL-12 (S3-002).
- **Vocabulary:** DRIVER is now "A person driving a motor vehicle on a road or trail." (S3-012).
- **Format check on `a3_aggregate.json`** (92 rules, 12 vocabulary terms): checks 1–6 and 8 pass. Check 7 still reports PARKED, rejected in a1.

## Coverage

### S3-001. Advice not to stop on railway tracks is not covered

*missing rule* · major · high confidence · rules: no rule

8.16: "Avoid stopping in the middle of railway tracks; for example, in heavy traffic, make sure you have enough room to cross the tracks completely before you begin." This is a place where stopping is discouraged, which is squarely within the topic. No rule states it. PARK-LOC-10 covers only parking within 15 m of the nearest rail.

- Fix: Add PARK-LOC-17: force ADVICE, modal SHOULD NOT, actor DRIVER, when "approaching a railway crossing", action "stop on the railway tracks, and before starting to cross should make sure there is enough room to cross the tracks completely", unless "". Evidence ["8.10","8.16"]. Vague term "enough room".

**Triage:** fixed, split by strength (as in overtaking a0 M6). New **PARK-LOC-17** (ADVICE, from 'Avoid'): "WHEN crossing railway tracks, the DRIVER SHOULD NOT stop in the middle of the tracks." New **PARK-LOC-18** (INSTRUCTION): "WHEN about to cross railway tracks, the DRIVER MUST make sure there is enough room to cross the tracks completely before starting to cross." Both cite 8.10 (list intro) and 8.16.

### S3-002. Where to pull over for an emergency vehicle at a roundabout or intersection is missing

*missing rule* · major · medium confidence · rules: PARK-PULL-01, PARK-PULL-03

The PULL group sets out where to stop for an emergency vehicle but leaves out two location rules. 9.64: "If you are in a roundabout when an emergency vehicle approaches, exit at your intended exit and proceed beyond the traffic island before pulling over. If you have not entered the roundabout yet, pull over to the right if possible…". 13.94: "If you are in an intersection and preparing to make a turn… abandon the turn and clear the intersection by proceeding straight… then pull to the right and stop."

- Fix: Add PARK-PULL-10 (INSTRUCTION, MUST): when "in a roundabout AND an EMERGENCY VEHICLE approaches", action "exit at the intended exit and proceed beyond the traffic island before pulling over". Evidence ["9.64"]. Add PARK-PULL-11 (ADVICE, SHOULD): when "in an intersection preparing to turn AND an EMERGENCY VEHICLE is approaching", action "abandon the turn, proceed straight when safe, then pull to the right and stop". Evidence ["13.94"].

**Triage:** fixed. Pulling-over locations for emergency vehicles were ruled in scope in a0 M10.2. 9.64 has two cases, so it gives two rules. New **PARK-PULL-10**: "WHEN in a roundabout AND an EMERGENCY VEHICLE approaches, the DRIVER MUST exit at the intended exit and proceed beyond the traffic island before pulling over." New **PARK-PULL-11**: "WHEN the DRIVER has not yet entered a roundabout AND an EMERGENCY VEHICLE approaches, the DRIVER MUST pull over to the right if possible and wait until the EMERGENCY VEHICLE has passed." New **PARK-PULL-12** (ADVICE, 13.94's 'should'): "…in an intersection AND preparing to make a turn AND an EMERGENCY VEHICLE is approaching, the DRIVER SHOULD abandon the turn, clear the intersection by proceeding straight when safe to do so, then pull to the right and stop."

### S3-003. Tire blowout: stop off the road is not covered, though the parallel emergencies are

*missing rule* · minor · medium confidence · rules: PARK-COND-07

The COND group includes stopping off the road for a stuck gas pedal (15.5) and for failed headlights (15.7). It leaves out 15.16: "Take your foot off the gas pedal to slow down and steer the vehicle firmly… Bring the vehicle to a stop off the road."

- Fix: Add PARK-COND-11 (INSTRUCTION, MUST): when "a tire blows out", action "take the foot off the gas pedal, steer firmly in the intended direction and bring the vehicle to a stop off the road". Evidence ["15.16"].

**Triage:** fixed, consistent with a0 M10.4 (stuck pedal and failed headlights were added). New **PARK-COND-11**: "WHEN a tire blows out, the DRIVER MUST take the foot off the gas pedal to slow down, steer the vehicle firmly in the intended direction and bring the vehicle to a stop off the road." (15.16; vague term "firmly").

### S3-004. Penalty for failing to stop for an emergency vehicle is not recorded

*missing penalty* · minor · high confidence · rules: PARK-PULL-01

13.117: "If you don't stop, you can be fined and get three demerit points for a first offence… you could also go to jail for up to six months." PARK-PULL-01 has penalty "" and does not cite 13.117.

- Fix: Set PARK-PULL-01 penalty to "Fine and three demerit points for a first offence; higher fines and up to six months in jail for later offences." Add 13.117 to its evidence.

**Triage:** rejected. PULL-01 is about where to stop. The 13.117 penalty is for not stopping at all, as decided when PULL-01 was added in a0 M10.2. Re-raising needs new evidence (overtaking allow list).

### S3-005. Penalty for misuse of an Accessible Parking Permit is not recorded

*missing penalty* · minor · medium confidence · rules: PARK-ACC-01, PARK-ACC-02, PARK-ACC-03

11.24: "Misuse of an Accessible Parking Permit will result in fines and revoked privileges." None of the ACC rules records this penalty or cites 11.24.

- Fix: Add penalty "Fines and revoked permit privileges (misuse of permit)." to PARK-ACC-01 and PARK-ACC-02, and cite 11.24.

**Triage:** rejected. Settled in a0 C3: permit misuse is a different offence from parking without a permit, and no penalty is inferred unless the handbook links it to the rule (overtaking a0 C6).

### S3-006. Licence suspension for failing to stop for police is omitted from the penalty

*missing penalty* · minor · medium confidence · rules: PARK-PULL-06

23.35–23.36: "Your licence will be suspended: If you fail to stop for a police officer (a minimum of five years)". PARK-PULL-06's penalty gives the seven demerit points and a general risk of suspension, but not this mandatory minimum.

- Fix: Append "; mandatory licence suspension of at least five years" to the penalty and add 23.35 and 23.36 to the evidence.

**Triage:** fixed. 23.36, under 'Mandatory HTA suspensions', names this exact offence. PULL-06's penalty now includes "a licence suspension of at least five years", it cites 23.35 (list intro) and 23.36, and the note traces each part of the penalty (overtaking a0 C5).

## Conflicts

### S3-007. General 'stop on the shoulder' rule contradicts rules that forbid the shoulder or require stopping at the curb

*contradiction* · major · high confidence · rules: PARK-LOC-02, PARK-PULL-04, PARK-PULL-08, PARK-LOC-12, PARK-RS-03, PARK-PULL-01

PARK-LOC-02 says: "WHEN the DRIVER needs to pull over and stop for some reason, the DRIVER MUST drive off the road onto the shoulder." Its condition has no limit, so it covers every pull-over. Several rules tell the same DRIVER the opposite in situations its condition takes in. PARK-PULL-04 ("MUST NOT move onto or stop on the shoulder" for an emergency vehicle; 13.92). PARK-PULL-08 (freeway, "MUST NOT drive on or block the shoulder"; 13.103). PARK-LOC-12 (watching an animal, "not PARK on the shoulder"; 13.58). PARK-RS-03 and PARK-PULL-01 (stop at the curb, on the roadway). The note on LOC-02 says the rule does not concern stops required by signals, signs or traffic. The statement itself has no such limit and no exceptions.

- Fix: Narrow PARK-LOC-02 to the 11.3 context: when: "the DRIVER must stop on a road that has a shoulder AND no other rule directs where to stop". Add unless: "an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal". Add cross-references to PARK-PULL-04, PARK-PULL-08 and PARK-LOC-12 in its note.

**Triage:** fixed. LOC-02 now reads "WHEN the DRIVER needs to pull over and stop for some reason on a road that has a shoulder, the DRIVER MUST drive off the road onto the shoulder, UNLESS an EMERGENCY VEHICLE is approaching OR the DRIVER is stopping to watch an animal." The note links PULL-04, PULL-08, LOC-12 and RS-03. The curb rules (RS-03, PULL-01) no longer overlap, because LOC-02 now applies only where there is a shoulder.

### S3-008. 'Never park on the travelled part of the road' clashes with curbside parallel parking

*inconsistent terms* · major · medium confidence · rules: PARK-LOC-01, PARK-PAR-01, PARK-PAR-03, PARK-RS-03, PARK-SIGN-01

PARK-LOC-01 forbids parking on the "TRAVELLED PART OF THE ROAD", which the vocabulary defines as "the portion of the road used by moving traffic". PARK-PAR-01 and PAR-03 allow or require parking parallel to the curb "on a road where parking is allowed" (11.28). PARK-RS-03 requires stopping within about 30 cm of the curb (11.47). Curbside spaces lie on the roadway, so read literally these rules conflict. The handbook itself separates the two cases: 29.246 says "Where there is no curb, park off the travelled part of the road."

- Fix: Change the TRAVELLED PART OF THE ROAD definition to exclude curbside parking lanes and spaces where parking is allowed. Or add to PARK-LOC-01 unless: "the DRIVER is parking at a curb or in a space where parking is allowed", with a note citing 29.246.

**Triage:** fixed, by the second option. LOC-01 now ends "…, UNLESS the DRIVER is parking at a curb where parking is allowed", and the note cites the split in 29.246. The definition was left alone: overtaking ruled that a definition is not narrowed to exclude look-alikes (allow list, S2-034).

### S3-009. Blanket 'turn off ignition and lights when parked' contradicts rules that keep engine or lights on

*contradiction* · major · high confidence · rules: PARK-GEN-02, PARK-GEN-04, PARK-SNOW-02, PARK-COND-03, PARK-RS-06, PARK-RS-08

PARK-GEN-02 requires that "WHEN the vehicle has been parked, the DRIVER MUST turn off the ignition and the lights…". PARK-GEN-04 requires turning off the vehicle when it is parked over 10 seconds. Other rules tell the same actor to do the opposite when parked or stopped. PARK-SNOW-02 says to "PARK the snowmobile … and leave it running" (30.98). PARK-COND-03 says to keep the low beams and hazard lights on when stopped off the road in fog (14.27). PARK-RS-06 and RS-08 say to turn on hazard lights and to shift into neutral "if not turning off the engine" (11.48, 11.49). The vocabulary PARK covers all of these stops, so neither GEN-02 nor GEN-04 has the exceptions it needs.

- Fix: Add to PARK-GEN-02 and PARK-GEN-04 unless: "the stop is a ROADSIDE STOP OR the DRIVER is stopped off the road in fog or bad weather OR the vehicle is a snowmobile stopped on a trail in a group". Note the conflicting rules in each.

**Triage:** fixed. GEN-02 and GEN-04 now end "…, UNLESS the stop is a ROADSIDE STOP OR the DRIVER is stopped off the road because of fog OR the vehicle is a snowmobile stopped on a trail in a group", and their notes name the rules that keep the engine or lights on (RS-06, RS-08, COND-03, SNOW-02).

### S3-010. Police pull-over overlaps emergency-vehicle rule with the opposite shoulder instruction

*overlapping conditions* · major · high confidence · rules: PARK-PULL-04, PARK-PULL-07

Police pull a driver over by "driving their vehicle with its emergency lights flashing and/or siren on behind your vehicle" (13.97). That situation also meets the condition of PARK-PULL-04 ("stopping for an approaching EMERGENCY VEHICLE … MUST NOT move onto or stop on the shoulder"). PARK-PULL-07 requires stopping on the shoulder. PULL-04 points to the difference only in its note; its statement has no exception.

- Fix: Add to PARK-PULL-04 unless: "the EMERGENCY VEHICLE is a police vehicle signalling the DRIVER to pull over".

**Triage:** fixed as proposed. PULL-04 now ends "…, UNLESS the EMERGENCY VEHICLE is a police vehicle signalling the DRIVER to pull over."

### S3-011. Manual-transmission securing instruction conflicts with road-test parallel-park step

*contradiction* · minor · medium confidence · rules: PARK-SEC-01

PARK-SEC-01 requires shifting "into first or reverse gear" for any properly parked manual vehicle, including after parallel parking (11.35). 29.248, for parallel parking, says to "shift into neutral if not turning off the engine, or shift into low or reverse if turning off the engine." The note acknowledges the difference, but no rule settles which applies when the engine stays on.

- Fix: Add to PARK-SEC-01 action: "(or, if the engine is left running, shift into neutral)". Add 29.248 to the evidence, or state in the note that the engine-off case is assumed.

**Triage:** rejected. Settled in a0 M6, where the reviewer chose to note the conflict and leave 29.248 out of SEC-01's evidence. No new evidence is given.

## Other

### S3-012. DRIVER defined as on-road motor-vehicle driver but used for snowmobiles on trails

*inconsistent terms* · minor · medium confidence · rules: PARK-SNOW-01, PARK-SNOW-02

The vocabulary defines DRIVER as "A person driving a motor vehicle on the road." The SNOW rules use "DRIVER of a snowmobile" stopping "on a trail", which is off the road, so the term is used outside its definition.

- Fix: Redefine DRIVER as "A person operating a vehicle, including a snowmobile, on a road or trail."

**Triage:** fixed. DRIVER is now "A person driving a motor vehicle on a road or trail." The a2 change (S2-018) had taken the overtaking definition, which does not fit the snowmobile rules.

