# Transport and picking robots

Read after `robot-core.md`. Mobile robots, driverless trucks and picking robots in warehouses, works and hospitals' service corridors.

## What is special
One person looks after many robots, and most of the time nothing happens. The screen is judged by the ten minutes when an aisle is blocked and orders wait. People on foot share the floor and are measured by their own targets, so they walk in front of robots, push them aside or hide them.

## Added checks
| Code | Check | Level |
|---|---|---|
| ROBO-LOG-01 | The exception list is the first view: what is blocked, what waits behind it, who is on it, how long until it hurts the orders | C |
| ROBO-LOG-02 | One cause is shown once: a blocked aisle is one event with twelve robots, not twelve alarms | C |
| ROBO-LOG-03 | The map answers a question at each zoom level: far away heat and blockages, close up robot, load, path. Robots with old positions look different | M |
| ROBO-LOG-04 | Closing a zone, evacuating or stopping all: the scope is drawn on the map, the effect is confirmed zone by zone, the robots that did not answer are listed. It is not presented as the emergency stop of the building | C |
| ROBO-LOG-05 | Who took an exception is visible, so that two people do not walk to the same robot and none is left. The shift hands over the open ones | M |
| ROBO-LOG-06 | A robot freed by hand is entered again deliberately: position, load, order, area clear | C |
| ROBO-LOG-07 | The load stays traceable when the robot fails: where it is, which order it belongs to, by hand or by another robot | M |
| ROBO-LOG-08 | The handheld works with gloves, in poor radio coverage and in a few seconds; the robot is identified by scanning or by a large number on it | M |
| ROBO-LOG-09 | The picking station follows the person's rhythm: next item, place and quantity readable from the working position, a wrong pick can be corrected without calling anybody | M |
| ROBO-LOG-10 | Numbers about robots are not turned into a watch over single employees without a decision and the people's representatives | M |
| ROBO-LOG-11 | Robots of several makers use one set of state words; the difference stands in the detail | m |

## Error levels
If the fleet uses VDA 5050, version 3 has four, and they are about the robot, not about the work: WARNING (goes on, no hurry), URGENT (goes on, needs attention now), CRITICAL (cannot continue this order), FATAL (needs a person at the robot or its control). Do not put them on the screen as they are: add what the stop does to orders and people, and sort by that.

## Situations to test
Wi-Fi hole; two robots facing each other; pallet standing out; fire alarm; robot in front of an emergency exit; shift change with nine open cases; half the fleet at the charger at the peak; map changed after rebuilding; a visitor in the aisle.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
