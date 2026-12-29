# Use Case Writer: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Template fields
```
Legal moment: none | assent to terms | payment obligation | subscription start or renewal | withdrawal or cancellation | publication of user content | interaction with AI
Markets: <list>   ← behaviour may differ by market
Evidence kept: what is recorded to prove what the person saw and did
```

## Writing rules
- Every UC with a legal moment has flows for: the person declines, the person abandons at the committing step, the person changes their mind afterwards within the legal period.
- Cancel, withdraw, refund and complain are written as first-class use cases.
- A UC for minors or for business buyers is written separately where the rules differ.

## Review
| Code | Addition | Level |
|---|---|---|
| UC-02 | A UC with a legal moment and no decline or change-of-mind flow | C |
| UC-05 | A UC with a legal moment and no link to the legal text ID or to the market | M |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
