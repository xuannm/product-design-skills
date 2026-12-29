# Review Orchestrator: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
Mobile app · mobile web · desktop web · email and messages for order updates.

## Chains
- Before handover: if the product has a mobile web channel with a checkout and it is not in the requested scope, propose adding it, with the share of traffic or orders it carries where the user has that figure. Do not add it without the user's agreement, and do not assume it carries the most traffic.
- Finishing the UI: `xnm-web-audit` PERF group is mandatory for listing and product pages.

## Topics triggered by what the inventory finds
| Seen in the design | Add |
|---|---|
| Search, listing, filters | groups DSC, NAV |
| Product page | groups PDP, REV, TRU · `xnm-writing-review` |
| Cart and checkout | groups CART, CHK · `xnm-cognitive-walkthrough-goms` · `xnm-abnormal-case-finder` |
| Orders, returns, subscriptions | groups ORD, RET, SUB |
| A marketplace | group MKT |

## Merge order
Unexpected cost and consumer-law risk first, then checkout blockers, then discovery.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
