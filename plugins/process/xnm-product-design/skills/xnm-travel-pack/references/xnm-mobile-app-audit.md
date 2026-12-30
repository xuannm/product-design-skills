# Mobile App Audit: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Hotel and rental booking apps, apps of a hotel or resort for its guests, attraction and event ticket apps, tour and activity booking, trip planners, and the parts of transport apps where a ticket for a trip is bought and used. Not covered: rides, local transport and fleet operation (`xnm-mobility-pack`), homes to live in (`xnm-property-pack`). Basket, card payment, discount codes and subscriptions: read `xnm-ecommerce-pack` as well (groups CART, CHK, SUB) and do not repeat its findings here.

## Inputs to ask for
- What is sold (stay, tour, timed entry, event, transport, package) and who the traveller's contract is with.
- Whether availability is live or confirmed later by the supplier, and how long a price or room is held.
- Mandatory charges paid on site, local taxes, deposits; cancellation rules by rate.
- Ages that count as child, infant and senior; largest party in one booking; rules for changing names.
- What has to work without a connection; how identity is checked on arrival; markets and languages.

## Checks: finding and choosing
| Code | Check | Level |
|---|---|---|
| TRVL-SRCH-01 | Place, dates and people are entered at the start, stay visible with the results, can be changed there, and are kept from list to detail and back | M |
| TRVL-SRCH-02 | The calendar shows the weekday, the number of nights, closed dates, minimum stay and, where prices move, the price by date; check-out cannot come before check-in | M |
| TRVL-SRCH-03 | People: adults and children are counted apart, ages are asked only where they change price, bed or permission, and the reason is given; more people than one room holds leads to a split, not to an empty result | M |
| TRVL-SRCH-04 | No result for these dates offers the nearest dates or places that do have one, and says which wish was dropped | M |
| TRVL-SRCH-05 | Results name what orders them; paid placement and influence of commission are marked on the item | C |
| TRVL-SRCH-06 | List and map show the same results with the same prices; the position is exact or marked as approximate, with travel time to what matters to the traveller | M |
| TRVL-ROOM-01 | Each room or unit states beds by number and size, the people it holds, area, bathroom, view, smoking, step-free access, and has photos of this room type, not of the property only | M |
| TRVL-ROOM-02 | Rates for one room are compared by what differs (meals, cancellation, time of payment), not by internal rate names | M |
| TRVL-ROOM-03 | What is closed, under building work, seasonal or paid extra during these dates is said before booking | M |
| TRVL-REV-01 | Reviews say whether the reviewer stayed or took part, when and with whom; the average is not shown without the number | M |

## Checks: price and conditions
| Code | Check | Level |
|---|---|---|
| TRVL-RATE-01 | From the first list on, the price is the total for the whole stay and party with all mandatory fees; a price per night or per person stands beside it and says so | C |
| TRVL-RATE-02 | Charges that cannot be avoided but are paid on site (local tax, resort or cleaning fee) are in the total or, where the market allows, named with amount, currency and place of payment beside it | C |
| TRVL-RATE-03 | A deposit or a hold on the card states amount, when it is taken and when it is released, apart from the price | M |
| TRVL-RATE-04 | The currency that will be charged is named; a converted amount is marked as an estimate | M |
| TRVL-RATE-05 | A price that changed since the search is announced with old and new amount and needs a new yes | C |
| TRVL-POL-01 | Cancellation is written as a date and time with the time zone of the place and an amount: "Free until 14 May, 18:00 (local time), then 120 EUR", beside the rate and again before payment | C |
| TRVL-POL-02 | "Non-refundable" is as visible as the lower price; where no legal right of withdrawal exists, this is said before booking and not left to the terms | C |
| TRVL-POL-03 | House rules that can end a stay or bar entry (age, identity document, pets, visitors, dress, height, health) come before payment | C |
| TRVL-TRU-01 | "Only 2 left", "booked 5 times today" and crossed-out prices are true for these dates, this room and this party, and say what they refer to | C |

