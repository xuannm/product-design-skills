# Web Audit: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

## Scope
Fleet and task management, control stations, maps, reports, administration, in a browser or on large screens. Rights, tables and bulk actions of business software: `xnm-saas-pack` as well.

## Inputs to ask for
- Robots for each person, shifts, distance from the screen, what else the person has to do.
- The worst hour of the last months: how many exceptions, who solved them.
- What may be ordered from afar in this market and with this safety concept.

## Added checks
| Code | Check | Level |
|---|---|---|
| ROBO-CON-01 | A person who looks up after ten quiet minutes sees at once what changed and what needs them | C |
| ROBO-CON-02 | A tab in the background, a sleeping screen, a lost session never lets a request for help pass unnoticed; there is a second channel and a next person | C |
| ROBO-CON-03 | From the request to the first right action it takes one step, with picture, place, last events and the likely answers side by side | C |
| ROBO-CON-04 | Alarms have few levels defined by what a person must do and by when; repeats are joined; an accepted alarm stays visible until it is solved | C |
| ROBO-CON-05 | Commands that move a machine look different from those that change data, and are not under the pointer by chance when the list moves | C |
| ROBO-CON-06 | The console shows when it has lost its own connection. Robots do not look calm because no data comes | C |
| ROBO-CON-07 | Simulation, training and real operation cannot be mistaken for each other | C |
| ROBO-CON-08 | A look back is possible: what the robot saw, what was ordered, by whom, in one timeline | M |
| ROBO-CON-09 | On large screens the most important state can be read from the farthest place, without colour alone | M |
| ROBO-CON-10 | Selling site: a film or picture shows what the product does by itself today; speeded up, steered from afar or planned is said in the picture | M |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
