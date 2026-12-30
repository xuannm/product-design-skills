# Humanoid and legged robots

Read after `robot-core.md`. Robots with legs or a body like a person, and wheeled ones that balance. Add the file for the place where it works.

## What is special
It looks as if it can do everything, and it cannot. The gap between what the body promises and what the software does is the main design problem. It can fall, on people too, and a stop without power may be what makes it fall. Some tasks are done or helped by a person far away, who then sees the inside of a home. The field changes fast and the standard for balancing robots in industry is only a draft (`law-and-standards.md`): write the date beside every statement.

## Added checks
| Code | Check | Level |
|---|---|---|
| ROBO-HUM-01 | Tasks are offered as a list of what it can do here today, with how reliably; an open question such as "What shall I do?" is followed by what it understood and what it will do, before it moves | C |
| ROBO-HUM-02 | Done by itself, done with help from afar, done by a person from afar: visible at the robot and in the app, before, during and after | C |
| ROBO-HUM-03 | Help from afar in a home: asked for each time or for named tasks, with who, what they see, which rooms are hidden, and an end at any time | C |
| ROBO-HUM-04 | The area in which it could fall is part of the display and of the instructions; stairs, children, animals and people lying down are named | C |
| ROBO-HUM-05 | "Stop" says what the body does: stands, kneels, sits, is held. Which of them is decided with the safety engineer | C |
| ROBO-HUM-06 | Where it looks and what it does next belong together; face and gestures do not show feelings that hide the state | M |
| ROBO-HUM-07 | Handing over an object: it is clear who holds it, when it lets go, and what it does when nobody takes it; hot, sharp and heavy things are excluded until proven | C |
| ROBO-HUM-08 | New skills, taught by showing or downloaded, are tried slowly and watched before they run alone, and can be removed | C |
| ROBO-HUM-09 | The question "why a body like a person?" is answered with the task. In a survey with 76 people most accepted humanoids at home, but preferred robots made for one purpose, as safer and more private | M |

## Situations to test
It falls and must get up beside a child; carpet edge, wet floor, darkness; object unknown; two people give contrary orders; a guest gives an order; helper from afar loses the connection while it holds a glass; battery ends while standing; someone pushes it to see what happens.

Survey: https://spectrum.ieee.org/home-humanoid-robots-survey (pictures and imagined situations, not life with a robot).

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
