# States and Feedback Design: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

## Two sources of truth
The screen has its states and the machine has its own. Draw both in one table: machine · connection · what the screen shows · what light and sound on the machine say · what can be done here · what can be done on the spot. The cells where machine and screen disagree are the ones to design.

## Feedback for a command
| Moment | Shown |
|---|---|
| Pressed | The control reacts at once; "sent" |
| Accepted by the robot | "On its way", with goal and path |
| Moving | What it does now and next |
| Refused | Why, and what would make it possible |
| No answer | After the time that this task allows: "No answer from the robot", the last known place and its age, what it does by itself in this case |
| Done | What really happened, with what was left out |

No optimistic updates for anything that moves, stops or releases a machine.

## Order of messages
Danger for a person, robot blocks a way, load at risk, task stopped, task late, upkeep. One cause gives one message. A protective stop that ends by itself is a state, not an alarm.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
