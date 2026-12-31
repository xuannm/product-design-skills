# xnm-robotics-pack

> Robotics industry pack: what robots of every kind (home, companion, warehouse, delivery and service, industrial, medical and care, drones, field, humanoid) add to each general skill. Covers apps, consoles, remote control and signals to people nearby, not mechanics or certification. Loaded on top of a general skill when the request says --robotics. Not for orders, couriers and tracking (xnm-mobility-pack), nor for lights, locks and routines of a home (xnm-smart-home-pack). Not a skill to run alone.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Robotics pack

The general skills of this library are written for any industry. This pack holds what robots add to them: machines that move in the same world as people, and the screens, lights, sounds and voices with which people use, supervise, teach, repair and meet them. It is not a skill to run on its own. It does not cover mechanics, control software, risk assessment, certification, vehicles on public roads, or software "robots" without a body.

## How to use it
1. Run the general skill the task calls for.
2. Read `references/robot-core.md`: what is true for every robot.
3. Read the one file for the type of robot, at most two. Do not load the others.

| Type | File |
|---|---|
| Home: vacuum, mop, lawn, pool, window | `references/type-home.md` |
| Companion, pet, learning, telepresence | `references/type-companion.md` |
| Warehouse, transport in works, picking | `references/type-logistics.md` |
| Delivery and service in public places | `references/type-public.md` |
| Industrial and collaborative arms | `references/type-industrial.md` |
| Surgery, rehabilitation, exoskeleton, care: with `xnm-health-pack` | `references/type-medical-care.md` |
| Drones | `references/type-drones.md` |
| Farming, building, inspection, rescue, under water | `references/type-field.md` |
| Humanoid, legged, balancing: with the file for the place where it works | `references/type-humanoid.md` |

4. Open the file of this pack named after the general skill (table below); if there is none, `references/domain-brief.md`. Apply it on top of the skill. Where they differ, the stricter one applies. Codes: a code with this pack's tag (`ROBO-STOP-01`) is the pack's own check and adds to the skill. Report each problem once. When two packs, or a pack and the skill, describe the same problem under different codes, report it once, cite every code, and keep the strictest level.
5. Markets, standards, conformity: `references/law-and-standards.md`, only when the task touches them.
6. In the report, state that the robotics pack was applied and for which type.

A review with this pack is no safety assessment. It never says that a robot, a stop or a distance is safe: it says what was seen in the design and what the safety engineer has to confirm. Look up every law, edition and number in the current source before it goes into a report.

## Files
Named after the skill they add to: `references/xnm.md`, `references/xnm-review-orchestrator.md`, `references/xnm-heuristic-evaluation.md`, `references/xnm-mobile-app-audit.md`, `references/xnm-web-audit.md`, `references/xnm-accessibility-review.md`, `references/xnm-ai-experience-review.md`, `references/xnm-cognitive-walkthrough-goms.md`, `references/xnm-abnormal-case-finder.md`, `references/xnm-states-and-feedback-design.md`, `references/xnm-state-machine-model.md`, `references/xnm-notification-design.md`, `references/xnm-prototype-plan.md`, `references/xnm-usability-test-plan.md`, `references/xnm-design-benchmark-research.md`, `references/xnm-persona-jtbd.md`, `references/xnm-ux-metrics-heart.md`, `references/xnm-spec-writer.md`, `references/xnm-use-case-writer.md`.

| Other skills | Pack file |
| --- | --- |
| `xnm-ux-writing`, `xnm-writing-review`, `xnm-figma-english-editor` | `references/xnm-ux-writing.md` |
| `xnm-translation-check` of the plugin `xnm-globalization` | `references/xnm-translation-check.md` |
| any other general skill | `references/domain-brief.md` |

---

## File: `references/domain-brief.md`

# Domain brief: robotics pack

This file is the pack's fallback. A general skill that has no file of its own in this pack (for example an interview guide, a roadmap, an ideation session, an information architecture) reads this brief, then `robot-core.md` and the one file for the type of robot. Scope: what people see, hear and operate around a robot: apps, screens on the machine, control stations, fleet consoles, teaching tools, and light, sound, voice and movement as signals. Not covered: mechanics, control software, the risk assessment, certification, and vehicles on public roads.

## People and roles
| Role | What they need | Often forgotten |
|---|---|---|
| Owner or buyer | Does it do the job, what does it cost to run | Is often not the user |
| Operator, supervisor | One or many robots, exceptions, handing over at the end of a shift | Boredom, then a sudden demand |
| Remote assistant or pilot | Enough picture of the place to decide | Sees less than the person beside the robot |
| Integrator, programmer | Teach, test, change | Works inside the area, where the risk is |
| Technician, cleaner | Make safe, reach, repair | Different training, gloves, no account |
| The person served | Their parcel, meal, floor, therapy | Did not choose the robot |
| The person nearby | To pass safely, to be left alone | Has no app, no training and no consent given; may be a child, blind, in a wheelchair |

Ask first which of these the screen is for. A screen for "the user" of a robot usually mixes two of them.

## Contexts and moments that matter
Unpacking and the first run in a real room; the first time it does something unexpected; a robot stuck where nobody is; taking over in the middle of a task; loss of connection; the end of a shift; a stranger meeting it; a fault with a load in the gripper; the update that changes how it moves; selling it or the maker closing down. Hands may be gloved or full, the place loud, bright, dusty or wet, the eyes on the machine and not on the screen.

## Sensitive data
Pictures and sound of homes and of people who never agreed, floor plans, habits (when nobody is home), work speed of employees, health data with care robots, the location of the machine and its goods. Control over the machine is itself sensitive: a stolen account can move something heavy.

## Doing research in this field
- The robot's behaviour is part of the interface: test with the machine, a simulator or a person who plays the robot, and say which. What people say about pictures of robots is not how they act beside one.
- The first hour is novelty. For use, trust and annoyance look again after weeks (`xnm-diary-study`).
- Watch bystanders as well as operators. Ask about the last time it went wrong.
- A session with a moving machine needs somebody with a stop device who does nothing else, a plan for the area, and the consent of the people who pass.

