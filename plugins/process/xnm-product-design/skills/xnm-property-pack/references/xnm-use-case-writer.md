# Use Case Writer: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Template fields
```
Primary actor: Seeker | Buyer | Tenant | Owner | Landlord | Agent | Building manager | Contractor | Guest | System
On behalf of: household member, absent owner, person under guardianship   <- and how the right to act is shown
Home: listing | reserved | let or sold | occupied | notice given | empty
Money: amount, who holds it, when it is returned
Access: which doors, whom, from when to when, who can withdraw it
```

## Writing rules
- A use case with money or a contract names the point from which it binds, and how to get out before and after it.
- A use case with a door has a flow for no phone, no network and no power.
- Exception flows cover: home gone, person not verified, two people decide differently, nobody reacts in time, relationship ended.

## Review
| Code | Addition | Level |
|---|---|---|
| UC-02 | A repair, access or payment use case without a flow for "nobody reacts" and a named person who then has to | C |
| PROP-UC-01 | It is not stated for which home, in which role, and on whose behalf the actor acts | C |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
