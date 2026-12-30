# Use Case Writer: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Template fields
```
Primary actor: Rider | Booker for another person | Driver | Courier | Sender | Recipient | Dispatcher | Fleet manager | Support | System
Other side: what this role sees, hears or has to do at the same time
States allowed: trip or delivery state · moving or stopped · on duty, on a break or off · position live, old or lost · network or none   ← state how behaviour differs
Who decides: person | rule | another platform
Money: price, fee or pay that changes through this use case, or none
```

## Writing rules
- A use case that changes a trip names the effect on every other role.
- Driver and courier use cases say whether each step may be done while moving.
- Exception flows cover: no signal, old position, nobody there, cancelled at the same moment, wrong place, danger, driving time reached.

## Review
| Code | Addition | Level |
|---|---|---|
| UC-01 | Behaviour while moving, or with an old position, is missing | C |
| UC-02 | No flow for nobody there, cancelled by the other side, or danger | C |
| MOB-UC-01 | The effect on the other side is missing | M |
| MOB-UC-02 | The use case assumes a decision (assignment, price) that belongs to another platform or role | M |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
