# What every robot adds

Read this file with every task in this field, then one file for the type of robot. It holds the checks that are true for a vacuum cleaner and for a factory arm. Codes defined here are not repeated elsewhere in the pack.

**Contents:** The four questions · What "stop" does to the body · Checks (stop, control, state, autonomy, connection, fleet, people nearby, failure, data) · States · Numbers · Sources

## The four questions
An interface for a robot is good when the person can answer these at a glance, on the screen and beside the machine:
1. What is it doing, and what will it do next?
2. Who is in control now: the robot, me, somebody else, nobody?
3. How sure is it, and how old is what I see?
4. How do I stop it, and what happens when I do?

A screen shows what the robot reported. The machine is somewhere else, has weight and goes on moving while the screen loads. Design from that difference.

## What "stop" does to the body
The word means something else for each machine. Get the answer from the safety engineer before a stop control is drawn, named or placed.

| Machine | What can go wrong when it simply stops or loses power |
|---|---|
| Wheeled robot | It blocks a door, a lift, an escape route or a crossing |
| Arm or gripper | The load drops or stays clamped; a person can remain trapped |
| Drone | It cannot stop in the air: hover, return, land and motors off are four different things |
| Balancing, legged, humanoid | It falls when the power goes |
| Surgical or worn robot | The instrument or the limb stays where it is; the clinical team needs a way out |
| Machine with a blade, spray or heat | The travel stops before the tool does, or the tool stays hot |

Four kinds that must not share one word or one button: **pause** (goes on later), **cancel** (the task is given up), **protective stop** (a safety function stopped it), **emergency stop** (a person used the device made for it).

## Checks
Level: C critical, M major, m minor. Basis: S a standard or law, R research, J judgement. Numbers in brackets lead to the sources below; S points stand in `law-and-standards.md`.

| Code | Check | Level | Basis |
|---|---|---|---|
| ROBO-STOP-01 | A way to stop the motion is visible in every view in which the robot can move, in the same place, reached with one action, without a menu and without signing in again | C | J |
| ROBO-STOP-02 | A stop on a phone, web page or ordinary touchscreen is not called, drawn or described as the emergency stop. It is named for what it does ("Stop robot"), and the place of the real device is shown where people need it. Whether a wireless device may count as one is for the safety engineer | C | S |
| ROBO-STOP-03 | After pressing stop the interface tells apart: sent, confirmed by the robot, no answer. "Stopped" appears only when the robot reported it. With no answer it says so at once and names the way to stop it on the spot | C | J |
| ROBO-STOP-04 | After a stop that a person made, releasing it never starts motion: starting again is a separate, deliberate action, once the reason is shown and the area can be seen or was checked. Where a robot goes on by itself after a protective stop, because the area is clear again, that is said beforehand and announced at the machine | C | S |
| ROBO-STOP-05 | The text beside the control says what will happen to the load, the tool and the task | M | J |
| ROBO-CTRL-01 | Who is in control is always visible, by role or name: autonomous, manual on site, remote, service, nobody | C | J |
| ROBO-CTRL-02 | Taking over and handing back are explicit. The interface says what the robot does during the change and when control has really passed; two people cannot steer at once without knowing it | C | J |
| ROBO-CTRL-03 | Modes are few and named by what the robot may do in them. The same gesture or stick never does something else without a visible change of mode | C | J |
| ROBO-CTRL-04 | A command that moves the robot shows its effect first (goal, path, area, speed) and matches the view: left on the control is left in the picture, or the difference is shown | C | R [2] |
| ROBO-CTRL-05 | Remote motion needs a continuing act of the person (hold to move) or a bounded goal. Lifting the finger, a call or a locked phone never leaves the robot driving | C | J |
| ROBO-STATE-01 | Now, next and why stand together: "Waiting for the lift, then room 12". A percentage alone is not a state | M | R [1] |
| ROBO-STATE-02 | Every value from the robot carries its age once it is older than the task allows. An old position or picture is marked on the object itself, not only in a status bar | C | J |
| ROBO-STATE-03 | Idle, waiting, blocked, stopped by safety, in error and unreachable are different states with different words, icons and next steps | M | J |
| ROBO-STATE-04 | Energy is shown as what is left for this task and the way back, with what happens at the limit | M | J |
| ROBO-AUTO-01 | Before the first use people learn what it cannot do, in situations they know: "does not see glass, stairs wider than …, cables". A demonstration never shows more than the product does | C | R [4] |
| ROBO-AUTO-02 | Uncertainty is shown where it changes what a person should do, in words and not only as a number: "Not sure this is the right box. Check it" | M | R [4] |
| ROBO-AUTO-03 | A request for help says what is needed, where, by when, and what the robot does meanwhile. It arrives while there is still time to act | C | R [5] |
| ROBO-AUTO-04 | After doing something unexpected the robot can say why, in one sentence, now and later in the history | M | J |
| ROBO-AUTO-05 | Behaviour that changes by learning or by an update is announced before it works near people, with what changed; the earlier behaviour can be restored where possible | M | J |
| ROBO-LINK-01 | What the robot does when the connection is lost is decided by the team, written in the product, and shown before a task that depends on it | C | J |
| ROBO-LINK-02 | Under delay the interface shows the delay, marks predicted positions as predicted, and offers goals instead of steering when steering no longer works | C | R [2] |
| ROBO-LINK-03 | Commands given while offline are not silently sent later. They expire, or the person confirms them again | C | J |
| ROBO-FLEET-01 | Several robots: the first view shows which one needs a person and since when, ordered by consequence, not a wall of equal cameras | C | J |
| ROBO-FLEET-02 | The robot meant by a command cannot be mistaken: name, place and picture on the control itself, and the same name on the machine | C | J |
| ROBO-FLEET-03 | An action for many robots says how many and which, and reports the ones that did not follow, one by one | C | J |
| ROBO-FLEET-04 | The number of robots for each person comes from a trial with the worst hour, not from the best | M | R [2, 6] |
| ROBO-NEAR-01 | People beside the robot who have no app can tell that it is on, where it is going, and that it has noticed them | C | R [3] |
| ROBO-NEAR-02 | A message in the room uses two channels (light and sound, shape and text) and works without knowing a colour code | M | R [5] |
| ROBO-NEAR-03 | Before it starts to move from rest, turns or reverses, it announces it, early enough to step aside | M | J |
| ROBO-NEAR-04 | Somebody without an account can stop it, move it or call a person who can: a number or a button on the machine | C | R [7] |
| ROBO-ERR-01 | A fault says what happened, whether it is safe to go near, and the next step for this reader. The code for the service stands below, not on top | C | R [5] |
| ROBO-ERR-02 | A repair on the machine begins with making it safe (stop, wait, power, load), before the steps | C | J |
| ROBO-ERR-03 | The state of the task after a fault is known: what was done, what lies where, what is repeated | M | J |
| ROBO-ERR-04 | The robot does not blame the person; an apology does not replace a way out | m | R [5] |
| ROBO-ERR-05 | An incident with a person is reported from the machine or the app in a few steps, and the record is kept from then on | M | J |
| ROBO-DATA-01 | Cameras, microphones and maps: what is recorded, when, for what and who sees it is said before the first run. People can see that it is recording, and that somebody remote is watching | C | R [8] |
| ROBO-DATA-02 | Rooms, times and zones can be closed to the robot and its sensors, and a physical way to cover or switch them off is preferred to a setting | M | R [8] |
| ROBO-DATA-03 | Control of the machine is treated as more than an account: pairing at the machine, a list of who can drive it, removal with immediate effect, a clean reset before it is sold | C | J |
| ROBO-DATA-04 | It says what still works when the service, the subscription or the maker is gone. A basic stop and a manual use never depend on a server | M | J |

