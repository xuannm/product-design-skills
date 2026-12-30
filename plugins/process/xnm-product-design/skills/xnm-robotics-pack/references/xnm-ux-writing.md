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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
