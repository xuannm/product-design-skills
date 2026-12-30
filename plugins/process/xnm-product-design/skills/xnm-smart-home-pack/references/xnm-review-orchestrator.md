# Review Orchestrator: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
The device with its lights, sounds and buttons, wall switch, app, widget and watch, panel, voice, message, packaging and quick guide, support page, installer's console.

## Chains
- Start with the list of devices and their worst effect; it decides the depth.
- For everything that acts from afar: `xnm-states-and-feedback-design` and `xnm-abnormal-case-finder` with this pack before the look of the screens.
- Life in the home cannot be judged from screens: name what only a visit or a test over weeks can show.

## Topics triggered by what the inventory finds
| Seen in the design | Add |
|---|---|
| Tiles, switches, scenes | groups STA, CTL · `xnm-microinteraction-design` |
| Rules, learning, assistant | group AUT · `xnm-ai-experience-review` · `xnm-business-rules-decision-model` for conflicts |
| Lock, garage, oven, water, alarm | group SAFE · `xnm-notification-design` |
| Members, guests, sharing | group HH · `xnm-privacy-pack` |
| Camera, microphone, location | groups CAM, HH · `xnm-privacy-pack` · `xnm-legal-pack` |
| Pairing | group SET · `xnm-onboarding-design` |
| Energy, tariffs | group ENE · `xnm-data-visualization-design` |
| Building, landlord, shared doors | `xnm-property-pack` |

## Merge order
Danger to people, then access and being watched, then false state, then no control by hand, then task blockers.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
