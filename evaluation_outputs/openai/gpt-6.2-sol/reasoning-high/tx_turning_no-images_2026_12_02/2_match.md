# Semantic match: tx_turning_no-images_2026_12_02

Stage 2 of the candidate check pipeline: the extraction's rules matched to the gold set by meaning, by the judge.

| | |
|---|---|
| Extraction | `extraction_outputs/openai/gpt-6.2-sol/reasoning-high/tx_turning_no-images_2026_12_02.json` |
| Extractor | openai / gpt-6.2-sol / reasoning-high |
| Handbook · topic · modality | tx · turning · no-images |
| Gold set | `gold_set/tx/turning/gold_set.json` (60 rules) |
| Scope notes | `gold_set/tx/turning/scope_notes.md` |
| Judge | openrouter/claude-opus-5.5-messages (batch) · run `20261207-064837-eval-match-all-tx-turning` |
| Gold rules | 56 covered, 3 partial, 1 missing |
| Extracted rules (92) | 57 match, 0 conflict, 0 duplicate, 17 out of scope, 18 extra |

## Partial gold rules (3)

- **TURN-SIGN-07** (condition; conditions and exceptions): C32 applies only to "double solid white pavement marking"; gold also covers a posted "Do Not Cross Double White Line" sign.
  - gold: WHEN a "Do Not Cross Double White Line" sign is posted OR the pavement is marked with double solid white lines, the DRIVER MUST NOT turn across the double white lines.
  - C32 (TURN-SIGN-08): WHEN the intended TURN would cross a double solid white pavement marking, the DRIVER MUST NOT cross the marking to make the TURN.
- **TURN-USER-03** (condition; conditions and exceptions): C84 adds "the DRIVER's intended TURN depends on the motorcycle turning"; gold applies whenever "a MOTORCYCLE shows a flashing turn signal".
  - gold: WHEN a MOTORCYCLE shows a flashing turn signal, the DRIVER MUST wait to be sure the MOTORCYCLE is going to turn before proceeding.
  - C84 (TURN-USER-08): WHEN a motorcycle displays a flashing turn signal AND the DRIVER's intended TURN depends on the motorcycle turning out of the conflicting path, the DRIVER MUST wait until sure the motorcycle is going to turn before proceeding.
- **TURN-USER-05** (strength; strength): C85 says "SHOULD ... instead of turning directly across its path"; gold says "MUST NOT turn directly across the path".
  - gold: WHEN turning right AND a CYCLIST is traveling in the same direction, the DRIVER MUST NOT turn directly across the path of the CYCLIST.
  - C85 (TURN-USER-09): WHEN preparing to turn right where bicycle traffic is traveling alongside or across the intended turning path, the DRIVER SHOULD slow down and merge with bicycle traffic for a safe right TURN instead of turning directly across its path.

## Conflicting extracted rules (0)


## Missing gold rules (1)

- TURN-SIGN-13: WHEN a "Crossover" sign marks a place on a divided highway, the DRIVER MAY cross over to the other side of the divided highway there.

## Duplicates (0)

None.

## Out of scope (17)

