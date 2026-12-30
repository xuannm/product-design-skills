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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
