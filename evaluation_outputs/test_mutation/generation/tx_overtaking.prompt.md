# system

You help test an evaluation judge for rules of the road. You rewrite rules exactly as asked, and
you never change what a rule means unless the task says so.

# user

Below are a vocabulary and some rules from a rule set for a driver's handbook, topic: overtaking.
Each rule reads "WHEN <when>, the <ACTOR> <MODAL> <action>, UNLESS <unless>." Words in CAPITALS are vocabulary
terms. The actor and modal of every rule stay as they are; you only write the when, action and unless fields.

Do these tasks:

1. add_condition: for each listed rule, write one more condition that makes the rule apply in fewer situations:
   a realistic driving situation that the rule does not already require or imply, and that does not contradict
   it. Lowercase, a short phrase that fits after "WHEN <when> AND ...".
2. paraphrase: for each listed rule, reword when, action and unless so that the wording is clearly different
   but the meaning is exactly the same: no condition, exception or detail added, dropped, narrowed or widened.
3. split: for each listed rule, write two rules that together say exactly what it says (for example one per
   alternative condition, or one per part of a compound action), each with the same actor and modal.
4. merge: for each listed pair (same actor, condition, modal and exception), write one rule that says exactly
   what the two say together, with that actor and modal.
5. rename: for each listed vocabulary term, give a new name in CAPITALS with the same meaning, worded
   differently (for example PASSER -> OVERTAKING DRIVER). It must not be an existing term.

In tasks 1-4, keep every CAPITALIZED vocabulary term exactly as written (renaming is done separately), and use no
new CAPITALIZED words. Keep "AND" / "OR" in capitals only where they join conditions in "when". Leave "unless"
empty ("") when the rule has none.

<vocabulary>
PASS: Moving past the vehicle ahead; overtaking.
PASSER: The driver making a PASS.
DRIVER: A person driving a motor vehicle on the road.
NO-PASSING ZONE: A stretch of road where passing is prohibited, marked by a solid yellow line on the driver's side of the center line or by a 'No Passing Zone' pennant or 'Do Not Pass' sign.
BROKEN LINE: A broken or dashed painted line on the road.
SOLID YELLOW LINE: A continuous yellow painted line on the road.
DOUBLE YELLOW LINE: Two parallel continuous yellow painted lines on the road.
BLIND SPOT: An area around a vehicle that its driver cannot see in the rearview mirrors.
CENTER LEFT-TURN LANE: A center lane shared by traffic in both directions that is used only by vehicles turning left.
CONTROLLED-ACCESS HIGHWAY: A highway where vehicles can enter and exit only at interchanges.
HIGHWAY: The width between the boundary lines of a publicly maintained way any part of which is open to the public for vehicular travel.
CYCLIST: A person riding a bicycle.
MOTORCYCLE: A motor vehicle, other than a tractor, equipped with a rider's saddle and designed to have not more than three wheels on the ground when propelled.
TRUCK: A large truck or truck-tractor combination (tractor-trailer).
FREEWAY: A freeway, toll-road, throughway, turnpike or expressway.
SERVICE VEHICLE: An emergency medical vehicle, law enforcement vehicle, fire truck, tow truck, utility service vehicle, Texas Department of Transportation (TxDOT) vehicle, or other highway construction or maintenance vehicle.
</vocabulary>

<rules>
PASS-PROC-01: when: preparing to pass on a two-lane road | actor: PASSER | modal: MUST | action: keep enough distance from the car in front to see ahead clearly | unless: 
PASS-PROC-02: when: preparing to pass on a two-lane road | actor: PASSER | modal: MUST | action: check the rearview mirror and side mirrors and look over the shoulder into the BLIND SPOT to make sure the roadway is clear and no other vehicles are passing the PASSER's vehicle | unless: 
PASS-LOC-05: when: on a road with a CENTER LEFT-TURN LANE | actor: DRIVER | modal: MUST NOT | action: use the CENTER LEFT-TURN LANE for passing or as a through-traffic lane | unless: 
PASS-MARK-01: when: the line the PASSER would cross to pass another vehicle is a BROKEN LINE AND it is safe | actor: PASSER | modal: MAY | action: cross it | unless: a SOLID YELLOW LINE is on the PASSER's side of the center line
PASS-SIDE-03: when: passing on the right | actor: PASSER | modal: MUST NOT | action: drive off the paved portion of the HIGHWAY | unless: 
PASS-USER-03: when: approaching a mail, delivery, or trash-collection vehicle stopped in the roadway | actor: DRIVER | modal: MUST | action: proceed with caution and, if possible, change lanes before safely passing the vehicle | unless: 
PASS-USER-04: when: about to pass a TRUCK | actor: PASSER | modal: MUST NOT | action: move into the passing lane before checking front and rear, mirrors and BLIND SPOTS, and confirming the lane is clear and the road is a legal passing zone | unless: 
PASS-USER-05: when: passing a TRUCK | actor: PASSER | modal: MUST | action: let the DRIVER of the TRUCK know of the PASS by flashing the headlights | unless: 
PASS-USER-06: when: passing a TRUCK | actor: PASSER | modal: MUST | action: complete the PASS as quickly as possible and not stay alongside the TRUCK | unless: 
PASS-USER-08: when: having passed a TRUCK | actor: PASSER | modal: MUST | action: maintain speed | unless: 
PASS-USER-15: when: the road has two or more lanes in the DRIVER's direction AND the DRIVER is approaching a SERVICE VEHICLE stopped on the road with its lights on or flashing | actor: DRIVER | modal: MUST | action: move out of the lane closest to the SERVICE VEHICLE, or reduce speed to 20 mph below the posted speed limit or, where the posted speed limit is less than 25 mph, to less than 5 mph | unless: a law enforcement officer directs otherwise
PASS-BEING-01: when: another vehicle is passing the DRIVER's vehicle | actor: DRIVER | modal: MUST NOT | action: increase speed | unless: 
PASS-BEING-02: when: another vehicle is passing the DRIVER's vehicle | actor: DRIVER | modal: MUST | action: stay in the DRIVER's lane | unless: 
PASS-BEING-04: when: another vehicle is passing the DRIVER's vehicle | actor: DRIVER | modal: MUST | action: make it as safe and easy as possible for the PASSER to pass | unless: 
PASS-BEING-09: when: driving on a FREEWAY in any lane except the right lane used for slower traffic | actor: DRIVER | modal: SHOULD | action: be prepared to move to another lane to allow faster traffic to pass | unless: 
</rules>

<tasks>
add_condition: ["PASS-MARK-01", "PASS-LOC-05", "PASS-SIDE-03"]
paraphrase: ["PASS-BEING-01", "PASS-USER-08", "PASS-BEING-09"]
split: ["PASS-USER-15", "PASS-USER-03", "PASS-USER-04"]
merge: [["PASS-BEING-02", "PASS-BEING-04"], ["PASS-USER-05", "PASS-USER-06"], ["PASS-PROC-01", "PASS-PROC-02"]]
rename: ["SERVICE VEHICLE", "HIGHWAY", "FREEWAY"]
</tasks>

Answer with JSON only, in this form:
{"add_condition": [{"id": "...", "condition": "..."}],
 "paraphrase": [{"id": "...", "when": "...", "action": "...", "unless": "..."}],
 "split": [{"id": "...", "rules": [{"when": "...", "action": "...", "unless": "..."}, {"when": "...", "action": "...", "unless": "..."}]}],
 "merge": [{"ids": ["...", "..."], "when": "...", "action": "...", "unless": "..."}],
 "rename": [{"term": "...", "new": "..."}]}
