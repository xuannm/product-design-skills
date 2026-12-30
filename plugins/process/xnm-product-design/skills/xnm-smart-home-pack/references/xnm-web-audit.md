# Web Audit: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Product and support pages, compatibility finders, shops for devices, web views of the home, consoles for installers and for landlords with many homes.

## Checks
The app file's groups STA, CTL, SAFE, AUT, HH, CAM, SET, LIFE and ENE apply to a web view of the home with the same codes. The web adds:

| Code | Check | Level |
|---|---|---|
| SMH-BUY-01 | Before purchase: what else is needed (hub, neutral wire, subscription, phone version), what works without the maker's service, and what a subscription adds or takes away later | C |
| SMH-BUY-02 | "Works with" says what works: on and off only, or all functions; and with which version | M |
| SMH-BUY-03 | Period of security updates, data that arises, and the capabilities camera, microphone and location stand on the product page, not only in a document | C |
| SMH-SUP-01 | Help is found by what is seen ("blinks red three times") and by the model as it is printed on the device, without signing in | M |
| SMH-SUP-02 | Pages for devices no longer sold or supported stay, with date and options | M |
| SMH-PRO-01 | An installer's access to a customer's home is given by the customer, for a time, seen and ended by the customer | C |
| SMH-PRO-02 | A landlord's or manager's console shows what running the building needs (fault, leak, frost), not presence, habits or pictures from inside a home | C |
| SMH-PRO-03 | An action on many homes shows how many and which, is tried on a few first, and leaves out what residents have set by hand unless there is danger | C |

## Law
The section "Law and standards" of `references/domain-brief.md`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
