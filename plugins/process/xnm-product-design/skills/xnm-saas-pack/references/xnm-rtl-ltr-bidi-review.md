# RTL / LTR / Bidi Review: SaaS / B2B pack

Additions for business software (SaaS web applications, admin consoles, dashboards, workflow and collaboration tools, developer-facing products). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Must not mirror
- Code, API keys, IDs, file paths, formulas, email addresses and URLs: always LTR.
- Charts: confirm axis direction with the brand; many keep time left to right.

## Checks
| Code | Addition | Level |
|---|---|---|
| BIDI-03 | Tables mirror column order, sort arrows and row actions; a pinned column pins to the reading-start side | M |
| BIDI-04 | User-generated content in another direction than the interface is isolated so punctuation and numbers do not jump | M |
| BIDI-08 | Keyboard navigation in grids follows the visual direction | M |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
