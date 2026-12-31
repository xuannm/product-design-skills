# Spec Writer: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Sections to add for every flow that binds or charges the user
- Legal texts: the ID, version, language and owner of each text shown; where it appears; what counts as acceptance; what is stored as evidence (who, when, which version, which act).
- Pre-contract information: the items the market requires before commitment, and the screen each appears on.
- Price: components, taxes, fees, currency, trial and renewal logic, what is shown at each step.
- Exit: cancel, withdraw, refund and complaint paths, with their time limits and confirmations.
- Labels: where advertising, sponsored, AI and generated-content labels appear, with fixed wording.
- Market variants: which markets see which flow, text and button wording; for each variant the row in `law-and-standards.md`, the date from which it holds, and who confirmed it. The form is in part 5 of `design-by-market.md`.
- Accessibility: the conformance target the law sets, as acceptance criteria.

## Rules
- Legal wording is referenced by ID, never retyped into the spec.
- A requirement that changes a legal text, a price display or a committing step is marked for legal review, with the market.
- The spec records open legal questions and who answers them; it does not record the team's own reading of the law as a requirement.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
