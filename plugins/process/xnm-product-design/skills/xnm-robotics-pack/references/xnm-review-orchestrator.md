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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
