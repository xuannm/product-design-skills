# Writing it down for developers

For one small thing a sentence is enough: "On **Send** the button says Sending; after the answer the message stands in the list; without an answer in the time engineering names, it stays with *Not sent, try again*." Use the table for a screen. Use the record below when several people build it, when money, deletion or other devices are involved, or when a specification is asked for.

```json
{"title": "Cancel a booking", "goal": "The room is free and the money comes back", "done_when": "the cancellation is confirmed by the booking service",
 "screens": ["Booking", "Bookings"], "requirements": ["REQ-7"],
 "interactions": [{
  "id": "INT-1", "screen": "Booking", "from": "confirmed", "trigger": "presses Cancel booking", "if": "more than 24 hours before",
  "rule": "free of charge until 24 hours before", "rule_status": "given", "rule_source": "terms, section 4",
  "shows": "a summary: date, 80 euros back", "where": "request", "effect": "irreversible", "prevents": "the summary, then one press",
  "twice": "the button is off until the answer; the service knows the request by its number (open: engineering)",
  "wait": {"takes": "not known, open", "shows": "Cancelling", "leave": "yes, a mail follows"},
  "outcomes": {
   "done": {"shows": "Cancelled. 80 euros are on their way", "tells": "completed", "known": "completed", "to": "Bookings", "completes": true},
   "refused": {"shows": "Too late for a free cancellation", "next": ["cancel for 40 euros", "keep it"]},
   "failed": {"shows": "Nothing was changed", "next": ["try again"]},
   "unknown": {"shows": "We do not know yet whether it went through", "next": ["look at the booking"]}},
  "requires": ["REQ-7"], "accept": ["Given a booking in 3 days, when it is cancelled, then the room can be booked by others"],
  "tests": ["TC-12"], "status": "known"}],
 "interruptions": [{"event": "no connection", "keeps": "the booking as it was", "on_return": "the state from the service, not the last picture"}]}
```

| Field | Values |
|---|---|
| `where` | `local`, `request` (an answer is waited for), `background`, `external` (another company or a person) |
| `effect` | `none`, `reversible`, `money`, `deletion`, `message`, `irreversible` |
| `outcomes` | `done`, `refused`, `failed`, `partial`, `unknown`, `cancelled`; only those that can occur |
| `tells`, `known` | `nothing`, `sent`, `accepted`, `working`, `completed`, `verified`: what the text says, and what the system has confirmed |
| `input`, `keeps` | true when something was entered; what of it is kept, where, how long |
| `opens`, `focus` | what comes on top; where the focus goes when it closes |
| `undo`, `undo_source`, `asks_first` | how it is taken back, who confirmed that this is possible; true when a question comes before |
| `rule_status`, `status` | `given` or `assumed`; `known`, `assumed`, `open` with the question in `open` |
| `surfaces` | `task, from, to, owner, seen, when, conflict, fallback, evidence` for several devices or people |
| `allow` | `{"IXC-13": "reason"}` for what is right here although the check names it |

Take IDs that exist. IDs you make begin with `P-` until the team has taken them over. Behaviour of a service that nobody has confirmed is `assumed`.

`python scripts/interaction_check.py check interaction.json` names contradictions and gaps, `table` prints it for people, `--strict` also counts missing criteria. A final state, a loop back or a control that is off is no fault. States with many ways: `xnm-state-machine-model` and its `flow_check.py`. The way on: `xnm-spec-writer`, `xnm-spec-traceability`, `xnm-abnormal-case-finder`, and as something to try: `xnm-figma-to-prototype`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
