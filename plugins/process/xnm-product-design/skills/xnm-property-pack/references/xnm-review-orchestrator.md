# Review Orchestrator: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
Listing portal, app for seekers, agent and landlord tools, resident app, screen at gate, intercom and lift, paper notice, message and email, telephone at night.

## Chains
- Ask first: finding a home, living in it, or managing it? A review of all three at once finds little in each.
- Before an audit of a portal: five listings through PROP-LST-01 to 08. If the content is not true, the interface is not the first problem.
- For a resident app: `xnm-abnormal-case-finder` with this pack, then the audit.

## Topics triggered by what the inventory finds
| Seen in the design | Add |
|---|---|
| Listings, map, filters | groups LST, FND · `xnm-search-ux-review` |
| Application, scoring, documents | groups APP, FMD · `xnm-form-design` · `xnm-privacy-pack` · `xnm-legal-pack` |
| Reservation, deposit, payment | groups CTR, BILL · `xnm-persuasive-design-review` · `xnm-fintech-pack` |
| Doors, visitors, cameras | group ACC · `xnm-privacy-pack` |
| Heating, light or alarm in the home | `xnm-smart-home-pack` |
| Repairs, notices | groups REP, COM · `xnm-notification-design` |

## Merge order
Danger and access, then unequal treatment, then money and truth of the listing, then privacy, then task blockers.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
