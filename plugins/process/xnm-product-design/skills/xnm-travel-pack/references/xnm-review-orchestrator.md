# Review Orchestrator: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
Mobile app · mobile web · desktop web · mail and messages (confirmation, change, arrival) · wallet pass and printed ticket · kiosk or lobby screen · tools of the front desk, host or gate.

## Chains
- Before handover: the confirmation, the change and the cancellation mail belong to the scope of a booking flow. If they are missing, propose adding them; do not add them without the user's agreement.
- If only the way to "Book" is shown, name change, cancellation and arrival as not reviewed.
- A staff tool goes to `xnm-web-audit` with its page on work applications, together with `xnm-saas-pack`.

## Topics triggered by what the inventory finds
| Seen in the design | Add |
|---|---|
| Search, dates, people, map, list | groups SRCH, REV · `xnm-search-ux-review` |
| Room, rate, price | groups ROOM, RATE, POL, TRU · `xnm-writing-review` |
| Traveller details, booking, holding | groups BKG, GRP · `xnm-form-design` · `xnm-abnormal-case-finder` |
| Basket, card, discount code | `xnm-ecommerce-pack`, groups CART and CHK |
| Change, cancel, refund, disruption | groups CHG, DISR · `xnm-business-rules-decision-model` |
| Check-in, passport, key | group ARR · `xnm-privacy-pack` |
| Tickets, timed entry, tours | group TKT |
| Children or teenagers use it themselves | `xnm-young-users-review` |

## Merge order
What can leave a traveller without bed, entry or money first; then unexpected cost and unclear conditions; then blocks in booking; then finding and comparing.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
