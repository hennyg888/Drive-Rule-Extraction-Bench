# system

You help test an evaluation judge for rules of the road. You rewrite rules exactly as asked, and
you never change what a rule means unless the task says so.

# user

Below are a vocabulary and some rules from a rule set for a driver's handbook, topic: turning.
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
DRIVER: A person driving a motor vehicle on the road.
CYCLIST: A person riding a bicycle.
BIKE LANE: A lane reserved for cyclists, typically marked by a solid white line.
PEDESTRIAN: A person on foot crossing or using the road or sidewalk, including people using motorized wheelchairs or medical scooters.
RIGHT-OF-WAY: The right to go first; yielding the right-of-way means letting another road user go first.
BLIND SPOT: The area on each side of the vehicle that the driver cannot see.
STOP LINE: A single white line painted across the road at an intersection that shows where a vehicle must stop.
CROSSWALK: The portion of a roadway that connects sidewalks on opposite sides into a continuous path or is marked by signs, lines or other markings for pedestrian crossing; it may be unmarked.
TWO-WAY LEFT-TURN LANE: A centre lane used by left-turning vehicles from both directions to wait for a chance to turn.
ADVANCE GREEN LIGHT: A flashing green light, or a left-pointing green arrow shown with a green light, displayed while oncoming traffic still faces a red light.
FULLY PROTECTED LEFT TURN: An intersection signal arrangement with separate traffic lights for left-turning traffic and for traffic going straight or turning right.
U-TURN: A turn made to go in the opposite direction.
THREE-POINT TURN: A manoeuvre to turn a vehicle around by driving forward across the road, reversing, and then driving forward in the new direction.
LARGE VEHICLE: A large commercial vehicle such as a truck, tractor-trailer or bus.
EMERGENCY VEHICLE: A police, fire, ambulance or special public-utility vehicle identified by flashing red or blue lights, a siren or bell, or alternating flashes of white light from its high beams.
</vocabulary>

<rules>
TURN-GEN-05: when: about to turn | actor: DRIVER | modal: MUST | action: slow down before entering the turn | unless: 
TURN-GEN-06: when: about to turn | actor: DRIVER | modal: MUST | action: finish braking before turning the steering wheel | unless: 
TURN-GEN-11: when: making a turn AND the DRIVER cannot complete it without stopping because the way is not clear or there is a stop sign or red light | actor: DRIVER | modal: MUST | action: come to a complete stop and not let the vehicle roll forward or backward | unless: 
TURN-LT-08: when: the DRIVER has turned left behind a motorcycle, bicycle, limited-speed motorcycle or moped (the smaller vehicle) and is still behind it | actor: DRIVER | modal: MUST NOT | action: pass the smaller vehicle | unless: the smaller vehicle has moved right
TURN-LT-09: when: turning left in front of an oncoming motorcycle with its turn signal on | actor: DRIVER | modal: MUST | action: make sure the motorcyclist is actually turning before turning | unless: 
TURN-LT-14: when: having turned left onto a multi-lane road | actor: DRIVER | modal: MUST | action: return to normal traffic speed and move into the curb lane when it is safe to do so | unless: 
TURN-LT-16: when: turning left on a red light from a one-way road onto a one-way road | actor: DRIVER | modal: MUST | action: come to a complete stop first, wait until the way is clear, and yield to PEDESTRIANS and traffic | unless: 
TURN-LTL-03: when: using a TWO-WAY LEFT-TURN LANE to turn left | actor: DRIVER | modal: MUST | action: carefully move forward to a spot opposite the road or driveway where the DRIVER wants to turn | unless: 
TURN-RBT-04: when: exiting a multi-lane roundabout | actor: DRIVER | modal: MUST | action: stay to the left if the DRIVER entered from the left lane, or stay to the right if the DRIVER entered from the right lane, and watch for vehicles on the right that continue to circulate when exiting from the left lane | unless: 
TURN-UT-02: when: about to make a U-TURN | actor: DRIVER | modal: MUST | action: check that there is no sign prohibiting it | unless: 
TURN-UT-05: when: on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view | actor: DRIVER | modal: MUST NOT | action: make a U-TURN | unless: 
TURN-UT-06: when: starting a U-TURN | actor: DRIVER | modal: MUST | action: signal for a right turn, check the mirror and over the shoulder, pull over to the right side of the road and stop | unless: 
TURN-UT-08: when: on a curve in the road OR on or near a railway crossing OR on or near a hilltop OR near a bridge or tunnel that blocks the DRIVER's view | actor: DRIVER | modal: MUST NOT | action: make a THREE-POINT TURN | unless: 
TURN-UT-10: when: making a THREE-POINT TURN | actor: DRIVER | modal: MUST | action: signal left and, when the way is clear in both directions, move forward slowly and smoothly turning the wheel sharply left to the far side of the road and stop; shift into reverse, signal right, check the way is still clear and back up slowly turning the wheel sharply right to the other side and stop; then shift to forward gear, check traffic and drive forward when the way is clear | unless: 
TURN-UT-11: when: making a THREE-POINT TURN | actor: DRIVER | modal: MUST | action: use the whole road, reverse only once, and not reverse over the edge or shoulder of the road or into the curb | unless: 
</rules>

<tasks>
add_condition: ["TURN-LT-16", "TURN-LTL-03", "TURN-LT-09"]
paraphrase: ["TURN-LT-08", "TURN-UT-02", "TURN-GEN-11"]
split: ["TURN-LT-14", "TURN-RBT-04", "TURN-UT-06"]
merge: [["TURN-GEN-05", "TURN-GEN-06"], ["TURN-UT-05", "TURN-UT-08"], ["TURN-UT-10", "TURN-UT-11"]]
rename: ["CROSSWALK", "BIKE LANE", "U-TURN"]
</tasks>

Answer with JSON only, in this form:
{"add_condition": [{"id": "...", "condition": "..."}],
 "paraphrase": [{"id": "...", "when": "...", "action": "...", "unless": "..."}],
 "split": [{"id": "...", "rules": [{"when": "...", "action": "...", "unless": "..."}, {"when": "...", "action": "...", "unless": "..."}]}],
 "merge": [{"ids": ["...", "..."], "when": "...", "action": "...", "unless": "..."}],
 "rename": [{"term": "...", "new": "..."}]}