## Vocabulary
| Term | Meaning | Plain wording for users |
|---|---|---|
| Teleoperation | A person steers from afar | "Driven by a person" |
| Supervised autonomy | The robot acts, a person watches and helps | "Works on its own, someone can help" |
| Protective stop | A safety function stopped it | "Stopped because someone was close" |
| Emergency stop | The device for danger was used | "Emergency stop pressed on the robot" |
| Localisation | Knowing its position | "Finding where it is" |
| Keep-out zone, geofence | Area it must not enter | "No-go area" |
| Payload, end effector | What it carries, what is on its arm | "Load", "gripper", "tool" |
| Fallback | What it does when it cannot go on | say the act: "stops and calls you" |

## Applying it by type of work
- Research and personas: at least one operator, one maintainer and one person nearby.
- Strategy: which part of the job goes to the robot and which work appears for people instead (loading, clearing the way, helping it, cleaning it). Compare with a simpler machine or none.
- Flows and structure: begin with the exceptions and the handover; the good run needs few screens.
- Visual design: state before beauty. A round friendly face raises what people expect it to understand.
- Specification: each command has sent, confirmed, refused, no answer; each state says who can leave it.
- Experiments: never vary a stop, a warning, speed near people or a safety text in a live test.

## What a specialist must still check
Risk assessment and safety functions, the emergency stop concept, conformity in each market, security of remote control, data protection for people nearby, aviation or medical rules where they apply.

## In the report
Say that the robotics pack was applied, for which type of robot, and that statements about safety are design observations, not a safety assessment. If only this brief applied, say that the pack has no file for the skill that was run.

---

## File: `references/law-and-standards.md`

# Law and standards for robots

Starting points for searching. Everything here is a risk for the safety engineer, the regulatory owner or counsel to confirm, never a finding of violation. The pack does not judge conformity, risk assessment or the performance of a safety function. State of 30 December 2026.

"Page" means the publisher's own page was read, not the standard itself: these texts are sold. Ask the team for the edition it works to.

## Which standard belongs to which robot
| Robot | Standard | State | Seen |
|---|---|---|---|
| Industrial robot | ISO 10218-1:2025 | Published February 2025, replaces 2011 | Page: https://www.iso.org/standard/73933.html |
| Its application and cell, collaborative use included | ISO 10218-2:2025 | Published February 2025, replaces 2011. The content of ISO/TS 15066 went into the 2025 edition, according to ANSI | Page: https://www.iso.org/standard/73934.html · https://blog.ansi.org/ansi/iso-10218-1-2025-robots-and-robotic-devices-safety/ |
| Service robots, private and commercial | ISO 13482, second edition | At the stage "under publication" since November 2026; replaces 2014. The 2014 edition was about personal care robots, the new one is about service robots. Check whether it is out | Page: https://www.iso.org/standard/83498.html |
| Driverless trucks and transport robots in works | ISO 3691-4:2023 | Published; a revision is at the draft stage. Places open to the public are excluded | Page: https://www.iso.org/standard/83545.html |
| Legged and balancing robots in industry | ISO 25785-1 | Committee draft, not a standard yet | Page: https://www.iso.org/standard/91469.html |
| Robotic surgery | IEC 80601-2-77:2019 with amendment 2023 | To be revised | Page: https://www.iso.org/standard/68473.html |
| Rehabilitation robots | IEC 80601-2-78:2019 with amendment 2024 | To be revised | Page: https://www.iso.org/standard/68474.html |
| Words | ISO 8373:2021, vocabulary | Not opened | https://www.iso.org/standard/75539.html |
| Emergency stop | ISO 13850, IEC 60204-1 | Not opened; read through the position of a German institute for occupational safety: with wireless or detachable devices, measures against taking an inactive one for an active one | https://dguv.de/medien/ifa/en/pra/maschinenschutz/ifa-position-on-active-and-inactive-emergency-stop-devices.pdf |

A humanoid in a home, a warehouse and a hospital falls under different rows. The place and the use decide, not the shape.

## What touches the interface
| Rule | What it means for the design | How it was checked |
|---|---|---|
| A touch panel does not replace a required emergency stop device | ROBO-STOP-02 | Makers of such devices say so in a trade journal: https://www.controldesign.com/safety/safety-components/article/55038146/what-are-the-different-acceptable-types-of-e-stop-devices. The clause was not seen |
| EU Machinery Regulation 2023/1230, applies from 20 January 2027 | Annex III: releasing an emergency stop only permits a restart (1.2.4.3); a failed wireless connection must not lead to a hazard (1.2.1); the interface suits the foreseeable operators, and machinery that acts by itself communicates with them in a way they understand (1.1.6); stress from sharing the space counts (1.3.7) | Excerpts in a copy of the annex: https://ai-resources.eu/atti-normativi/ue/macchine/allegati/allegato-03/. The official text did not open: https://eur-lex.europa.eu/eli/reg/2023/1230/oj |
| The same, supervisory function for autonomous mobile machinery (3.2.4) | Where it is required: the supervisor is alerted and informed, and can from afar only stop, start or bring the machine to a safe place, and only while seeing it, directly or by camera. A dashboard with a "Go" button is not enough | Two commentaries, not the text: https://getreadycompliance.eu/autonomous-machinery-eu-machinery-regulation/ · https://www.maxwell-robotics.de/blog/robot-dog-payload-eu-machinery-regulation |
| EU Cyber Resilience Act | Makers of connected products report exploited vulnerabilities since 11 September 2026; the main duties follow on 11 December 2027. The design needs a place for updates, their end date and security notices | https://digital-strategy.ec.europa.eu/en/policies/cra-reporting for the first date; confirm the second |
| EU AI Act | People are told that they deal with an AI (Article 50, from August 2026). Dates for high-risk systems were moved to December 2027 and August 2028, and machinery is treated apart | A law firm's report on the agreement: https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/. Confirm in the Official Journal |
| Drones, EU open category | Below 120 m; distances to people by class; registration and remote identification | https://www.easa.europa.eu/en/node/119320 |
| Drones beyond the line of sight, US | Part 108: proposed in August 2025, cleared by the White House with changes in December 2026, not published on 24 December 2026. It names an operations supervisor and a flight coordinator. Until it applies, the present rules and waivers hold | https://avweb.com/aviation-news/part-108-clears-white-house-review/ |
| Several drones for one pilot, US | Under Part 107 one person may not fly or be pilot in command of more than one small drone at the same time (14 CFR 107.35); exceptions need a waiver. Other markets: look up | https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107/subpart-B/section-107.35 for the rule; the waiver: confirm |
| Work on industrial robots, US | Teaching at reduced speed, 250 mm/s or less, with an enabling device held in the middle position; many accidents happen in set-up, programming and maintenance, not in normal running | https://osha.gov/otm/section-4-safety-hazards/chapter-4 |

