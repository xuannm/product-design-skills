# Robotics pack – 30 December 2026

A first try of `xnm-robotics-pack`, not a measurement: one run each with Claude Sonnet, by the session that wrote the pack, the requests and the outcomes. Nobody who works with robots has judged it.

## Routing
The 6 requests of [requests-robotics.json](../../ask/requests-robotics.json) were decided once, against the skills of version 1.2.1 with the pack, before the entry skill was changed in 1.3.0. All 6 went to an accepted skill. The pack was applied in the 4 that need it, read with the right type file, and left out in the 2 that only sound like it (a shop for spare parts, a support bot). Decisions: [decisions.json](decisions.json).

## One review, with and without the pack
An invented screen for steering an inspection drone: [request](request.txt), [with the pack](with-pack.md), [without it](without-pack.md).

| | With | Without |
|---|---|---|
| Frozen picture after the link is lost, unclear stop buttons, Home on one tap, four drones on one screen | found | found |
| "Emergency stop" on a touchscreen should not be called that | found | not found |
| Stop: sent, confirmed by the drone, no answer | found | not found |
| Commands given without a link must not be sent later | found | not found |
| Whether the battery is enough for the way back | critical | major |
| Which drone it is and who is in control | found | only for the four drones |
| A stick layout that pilots know | found, not from the pack | not found |
| The rule in the US against several drones for one pilot | asks to check it | found |

The general skills already found the largest problems. The pack added what is particular to machines. After the run it received two points that came up here: the US rule and the stick layout. They were not tried again.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