## Checks: booking for one, a family or a group
| Code | Check | Level |
|---|---|---|
| ACT-01 | A booking has all its states: held → waiting for the supplier → confirmed / refused / no answer in time. "Request sent" is never shown as "Booked", and each state says whether money was taken | C |
| TRVL-BKG-01 | Before payment one summary shows place, dates with weekday, nights, rooms, people, what is included, total and conditions, each with a way to change it | C |
| TRVL-BKG-02 | Names are asked as in the travel document where this matters, with an example; the form takes one name only, long names and other scripts, and says until when a mistake can be corrected | C |
| TRVL-BKG-03 | Somebody can book for others: contact, payer and traveller are separate people | M |
| TRVL-BKG-04 | A hold with a time limit is real, shows the time left, can be prolonged where possible, and keeps what was typed when it ends | M |
| TRVL-BKG-05 | A wish (quiet room, cot, late arrival) is told apart from a promise, and its answer comes back to the traveller | M |
| TRVL-BKG-06 | Several suppliers in one trip: who provides each part, which parts are booked and which failed, and whether they are bound to each other | C |
| TRVL-GRP-01 | A family sees before booking whether it will be together: beds for each child, connecting rooms, seats side by side; what cannot be guaranteed is said | M |
| TRVL-GRP-02 | A group can share options, vote or comment and split the cost without everybody having an account; it stays clear who owes what and until when | m |
| TRVL-GRP-03 | One person of a party can be added, renamed or removed without cancelling the others; the effect on price, room and group discount is shown first | C |

## Checks: change, cancel, disruption
| Code | Check | Level |
|---|---|---|
| TRVL-CHG-01 | Change and cancel start from the booking and are no harder to find than booking was | C |
| TRVL-CHG-02 | Before the last tap: what is given up, the fee and how it is worked out, the refund, to which method and by when; for a change also the difference in price and that the old booking stands until the new one is certain | C |
| TRVL-CHG-03 | A refund has states with dates and names who holds the money; a voucher is an offer beside the refund with value, expiry and limits, never the preselected way | C |
| TRVL-DISR-01 | When the supplier cancels, moves or overbooks: what happened, what is offered, what the traveller may choose, until when, and a person to reach | C |
| TRVL-DISR-02 | One changed part of a trip shows which other parts it now clashes with | M |

## Checks: before and during the trip
| Code | Check | Level |
|---|---|---|
| TRVL-TRIP-01 | The upcoming trip opens first and shows the next step only: address in the local script as well, how to get there, times in local time, contact, code | M |
| TRVL-TRIP-02 | Booking, address, entry code and emergency contact work with no connection and can be saved or printed | C |
| TRVL-TRIP-03 | Documents, visas, health rules and age limits are named early with their official source and a date; the app does not promise entry | M |
| TRVL-ARR-01 | Online check-in asks only for what the place must record, says why and for how long it is kept, and never needs a copy of the document where a check on site is enough | C |
| TRVL-ARR-02 | After online check-in it is clear what is still to do on arrival; earliest check-in, late arrival and storage of luggage are said | M |
| TRVL-ARR-03 | A phone key or entry code has another way in when the phone is empty, lost or offline, for each guest of the room | C |
| TRVL-ARR-04 | The room number is never shown on a lock screen or in a message together with the name of the place | C |
| TRVL-STAY-01 | Requests during the stay show price before ordering, expected time, state, and how to reach a person; charges to the room are visible as they arise | M |
| TRVL-TKT-01 | A ticket opens in one tap, bright and large, one for each person, with entry time, gate and what to bring; several tickets can be shared out | M |
| TRVL-TKT-02 | A code already used, for another day or too early is explained to the visitor, not only refused at the gate | M |
| TRVL-NOTIF-01 | Messages about gate, time, cancellation and check-in are separate from offers and respect the local night of the traveller | M |
| PLAT-08 | Wallet pass, widget and lock screen show the present state of the trip after a change, or say when they were updated | M |

