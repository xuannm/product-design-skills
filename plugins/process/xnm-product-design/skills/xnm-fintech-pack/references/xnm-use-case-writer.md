# Use Case Writer: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Template fields
```
Primary actor: Account holder | Joint holder | Delegate / carer | Business user (maker, approver) | Support agent | System
Secondary actors: payment scheme, card network, identity provider, fraud engine, credit bureau
States allowed: account status (pending verification, active, restricted, frozen, closed) · verification level · limits   ← state how behaviour differs
Money outcome: no movement | pending | moved | reversed
```

## Writing rules
- Every UC that moves money has flows for: insufficient funds, limit exceeded, step-up failed, suspected fraud hold, timeout with unknown outcome, duplicate submission.
- State who bears the loss and what the user can do in each exception flow.

## Review
| Code | Addition | Level |
|---|---|---|
| UC-01 | Account status and verification level missing from the allowed states | C |
| UC-02 | A money-moving UC with no "outcome unknown" flow | C |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
