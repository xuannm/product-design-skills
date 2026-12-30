# Review Orchestrator: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
Rider app · driver or courier app · recipient's tracking page · booking on the web · dispatch console · fleet management · messages (SMS, push, email). Displays built into a vehicle are not covered.

## Chains
- Every chain starts with the role, and with who may assign, cancel and change a price.
- One trip on several surfaces: first compare the states across them (`xnm-abnormal-case-finder`, `xnm-state-machine-model`), then audit each surface.
- A driver app: groups JOB, DRV and WORK first. A pretty screen that needs reading on the road has failed.

## Topics triggered by what the inventory finds
| Seen in the design | Add |
|---|---|
| Map, position, arrival time | groups TRACK, MAP · `xnm-accessibility-review` |
| Price, surge, fees, tips | group FARE · `xnm-persuasive-design-review` |
| Emergency button, trip sharing, report | group SAFE · `xnm-writing-review` |
| Offer, earnings, rating, suspension | groups JOB, EARN, WORK · the legal pack |
| Live or past positions of workers | group MON · the privacy pack |
| Proof of delivery, photo, door code | group DLV · the privacy pack |
| List of jobs or alarms | groups DSP, ASG · `xnm-data-visualization-design` |

## Merge order
Safety of people, then distraction on the road, then price and promise, then access and privacy, then fairness to workers, then task blockers.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