## Not checked, ask the specialist
Robots on pavements (rules differ by city and state), radio and battery rules, product liability, rules for toys and children, monitoring of employees by robots and their cameras, medical device classes (with `xnm-health-pack`), aviation rules outside the EU and the US, and every market not named here.

---

## File: `references/robot-core.md`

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

## File: `references/type-companion.md`

# Companion, learning and telepresence robots

Read after `robot-core.md`. Social robots, robot pets, learning robots and robots through which a person is present somewhere else.

## What is special
The interface is a character. Eyes, voice and movement promise understanding, and people answer to them as to a being. That can help, and it can mislead those who are lonely, very young or have dementia. Judge what it leads people to believe, not only whether they like it. Children: with `xnm-young-users-review`.

## Added checks
| Code | Check | Level |
|---|---|---|
| ROBO-COMP-01 | It says that it is a machine when asked, and it never pretends to be a person or that a person is not listening when one is | C |
| ROBO-COMP-02 | The body does not promise more than it can do: what looks like eyes sees, what looks like hands grips, or people are told | M |
| ROBO-COMP-03 | It does not use affection to keep people: no sadness when switched off, no guilt, no paid feature sold by the character | C |
| ROBO-COMP-04 | For what it hears about danger, abuse or self-harm there is a decided and reviewed way to a human being | C |
| ROBO-COMP-05 | Recording and what it remembers can be seen, corrected and deleted by the person concerned; relatives who can look in are named to the person living there | C |
| ROBO-COMP-06 | Turns in talk: it shows that it listens, thinks, did not understand; a person can interrupt; a second way works without voice | M |
| ROBO-COMP-07 | Telepresence: people in the room see who is there, that camera and microphone are on, and can end it. No silent arrival | C |
| ROBO-COMP-08 | Telepresence: the remote person sees how loud they are, what is behind them and whether the others can see them | M |
| ROBO-COMP-09 | The end is designed: what happens to the character and its memories when the service stops, above all for a child or a person with dementia | M |

## Situations to test
Two people talk at once; dialect, speech of a child or after a stroke; a television answers; the robot falls from the table; a visitor does not want to be filmed; the user asks for medical or legal advice; the battery ends in the middle of a story.

---

## File: `references/type-drones.md`

# Drones

Read after `robot-core.md`. Flying robots for pictures, inspection, farming, delivery and rescue, with a pilot or largely automatic.

## What is special
It cannot simply stop. The pilot looks up and not at the screen, has cold hands and sun on the display, and energy runs out in minutes. Airspace and weather decide whether the flight is possible at all. One word such as "Home" can mean the starting point, the pilot or a place saved last week.

## Added checks
| Code | Check | Level |
|---|---|---|
| ROBO-DRON-01 | Hover, return, land here and motors off are separate commands, each with its effect; motors off in the air is protected against a slip and says that it will fall | C |
| ROBO-DRON-02 | Before the start: may I fly here now, with this machine, this licence and these people below; is the wind within limits; what does it do when the signal is lost. An old map of the airspace is marked with its date | C |
| ROBO-DRON-03 | The return is drawn: point, height, obstacles, time; it is updated when the pilot walks away, and the battery needed for it is taken off what is shown as available | C |
| ROBO-DRON-04 | Which way the nose points and where the drone is from the pilot can be read in one look, also when it flies towards the pilot | C |
| ROBO-DRON-05 | A low battery comes in steps with a decision at each, and says early what the machine will do by itself | C |
| ROBO-DRON-06 | The most important values stand at the edge of the picture and are spoken or felt, so that the eyes can stay in the air | M |
| ROBO-DRON-07 | Obstacle detection says when and in which directions it does not work: at night, sideways, in sport mode, with thin wires | C |
| ROBO-DRON-08 | Automatic missions show the whole route with heights over the ground, can be paused and joined again at a sensible place | M |
| ROBO-DRON-09 | People below: distance, crowds, private ground and the recording are part of the preparation. The person asked by a neighbour has something to show | M |
| ROBO-DRON-10 | The sticks follow the layout the pilots were trained on, the layout is shown and can be changed, and turning and the camera are part of it | M |
| ROBO-DRON-11 | Several drones for one person: first whether the market allows it (`law-and-standards.md`), then with `ROBO-FLEET` checks, and always one with priority; the airspace conflict comes before the fault | M |
| ROBO-DRON-12 | After a crash or landing elsewhere: last position, sound or light to find it, warning about the battery | M |

## Situations to test
Signal lost behind a building; helicopter nearby; bird; magnetic disturbance; phone rings or overheats; battery colder than expected; start from a boat; pilot turned round; child runs to the landing place. Rules by country: `law-and-standards.md`.

---

## File: `references/type-field.md`

# Robots outdoors and in hard places

Read after `robot-core.md`. Farming, building, mining, energy, inspection, rescue, under water.

## What is special
Far away, badly connected, dirty, and often only one try. The operator may see nothing but the robot's cameras. Under water a command can take seconds and the picture may arrive after the dive; in a rescue the operator is tired and under pressure; on a farm the season does not wait for a service visit.

