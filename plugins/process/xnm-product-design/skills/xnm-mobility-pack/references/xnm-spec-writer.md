# Spec Writer: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Sections to add
- Life cycle of the trip or delivery: states, who or what causes each change, what every role sees, and what a cancellation costs at each point.
- Position: how often, how exact, when it counts as old, how old and lost look, what is computed from it, who sees it and until when.
- Arrival time: source, rounding, how often it may change, when a delay is told.
- Price: parts, rule for a raise and its limit, validity of the offered price, what may change it, rounding, receipt.
- Assignment: who or what decides, by which criteria, time to answer, what a refusal leads to, how a person can step in.
- Driver use: for each function whether it works while moving, only at a stop, or by voice, and how the app knows.
- Safety: for each function the trigger, whom it reaches, the data sent, the hours, the fallback with no network, and the procedure of the people behind it.
- Work without network: what is kept, what may be done, the order in which it is sent, who wins in a conflict.
- Working time: how it is counted, when it warns, who may correct it, the rule of each market and its source.

## Rules
- Every threshold (late, idle, old position, detour) has a value, a reason and an owner. A guess is marked as provisional.
- A decision that costs somebody work or money names the person who can review it.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
