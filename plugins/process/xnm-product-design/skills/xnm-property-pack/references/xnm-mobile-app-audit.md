# Mobile App Audit: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Apps and portals for buying, selling and renting homes; agents' and landlords' tools; resident apps for charges, repairs, visitors, deliveries, shared facilities and notices. Not covered: hotels and holiday stays (`xnm-travel-pack`), construction planning, the loan itself (`xnm-fintech-pack`), and the control of devices inside a home (`xnm-smart-home-pack`). A resident app that opens a door or runs the heating takes both packs.

## Inputs to ask for
- Which side pays for the product (seller, landlord, building manager, resident), and where that conflicts with the person on the screen.
- Markets; who may publish a listing; how a listing is checked and how fast it is taken down.
- All costs of a home: once, monthly, on leaving; which are optional.
- Who reacts to a repair, a blocked entrance or an alarm at night, and within which time.
- What entry logs and cameras record, for how long, and who can see it.

## Checks
| Code | Check | Level |
|---|---|---|
| PROP-LST-01 | A listing shows its state (available, under offer, let, sold), the date of the last check, and who published it; a home that is gone leaves the results or is clearly marked | C |
| PROP-LST-02 | Price with everything that must be paid: rent or price, compulsory monthly charges, deposit, agent's and one-time fees, taxes where they fall on the user; optional costs apart | C |
| PROP-LST-03 | Size states what is measured (net, gross, with balcony) and in the market's unit; comparisons use one measure | M |
| PROP-LST-04 | Facts that end the interest of many people stand on the first screen of the listing or in the filters: floor and lift, step-free access, term, pets, furnished, start date, length of lease | M |
| PROP-LST-05 | Known burdens (defects, flood risk, building work, disputes, restrictions) are shown where the market asks for them and are not only in a document to download | C |
| PROP-LST-06 | Photos are of this home; computer pictures, virtual furniture and pictures of a similar flat are labelled on the picture itself; a floor plan with dimensions is there or its absence is stated | M |
| PROP-LST-07 | The exact address and the times when nobody is home are not public unless the seller or landlord chose that; an approximate position on the map says that it is approximate | M |
| PROP-LST-08 | Paid placement is labelled in the list and on the map | M |
| PROP-FND-01 | Map and list show the same set, moving the map says whether the results follow, and the way back from a listing keeps place, filters and zoom | M |
| PROP-FND-02 | Saved homes keep what the person knew: price at the time of saving, changes since, notes, visited or not; homes can be compared and shared with the people who decide too | M |
| PROP-FND-03 | No filter, ranking, alert or text sorts homes or people by origin, religion, family, disability or a stand-in for it ("good neighbours", composition of a district) | C |
| PROP-VIEW-01 | Booking a viewing states place, person, length, what to bring and how to cancel; requested and confirmed look different | M |
| PROP-VIEW-02 | No deposit, fee or identity document is asked for before the home can be seen or the lister is verified; the product warns of payment outside it at the moment when it is likely | C |
| PROP-APP-01 | An application says before it starts which documents and conditions apply, how many people are considered, what happens to the papers of those refused, and by when there is an answer | M |
| PROP-APP-02 | A refusal by a score or a rule can be questioned, and a person looks at it | C |
| PROP-CTR-01 | Before signing or reserving: what is binding, what is paid, what is returned under which condition, until when one can withdraw, and a copy to take away and show to somebody | C |
| PROP-BILL-01 | A charge can be traced: period, reading or share, rate, comparison with the period before, whom to ask; estimated and measured differ | M |
| PROP-BILL-02 | Paid, in processing and overdue are different states; a late fee is announced before it arises; somebody who cannot pay finds a way to talk to a person | C |
| PROP-BILL-03 | A deposit shows where it is held, what is deducted with evidence, and how to object | C |
| PROP-REP-01 | A report starts from what is seen ("water on the ceiling"), takes photo and place, and tells an emergency apart in the first step, with a number that works without the app | C |
| PROP-REP-02 | A repair shows real states (received, assigned, date, done, reopened) with a name and time; "done" is confirmed by the resident or can be contradicted | M |
| PROP-REP-03 | Entry into the home needs an agreed time, says who comes and how they identify themselves; entry without consent is only for a named emergency and is told afterwards | C |
| PROP-ACC-01 | Leaving a building never needs the app, a network or a charged phone; entering has a second way (card, code, person) | C |
| PROP-ACC-02 | A visitor pass states for whom, which doors, from when to when, how often; it can be withdrawn at once, and it needs no app and no account from the guest | M |
| PROP-ACC-03 | A visitor is announced to the resident who is visited; nobody at the entrance can see who lives where or whether somebody is home | C |
| PROP-ACC-04 | Move-out, separation and the end of a contract end all passes, shared accounts and access to old logs on the day, and somebody checks it | C |
| PROP-COM-01 | Building messages keep apart: danger now, things that need action by a date, news, adverts; the first two cannot be buried by the last two | M |
| PROP-COM-02 | In shared rooms, votes and groups a resident's flat number, arrears, vote or complaint is not visible to neighbours unless the law or the resident wants it | C |
| ACCT-02 | Household, co-owner, tenant, relative and manager have rights of their own; a tenant's private data is not visible to the owner by default | C |

## Law
The section "Law and regulation" of `references/domain-brief.md`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