## Added checks
| Code | Check | Level |
|---|---|---|
| ROBO-FIELD-01 | Position in the world, attitude to the horizon and what is around it can be judged from the screen: scale, slope, distance to edges, what the camera does not show | C |
| ROBO-FIELD-02 | The task is planned so that it can go on without a connection, with limits set before: area, depth, time, energy to return, when to give up | C |
| ROBO-FIELD-03 | Views from the robot and from outside are kept apart and named; changing does not turn left into right | M |
| ROBO-FIELD-04 | Large machines with people in the area: who was seen, who may be hidden, and who released the start. Entering the area is reported, not assumed away | C |
| ROBO-FIELD-05 | Findings (crack, weed, person) show place, picture, time and certainty, can be confirmed or refused, and what was not looked at is shown as clearly as what was | M |
| ROBO-FIELD-06 | Rescue: the interface tells "nobody found" from "not searched" and "not visible" | C |
| ROBO-FIELD-07 | What it put on the field or built can be proven: where, how much, when, by which setting | M |
| ROBO-FIELD-08 | Works in sun, rain, dust and with gloves; the most important controls are physical where the hand is not still | M |
| ROBO-FIELD-09 | Two-person work is supported: one drives, one looks, both see the same mark | m |

## Situations to test
Satellite position jumps; mud on the camera; tether caught; dusk; animal in the field; rented machine with another user's settings; robot under a collapsed ceiling with 20 % energy; data of three hours to be read before tomorrow.

---

## File: `references/type-home.md`

# Robots in and around the home

Read after `robot-core.md`. Vacuum, mop, lawn, pool and window robots.

## What is special
The owner is a layman who wants to forget the robot. It works when nobody looks, in rooms that change every day, among pets, children, cables and guests. The real task is not "start cleaning" but "the floor is clean and I did nothing". Count the work the robot makes: clearing the floor, emptying, freeing it.

## Added checks
| Code | Check | Level |
|---|---|---|
| ROBO-HOME-01 | The first run asks for little and explains the slow part: how to prepare the floor, what the mapping run does, how long it takes, when it can be left alone | M |
| ROBO-HOME-02 | The map is edited in the words of the home (kitchen, under the sofa), can be undone, is kept safe when a new one is made, and several floors are possible | M |
| ROBO-HOME-03 | No-go areas show whether the robot will really keep them now: set, sent, active. A failed transfer is not shown as set | C |
| ROBO-HOME-04 | Lawn and other robots with a blade: the app never starts the blade without saying that children and animals must be away, shows the lock and the lift sensor in words, and offers no schedule at night without naming the danger for small animals | C |
| ROBO-HOME-05 | "Stuck" says where (room, place on the map), why if known, and what to do; it is sent once and not every minute | M |
| ROBO-HOME-06 | The result is honest: what was cleaned, what was left out and why, one tap to do the rest | M |
| ROBO-HOME-07 | Basic use works on the machine, without app, account and internet | M |
| ROBO-HOME-08 | Everyone in the household can stop it and send it home; rights for map, camera and history are apart. Guests are thought of | M |
| ROBO-HOME-09 | A robot with a camera shows when it looks, says whether pictures leave the home and who may see them, and has training of models switched off until someone agrees | C |
| ROBO-HOME-10 | Parts and wear: what is due, how to do it in pictures, without pressure to buy the maker's own | m |

## Situations to test
Cable, sock, pet mess; dark or glossy floor; door closed during the run; furniture moved; robot carried to another floor; power cut; Wi-Fi changed; child presses the button; schedule while guests sleep; owner away and robot stuck under the bed.

---

## File: `references/type-humanoid.md`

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

## File: `references/type-industrial.md`

# Industrial and collaborative robots

Read after `robot-core.md`. Robot arms and cells, collaborative applications, and the tools with which they are taught, run and repaired.

## What is special
The dangerous hours are set-up, teaching and clearing faults, when a person is inside the area; normal running is behind a fence or slow. "Collaborative" describes an application that was assessed, not a robot that is safe by itself: tool, part and place decide. Do not write "safe robot" or "no fence needed".

## Added checks
| Code | Check | Level |
|---|---|---|
| ROBO-IND-01 | The mode (automatic, manual at reduced speed, manual at high speed, service) is readable from where the person works, and changing it takes a deliberate act by someone allowed to | C |
| ROBO-IND-02 | In teaching, eyes stay on the robot: large controls without looking, the axis or direction shown before it moves, speed always visible, the enabling device never explained away | C |
| ROBO-IND-03 | Changing coordinate system, tool or load data is shown clearly and checked before the next movement; a wrong one makes a right command dangerous | C |
| ROBO-IND-04 | A program is tested first in simulation or slowly, step by step, with the next movement shown; running at full speed is a separate step | C |
| ROBO-IND-05 | Safety settings look different from process settings, need their own right, show what changed against the approved state, and name who approved it. The interface does not invent a limit | C |
| ROBO-IND-06 | Clearing a fault: what stopped it, may I go in, what is under tension or hot, where is the part, how does it start again. In this order, with pictures | M |
| ROBO-IND-07 | Slowed and stopped by a person nearby is a normal state with its own look, not an alarm; if it happens too often, that is information for the planner | M |
| ROBO-IND-08 | Blocks and flow charts for beginners and code for experts describe the same program; nobody loses work by changing the view | M |
| ROBO-IND-09 | Changes to programs have a history with names, comparison and a way back | M |
| ROBO-IND-10 | Machine lights keep the colours the works already uses; a new meaning is agreed first | m |

## Situations to test
Night shift with a new operator; part slips in the gripper; person reaches in; restart after a break; tool changed but not the data; two pendants; program copied to a cell that is not the same; power cut with a clamped part; language of the operator is not that of the programmer.

An evaluation tool made for this place, with 84 heuristics in its short form and 228 in the long one, is HEUROBOX (2023): https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10501719/. Use it for a deep review by a specialist, not for a quick look.

---

## File: `references/type-logistics.md`

# Transport and picking robots

Read after `robot-core.md`. Mobile robots, driverless trucks and picking robots in warehouses, works and hospitals' service corridors.

## What is special
One person looks after many robots, and most of the time nothing happens. The screen is judged by the ten minutes when an aisle is blocked and orders wait. People on foot share the floor and are measured by their own targets, so they walk in front of robots, push them aside or hide them.

