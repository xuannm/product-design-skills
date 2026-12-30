# Use Case Writer: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Template fields
```
Primary actor: Owner | Member | Guest | Child | Installer | Landlord or manager | Rule or system
Also affected: who is in the room, at the door, in the picture
Trigger: hand on site | app | voice | rule | another system
Place of the actor: in the room | at home | away
Path: local | through the maker's service      <- behaviour when it is missing
Confirmed by: sensor | report of the device | nothing
```

## Writing rules
- A use case with a physical effect has two results: the command and the confirmed effect. Write what holds in between.
- Exception flows cover: not reachable, not confirmed, acted on by somebody else, person nearby in danger, access withdrawn while it runs.
- An automation is a use case with the rule as actor; it names who is told and how it is stopped.

## Review
| Code | Addition | Level |
|---|---|---|
| UC-02 | Control from afar without a flow for "not confirmed" | C |
| SMH-UC-01 | People affected who are not the actor are not named | M |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
