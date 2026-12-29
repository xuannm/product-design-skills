# Spec Writer: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Sections to add
- Price logic: which price is shown (regular, sale, member, unit), tax inclusive or exclusive per market, rounding, currency.
- Stock and availability states: in stock, low stock (with the real threshold), back-order, pre-order, out of stock, discontinued.
- Promotions: eligibility, stacking, what is shown when a code fails.
- Cart rules: merge on sign-in, expiry, price or stock change since adding.
- Checkout: fields per country, validation, payment methods per market, 3-D Secure outcomes, order creation versus payment capture.
- Post-order: status model, cancel and change windows, return and refund flow, messages sent at each status.
- Legal texts and button labels per market, with their IDs.

## Rules
- Any countdown, stock message or "popular" badge has its data source written in the spec; none is static.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
