# Start: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Which surface is meant
| Words in the request | Surface | What differs |
|---|---|---|
| book, ride, passenger, where is my driver | Rider app or web | Trust, finding each other, price, safety |
| driver, courier, accept a job, earnings, route | Worker app | Short looks, one hand, weak network, pay and fairness |
| parcel, order on its way, recipient, sender | Tracking and handover | Often a web page from a message, no account |
| dispatch, assign, jobs, control room | Dispatch console | Many jobs, exceptions, two people on one job |
| fleet, my drivers, vehicles, monitoring | Fleet management | People and vehicles, not the assignment of jobs, unless the user says so |

"Fleet monitoring" can mean the last two: ask who uses it and what that person may decide, before a map is drawn. A screen built into the vehicle is not covered here: say so.

## Which skill owns which request
- A trip or delivery and its states: `xnm-state-machine-model`. What was forgotten: `xnm-abnormal-case-finder`.
- The way of a rider, a driver and a dispatcher through the same trip: `xnm-journey-map-service-blueprint`.
- Rules of price, cancellation or assignment: `xnm-business-rules-decision-model`.
- Finished screens: `xnm-mobile-app-audit` for the rider and driver apps, `xnm-web-audit` for tracking pages and consoles.
- A shop whose parcel is the last step: the e-commerce pack leads, this pack covers tracking and handover.
- A robot or drone brings the goods: order, tracking and handover stay here; the machine, its state and the people it passes belong to `xnm-robotics-pack`.
- A flight, a stay or a package: `xnm-travel-pack`. The ride to and from it stays here.

## Everyday tasks
1. Find what goes wrong between booking and pick-up.
2. Check whether a driver can use a screen safely.
3. Decide what a dispatcher must see first.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