## Dark patterns to flag
Fees that appear at the end, false demand for the dates, insurance or a seat already ticked, a free-cancellation badge whose limit has passed, a voucher offered as the only refund, a cancel button that leads to a phone number, seats that split a family unless paid for.

## Law and standards by market (starting points; legal to confirm)
- First question for every product: who is the traveller's contract with (the property, a host, an organiser, an agent), and does the combination on sale count as a package? The answer decides who refunds, who helps and what must be shown before booking.
- EU: Package Travel Directive (EU) 2015/2302, amended by Directive (EU) 2026/1024, in force since 28 May 2026 with national laws to follow, reported to apply from 2029 (refund within 14 days kept; vouchers only with the traveller's agreement; the class of linked travel arrangements dropped). Consumer Rights Directive, Article 16(l): no right of withdrawal for accommodation, car rental, catering and leisure services booked for a specific date or period, so the property's own cancellation terms carry the weight. Regulation (EU) 2024/1028 on short-term rentals, applying since 20 May 2026 (registration numbers on listings). Air Services Regulation (EC) No 1008/2008 (final price of a flight shown from the start). Regulation (EC) No 261/2004 on air passengers; an amendment was adopted in July 2026 and is reported to apply from the second half of 2027. Omnibus Directive (ranking, reviews, price reductions); GDPR; European Accessibility Act.
- UK: Digital Markets, Competition and Consumers Act with the CMA's price transparency guidance (CMA209), which counts unavoidable charges payable on arrival or departure as mandatory; the CMA's principles for accommodation booking sites (ranking, availability messages, like-for-like discounts, compulsory charges); Package Travel and Linked Travel Arrangements Regulations 2018.
- US: FTC Rule on Unfair or Deceptive Fees, in effect since 12 May 2025 for short-term lodging and live-event tickets (total price with mandatory fees, shown more prominently than other prices); ADA reservation rule, 28 CFR 36.302(e) (accessible rooms described, bookable in the same way, held); DOT rules on airline refunds (14 CFR Part 260) and full-fare advertising, both to be checked for their current status, since the DOT rule on ancillary fees was vacated in February 2026.
- China: Interim Provisions on the Administration of Online Tourism Business Services, since 1 October 2020 (no unfair terms set from a traveller's records and preferences; no removal of reviews without permission); PIPL.
- India: Guidelines for Prevention and Regulation of Dark Patterns 2023; DPDP Act; registration of foreign guests.
- Gulf: each state's rules on tourism, holiday homes, guest identity and consumer protection.
- Guest registration: many countries oblige the accommodation to record or report who stays (for example Spain, and Viet Nam under its Law on Residence 2020). What must be collected is not the same as a copy of the document: the Spanish data protection authority holds that asking for copies of identity cards or passports breaks data minimisation.
- Payment, cards, subscriptions and goods sold beside the trip: the law list of `xnm-ecommerce-pack`.

Sources checked December 2026 for the dated items: https://eur-lex.europa.eu/eli/dir/2026/1024/oj · https://www.innovatesolution.com/insights/eu-package-travel-directive-2026-changes · https://transition-pathways.europa.eu/tourism/news/get-ready-changes-eu-short-term-rentals · https://aviationregwatch.com/eu-air-passenger-rights-regulation-reform-2026-ec-261-2004/ · https://www.gov.uk/government/publications/price-transparency-cma209 · https://www.ftc.gov/business-guidance/resources/rule-unfair-or-deceptive-fees-frequently-asked-questions · https://www.law.cornell.edu/cfr/text/28/36.302 · https://dwuconsulting.com/dwu-ai/dot-consumer-protection-rulemaking · https://english.www.gov.cn/statecouncil/ministries/202009/01/content_WS5f4deb32c6d0f7257693b63e.html · https://privacymatters.dlapiper.com/2025/06/spain-aepd-guidance-important-update-on-royal-decree-933-2021/

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
