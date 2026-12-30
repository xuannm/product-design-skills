# Notification Design: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

## Sort by what the robot does meanwhile
| Situation | Channel |
|---|---|
| A person may be in danger, or the robot blocks an escape route or crossing | At the machine first (light, sound, voice), at once to the person on duty with a next person if nobody answers. Never only a push message |
| It stands and waits for you | Push, once, with place, reason, choice; a second time only when something changes |
| It goes on but not as planned | In the app; in the digest of the shift |
| Done | Silent or none, unless somebody waits for it (delivery, therapy) |
| Upkeep | Collected, at a time when it can be done |

## Rules
- The choices in a message are those that can be made safely without seeing the area. "Go on" is not one of them when a person stopped it.
- A message about a stop is taken back when the state is over.
- The lock screen does not tell strangers that nobody is home, or show pictures of a room.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
