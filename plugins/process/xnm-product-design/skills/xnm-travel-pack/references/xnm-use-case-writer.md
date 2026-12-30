# Use Case Writer: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Template fields
```
Primary actor: Traveller | Booker (does not travel) | Group organiser | Guest at the place | Host | Front desk | Gate staff | Support agent | System
Secondary actors: property or supplier system, organiser, payment provider, door lock or scanner, registration authority
States allowed: booking (held, waiting, confirmed, refused, changed, partly cancelled, cancelled) · payment (none, hold, paid, refund on its way, refunded) · guest (expected, checked in, departed, no-show)   ← state how behaviour differs
```

## Writing rules
- Booking and payment have states of their own; a step names both.
- Every booking UC has flows for: sold out meanwhile, price changed, supplier does not answer, hold ended, payment outcome unknown, party too large.
- Change, partial cancellation, cancellation by the supplier, late arrival and no-show are use cases of their own, not exceptions.
- Say for whom the actor acts: for himself or herself, for a family, for a group.
- Arrival UCs have a flow without a phone and one without a connection.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
