# State-Machine Model: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

## What to model apart
Do not put everything into one machine. Three objects usually run side by side: **task** (ordered, accepted, running, paused, half done, done, given up), **mode of control** (automatic, manual on site, remote, service), **readiness** (starting, ready, stopped by safety, emergency stop, fault, not reachable). Write which combinations are impossible and why.

## Events each state must answer
Connection lost · connection back · stop pressed on the machine · stop sent from a screen · person enters the area · energy below what the return needs · control asked for by somebody else · robot moved by hand · update offered.

## Rules
- From every state with motion one event leads to standing still, or for flying and balancing robots to the safe state decided for them.
- The way out of an emergency stop has two steps by a person: release, then start.
- "Not reachable" is a state of the screen's knowledge. The robot is still in some other state; say which one it was in last.
- Coming back after a lost connection leads to comparing, never straight to going on.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
