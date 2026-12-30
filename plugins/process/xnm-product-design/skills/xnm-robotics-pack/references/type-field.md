# Robots outdoors and in hard places

Read after `robot-core.md`. Farming, building, mining, energy, inspection, rescue, under water.

## What is special
Far away, badly connected, dirty, and often only one try. The operator may see nothing but the robot's cameras. Under water a command can take seconds and the picture may arrive after the dive; in a rescue the operator is tired and under pressure; on a farm the season does not wait for a service visit.

## Added checks
| Code | Check | Level |
|---|---|---|
| ROBO-FIELD-01 | Position in the world, attitude to the horizon and what is around it can be judged from the screen: scale, slope, distance to edges, what the camera does not show | C |
| ROBO-FIELD-02 | The task is planned so that it can go on without a connection, with limits set before: area, depth, time, energy to return, when to give up | C |
| ROBO-FIELD-03 | Views from the robot and from outside are kept apart and named; changing does not turn left into right | M |
| ROBO-FIELD-04 | Large machines with people in the area: who was seen, who may be hidden, and who released the start. Entering the area is reported, not assumed away | C |
| ROBO-FIELD-05 | Findings (crack, weed, person) show place, picture, time and certainty, can be confirmed or refused, and what was not looked at is shown as clearly as what was | M |
| ROBO-FIELD-06 | Rescue: the interface tells "nobody found" from "not searched" and "not visible" | C |
| ROBO-FIELD-07 | What it put on the field or built can be proven: where, how much, when, by which setting | M |
| ROBO-FIELD-08 | Works in sun, rain, dust and with gloves; the most important controls are physical where the hand is not still | M |
| ROBO-FIELD-09 | Two-person work is supported: one drives, one looks, both see the same mark | m |

## Situations to test
Satellite position jumps; mud on the camera; tether caught; dusk; animal in the field; rented machine with another user's settings; robot under a collapsed ceiling with 20 % energy; data of three hours to be read before tomorrow.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
