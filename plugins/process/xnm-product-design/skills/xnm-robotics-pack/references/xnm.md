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
