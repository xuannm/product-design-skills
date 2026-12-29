# Mobile App Audit: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Retail and marketplace shopping apps, grocery and quick commerce, subscriptions and memberships, second-hand and peer-to-peer selling, loyalty apps.

## Inputs to ask for
- Business model: own stock, marketplace, or both; who is the seller of record for each listing.
- Markets, currencies, taxes shown inclusive or exclusive, delivery methods, payment methods per market.
- Return and refund policy; guest checkout allowed or not; subscription products.

## Checks
| Code | Check | Level |
|---|---|---|
| ECOM-DSC-01 | Search tolerates typos and synonyms, shows the query, and a no-results page offers a way forward | M |
| ECOM-DSC-02 | Filters and sort: applied filters are visible and removable; counts update; sponsored results are labelled | M |
| ECOM-PDP-01 | Product page: price with tax treatment, availability, delivery estimate to the user's location, return terms, seller identity, before add-to-cart | C |
| ECOM-PDP-02 | Variants (size, colour) show which are out of stock and never switch the price silently | M |
| ECOM-PDP-03 | A discount shows the reference price it is measured against, and the reference is genuine | C |
| ECOM-PDP-04 | Required choices (size, colour, quantity, personalisation) are clear before "add to cart", and a missing choice is pointed to, not answered with a generic error; a size guide gives measurements in the market's units | M |
| ECOM-PDP-05 | A product that is out of stock stays findable, says so before the product page is opened where possible, and offers a restock alert or an alternative | m |
| ECOM-CART-01 | The cart is kept across sessions and devices when signed in; changes in price or stock since adding are announced | M |
| ECOM-CART-02 | Nothing is added to the cart that the user did not choose (insurance, donations, memberships) | C |
| ECOM-CHK-01 | Guest checkout exists or the reason for requiring an account is given; account creation can wait until after the order | M |
| ECOM-CHK-02 | The full total with delivery, taxes, duties and fees is shown before payment details are asked for | C |
| ECOM-CHK-03 | Address entry: autocomplete, validation by country format, saved addresses, a clear error for an undeliverable address | M |
| ECOM-CHK-04 | The payment methods that matter in the market are offered, wallets first on mobile; card errors say what to fix | M |
| ECOM-CHK-05 | The order button states the obligation to pay and the amount; the order summary is reviewable beside it | C |
| ECOM-CHK-06 | A failed or interrupted payment says whether an order was created and whether money was taken | C |
| ECOM-CHK-07 | For a cross-border order, who pays import duties and taxes, and roughly how much, is stated before payment; delivery options show a date range for the address, the cost and the order cut-off time | C |
| ECOM-CHK-08 | A discount code says why it does not apply (expired, minimum spend, excluded items), shows what it took off and from which lines, and partial payment by gift card or store credit shows the remaining amount and method | m |
| ECOM-CHK-09 | Age-restricted, prescription or regulated goods state the check that will be made (at order or at delivery) before the user commits | M |
| ECOM-ORD-01 | Order confirmation in app and by message: items, total, delivery estimate, how to change or cancel | M |
| ECOM-ORD-02 | Tracking shows real states with times; a delay is announced with a new estimate and options | M |
| ECOM-ORD-03 | Until dispatch the order shows what can still be changed or cancelled and until when; an order split into several parcels shows each with its own status; a missed delivery states what happens next | M |
| ECOM-ORD-04 | Pick-up in store or at a locker states where, opening hours, how long the order is held and what to bring, with a code that works offline | M |
| ECOM-RET-01 | Return, cancel and refund start from the order, state cost, deadline and refund method, and show refund progress | C |
| ECOM-RET-02 | Where a statutory withdrawal right applies, an online withdrawal function is easy to find for the whole period | C (EU) |
| ECOM-SUB-01 | A subscription states price, billing period, renewal date and how to cancel before purchase; cancelling is as easy as subscribing | C |
| ECOM-REV-01 | Reviews say whether they come from verified buyers; ratings show count and distribution; incentivised reviews are labelled | M |
| ECOM-MKT-01 | On a marketplace each listing shows who sells and who ships, and whether the seller is a business or a private person | C |
| ECOM-TRU-01 | No false urgency or scarcity: timers, "only 2 left" and "5 people are viewing" reflect real data | C |
| ECOM-NOTIF-01 | Order and delivery messages are separate from marketing and cannot be turned off together | M |

## Dark patterns to flag
Drip pricing, confirm-shaming, pre-selected add-ons, forced account creation, disguised ads, hard-to-find cancel, nagging permission prompts, basket sneaking.

## Law and standards by market (starting points; legal to confirm)
- EU: Consumer Rights Directive, including the online withdrawal function for distance contracts concluded online (Article 11a, added by Directive (EU) 2023/2673, applying since 19 June 2026); Omnibus Directive (price reductions must refer to the lowest price of the previous 30 days; disclosure of how reviews are verified and how results are ranked); Unfair Commercial Practices Directive; Digital Services Act (trader traceability on marketplaces, ban on dark patterns for platforms); General Product Safety Regulation; Price Indication Directive; GDPR and ePrivacy; European Accessibility Act (e-commerce services in scope since 28 June 2025); PSD2 strong customer authentication at checkout.
- UK: Consumer Contracts Regulations; Digital Markets, Competition and Consumers Act (fake reviews, drip pricing, subscription rules).
- US: FTC Act section 5; ROSCA for online subscriptions and automatic renewal. The FTC's 2024 "click-to-cancel" rule was vacated by a federal appeals court in July 2025 and the FTC reopened rulemaking in 2026, so check the current status; state automatic-renewal laws (California among them) apply meanwhile. Also the INFORM Consumers Act for marketplaces, state privacy laws, CAN-SPAM, ADA for accessibility.
- India: Consumer Protection (E-Commerce) Rules 2020; Guidelines for Prevention and Regulation of Dark Patterns 2023; Legal Metrology (Packaged Commodities) Rules for MRP and origin; DPDP Act.
- China: E-Commerce Law; Law on the Protection of Consumer Rights and Interests (seven-day return for online purchases); PIPL.
- Gulf: each state's e-commerce and consumer protection law (for example the Saudi E-Commerce Law, UAE Federal Decree-Law on consumer protection).
- Payments: PCI DSS; 3-D Secure flows.

Sources checked December 2026 for the two dated items: https://chambers.com/articles/three-months-into-the-eu-withdrawal-button-regime-operational-impacts-for-online-traders · https://www.gibsondunn.com/wp-content/uploads/2026/02/ftc-restarts-negative-option-rulemaking-after-eighth-circuit-vacatur-enforcement-under-rosca-continues.pdf
---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