- C6 (TURN-YLD-06): WHEN turning onto a road, street, or highway from a private road, alley, building, or driveway, the DRIVER MUST stop before the sidewalk and YIELD to all approaching VEHICLES and PEDESTRIANS. — entering a road from a driveway or alley is out of scope
- C9 (TURN-YLD-09): WHEN turning across a PEDESTRIAN's path at an intersection AND the PEDESTRIAN has no sign or signal controlling entry to the crosswalk, has a WALK indication, has a green light where there is no pedestrian control signal, or is already in the crosswalk when the light changes, the DRIVER MUST YIELD to the PEDESTRIAN. — pedestrians' right of way at crosswalks is out of scope
- C11 (TURN-SIG-02): WHEN approaching a steady red light to TURN, the DRIVER MUST stop behind the white stop line if present or otherwise before entering the crosswalk or intersection, UNLESS a green arrow displayed with the red light authorizes the intended TURN OR a law enforcement officer directing traffic directs otherwise. — stopping behind a stop line is out of scope
- C30 (TURN-SIGN-06): WHEN approaching a stop sign to TURN, the DRIVER MUST come to a complete stop behind any white stop line or otherwise before the crosswalk, intersection, or stop sign, then YIELD to PEDESTRIANS or other VEHICLES and proceed carefully. — stop-sign stopping applies whatever the driver is heading for
- C39 (TURN-COM-02): WHEN signaling an intended TURN, the DRIVER MAY use either the turn signal lights or hand and arm signals. — hand-and-arm signals are a human technique
- C41 (TURN-COM-04): WHEN using a hand signal for a TURN, the DRIVER MUST extend the hand and arm well out of the car window. — hand-and-arm signals are a human technique
- C44 (TURN-COM-07): WHEN using a hand signal for a TURN at an intersection, the DRIVER MUST hold it until close enough to the intersection for others to know the intended movement, then stop signaling by hand before turning so both hands are on the wheel. — hand signals and hands on the wheel are human techniques
- C58 (TURN-PROC-14): WHEN making a right TURN, the DRIVER MUST turn using both hands on the steering wheel. — hand positions on the wheel are a human technique
- C66 (TURN-HAZ-01): WHEN a warning sign indicates a sharp TURN in the road ahead or a sharp right TURN followed by a sharp left TURN, the DRIVER MUST slow down and keep right through the indicated TURN or turns. — turn here means a bend in the road
- C67 (TURN-HAZ-02): WHEN the road is wet AND a warning sign warns of the wet-road hazard, the DRIVER MUST NOT make a sudden TURN. — sudden turn means steering, out of scope
- C68 (TURN-HAZ-03): WHEN traveling on a road surface covered with loose gravel as indicated by a warning sign, the DRIVER MUST NOT make a sharp TURN. — sharp turn means steering, out of scope
- C70 (TURN-HAZ-05): WHEN turning on a bridge where a warning sign indicates an ice hazard, the DRIVER SHOULD NOT make sharp or sudden steering movements. — about steering movements on icy bridges
- C71 (TURN-HAZ-06): WHEN an advisory speed sign gives the highest safe speed for an upcoming TURN, the DRIVER SHOULD travel through the TURN at or below the displayed advisory speed. — advisory speed for a bend in the road
- C76 (TURN-RND-03): WHEN approaching a multilane ROUNDABOUT for an intended exit, the DRIVER MUST use the advance lane movement sign to choose the entry lane and not change lanes while driving in the circle. — roundabout entry lane and circulation are out of scope
- C80 (TURN-USER-04): WHEN approaching a TURN near a truck, the DRIVER MUST NOT cut in front of the truck to reach the turning point. — cutting in front of a truck to reach a turn is out of scope
- C91 (TURN-BIKE-03): WHEN signaling a right TURN, the BICYCLIST MUST point the left arm up or point the right arm horizontally. — hand-and-arm signals are a human technique
- C92 (TURN-BIKE-04): WHEN preparing to make a left TURN, the BICYCLIST MUST signal the left TURN by pointing the left arm horizontally. — hand-and-arm signals are a human technique

## Extra (no gold equivalent) (18)

- C1 (TURN-YLD-01): WHEN turning from a one- or two-lane road onto a divided road or a road with three or more lanes, the DRIVER MUST YIELD to VEHICLES traveling on that road.
- C2 (TURN-YLD-02): WHEN turning from an unpaved road onto a paved road, the DRIVER MUST YIELD to VEHICLES traveling on the paved road.
- C3 (TURN-YLD-03): WHEN approaching to TURN at an intersection not controlled by signs, signals, lane count, or pavement type, the DRIVER MUST YIELD to any VEHICLE that has entered or is approaching the intersection from the right.
- C4 (TURN-YLD-04): WHEN approaching to TURN at an intersection not controlled by signs, signals, lane count, or pavement type AND the road to the right is clear or approaching VEHICLES from the right are far enough away to make the maneuver safe, the DRIVER MAY proceed with the TURN after checking for traffic from the left and making sure any conflicting DRIVER yields.
- C8 (TURN-YLD-08): WHEN preparing for or making a TURN, the DRIVER SHOULD look out for PEDESTRIANS whether or not they have priority.
- C10 (TURN-SIG-01): WHEN preparing for or making a TURN where a law enforcement officer is directing traffic, the DRIVER MUST follow the officer's directions even if they conflict with the signal or with what is ordinarily lawful.
- C14 (TURN-SIG-05): WHEN approaching a flashing red light to TURN, the DRIVER MUST stop completely before entering the crosswalk or intersection and proceed only when it is safe to do so, UNLESS a law enforcement officer directing traffic directs otherwise.
- C15 (TURN-SIG-06): WHEN approaching a steady yellow light to TURN, the DRIVER MUST stop before entering the nearest crosswalk at the intersection, UNLESS the stop cannot be made safely OR a law enforcement officer directing traffic directs otherwise.
- C16 (TURN-SIG-07): WHEN approaching a steady yellow light to TURN AND the stop cannot be made safely, the DRIVER MAY proceed cautiously through the intersection before the light changes to red, UNLESS a law enforcement officer directing traffic directs otherwise.
- C17 (TURN-SIG-08): WHEN facing a flashing yellow traffic light while approaching to TURN, the DRIVER MUST slow down and proceed with caution, UNLESS a law enforcement officer directing traffic directs otherwise.
- C20 (TURN-SIG-11): WHEN preparing to TURN on a steady green light, the DRIVER MUST watch for VEHICLES and PEDESTRIANS in the intersection, including VEHICLES that may enter against a red light.
- C33 (TURN-SIGN-09): WHEN approaching to TURN at an intersection where supplementary stop signs indicate all approaching traffic must stop, the DRIVER MUST stop and proceed in arrival order, yielding to the VEHICLE on the right if both VEHICLES arrive at the same time.
- C75 (TURN-RND-02): WHEN preparing to turn right out of a ROUNDABOUT, the DRIVER MUST observe traffic signs and pavement markings and look for BICYCLISTS and PEDESTRIANS using the exit crosswalk.
- C77 (TURN-USER-01): WHEN another VEHICLE is preparing for a left TURN AND conditions permit safe passing on the right using a paved shoulder, the DRIVER MAY pass that VEHICLE on the paved shoulder without driving off the paved portion of the highway.
- C78 (TURN-USER-02): WHEN driving near a truck that could make a right TURN, the DRIVER MUST pay attention to the truck's turn signals.
- C81 (TURN-USER-05): WHEN entering or leaving a traffic lane to prepare for a TURN OR preparing to TURN at an intersection, the DRIVER MUST check mirrors and each relevant BLIND SPOT for motorcycles.
- C87 (TURN-USER-11): WHEN preparing for or making a TURN AND seeing a PEDESTRIAN crossing or attempting to cross the street in the intended path, the DRIVER MUST slow down, use the horn if necessary, and be prepared to stop.
- C88 (TURN-USER-12): WHEN preparing for or making a TURN AND a PEDESTRIAN is crossing or attempting to cross the street in the intended path, the DRIVER MUST take the necessary precautions to avoid injury or danger and come to a full stop if that is the only way to avoid injury or danger.

