# Onboarding Design: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## What is special
The first person sets up a thing; everybody after joins a home that already works. Two onboardings are needed, and a third for the person who takes over the home.

## Checks
| Code | Check | Level |
|---|---|---|
| ONBD-01 | First value is that the device does its job in the room (light goes on, room gets warm), not that an account exists | M |
| ONBD-02 | Account, subscription, cloud and linked services come after the first working use, where the device can work without them | M |
| ONBD-05 | Bluetooth, local network, location, camera and microphone are each asked for at the step that needs them, with the reason; a refusal leads to a named second way | M |
| ONBD-08 | A person who joins gets access without the password of the first, sees what they can do and what is recorded, and can operate the main things without the app | C |
| SMH-ONB-01 | Pairing has a second way beside code, radio or camera: number to type, button, help by a person; codes are readable after mounting, or the app asks to keep a photo | M |
| SMH-ONB-02 | A failure names the likely cause in the home (wrong network, too far, already belongs to another account) and the next step, not a number alone | M |
| SMH-ONB-03 | A device gets a room and a name as people say it, and the product warns of names that sound alike for voice | m |
| SMH-ONB-04 | The proposed automations are few, off by default where they can disturb or endanger, and say what they will do in this home | M |
| SMH-ONB-05 | A device that belonged to somebody else can be taken over only after release; the way to do that is explained to both sides | C |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
