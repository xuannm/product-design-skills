# Spec Writer: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Sections to add for every screen that moves money
- Money states: initiated, pending, completed, failed, returned, reversed; who can see each and for how long.
- Limits and cut-off times; behaviour at the limit.
- Authentication: when step-up is required and what happens when it fails.
- Idempotency: what the user sees when a request is sent twice or the connection drops after sending.
- Fees and exchange rate: where each is shown, how long a quoted rate holds, what happens when it expires.
- Disclosures and consents: the exact text ID, the version, and the evidence stored that the user saw and accepted it.
- Audit: what is logged for a dispute.

## Rules
- Amounts: currency, precision, rounding rule and the display format per locale are written in the spec, never left to the developer.
- A requirement that touches a disclosure, a fee or authentication is marked for compliance review.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