## Covered gold rules (56)

- TURN-SIG-01 ← C12
- TURN-SIG-02 ← C13
- TURN-SIG-03 ← C12, C13
- TURN-SIG-04 ← C19
- TURN-SIG-05 ← C22
- TURN-SIG-06 ← C18
- TURN-SIG-07 ← C21
- TURN-SIG-08 ← C23
- TURN-SIG-09 ← C24
- TURN-SIG-10 ← C36
- TURN-SIG-11 ← C18
- TURN-SIGN-01 ← C25, C31
- TURN-SIGN-02 ← C28
- TURN-SIGN-03 ← C29
- TURN-SIGN-04 ← C26
- TURN-SIGN-05 ← C27
- TURN-SIGN-06 ← C37
- TURN-SIGN-08 ← C34
- TURN-SIGN-09 ← C35
- TURN-SIGN-10 ← C69, C7
- TURN-SIGN-11 ← C65
- TURN-SIGN-12 ← C7
- TURN-PROC-01 ← C46
- TURN-PROC-02 ← C47
- TURN-PROC-03 ← C48
- TURN-PROC-04 ← C49
- TURN-PROC-05 ← C50
- TURN-PROC-06 ← C45
- TURN-PROC-07 ← C51, C55, C60
- TURN-PROC-08 ← C51
- TURN-PROC-09 ← C52
- TURN-PROC-10 ← C52
- TURN-IND-01 ← C38
- TURN-IND-02 ← C40
- TURN-IND-03 ← C43
- TURN-IND-04 ← C42
- TURN-IND-05 ← C74
- TURN-RT-01 ← C54
- TURN-RT-02 ← C56
- TURN-RT-03 ← C57
- TURN-LT-01 ← C59
- TURN-LT-02 ← C53
- TURN-LT-03 ← C53
- TURN-LT-04 ← C5, C53
- TURN-LT-05 ← C61
- TURN-LT-06 ← C62
- TURN-LT-07 ← C63
- TURN-LT-08 ← C64
- TURN-USER-01 ← C82
- TURN-USER-02 ← C83
- TURN-USER-04 ← C85
- TURN-USER-06 ← C86
- TURN-USER-07 ← C79
- TURN-USER-08 ← C89
- TURN-USER-09 ← C90
- TURN-COND-01 ← C72, C73

## Vocabulary mapping

| Extracted term | Gold term |
|---|---|
| DRIVER | DRIVER |
| VEHICLE | (no gold equivalent) |
| TURN | (no gold equivalent) |
| U-TURN | U-TURN |
| YIELD | YIELD |
| PEDESTRIAN | PEDESTRIAN |
| BICYCLIST | CYCLIST |
| BLIND SPOT | (no gold equivalent) |
| SHARED LEFT-TURN LANE | SHARED LEFT-TURN LANE |
| ROUNDABOUT | (no gold equivalent) |
