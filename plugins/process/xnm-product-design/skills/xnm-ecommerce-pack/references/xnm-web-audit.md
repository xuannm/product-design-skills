# Web Audit: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Storefronts, marketplaces, product listing and product detail pages, cart and checkout, account and order pages, landing pages for campaigns.

## Inputs to ask for
Markets and currencies; tax display rule per market; seller model; return policy; the platform (hosted checkout or own).

## Checks
The app pack's groups DSC, PDP, CART, CHK, ORD, RET, SUB, REV, MKT and TRU apply to web with the same codes. Where one of these covers the same ground as the skill's own COM or BOOK checks (ECOM-CHK-02 with COM-01, ECOM-CART-02 with COM-02, ECOM-CHK-06 with COM-04), report the problem once under the skill's code and cite the pack's code beside it. Web adds:

| Code | Check | Level |
|---|---|---|
| COM-01 | Unit price is shown where the market requires it, and price including tax for consumers | C |
| ECOM-NAV-01 | Category structure, breadcrumbs and a persistent cart with item count on every page | M |
| ECOM-NAV-02 | Listing pages keep filter, sort and scroll position when the user returns from a product | M |
| ECOM-SEO-01 | The design leaves room for structured product data, unique titles and indexable category pages; faceted filters do not create duplicate pages | m |
| PERF-01 | The product image is the LCP element: sized, prioritised, with a placeholder of fixed ratio | M |
| PERF-03 | Late-loading price, stock badges, banners and recommendation rows do not shift the layout | M |
| A11Y-04 | Image galleries, zoom and carousels work with keyboard and without dragging | M |
| A11Y-06 | Checkout fields have autocomplete attributes, correct input types and inline errors | M |
| ECOM-COOK-01 | The consent banner offers refusal as easily as acceptance and does not cover the buy button | M |
| ECOM-INTL-01 | Country, language and currency are chosen separately and remembered; duties and delivery limits for the destination are shown before checkout | M |
| ECOM-LEG-01 | Trader identity, contact details, terms, returns and privacy are reachable from every page | M |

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