## Added checks
| Code | Check | Level |
|---|---|---|
| ROBO-LOG-01 | The exception list is the first view: what is blocked, what waits behind it, who is on it, how long until it hurts the orders | C |
| ROBO-LOG-02 | One cause is shown once: a blocked aisle is one event with twelve robots, not twelve alarms | C |
| ROBO-LOG-03 | The map answers a question at each zoom level: far away heat and blockages, close up robot, load, path. Robots with old positions look different | M |
| ROBO-LOG-04 | Closing a zone, evacuating or stopping all: the scope is drawn on the map, the effect is confirmed zone by zone, the robots that did not answer are listed. It is not presented as the emergency stop of the building | C |
| ROBO-LOG-05 | Who took an exception is visible, so that two people do not walk to the same robot and none is left. The shift hands over the open ones | M |
| ROBO-LOG-06 | A robot freed by hand is entered again deliberately: position, load, order, area clear | C |
| ROBO-LOG-07 | The load stays traceable when the robot fails: where it is, which order it belongs to, by hand or by another robot | M |
| ROBO-LOG-08 | The handheld works with gloves, in poor radio coverage and in a few seconds; the robot is identified by scanning or by a large number on it | M |
| ROBO-LOG-09 | The picking station follows the person's rhythm: next item, place and quantity readable from the working position, a wrong pick can be corrected without calling anybody | M |
| ROBO-LOG-10 | Numbers about robots are not turned into a watch over single employees without a decision and the people's representatives | M |
| ROBO-LOG-11 | Robots of several makers use one set of state words; the difference stands in the detail | m |

## Error levels
If the fleet uses VDA 5050, version 3 has four, and they are about the robot, not about the work: WARNING (goes on, no hurry), URGENT (goes on, needs attention now), CRITICAL (cannot continue this order), FATAL (needs a person at the robot or its control). Do not put them on the screen as they are: add what the stop does to orders and people, and sort by that.

## Situations to test
Wi-Fi hole; two robots facing each other; pallet standing out; fire alarm; robot in front of an emergency exit; shift change with nine open cases; half the fleet at the charger at the peak; map changed after rebuilding; a visitor in the aisle.

---

## File: `references/type-medical-care.md`

# Surgical, rehabilitation and care robots

Read after `robot-core.md`. Robotic surgery, exoskeletons and therapy devices, lifting and care robots, hospital logistics close to patients.

## Two packs
Apply `xnm-health-pack` as well: units, patient identity, health data, medical device rules, tests with safety-critical tasks and accessibility stand there and are not repeated. This file holds only what the body of the robot adds. Transport robots in the corridors: `type-logistics.md` for the staff, `type-public.md` for patients and visitors. First question: is it a medical device, and is this screen part of it?

## Added checks
| Code | Check | Level |
|---|---|---|
| ROBO-MED-01 | The person treated or lifted can stop it alone, in the position they are in, with the strength and speech they have; where they cannot, it is decided who can and how | C |
| ROBO-MED-02 | Surgery: which instrument and which arm a hand or pedal moves now, and whether the movement is scaled, is visible in the picture the surgeon looks at | C |
| ROBO-MED-03 | Surgery: the team at the table sees the same state as the console, and the change to operation by hand has a practised, visible sequence | C |
| ROBO-MED-04 | A warning tells the clinical person what it means for the patient now. It uses the levels of the device's own alarm concept | C |
| ROBO-MED-05 | Worn robots: before standing up, walking or stairs it says what comes next and waits for agreement; it shows whether the person or the device does the work | C |
| ROBO-MED-06 | Therapy: progress compares the person with themselves, tells help by the device from own strength, and leaves the change of the plan to the therapist | M |
| ROBO-MED-07 | Care: touching, lifting and washing are announced, asked for and can be refused. Refusing brings a person, not a repetition | C |
| ROBO-MED-08 | Relatives and staff who look through the robot are visible to the person cared for | M |
| ROBO-MED-09 | It is planned what staff do with the time and what they still do themselves; the robot is not presented as company in place of people | M |

## Situations to test
Pain or spasm during the movement; confused person; two patients in a room; loss of power with the patient in the air; staff called away in mid-task; disinfecting the screen; gloves with fluid; alarm of the robot among ten others.

---

## File: `references/type-public.md`

# Delivery and service robots in public places

Read after `robot-core.md`. Pavement and indoor delivery, hotels, shops, restaurants, airports, commercial cleaning, security rounds.

## What is special
Three groups at once: the customer with an app, the staff who own the problem, and passers-by who agreed to nothing. The third group is the largest and the one the brief leaves out. A robot that waits politely can still stand on the only dropped kerb.

## Added checks
| Code | Check | Level |
|---|---|---|
| ROBO-PUB-01 | It never waits on a dropped kerb, tactile paving, in front of a lift, door or emergency exit; if it is stuck there, that is the most urgent kind of help request | C |
| ROBO-PUB-02 | People who are blind, deaf, slow or use a wheelchair can notice it, tell where it goes and get past without operating anything | C |
| ROBO-PUB-03 | Going on, stopping and turning are shown apart. In one survey with 147 people a display was clearer than lights alone, words suited going and stopping, a symbol suited turning; most took part from a university, so test on the spot | M |
| ROBO-PUB-04 | A name, a number and a way to reach a person stand on the robot, readable and also by touch or sound | C |
| ROBO-PUB-05 | The customer knows: where it is, where exactly to meet it, how long it waits, how to open it, what happens if nobody comes. The code or phone works with full hands and in the rain | M |
| ROBO-PUB-06 | The hand-over works for people who cannot go out, bend down or use the app: another way without extra cost | M |
| ROBO-PUB-07 | Staff can send it away, pause it for an hour and move it by hand, without calling the maker | M |
| ROBO-PUB-08 | In a restaurant, hotel or shop it says briefly what it is there for; it does not advertise while people need to get past | M |
| ROBO-PUB-09 | Security rounds: people see that it records and for whom; it does not accuse, order or follow anybody by its own decision | C |
| ROBO-PUB-10 | Vandalism, teasing and children who block it have a calm answer: it waits, says one sentence, then calls somebody | m |

