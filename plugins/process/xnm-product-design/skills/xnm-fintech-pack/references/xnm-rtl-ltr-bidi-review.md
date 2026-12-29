# RTL / LTR / Bidi Review: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Must not mirror
- Account numbers, IBANs, card numbers, reference codes and amounts: digits stay LTR inside an RTL line.
- Charts with a time axis: confirm the direction with the brand; many keep time left to right.

## Checks
| Code | Addition | Level |
|---|---|---|
| BIDI-04 | Currency symbol or code and the minus sign sit on the correct side of the amount for the locale, and do not jump when digits are LTR | C |
| BIDI-05 | One numeral system for all amounts in a product; never mixed within a statement | M |

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
