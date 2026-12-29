# Use Case Writer: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Template fields
```
Primary actor: Guest shopper | Signed-in customer | Subscriber | Marketplace seller | Support agent | System
Secondary actors: payment provider, carrier, warehouse, tax service, fraud screening
States allowed: guest or signed in · cart state · order status (placed, paid, packed, shipped, delivered, returned, refunded)   ← state how behaviour differs
```

## Writing rules
- Every purchase UC has flows for: item out of stock during checkout, price changed, payment declined, payment outcome unknown, address undeliverable, promotion invalid.
- Post-order UCs (cancel, change, return, refund) are written as first-class use cases, not as exceptions.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
