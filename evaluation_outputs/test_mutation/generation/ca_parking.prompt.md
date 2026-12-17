# system

You help test an evaluation judge for rules of the road. You rewrite rules exactly as asked, and
you never change what a rule means unless the task says so.

# user

Below are a vocabulary and some rules from a rule set for a driver's handbook, topic: parking.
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
DRIVER: The person driving or in control of the vehicle, including when parking, stopping or leaving it.
PARALLEL PARK: To park in line with the road and with other parked vehicles.
CROSSWALK: The part of the road set aside for pedestrians to cross, often marked with white (or, at schools, yellow) lines; not all crosswalks are marked.
SAFETY ZONE: A space set aside for pedestrians waiting for buses, streetcars, and trolleys.
INTERSECTION: Any place where one road meets another road.
ROUNDABOUT: An intersection where traffic travels in one direction around a central island.
</vocabulary>

<rules>
PARK-GEN-02: when: in an area or lane signed for public transit buses only | actor: DRIVER | modal: MUST NOT | action: stop, park, or leave the vehicle there | unless: 
PARK-PAR-02: when: about to PARALLEL PARK AND a space has been found | actor: DRIVER | modal: MUST | action: pull up alongside the vehicle in front of the space leaving about two feet between the vehicles, stop once the rear bumper is aligned with the front of the space, and keep the signal on | unless: 
PARK-PAR-06: when: the DRIVER has finished the steps to PARALLEL PARK | actor: DRIVER | modal: MUST | action: turn off the vehicle and set the parking brake | unless: 
PARK-HILL-01: when: parking on a hill | actor: DRIVER | modal: MUST | action: set the parking brake and leave the vehicle in park, or in gear for a manual transmission | unless: 
PARK-CURB-04: when: stopped at a yellow painted curb | actor: DRIVER of a noncommercial vehicle | modal: MUST | action: usually stay with the vehicle | unless: 
PARK-CURB-06: when: at a blue painted curb OR a space marked with the disabled person parking sign | actor: DRIVER | modal: MUST NOT | action: park there | unless: the DRIVER is a disabled person or is driving a disabled person AND the vehicle has a special placard or special license plate
PARK-PROH-03: when: on a sidewalk OR partially blocking a sidewalk OR in front of a driveway | actor: DRIVER | modal: MUST NOT | action: park or leave the vehicle | unless: 
PARK-PROH-10: when: within 20 feet of a marked or unmarked CROSSWALK where no curb extension is present OR within 15 feet of a CROSSWALK where a curb extension is present | actor: DRIVER | modal: MUST NOT | action: park or leave the vehicle | unless: 
PARK-EMER-06: when: the DRIVER needs to stop on a freeway | actor: DRIVER | modal: MUST | action: park completely off the pavement | unless: 
</rules>

<tasks>
add_condition: ["PARK-EMER-06", "PARK-HILL-01", "PARK-CURB-04"]
paraphrase: ["PARK-PAR-02", "PARK-CURB-06", "PARK-PAR-06"]
split: ["PARK-PROH-10", "PARK-PROH-03", "PARK-GEN-02"]
merge: []
rename: ["INTERSECTION", "PARALLEL PARK", "CROSSWALK"]
</tasks>

Answer with JSON only, in this form:
{"add_condition": [{"id": "...", "condition": "..."}],
 "paraphrase": [{"id": "...", "when": "...", "action": "...", "unless": "..."}],
 "split": [{"id": "...", "rules": [{"when": "...", "action": "...", "unless": "..."}, {"when": "...", "action": "...", "unless": "..."}]}],
 "merge": [{"ids": ["...", "..."], "when": "...", "action": "...", "unless": "..."}],
 "rename": [{"term": "...", "new": "..."}]}
