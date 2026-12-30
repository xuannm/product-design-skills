# Mobile App Audit: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

## Scope
The owner's app, the operator's handheld, the pilot's app. Text messages and the lock screen belong to it.

## Inputs to ask for
- Type of robot, the place, who is near it; can the app move it, or only start tasks?
- What the robot does on each kind of stop and when the connection is lost.
- How it is connected (Bluetooth, local network, service) and how old a value can be.
- What is on the machine itself: buttons, light, sound, stop device.

## Added checks
| Code | Check | Level |
|---|---|---|
| ROBO-APP-01 | Pairing proves that the person is at the machine, tells which one it is (light, sound), and has a way out when it fails half way | M |
| ROBO-APP-02 | Opening the app shows the present state or its age before any control can be used; controls wait for the first true answer | C |
| ROBO-APP-03 | A widget, watch, voice assistant or automation starts nothing that needs a look at the area first, and shows the same state as the app | C |
| ROBO-APP-04 | Steering by touch works without looking: large area, no system gesture beside it, release means stop, turning the phone does not swap directions unseen | C |
| ROBO-APP-05 | A call, a locked phone, low battery or a closed app has a known effect on a moving robot, and it is stated | C |
| ROBO-APP-06 | A picture from the robot shows whether it is live, how late it is, and which way the camera looks compared with the direction of travel | M |
| ROBO-APP-07 | An update says how long the robot cannot be used, what changes in its behaviour, and is never started during a task | M |
| ROBO-APP-08 | Two people with the app at once: both see who gave the last command | M |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
