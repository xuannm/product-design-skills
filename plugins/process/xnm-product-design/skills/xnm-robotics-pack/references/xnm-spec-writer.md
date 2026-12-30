# Spec Writer: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

## Sections to add
- **Machine and place:** type, version, what moves, who is near, what is outside this document. Link to the risk assessment; a requirement that carries out a safety measure has its number and is not changed without the safety engineer.
- **Commands:** for each one who may give it, from where, when it is allowed, what is shown before, answers (sent, accepted, refused, no answer), time limits, what happens when it comes late.
- **Control:** who can hold it, how it changes, what happens when the holder is gone.
- **Stops:** each kind, who causes it, what the body, tool and load do, how it is shown at the machine and on the screen, how it is ended.
- **States** of machine and connection, with the age at which a value counts as old.
- **Signals at the machine:** light, sound, voice, movement for each state; where it must be seen or heard.
- **Without connection or service:** what works, for how long, what happens after.
- **Data:** what sensors record, purpose, who sees it, how long, how people nearby learn of it.
- **History:** what is kept to explain an event.

## Rules
- "Real time", "immediately" and "safe" are not requirements. Write a time with its measurement, or an open question to the engineers.
- Speeds, distances, forces and limits come from the engineers with their source. Never fill them in as an example that looks true.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
