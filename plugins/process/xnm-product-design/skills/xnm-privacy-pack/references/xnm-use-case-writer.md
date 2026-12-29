# Use Case Writer: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Template fields
```
Personal data used: <items> · Purpose · Legal basis · Recipients
Consent state: not asked | given | refused | withdrawn   ← state how behaviour differs
Permission state: not asked | granted | denied | limited | revoked in OS settings
Data subject: the actor, or another person whose data the actor handles (a contact, a child, a customer)
```

## Writing rules
- Every UC that needs optional data or a permission has a flow for refusal that still reaches the user's goal where possible.
- Withdrawal of consent, export and deletion are written as use cases of their own.
- When the actor handles another person's data, say how that person is informed or protected.

## Review
| Code | Addition | Level |
|---|---|---|
| UC-01 | Consent or permission state missing from the allowed states | M |
| UC-02 | No refusal flow for an optional data request | C |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