## Situations to test
Crowd, dog, pram, child who climbs on it; crossing with a turning lorry; snow, rain, sun on the display; lift full; guest in night clothes at the door; wrong person takes the parcel; robot meets a second one on a narrow pavement; accident with an injured person.

Basis: https://arxiv.org/html/2404.05050v1 (people with mobility disabilities) and https://ar5iv.labs.arxiv.org/html/2108.03045 (signals on delivery robots).

---

## File: `references/xnm-abnormal-case-finder.md`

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

## File: `references/xnm-accessibility-review.md`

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

## File: `references/xnm-ai-experience-review.md`

# AI Experience Review: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

- An error of this AI has weight and speed. Rate a wrong act by what it can do in the room, not by how often it happens.
- Before acting on an open request the robot says what it understood and what it will do; for anything with people, animals, heat, blades, medicine or heights it waits for a yes, or does not do it.
- Words and acts agree: it does not say "I am stopping" while it moves, and does not claim to have done what its sensors cannot tell.
- Text it reads or hears in the room (a sign, a television, a stranger) is not a command. Ask who may give which order and how it knows the person.
- Limits set by the safety functions are not up for discussion with the model. The interface does not suggest that asking nicely lifts them.
- "Autonomous", "learns", "understands" are used only where it is true today and for this place. Help by people from afar is named.
- Feedback such as "do not do that again" shows what will be different, for which place, and can be taken back.

---

## File: `references/xnm-cognitive-walkthrough-goms.md`

# Cognitive Walkthrough and GOMS: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

- Walk the takeover, not only the good run. Start point: the person does something else and is called.
- Add three questions to each step: Does the person know what the machine is doing at this moment? Do their eyes have to be on the screen or on the machine? What does the robot do while they think?
- Do one walk as the person nearby, who has nothing but what the machine shows.
- GOMS estimates count hands and eyes of a trained person. Add walking to the robot, putting on or taking off gloves, looking up, and the time until the robot answers; for recovery after a surprise they give a lower limit, not a forecast.

---

## File: `references/xnm-design-benchmark-research.md`

# Design Benchmark Research: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

## Targets
Three to five products of the same type, one from a neighbouring type that solved the same moment (drones for lost connection, warehouse fleets for many machines, lifts and vehicles in works for signals), and the way without a robot.

## Sources
Manuals, above all the pages on lights, sounds, faults and stops · release notes and update histories · store reviews and forums, where the failures stand · teardown and test reports · recall and incident databases · studies with real users · films by users. Films by makers show the best run: note whether it is speeded up, cut, staged or steered from afar, and do not count it as proof of an ability.

## Extra profiling criteria
What stop does, in how many places · states and their words · light and sound code · behaviour without connection, and without the maker's service · request for help · takeover · no-go areas · rights for cameras · what a passer-by can learn from the machine · set-up time in a normal place · interventions for each hour or task, if published.

## Dates
Abilities change with software. Write version and date beside every statement. Laws and standards: `law-and-standards.md`.

---

## File: `references/xnm-heuristic-evaluation.md`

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

## File: `references/xnm-mobile-app-audit.md`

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

## File: `references/xnm-notification-design.md`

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

## File: `references/xnm-persona-jtbd.md`

# Personas and Jobs-to-be-Done: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

- One persona each for the person who operates, who repairs and who is only nearby, or say which is left out. "The user" is not enough here.
- Add to each: distance to the robot, eyes and hands free or not, what they do besides, what they are blamed for, what they believe it can do, who they call.
- The job is the result ("the ward has its linen by seven"), not running a robot. Competing solutions: a trolley, a colleague, a simple machine, leaving it undone.
- Switch interviews: ask also about robots that were bought and stand in a corner. What ended the use says more than what began it.
- Work that the robot makes for people belongs in the forces against it. So do fear for the job and being watched; do not explain them away.

---

## File: `references/xnm-prototype-plan.md`

# Prototype Plan: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

| Question | Cheapest prototype that can answer it |
|---|---|
| Do people understand the state words and the next step? | Screens with a film or animation of the robot beside them |
| Can they foresee where it goes? | Film from the height of a passer-by, stopped before the turn; then the real machine, slowly |
| Do light and sound work in the place? | Lamp and speaker on a trolley, pushed by hand, in that place |
| Does taking over work under delay? | Simulator or remote-controlled model with added delay that varies |
| Does it fit into the shift? | A person plays the robot's decisions behind the scenes for some days |
| Does the body raise the wrong hopes? | Pictures or a model, then the question "What could you ask it to do?" |

A click-through prototype must be able to answer late, refuse and fall silent. One in which each command works at once hides the hard part. Say in the report who played the robot.

---

## File: `references/xnm-review-orchestrator.md`

# Review Orchestrator: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

## Channels
Owner's app · handheld · fleet console and control station · screen, light, sound and voice on the machine · teaching tool · remote control · instructions and stickers on the machine · messages.

## Chains
- Every chain starts with four facts: type of robot, place, who is near, what a stop does. Missing and important for the result: ask once; otherwise go on and mark what depends on it.
- Flow not fixed: `xnm-abnormal-case-finder` and `xnm-state-machine-model` before any look at the surface.
- Screens given without the machine: review the screens and say plainly that signals in the room were not judged.

## Topics triggered by what the inventory finds
| Seen in the design | Add |
|---|---|
| Start, stop, steering | groups STOP, CTRL, LINK in full, whatever the depth |
| Several robots | group FLEET · `xnm-data-visualization-design` for map and numbers |
| Camera, microphone, map of rooms | group DATA · `xnm-privacy-pack` |
| Voice, open requests, learning | `xnm-ai-experience-review` |
| Care, therapy, surgery | `xnm-health-pack` |
| Children or a character | `type-companion.md` · `xnm-young-users-review` |

## Merge order
Danger for people, then control and stops, then privacy and access, then people nearby, then the task, then the rest. Findings about safety go to the safety engineer with the words "observed in the design"; the review never says that the robot is safe.

---

## File: `references/xnm-spec-writer.md`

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

## File: `references/xnm-state-machine-model.md`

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

## File: `references/xnm-states-and-feedback-design.md`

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

