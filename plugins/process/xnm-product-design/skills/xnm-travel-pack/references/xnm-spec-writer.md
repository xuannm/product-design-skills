# Spec Writer: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Sections to add
- Party and ages: limits, what counts as child or infant, how the party is spread over rooms or seats.
- Dates and time: time zone of every time, start and end of a "night", minimum and longest stay, closed days, what "today" means after midnight.
- Price: what the total holds, charges paid on site, rounding, currency shown and charged, how long a price is good.
- Availability: live or cached, age of the data, hold time, what happens when it ends.
- Conditions by rate as a decision table: time left × who cancels × reason → fee, refund, method, term.
- Life of a booking: states, who may trigger each step, message sent, effect on payment, on room or ticket and on other parts of the trip.
- Party changes: add, rename, remove; last moment for each; effect on price.
- Arrival: data asked and the duty behind it, how long it is kept, other way in without a phone.
- Without a connection: what is stored, for how long, how its age is shown.
- Disruption: trigger, choices, deadline, what applies when nobody answers.
- What staff see and may override.

## Rules
- Every date in an example has a weekday and a time zone. "Free cancellation" never stands without its end.
- A message of demand or scarcity names its data source and the dates and party it is counted for.
- Basket, card payment and discount codes: sections of `xnm-ecommerce-pack`, not written twice.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