## States
Draw or write these besides the usual ones: starting and finding its position · position lost · waiting for a person, a door, another robot · slowed because someone is near · stopped by safety · emergency stop pressed on the machine · carried or pushed by hand · charging, too little energy for the task · updating · in service · connection poor, lost, back with an older task · control taken by somebody else · task half done.

One interoperability format for transport robots shows that "out of order" is several things: automatic, semi-automatic, intervened, manual, starting, service and teaching are separate modes, and an emergency stop is either released on the machine or from afar [9].

## Numbers
Starting points. Take the values of the project from its own tests and the safety assessment.

| Question | Known | Limits |
|---|---|---|
| When does delay hurt steering? | In studies collected in [2]: driving got worse at about 170 ms, people separated command and response at about 300 ms, and above about 1 s they changed to "move and wait" | Older vehicles and simulators. A delay that varies is worse than a steady one |
| The same, newer | Speed and accuracy fell between 200 and 300 ms [10] | A preprint with 10 participants |
| How smooth must the picture be? | Remote driving suffered clearly at 5 to 6 pictures a second; at least about 8 to 10 is advised [2] | For driving, not for fine work with a gripper |
| How many robots for one person? | Fan-out = activity time ÷ interaction time: how long a robot gets on after a command, divided by how long the command takes [6] | The authors call it an estimate; their robots were simulated and never crashed |

## Sources
Opened in December 2026, through a summary of the page by a reading tool unless noted. Look at the original before quoting it.

1. Clarkson, E., Arkin, R. C. (2007). Applying heuristic evaluation to human-robot interaction systems. https://cdn.aaai.org/FLAIRS/2007/FLAIRS07-010.pdf
2. Chen, J. Y. C., Haas, E. C., Pillalamarri, K., Jacobson, C. N. (2006). Human-robot interface: issues in operator performance, interface design, and technologies. ARL-TR-3834. https://www.govinfo.gov/content/pkg/GOVPUB-D101-PURL-gpo9710/pdf/GOVPUB-D101-PURL-gpo9710.pdf
3. Dragan, A., Lee, K., Srinivasa, S. (2013). Legibility and predictability of robot motion: motion that is easy to foresee and motion that shows its goal are different and can contradict each other. https://publications.ri.cmu.edu/legibility-and-predictability-of-robot-motion
4. Robinette, P. and others (2016). Overtrust of robots in emergency evacuation scenarios: all 26 participants followed the robot, although half had just seen it navigate badly. https://pure.psu.edu/en/publications/overtrust-of-robots-in-emergency-evacuation-scenarios/ · See also the guidelines for human-AI interaction: https://www.microsoft.com/en-us/research/blog/guidelines-for-human-ai-interaction-design
5. Honig, S., Oron-Gilad, T. (2018). Understanding and resolving failures in human-robot interaction. https://pmc.ncbi.nlm.nih.gov/articles/PMC6013580
6. Olsen, D. R., Wood, S. B. (2004). Fan-out: measuring human control of multiple robots. https://hci.rwth-aachen.de/materials/conferences/CHI2004/1p231.pdf
7. Study with people with mobility disabilities and robotic practitioners on robots in public places (2024). https://arxiv.org/html/2404.05050v1
8. Study on privacy with 15 households and 36 participants (2026, preprint). https://arxiv.org/html/2602.16975v1
9. VDA 5050, interface between transport robots and fleet control, version 3, read in the original. https://github.com/VDA5050/VDA5050
10. Effects of communication delay in mobile robot teleoperation (2025, preprint). https://arxiv.org/pdf/2508.18074

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
