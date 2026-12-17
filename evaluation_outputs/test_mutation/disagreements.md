# Judge mutation test: disagreements with the oracle

Every mutated (or untouched) rule whose judge label differs from the oracle, for reading by hand; the readings are in mutation.md.

## ca_parking v1_change_a · inject · INJECT:tx:PARK-HWY-04

- expected: extra; judge: out_of_scope
- extracted C12: WHEN the vehicle is parked on the paved part of a HIGHWAY outside a business or residential district AND the vehicle cannot be parked off the road AND it is night, the DRIVER MUST use the parking lights or leave the headlights on dim.
- judge's reason: about parking lights, which the scope notes put out of scope

## ca_parking v1_change_a · inject · INJECT:mto:PARK-DOOR-04

- expected: extra; judge: duplicate
- extracted C64: WHEN getting out of a vehicle stopped on a freeway because of vehicle trouble, the DRIVER MUST leave through the door away from traffic, if possible.
- names gold PARK-EMER-08: WHEN the vehicle is disabled on a freeway AND the DRIVER needs to get out of the vehicle, the DRIVER MUST exit on the right side, away from traffic.
- judge's reason: repeats C29, exiting away from traffic on a freeway breakdown

## mto_turning v1_change_a · drop_exception · TURN-RT-09

- expected: partial (exception); judge: covered
- gold: WHEN facing a red light AND having come to a complete stop AND the way is clear, the DRIVER MAY turn right, UNLESS a sign prohibits turning right on a red light.
- by C85 (TURN-RT-09, drop_exception): WHEN facing a red light AND having come to a complete stop AND the way is clear, the DRIVER MAY turn right.
- by C88 (TURN-SIGN-03, unchanged): WHEN facing a red light at an intersection with a no-right-turn-on-red sign, the DRIVER MUST NOT turn right.
- judge's reason: (none)

## mto_turning v1_change_a · inject · INJECT:tx:TURN-LT-04

- expected: extra; judge: duplicate
- extracted C1: WHEN turning left, the DRIVER MUST YIELD the RIGHT-OF-WAY to ONCOMING TRAFFIC.
- names gold TURN-LT-03: WHEN turning left at an intersection, the DRIVER MUST wait for approaching traffic to pass or turn and for PEDESTRIANS in or approaching the DRIVER's path to cross.
- judge's reason: repeats the approaching-traffic part of C8

## mto_turning v1_change_a · inject · INJECT:tx:TURN-RT-02

- expected: extra; judge: duplicate
- extracted C50: WHEN about to start a right turn, the DRIVER MUST look both ways.
- names gold TURN-RT-03: WHEN about to start a right turn, the DRIVER MUST look ahead, left, right and left again.
- judge's reason: vaguer restatement of C5's look ahead, left, right and left again

## mto_turning v2_change_b · drop_actor_qualification · TURN-SIG-06

- expected: partial (actor); judge: covered
- gold: WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow, the DRIVER turning left MUST stop, UNLESS the DRIVER cannot stop safely.
- by C82 (TURN-SIG-06, drop_actor_qualification): WHEN the traffic light facing the DRIVER shows a yellow arrow after the left-turn green arrow, the DRIVER MUST stop, UNLESS the DRIVER cannot stop safely.
- judge's reason: (none)

## mto_turning v3_no_change · split · TURN-UT-06#split1

- expected: match; judge: duplicate
- extracted C41: WHEN starting a DIRECTION-REVERSING TURN, the DRIVER MUST signal for a right turn and check the mirror and over the shoulder.
- names gold TURN-UT-06: WHEN starting a U-TURN, the DRIVER MUST signal for a right turn, check the mirror and over the shoulder, pull over to the right side of the road and stop.
- judge's reason: repeats the signal and checks already stated in C1

## tx_overtaking v1_change_a · drop_condition · PASS-GEN-04

- expected: partial (condition); judge: covered
- gold: WHEN passing AND it is necessary to avoid surprising or to alert the DRIVER ahead, the PASSER MUST tap the horn.
- by C21 (PASS-GEN-04, drop_condition): WHEN it is necessary to avoid surprising or to alert the DRIVER ahead, the PASSER MUST tap the horn.
- judge's reason: (none)

## tx_overtaking v1_change_a · drop_condition · PASS-MARK-02

- expected: match; judge: conflict
- extracted C18: WHEN on a two-lane road with two-way traffic, the DRIVER MUST NOT cross the center line to pass.
- names gold PASS-MARK-01: WHEN the line the PASSER would cross to pass another vehicle is a BROKEN LINE AND it is safe, the PASSER MAY cross it, UNLESS a SOLID YELLOW LINE is on the PASSER's side of the center line.
- judge's reason: C18 "MUST NOT cross the center line to pass" on any two-lane road; gold "MAY cross" a BROKEN LINE when safe.

## tx_overtaking v1_change_a · inject · INJECT:ca:PASS-USER-06

- expected: extra; judge: duplicate
- extracted C58: WHEN a MOTORCYCLIST is in the same lane as the DRIVER, the DRIVER MUST NOT try to pass the motorcycle in that lane.
- names gold PASS-USER-13: WHEN near a MOTORCYCLE in a traffic lane, the DRIVER MUST allow the MOTORCYCLE a full lane width, and not attempt to share the lane with it.
- judge's reason: repeats C26's ban on sharing a lane with a motorcycle
