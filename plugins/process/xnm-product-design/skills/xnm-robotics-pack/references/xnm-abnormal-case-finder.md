# Abnormal Case Finder: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

## Situation dimensions: robot values
| Dimension | Examples of abnormal values |
|---|---|
| V1 Product / device state | Starting, position unknown, carried away, tipped over, gripper full, tool missing, sensor dirty, in service, sold to somebody else |
| V2 Power | Not enough for the task and the way back; charger occupied, moved or without power; battery cold or swollen; power gone with a load in the gripper |
| V3 Connectivity | Lost during remote control; back with an old task; delay that varies; picture frozen but commands still work, or the reverse |
| V4 Connected devices & OS | Lift, door, scanner, charger or fleet control does not answer; two apps connected at once |
| V5 User / profile | Child, visitor, cleaner, new operator, somebody who left the company and still has access; remote helper instead of the user |
| V6 Data | Old map, two maps for one place, wrong load data, no-go area not received, position jumps |
| V7 Time | Help needed at night; person answers after the robot went on; schedule meets a holiday or a time change; command arrives late |
| V8 Concurrency | Two people steer; stop on the machine and start in the app together; two robots in one narrow place; update during a task |
| V9 System | Update stops half way; service of the maker gone; behaviour new after learning; robot and app of different versions |
| V11 Display environment | Sun, dust, rain on the screen; eyes must stay on the machine; seen from three metres |
| V12 Input | Gloves, wet or full hands, noise, shaking platform, stick released by accident |
| V13 Safety & security | Person in the area; robot blocks an escape route; stop pressed by a joker; control by a stranger; robot damaged but still able to move |
| V14 Surroundings | Glass, mirror, stairs, ramp, cable, snow, crowd, animal, furniture moved, fire alarm, something new it has never seen |

Take each task through four moments: before the start, on the way, with the load or tool in use, on the return. The rare cases are usually where two dimensions meet: connection lost **while** it carries something **near** a person.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
