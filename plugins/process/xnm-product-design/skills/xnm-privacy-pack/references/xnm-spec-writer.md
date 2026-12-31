# Spec Writer: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Sections to add for every screen that collects, shows or shares personal data
- Data table: item, purpose, legal basis, required or optional, source, retention, recipients, countries.
- Consent and choices: the exact text ID and version shown, what is stored as evidence (who, when, which version, which choice), and how withdrawal works.
- Permissions: when each is requested, the explanation shown first, behaviour when refused or later revoked.
- Defaults: the initial state of every sharing and visibility setting, with the reason.
- Rights: how access, correction, export, deletion and objection are reached from this feature.
- Third parties: SDKs and embedded services involved, and what loads before a choice.
- Regional variants: which markets see which version of the flow; for each variant the row in `law-and-standards.md`, the date from which it holds, and who confirmed it. The form is in part 5 of `design-by-market.md`.

## Rules
- A requirement that adds a data item or a recipient is marked for privacy review, and may need an impact assessment.
- "Collect for future use" is not a purpose: every item has one now.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
