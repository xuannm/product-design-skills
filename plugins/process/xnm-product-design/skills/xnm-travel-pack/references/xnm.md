# Entry skill: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Which surface is meant
| The request shows | Surface | What it changes |
|---|---|---|
| Search, rooms, dates, prices, booking | Traveller, before the trip | Comparison, total price, conditions |
| My trip, check-in, room key, ticket code, requests to the hotel | Traveller, during the trip | One hand, no connection, tired, other language |
| Arrivals list, room status, scanning at the gate, rates and availability, listings of a host | Staff or host | People work in it: speed, errors, handing over between shifts. `xnm-web-audit` with its page on work applications, and `xnm-saas-pack` for tenants and roles |
| A self-service kiosk or a screen in the lobby or room | Shared public device | Privacy, time-out, reach, language choice first |

If the surface is open and changes the answer, ask for it together with the kind of product (stay, tour, attraction, event, transport, package).

## Everyday tasks
- Check whether people see the full price and the cancellation terms before they pay: `xnm-conversion-review` or `xnm-web-audit`.
- Find what a booking flow forgot (sold out, changed price, one traveller drops out): `xnm-abnormal-case-finder`.
- Design changing or cancelling part of a booking: `xnm-interaction-flow-design`, with the rules in `xnm-business-rules-decision-model`.

## Border
A pure shop, its basket and its card payment belong to `xnm-ecommerce-pack`. Rides, local transport and fleet work belong to `xnm-mobility-pack`, a home rented to live in to `xnm-property-pack`. A robot that serves guests: `xnm-robotics-pack` for the machine. Door locks and room controls of the guest: `xnm-smart-home-pack` as well. Medical travel also takes `xnm-health-pack`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
