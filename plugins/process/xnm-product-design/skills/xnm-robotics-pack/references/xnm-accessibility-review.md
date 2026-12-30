# Accessibility review: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

## Added checks
| Code | Check | Level |
|---|---|---|
| ROBO-AX-01 | Everything the robot tells by light can be learned in another way, and everything it tells by sound too, at the machine as well as in the app | C |
| ROBO-AX-02 | Steering has another way than a stick or dragging: buttons with steps, goals on a list; the map has a list of the same places | C |
| ROBO-AX-03 | Time limits set by the machine (lid closes, robot leaves) can be extended or are long enough for slow people | C |
| ROBO-AX-04 | Opening, loading, charging and freeing work with one hand, little strength and sitting, or a way without them is offered | M |
| ROBO-AX-05 | Voice control accepts unclear speech or offers another way that does the same | M |
| ROBO-AX-06 | Lights that signal danger do not flash in the range that can cause seizures (WCAG 2.2, 2.3.1 for screens; for lamps ask the specialist) | C |
| ROBO-AX-07 | People who are blind, deaf, use a wheelchair or walk with a stick took part in a test beside the robot, where it works among the public | M |

WCAG judges the screens. For the machine in the room there is no equal list; the points above are design experience and must be tried with people.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
