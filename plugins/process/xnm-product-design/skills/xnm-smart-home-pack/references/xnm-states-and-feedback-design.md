# States and Feedback Design: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## States every device needs
| State | What the person must be able to tell |
|---|---|
| On, off, value | Setting and actual value; since when |
| Command on its way | Which command; what holds until it is confirmed |
| Not confirmed | The last sure state with its time, and how to check on site |
| Not reachable | Which link is broken; whether the device goes on by itself |
| Run by a rule | Which rule, and until when a change by hand holds |
| Used by somebody else | That it was changed, by whom where that is fitting |
| Needs care | Battery, filter, cleaning, sensor at the end of its life, with days left |
| Danger | Where, what first, whom to call |
| Update, end of support | What works meanwhile, what will stop |

## Checks
| Code | Check | Level |
|---|---|---|
| STF-04 | The control answers at once; the confirmed state follows. An optimistic switch jumps back visibly and says why when the device does not follow | C |
| STF-11 | "No movement", "sensor not reachable" and "sensor off" are three different states | C |
| STF-13 | "Try again" for door, garage, oven or water first reads the state: a second command can open what was just closed | C |
| SMH-STF-01 | The state can be read in the room too: light, sound or position on the device, for people without the app | M |
| SMH-STF-02 | The overview of the home starts with what is not as it should be (window open, door not confirmed, sensor silent), not with a wall of tiles | M |
| SMH-STF-03 | Several systems control one device: the interface shows the last confirmed state, whoever caused it | M |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