## File: `references/xnm-translation-check.md`

# Translation Check: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `ROBO-` is the pack's own check and adds to the skill.

## Ask for
- The channel of each text: app, console, screen or sticker on the machine, voice, message to people nearby. The same key can stand on several.
- What each stop, pause and return really does to this machine, from the safety engineer, and the approved safety texts of each market.
- Which languages staff and passers-by read at the place of use. That is not always the language of the account.

## Checks
| Code | Addition | Level |
|---|---|---|
| L10N-05 | Speed, distance, load, temperature and time follow the market; a limit or set value is converted by the software and rounded to the safe side, never in the translation | C |
| ROBO-L10N-01 | Pause, cancel, protective stop, emergency stop, return, land and motors off stay different words in every language. Two of them under one word is a fault, also where the language has one everyday word for both | C |
| ROBO-L10N-02 | "Emergency stop" in translation stands only for the real device. A stop in an app does not become one because the language prefers the stronger word | C |
| ROBO-L10N-03 | How far a command got keeps its strength: sent, accepted, moving, stopped, off, without power. "Stop sent" does not become "stopped" | C |
| ROBO-L10N-04 | Texts about going near, reaching in, blades, loads, heat and starting again keep condition, negation and order of the steps. They are checked by a native reader who knows the machine, against the approved text of the market; no shorter version is proposed for them without that person | C |
| ROBO-L10N-05 | It stays clear who acts, the robot, the person beside it or the remote operator, also in languages that leave out the subject | C |
| ROBO-L10N-06 | Left, right, forward and back keep their point of view (the robot's, the person's, the picture's). In right-to-left languages the text and the layout turn; a map, a camera picture, a joystick and the direction of travel do not | C |
| ROBO-L10N-07 | App, console, machine, sticker, voice and manual use the same word for the same state and command in each language | M |
| ROBO-L10N-08 | Spoken commands are the words people really say in that language, and the words for stop, go and names of places do not sound alike. Tried aloud with speakers, in the noise of the place | C for stop, M otherwise |
| ROBO-L10N-09 | Spoken sentences are timed in each language: a longer one still ends before the robot moves, turns or reaches the person | M |
| ROBO-L10N-10 | Texts on the machine for passers-by are in the languages of the place and work with a symbol; a translated sticker fits at a size that is read from where people stand | M |
| ROBO-L10N-11 | "Autonomous", "assisted", "supervised" and "safe" promise no more than the source | C |

Basis: judgement, built on `robot-core.md`; the difference between a stop and the emergency stop device also on `law-and-standards.md`. Whether instructions and warnings must be in a language of the country is a question for legal in each market.

## Report
Stop, restart and approach texts first, side by side in all languages with what the machine does. A complete table of strings says nothing about whether the right word stands on the right control: say which texts were seen in place, which were heard, and which no native reader has checked. What the skill cannot judge from the table (meaning, sound, timing) stands as not checked, with who can do it.

---

## File: `references/xnm-usability-test-plan.md`

# Usability Test Plan: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

## Safety of the session
A person with a stop device who has no other job; an area that is marked and tested; lowest speed that still shows the behaviour; a release by the safety engineer for tests with a moving machine near participants; insurance and consent, also from people who pass. If this is missing, test with a simulator, a film or a person who plays the robot, and say what cannot be learned that way.

## People
Newcomers and experienced operators apart; the maintainer; people nearby, with children, older and disabled people where the place has them. Eight owners who bought it do not stand for a pavement.

## Tasks
First set-up in an untidy room · say what it is doing now and will do next, from the screen and from beside it · stop it, and say what happened · help it when stuck · take over and hand back · go on after the connection was lost · find out why it did that · for several robots: find the one that needs help first, during a second task.

Plan at least one fault the participant does not know of, harmless and agreed with the safety engineer; tell them before the session that faults can happen and explain it afterwards.

## Measures
Time from the event to noticing and to the first right action · wrong robot, wrong direction, wrong mode · share of right answers to "what will it do next?" (stop the scene and ask) · whether they trusted it when it was right and doubted it when it was wrong; a single trust score does not show this · how close they let it come · help needed for each hour of running.

Trust and novelty change: a one-hour test says little about week four.

---

## File: `references/xnm-use-case-writer.md`

# Use Case Writer: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

- The robot is part of the system when the use case is about people and the product. In a use case about a fleet control the robot can be an actor. Say which.
- Name actors by role: operator, remote helper, technician, person nearby. The person nearby has use cases too: "gets past", "stops it", "calls somebody".
- Preconditions hold the state of the area, not only of the software: area clear, energy enough for the return, position known.
- Extensions in every use case with motion: person in the way · connection lost · robot refuses · cannot reach the goal · stopped by somebody else · energy too low.
- The minimal guarantee says where the machine, the load and the tool are after a failure, and who knows of it.

---

## File: `references/xnm-ux-metrics-heart.md`

# UX Metrics (HEART): robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

| Dimension | Signals for robots |
|---|---|
| Happiness | Would miss it after eight weeks; annoyance per week; complaints from people nearby |
| Engagement | Tasks given to it out of those it could do. Time in the app is no success: less is often better |
| Adoption | First complete task without help; second week with normal use |
| Retention | Share still running after 90 days; share standing unused |
| Task success | Tasks finished without a person; time for each intervention; right first action in an exception |

Guard rails, never traded against the others: stops not understood, wrong-robot commands, near misses and contacts, blocked ways, answers to help requests that came too late.

- Count interventions for each hour or task and say who counts as intervening: owner, staff, remote helper. A robot helped from afar is not one that works alone.
- Few robots with many tasks are not many independent cases: compare by robot, site and person.
- A falling number of stops can mean better design or a switched-off warning. Look at both.

---

## File: `references/xnm-ux-writing.md`

# UX Writer: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

For `xnm-ux-writing`, `xnm-writing-review` and `xnm-figma-english-editor`.

## Channels
App, console, screen on the machine, voice, stickers and light legends, messages to staff and to people nearby.

## Checks against real conditions
- Say what the machine does, not which module reports it: "Can't find its position. Put it back near the charger", not "Localisation lost (E-114)". The code stands below for the service.
- Sent is not accepted, accepted is not moving, stopped is not off, off is not without power.
- "Stop robot", "Pause", "Cancel task", "Return" and "Land here" are different promises. Use one word for one effect, on the button, in the message and on the machine.
- "Emergency stop" only for the real device.
- State first, reason second, act third: "Stopped. Someone is close. Goes on when the way is clear."
- Before anybody goes near: "Safe to approach" only when the system knows it. Otherwise: "Press the red button on the robot before you reach in."
- Numbers from the machine with unit and time: "2 min ago".
- Not "safe", "never", "always recognises", "fully autonomous", unless legal and safety have released it.

## Risk level 1 strings
Every text about stopping, starting again, going near, reaching in, no-go areas, people and animals, loads, blades and heat; requests for help; what happens without connection; consent for cameras and remote helpers.

## Voice of the robot
- Short, to somebody walking past: "Turning right." "Please go ahead." No jokes in a fault, no reproach ("You are in my way").
- "I" only where the character is meant; warnings stay without a character.
- Speech and light say the same at the same time. Loud enough for the place, quieter at night.
- Understandable to people who speak another language: symbol and sound carry the core.

## Weak and strong
| Weak | Strong |
|---|---|
| "Error: path planning failed" | "The way to room 12 is blocked. Clear it or choose another way" |
| "Robot offline" | "No contact for 4 min. Last seen at the lift. It stops by itself when it loses contact" (only if that is so) |
| "Emergency stop" on a phone | "Stop robot" and "The red button is on its back" |
| "Oops! I got stuck" | "Stuck under the sofa in the living room" |

The words for technical terms stand in `domain-brief.md`.

---

## File: `references/xnm-web-audit.md`

# Web Audit: robotics pack

Additions for robots. Read `robot-core.md` and the one file for the type of robot first: their checks hold here and are not repeated. Where the skill and the pack differ, the stricter one applies.

## Scope
Fleet and task management, control stations, maps, reports, administration, in a browser or on large screens. Rights, tables and bulk actions of business software: `xnm-saas-pack` as well.

## Inputs to ask for
- Robots for each person, shifts, distance from the screen, what else the person has to do.
- The worst hour of the last months: how many exceptions, who solved them.
- What may be ordered from afar in this market and with this safety concept.

## Added checks
| Code | Check | Level |
|---|---|---|
| ROBO-CON-01 | A person who looks up after ten quiet minutes sees at once what changed and what needs them | C |
| ROBO-CON-02 | A tab in the background, a sleeping screen, a lost session never lets a request for help pass unnoticed; there is a second channel and a next person | C |
| ROBO-CON-03 | From the request to the first right action it takes one step, with picture, place, last events and the likely answers side by side | C |
| ROBO-CON-04 | Alarms have few levels defined by what a person must do and by when; repeats are joined; an accepted alarm stays visible until it is solved | C |
| ROBO-CON-05 | Commands that move a machine look different from those that change data, and are not under the pointer by chance when the list moves | C |
| ROBO-CON-06 | The console shows when it has lost its own connection. Robots do not look calm because no data comes | C |
| ROBO-CON-07 | Simulation, training and real operation cannot be mistaken for each other | C |
| ROBO-CON-08 | A look back is possible: what the robot saw, what was ordered, by whom, in one timeline | M |
| ROBO-CON-09 | On large screens the most important state can be read from the farthest place, without colour alone | M |
| ROBO-CON-10 | Selling site: a film or picture shows what the product does by itself today; speeded up, steered from afar or planned is said in the picture | M |

---

## File: `references/xnm.md`

# Finding the way: robotics pack

For `xnm`: which robot, which surface, and which skill a request needs.

## 1. Which robot
| It is about | Read |
|---|---|
| Vacuum, mop, lawn, pool or window robot in or around a home | `type-home.md` |
| Social or companion robot, robot pet, learning robot, telepresence | `type-companion.md` |
| Transport and picking robots in warehouses and works | `type-logistics.md` |
| Delivery on pavements or in buildings; robots in hotels, shops, restaurants, airports; commercial cleaning, security rounds | `type-public.md` |
| Robot arms, cells, collaborative robots, welding, assembly | `type-industrial.md` |
| Surgery, rehabilitation, exoskeletons, care and hospital robots | `type-medical-care.md`, and `xnm-health-pack` |
| Drones | `type-drones.md` |
| Farming, building, inspection, rescue, under water | `type-field.md` |
| Humanoid and legged robots | `type-humanoid.md`, and the file for the place where it works |

One type, at most two. Two at once: the place gives the rules for people nearby, the body gives what a stop means. Type unknown and it changes the answer: ask once, with the likely types as choices. Otherwise use `robot-core.md` alone and say so.

Not this pack: a chatbot or software "robot" without a body (`xnm-ai-experience-review`), software that automates office work (`xnm-saas-pack`), a shop that sells robots (`xnm-ecommerce-pack`), the order, the courier and the tracking of a delivery (`xnm-mobility-pack`; take both when the screens also show the machine that brings it), lights, locks and routines of a home (`xnm-smart-home-pack`; take both when the robot is part of a routine or of the shared access), a vehicle on public roads.

## 2. Which surface
| Surface | Skill |
|---|---|
| Phone app of the owner, handheld of an operator | `xnm-mobile-app-audit` |
| Fleet or control station in a browser or on large screens | `xnm-web-audit`; its numbers and maps: `xnm-data-visualization-design` |
| Screen, light, sound or voice on the robot | `xnm-states-and-feedback-design`, `xnm-motion-design-spec`, `xnm-ux-writing` |
| Teaching and programming tool | `xnm-interaction-flow-design`, `xnm-cognitive-walkthrough-goms` |
| Behaviour that learns, talks or decides | `xnm-ai-experience-review` |

## 3. Everyday tasks
- "What should people see when the robot is stuck?": `xnm-states-and-feedback-design`
- "Check our control screen": `xnm-review-orchestrator`
- "What can go wrong when someone takes over?": `xnm-abnormal-case-finder`

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
