# Heuristic Evaluation: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

## Set A: check questions for robots
| # | Check question |
|---|---|
| N1 | Is it clear what the robot does now and next, who is in control, and how old this is? |
| N2 | Do left, right, up and the map match what the person sees beside the machine? Do state words describe acts, not modules? |
| N3 | Can every movement be stopped and every takeover be ended? Is it said what stopping does? |
| N4 | Same words and signals on the machine, in the app and in the console? |
| N5 | Is the effect shown before the machine moves? Is the wrong robot, tool or map prevented? |
| N9 | Does a fault say first whether it is safe to go near? |

## Set D: robot-specific heuristics
| # | Heuristic |
|---|---|
| D1 | Two places, one truth: machine and screen never tell different stories, and a gap is shown |
| D2 | Intent before motion: people can foresee what comes, by path, light, sound or the way it moves |
| D3 | Honest ability: body, voice and words promise what it can do, and its limits are known before they hurt |
| D4 | Control has one owner, and changing it is an act |
| D5 | A stop is always there, is understood, and is not confused with the device for emergencies |
| D6 | It fails well: safe, explained, with somebody responsible |
| D7 | The person nearby counts, without app, training or language |
| D8 | Attention is spent well: calm when nothing is needed, early and exact when it is |

Set D is this pack's own summary for screens and signals. It leans on published sets for human-robot interaction, among them Clarkson and Arkin (2007) and, for factories, HEUROBOX (2023), and it was not validated in a study: say so when the reader may take it for a standard. Links: `robot-core.md`, `type-industrial.md`.

## Doing it
Walk through one good run and three bad ones (blocked, connection lost, person in the way). Look at the machine or a film of it, not only at the screens. Have at least one reviewer who knows the robot.

## Severity
What could lead to unexpected motion, a stop that fails or is misunderstood, or a person not noticed is level 4 and goes to the safety engineer as well.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
