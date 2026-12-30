# xnm-travel-pack

> Travel and hospitality industry pack: what hotels, holiday rentals, tours, attraction and event tickets, and trips of families and groups add to each general skill. Loaded on top of a general skill when the request says --travel or --hospitality. Not a skill to run alone. Not for rides and delivery (use xnm-mobility-pack), homes to live in (use xnm-property-pack), nor basket and card payment (use xnm-ecommerce-pack).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Travel pack

The general skills of this library are written for any industry. This pack holds what travel and hospitality add to them: travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip), from the search to the refund after the trip. It is not a skill to run on its own. Scope is global: where law differs by market, the files name the regulators and laws of the US, EU, UK, China, India and the Gulf as starting points.

Basket, card payment, discount codes and subscriptions are not repeated here. Where a design holds them, apply `xnm-ecommerce-pack` as well.

## How to use it
1. Run the general skill the task calls for.
2. Open the file in this pack named after that skill (table below); if there is none, open `references/domain-brief.md` and apply it on top of the skill: extra inputs to ask for, extra checks and codes, vocabulary, law. Where the skill and the pack differ, the stricter one applies. Codes: a bare skill code in a pack file (`ACT-01`) is that same check in this field's wording, and replaces the skill's wording and level. A code with this pack's tag (`TRVL-RATE-01`) is the pack's own check and adds to the skill. Report each problem once. When two packs, or a pack and the skill, describe the same problem under different codes, report it once, cite every code, and keep the strictest level.
3. In the report, state that the travel pack was applied.

Legal points are risks for legal and compliance to confirm. Look up every law, date and threshold in the current source for the target market before it goes into a report.

## Files
| General skill | Pack file |
| --- | --- |
| `xnm` | `references/xnm.md` |
| `xnm-cognitive-walkthrough-goms` | `references/xnm-cognitive-walkthrough-goms.md` |
| `xnm-design-benchmark-research` | `references/xnm-design-benchmark-research.md` |
| `xnm-persona-jtbd` | `references/xnm-persona-jtbd.md` |
| `xnm-usability-test-plan` | `references/xnm-usability-test-plan.md` |
| `xnm-ux-metrics-heart` | `references/xnm-ux-metrics-heart.md` |
| `xnm-design-build-parity` | `references/xnm-design-build-parity.md` |
| `xnm-design-critique-session` | `references/xnm-design-critique-session.md` |
| `xnm-design-system-lint` | `references/xnm-design-system-lint.md` |
| `xnm-heuristic-evaluation` | `references/xnm-heuristic-evaluation.md` |
| `xnm-mobile-app-audit` | `references/xnm-mobile-app-audit.md` |
| `xnm-review-orchestrator` | `references/xnm-review-orchestrator.md` |
| `xnm-review-publisher` | `references/xnm-review-publisher.md` |
| `xnm-rtl-ltr-bidi-review` | `references/xnm-rtl-ltr-bidi-review.md` |
| `xnm-translation-check` of the plugin `xnm-globalization` | `references/xnm-translation-check.md` |
| `xnm-ui-pixel-qa` | `references/xnm-ui-pixel-qa.md` |
| `xnm-web-audit` | `references/xnm-web-audit.md` |
| `xnm-abnormal-case-finder` | `references/xnm-abnormal-case-finder.md` |
| `xnm-spec-traceability` | `references/xnm-spec-traceability.md` |
| `xnm-spec-writer` | `references/xnm-spec-writer.md` |
| `xnm-use-case-writer` | `references/xnm-use-case-writer.md` |
| `xnm-accessibility-review` | `references/xnm-accessibility-review.md` |
| `xnm-persuasive-design-review` | `references/xnm-persuasive-design-review.md` |
| any other general skill | `references/domain-brief.md` |
| `xnm-ux-writing`, `xnm-writing-review`, `xnm-figma-english-editor` | `references/xnm-ux-writing.md` |

---

## File: `references/domain-brief.md`

# Domain brief: travel pack

This file is the pack's fallback. A general skill that has no file of its own in this pack (for example an interview guide, a roadmap, an ideation session, an information architecture) reads this brief and applies it. Scope: finding, booking, changing and using a stay, a tour, an attraction or event ticket, a package, or a transport ticket bought for a trip. Rides, local transport and fleet work belong to `xnm-mobility-pack`.

## People and roles
Often several people in one booking: the one who searches, the one who decides, the one who pays, those who travel. Solo and business traveller, couple, family with children, group organiser, older traveller, traveller with a disability, traveller from another country, last-minute guest, person who books for somebody else. On the other side: front desk, reservations, housekeeping, host of a rental, guide, gate staff, support agent.

## Contexts and moments that matter
Weeks of dreaming and comparing on several devices, then a decision under pressure. Later the same person stands tired in a queue, abroad, with a low battery, no data and a different language. A mistake in a date or name is found on the day it can no longer be put right. A trip is one thing for the traveller even where it is five contracts with five suppliers.

## Sensitive data
Passport and identity data, dates when a home stands empty, who shares a room with whom, children's names and ages, health and access needs, religion shown by meal requests, room number, location during the stay.

## Doing research in this field
Use trips that participants really plan or have just made; an invented trip hides budget, companions and compromise. Include the person who does not book but travels. Watch check-in and entry on site. Never collect real passports or complete a booking that cannot be cancelled. Season and school holidays change behaviour: say when the data was gathered.

## Law and regulation (risks to confirm, never findings)
Total price with mandatory fees and local taxes, package travel and who is liable, cancellation and refund, the missing right of withdrawal for dated services, registration of rentals, guest registration, passenger rights, accessible rooms, ranking and reviews. All differ by market.

## Vocabulary
Rate, rate plan, board (room only, breakfast, half board), occupancy, minimum stay, availability, hold, on request, allotment, no-show, deposit, pre-authorisation, city tax, resort fee, voucher, timed entry, organiser, supplier.

## Applying it by type of work
- Research and journey maps: from the first idea to the refund after the trip; mark who acts for whom, and what happens with no connection.
- Strategy and metrics: a booking that is cancelled, complained about or not honoured is no success; watch the stay, not only the sale.
- Process and state models: booking, payment, room or ticket and each guest have a life of their own. Cancellation is a table of rules: rate, time left, who cancels, reason.
- Design and IA: dates, people and place stay with the traveller through the whole path; after booking, the trip becomes the home.
- Persuasion and experiments: messages about demand must be true for these dates and this many people; never test a hidden fee or a hidden condition.

## Together with other packs
Basket, card payment, discount codes, loyalty subscriptions and goods: `xnm-ecommerce-pack`. Passport data, location, children: `xnm-privacy-pack`. Terms and liability: `xnm-legal-pack`.

## What a specialist must still check
Travel and consumer law for each market, revenue management, contracts with suppliers, fire and safety information, access on site.

## In the report
Say that the travel pack was applied through its domain brief and that the pack has no checks specific to the skill that was run.

---

## File: `references/xnm-abnormal-case-finder.md`

# Abnormal Case Finder: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Situation dimensions: travel values
| Dimension | Examples of abnormal values |
|---|---|
| V1 Product state | Last room taken between choice and payment; price changed; supplier has not confirmed; place overbooked, closed or under building work; event moved; attraction shut for weather; tour below its smallest group |
| V2 Power | Phone empty at the door, at the gate or at the border |
| V3 Connectivity | No roaming on arrival; crowded network at the entrance; hotel login page blocks the app; supplier system does not answer |
| V5 User / profile | Booker does not travel; guest without an account; two guests with the same name; child turns the next age during the trip; lead guest cannot come; one of the group withdraws; unaccompanied minor |
| V6 Data | Single name, very long name, name in another script; name differs from passport; 0 nights; 30 nights; party larger than any room; no photo; address without street number; price in millions of a small currency |
| V7 Time | Booking after midnight for "tonight"; arrival after the desk closes; clock change during the stay; date line; free cancellation ends in minutes or by another time zone; 29 February; late departure; passport expires before return |
| V8 Concurrency | Two members of a family book the same trip; change made by phone and in the app at once; ticket opened on two phones; staff and guest change the booking together |
| V10 Language & region | Month and day read the wrong way round; other week start; card currency differs from the price; destination banned or visa refused; local tax rule changed after booking |
| V13 Safety & security | Booking reference guessed or posted in a photo; false message that asks to pay again; room number told to a stranger; key still valid after departure; stolen passport; emergency at the destination |
| V14 Booking and money | Held but not paid; paid but not booked; one part of a package fails; partial cancellation; refund to a closed card; deposit not released; no-show for the first night only; damage claimed after departure; voucher expires; supplier insolvent |

## Pairs that are often forgotten
- Part × whole: one night, one room, one person or one leg is changed, and the rest must stand.
- Who cancels × why: traveller, supplier, organiser or authority; free choice, illness, weather. Each pair may have other money and other words.
- Before × during: the same request the evening before and an hour after arrival.
- App × person on site: what does staff see, and who is right when the two differ?

---

## File: `references/xnm-accessibility-review.md`

# Accessibility review: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Every code here carries this pack's tag (`TRVL-`) and is the pack's own check: it adds to the skill's checks and never replaces one. Legal points are risks to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| TRVL-AX-01 | The date range can be chosen with a keyboard and a screen reader, and by typing; closed days, price and chosen range are announced. | M |
| TRVL-AX-02 | Map results and seat or room plans have a list with the same content and the same actions. | M |
| TRVL-AX-03 | Accessible rooms, seats and entrances can be filtered, are described by facts and measures, and can be booked online like any other. | M |
| TRVL-AX-04 | A need for help or access is stated once, kept for the whole trip, passed to each supplier with consent, and answered. | M |
| TRVL-AX-05 | A hold with a time limit can be prolonged; the time left is not announced every second. | M |
| TRVL-AX-06 | Ticket and key can be used without sight of the code and without a fine movement; there is another way at the door. | M |
| TRVL-AX-07 | A kiosk for check-in or tickets can be reached and used seated, without sight and without hurry, or staff do the same at once. | M |

Levels are a starting point: raise to C where the problem blocks booking, entry or the way to the room for some travellers.

---

## File: `references/xnm-cognitive-walkthrough-goms.md`

# Cognitive Walkthrough & GOMS: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Walk three paths: two adults on fixed dates; a family with children's ages and two rooms; a guest who has booked and stands at the door offline.
- Count the operations for dates and people: they come first in every search and are repeated with each change. Compare a calendar with typed dates.
- Comparing rates loads memory: note every fact that has to be carried from one screen to the next (price, meals, last day to cancel).
- Question 2: is it clear that the price in view is for all nights and all people?
- Question 4: after the last tap, can the traveller tell "confirmed" from "request sent"?
- Walk the cancellation as strictly as the booking, up to the moment the money is back.

---

## File: `references/xnm-design-benchmark-research.md`

# Design Benchmark Research: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Targets
In each market: the leading booking platform, a large hotel group's own channel, a rental platform, a small independent property with a good site, a tour or attraction seller, and one operator known for its app during the stay. Look beyond the field for single moments: airlines for disruption and boarding, theatres for seat choice, calendars for shared planning. Compare like with like: a platform with a million places and one hotel have different problems.

## Sources
Live sites and apps up to payment; help pages on cancellation and refunds; store listings, reviews and release notes; published usability research on travel (Baymard Institute has separate studies of accommodation and of tours); regulators' cases on booking sites; official tourism statistics. Fix the task before capturing: same place, dates, party (for example two adults and a child of seven) and currency, on the same day, since prices and stock move. Stop before paying; what lies after it comes from help pages or from people who have a booking, and is marked so.

## Extra profiling criteria
Entry of dates and people; flexible dates; what the first price contains and how it grows to the last step; difference between rates; cancellation wording and place; room facts and photos; map; ranking and advertising labels; messages of demand; family and group; hold time; confirmation; change and partial cancellation; refund tracking; offline access; online check-in; key or ticket; requests during the stay; what happens on disruption; access information.

For price, keep one row for each step: `Step | Price shown | Includes | Excluded, where said | Currency`. The difference between the first and the last row is a finding in itself.

## Technical constraints
Property management and channel systems and their delay; live or cached availability; rate and content feeds of suppliers; hosted booking engine; hold and allotment rules; payment on site or in advance; local registration interface; door locks and gate scanners; maps; weak networks on site.

## Evidence worth knowing
Reference values from Baymard Institute, to be read in their context before they are quoted: in its accommodation tests 99% of participants on booking, hotel-brand and rental sites went straight to the booking search, while 25% of sites did not make it the main content of the home page; on sites of small hotels 73% looked at the property first. Among tour sites, up to 83% did not always give the detailed information people look for. Its 2026 benchmark rated one of nine accommodation sites and apps "decent" and none better. Being common among leaders is therefore no proof that a pattern works.
Sources: https://baymard.com/blog/travel-accommodations-booking-search · https://baymard.com/blog/travel-site-ux-best-practices · https://baymard.com/blog/travel-accommodations-ux-benchmark-2026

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

## File: `references/xnm-design-build-parity.md`

# Design–Build Parity: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Compare with real extremes: one night and thirty, party of one and of nine, sold out, price in a currency with many digits, no photo, a rate that can no longer be cancelled free of charge.
- PAR-01: a missing state of the booking (held, waiting, refused, partly cancelled) is C.
- PAR-02: a wrong total, tax note, cancellation date or time zone in the build is C, also when the design had it right.
- Set the device to another time zone and language than the place, and check every date and time.
- Check trip, code and address in flight mode after a restart of the app.
- Use the supplier's test system or bookings that can be cancelled; delete guest data afterwards.

---

## File: `references/xnm-design-critique-session.md`

# Design Critique Session: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- State the party, dates and moment (dreaming, comparing, on the way, at the door) before the first comment; a screen good for one is often wrong for another.
- Bring the reasons for cancellations, calls to support and complaints at the desk; start with the step that causes most of them.
- Invite somebody from the front desk, gate or support: they know what the interface leaves open.
- For each message of demand, badge and default ask: is it true for these dates, and would the guest feel tricked at the desk?

---

## File: `references/xnm-design-system-lint.md`

# Design System Lint: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| DS-07 | Date range picker (free, chosen, in range, closed, minimum stay, price by day), people picker, room card, rate row, price summary, booking status, ticket and timeline of the trip exist as components with all states, including sold out, on request and loading | M |
| TRVL-DS-01 | One price component carries amount, currency, unit (stay, night, person) and tax note together; no screen builds a price from loose text | M |
| TRVL-DS-02 | Booking states use one set of names, icons and colours in app, web, mail and staff tools, never colour alone | M |
| TRVL-DS-03 | Code and ticket have a fixed light ground with sufficient quiet zone in dark mode too | M |

---

## File: `references/xnm-heuristic-evaluation.md`

# Heuristic Evaluation: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Set A: check questions for travel
| # | Check question |
|---|---|
| N1 | Is it always clear for which dates, people and place a price holds? Is a booking held, requested or confirmed? |
| N2 | Are rates and rooms described in a guest's words, without internal rate names? Do dates show the weekday? |
| N3 | Can dates and people be changed at any point without losing the rest? Can one person or night be changed? |
| N4 | Do place, app, message and paper on site use the same names for room, ticket, gate and time? |
| N5 | Are wrong month, wrong number of nights, wrong name and double booking caught before payment? |
| N6 | Do dates, people and the reason for a choice stay in view while comparing? |
| N9 | When the supplier refuses or cancels, does the message say what happened to the money and what to do now? |
| N10 | Can a traveller on the way reach help in one step, also without a connection? |

## Set D: travel-specific heuristics
| # | Heuristic |
|---|---|
| D1 | One true price: the first price seen is the price paid for this stay and party |
| D2 | Conditions beside the choice: what it costs to change one's mind is known before choosing |
| D3 | Requested is not booked: every state of the promise is told as it is |
| D4 | Everybody who travels counts: booker, payer, children, companions and those with access needs |
| D5 | It works on arrival: tired, offline, in another language, with an empty phone |
| D6 | Plans change: changing, partly cancelling and getting money back are designed as well as booking |
| D7 | One trip, although many suppliers: the traveller never has to find out alone who is responsible |

## Severity
A problem that can leave somebody without a bed, entry or transport, that makes the trip cost more than shown, or that costs a refund is at least level 3. If it strikes after arrival with no way out, it is level 4.

---

## File: `references/xnm-mobile-app-audit.md`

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

## File: `references/xnm-persona-jtbd.md`

# Persona & JTBD: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Starting personas (provisional; verify with market data)
| Code | Group | Points to watch |
|---|---|---|
| P1 | Family planner | School holidays, beds for each child, total cost, food, cancellation when a child falls ill |
| P2 | Group organiser | Collects wishes and money, changes numbers, carries the risk for others |
| P3 | Couple on a short break | Mood and pictures first, dates flexible, books late |
| P4 | Business traveller | Fixed place and date, invoice, policy, speed, changes on the way |
| P5 | Budget traveller | Compares widely, moves dates for the price, afraid of extra fees |
| P6 | Older traveller | Wants certainty and a person to call; larger text; may book for a companion |
| P7 | Traveller with a disability | Needs facts about access, not a symbol; checks by phone because the site is not trusted |
| P8 | Traveller from another country | Script, currency, documents, payment method, arrival at night |
| P9 | Person who books for somebody else | Is not there when something goes wrong |
| P10 | Front desk or gate staff | Queue, several systems, handles what the app left open |

One person changes group from trip to trip: describe the trip and the party, not a fixed type of person.

## Job story examples
"When I find a place that suits all five of us, I want to hold it until the others have agreed, so that I do not have to pay for everybody or lose it."
"When our flight arrives after midnight, I want to know that somebody will let us in, so that I do not stand outside with two sleeping children."

## Journey map
Stages: dream / agree with companions / search and compare / book / prepare / travel there / arrive / stay / leave / refund, review, next time. Add three rows: who of the party acts, which supplier is responsible, what works without a connection.

---

## File: `references/xnm-persuasive-design-review.md`

# Persuasive design review: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Every code here carries this pack's tag (`TRVL-`) and is the pack's own check: it adds to the skill's checks and never replaces one. Legal points are risks to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| TRVL-PD-01 | Messages of demand ("2 left", "12 people are looking") say what they count, and count these dates, this room and this party. | M |
| TRVL-PD-02 | A crossed-out price is one for the same room, dates, party and conditions, not for the dearest day of the season. | M |
| TRVL-PD-03 | Sold-out places are not put into the list only to press; if shown, they are marked and can be hidden. | M |
| TRVL-PD-04 | Insurance, seat, transfer and donation are not chosen in advance; saying no is one neutral tap. | M |
| TRVL-PD-05 | "Free cancellation" stands with its end, and is not shown when that moment has passed or is about to. | M |
| TRVL-PD-06 | Parents are not made to pay out of fear of being separated from a child; what is assured without payment is said first. | M |
| TRVL-PD-07 | On cancellation the refund comes first; voucher or change is offered beside it, not in its place. | M |
| TRVL-PD-08 | Different prices for different people follow stated rules (age, membership), not a hidden profile. | M |

Levels are a starting point: raise to C where the claim is false, the exit is blocked, or the person is already on the way and has no other choice.

---

## File: `references/xnm-review-orchestrator.md`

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

## File: `references/xnm-review-publisher.md`

# Review Publisher: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Jira labels: `search`, `rates`, `booking`, `change-cancel`, `arrival`, `tickets`, and `consumer-law` for findings on price display, cancellation, package terms or guest data.
- Name in each finding the party, dates and rate with which it was seen; without them nobody can repeat it.
- Stakeholder summary: stranded travellers and lost refunds first, then price and conditions, then booking, then comparison.
- Say who has to act: product, property, supplier or legal. Many faults of a trip cannot be mended in the interface alone.
- Remove names, booking references and codes from pictures before they are published.

---

## File: `references/xnm-rtl-ltr-bidi-review.md`

# RTL / LTR / Bidi Review: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Must not mirror
- Maps, floor plans, seat plans and photographs. The labels around them follow the language.
- Booking references, flight and room numbers, codes, telephone numbers and times: digits stay LTR within an RTL line.

## Checks
| Code | Addition | Level |
|---|---|---|
| BIDI-03 | Calendar, date range (arrival on the right), stepper, timeline of the trip and arrow between departure and destination run in the reading direction | M |
| BIDI-04 | Date ranges, "2 × 3 nights", prices with currency and mixed place names keep their order; an arrow between two places in different scripts still points from start to end | C |
| BIDI-05 | One kind of digits in calendar, price and ticket; a code that staff must read or type stays in the digits staff use | M |
| TRVL-BIDI-01 | Where the market uses another calendar beside the Gregorian one, both dates are shown and the binding one is marked | M |

---

## File: `references/xnm-spec-traceability.md`

# Spec Traceability: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Trace each legal requirement of the target markets (total price, conditions before booking, organiser or host, package information, guest registration, access information) to a screen or message; a required element with no target is C.
- TRACE-06: the state list adds held, waiting for supplier, refused, confirmed, changed, partly cancelled, cancelled by supplier, checked in, used, no-show, refund on its way, refunded.
- Follow each cancellation rule to every place where it is shown: rate, summary, confirmation, trip, cancel screen, mail. Different wording in two places is a finding.
- Mails, wallet passes, printed tickets and the view of staff belong in the matrix beside the screens.

---

## File: `references/xnm-spec-writer.md`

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

## File: `references/xnm-translation-check.md`

# Translation Check: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| L10N-05 | Dates write the month as a word and carry the weekday; 12 or 24 hours, first day of the week, currency, area, distance and temperature follow the locale; times stay local to the place and say so | C |
| TRVL-L10N-01 | Board, bed and room types keep the exact meaning in each language (twin and double, half board, sea view and sea side); a table of terms exists | M |
| TRVL-L10N-02 | Terms with legal weight (non-refundable, free cancellation, deposit, package, organiser, no-show) use the wording of the market's law and are never shortened | C |
| TRVL-L10N-03 | The address is shown in the local script beside the reader's own, so that a driver can read it | M |
| TRVL-L10N-04 | Texts from properties and hosts, and reviews, are marked when translated by machine, with the original one tap away | m |
| TRVL-L10N-05 | Forms of address, plural and gender work for one guest, a pair and a group | M |

---

## File: `references/xnm-ui-pixel-qa.md`

# UI Pixel QA: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| PX-08 | Long names of places and rooms, large prices with currency, date ranges with weekday and two-line rate conditions are not clipped in card, summary, ticket and widget | M |
| PX-11 | Photos of rooms and places are not stretched, nor cut so that the bed, the view or a limit cannot be seen | M |
| PX-15 | Calendar with the longest weekday and month names, six week rows and a price in each day, at the narrowest width | M |
| TRVL-PX-01 | A range across two months, a stay of one night, and first and last day in a row are drawn right in the calendar | M |
| TRVL-PX-02 | The code on a ticket is large, on a light ground, with its quiet zone free of text and fold | M |

---

## File: `references/xnm-usability-test-plan.md`

# Usability Test Plan: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Use the participant's own next trip, or a scenario with real limits: dates, budget, party with ages, one wish that cannot be met.
- Use dates in the future that have stock on the test day; check them that morning. Prefer a test system. On a live site stop before payment.
- Never use real passports or cards; give a made-up traveller whose name does not fit simple forms.
- Test some sessions in pairs: trips are planned together, and the talk shows the criteria.
- Test arrival tasks standing, with luggage, in flight mode, at 10% battery or in bright light where the study allows.
- Tasks to cover: find a stay for a family on fixed dates; say what the whole trip costs and what it costs to cancel on a given day; choose between two rates; correct a name; remove one person; cancel and find the refund; show the ticket offline; understand a message that the supplier cancelled.
- Measures: the participant states total price, dates and last free cancellation correctly before paying; wrong dates or people noticed or not; time to show the code; confidence that the booking is confirmed.
- Recruit families, group organisers, older travellers, people with access needs, and speakers of the destination's and of another language.

---

## File: `references/xnm-use-case-writer.md`

# Use Case Writer: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Template fields
```
Primary actor: Traveller | Booker (does not travel) | Group organiser | Guest at the place | Host | Front desk | Gate staff | Support agent | System
Secondary actors: property or supplier system, organiser, payment provider, door lock or scanner, registration authority
States allowed: booking (held, waiting, confirmed, refused, changed, partly cancelled, cancelled) · payment (none, hold, paid, refund on its way, refunded) · guest (expected, checked in, departed, no-show)   ← state how behaviour differs
```

## Writing rules
- Booking and payment have states of their own; a step names both.
- Every booking UC has flows for: sold out meanwhile, price changed, supplier does not answer, hold ended, payment outcome unknown, party too large.
- Change, partial cancellation, cancellation by the supplier, late arrival and no-show are use cases of their own, not exceptions.
- Say for whom the actor acts: for himself or herself, for a family, for a group.
- Arrival UCs have a flow without a phone and one without a connection.

---

## File: `references/xnm-ux-metrics-heart.md`

# UX Metrics (HEART): travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## HEART signals
| Dimension | Suggested signals |
|---|---|
| Happiness | Satisfaction after booking and again after the trip; "as described" score; complaints per 1,000 bookings |
| Engagement | Trips saved or shared with companions; return to the same search; not the number of searches, which may mean that nothing fits |
| Adoption | First booking; use of online check-in, phone key or wallet pass among those entitled |
| Retention | Next trip booked with the same product, measured over a year or more: most people travel seldom |
| Task success | Search with a suitable result, booking completed by step, correct dates and names, change or cancellation completed without contact, entry at the first scan |

## Measures the industry requires
- Difference between first price shown and price paid, as a share of bookings above zero.
- Supplier refusals and overbookings after "Book", and time until the traveller knew.
- Cancellations by reason and by time after booking: many in the first hour point to wrong dates or a late discovery of conditions.
- Corrections of name or date; share that cost the traveller money.
- Time from cancellation to refund, against the promise.
- Contacts per 100 trips in the last 48 hours before arrival and on the day.
- Every key measure apart for families, groups, guests with access needs and guests from abroad.
Compare with the same weeks of the year before, not with last month: season and holidays move everything. Do not treat bookings alone as success: pair them with cancellations, refusals and complaints at the place.

---

## File: `references/xnm-ux-writing.md`

# UX Writer: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the references of every `xnm-ux-writing` skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
Mobile, web, plus confirmation, change, arrival and refund messages, wallet pass and ticket, kiosk, signs and cards on site where they repeat the interface. Praise of the destination is out of scope unless asked.

## Checks against real conditions
- States of a booking: held is not booked, requested is not confirmed, confirmed is not paid, cancelled is not refunded, checked in online is not having the key.
- A price says for what: whole stay, night or person; how many people; what is left out and where it is paid.
- "Free cancellation" carries its last moment with date, time and time zone. "Non-refundable" is written out, not hinted at.
- Dates have weekday and month as a word. "Tonight", "tomorrow" and "midnight" are avoided or fixed by a date.
- "Nearby", "sea view", "family room" and "accessible" are claims: say distance, side, beds, measures.
- A wish is not a promise: "We have passed on your wish. The hotel decides on arrival."

## Risk level 1 strings
Besides the general kinds: total price and charges on site, cancellation and refund, deposit, names as in the document, entry conditions and documents, organiser and liability, arrival when nobody is at the desk, emergency contact, anything on children travelling.

## Copy guide additions
- The last button says what happens: "Book and pay 420 EUR", "Send request, pay nothing yet".
- Confirmation in this order: confirmed or not, what and when, what to do next, how to change it.
- Bad news from a supplier: what happened, the money, the choices, until when. No blame, no "unfortunately" three times.
- Cancelling: "Cancel for Lan only" and "Cancel for all 4"; the way back reads "Keep booking", never a second "Cancel".
- Messages on the way hold one step, fit a lock screen and leave out the room number.
- Words that work in a second language: short sentences, no idioms, no jokes in anything a guest must act on.
- Say "guest", "traveller" or "visitor" as the product does, and one word only.

## Vocabulary
| Term | Plain wording |
|---|---|
| Rate plan | What is included and when you can cancel |
| Half board / full board | Breakfast and dinner / breakfast, lunch and dinner |
| Pre-authorisation | We hold 100 EUR on your card and release it after you leave |
| No-show | You did not arrive and did not tell us |
| Resort fee, city tax | A charge everybody pays; say the amount and where |
| On request | The hotel has to agree first |
| Allotment, inventory | Not for guests |
| Organiser | The company responsible for the whole trip |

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

## File: `references/xnm-web-audit.md`

# Web Audit: travel pack

Additions for travel and hospitality products (hotels and holiday rentals, tours and attractions, event and venue tickets, packages, transport tickets bought for a trip). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Booking sites, sites of a hotel or small property, rental and tour platforms, attraction and event ticket sales, destination sites, "my booking" areas. Pages where staff work: read the skill's page on work applications too.

## Inputs to ask for
Markets and currencies; who the contract is with; own booking engine or a hosted one on another address; live or delayed availability; mandatory charges on site; languages; what guests find in search engines.

## Checks
The app pack's groups SRCH, ROOM, REV, RATE, POL, TRU, BKG, GRP, CHG, DISR, TRIP, ARR, STAY and TKT apply to web with the same codes. Where one covers the ground of the skill's own COM or BOOK checks (TRVL-RATE-01 with COM-01, TRVL-POL-01 with COM-04), report the problem once under the skill's code and cite the pack's code beside it. Basket and payment: `xnm-ecommerce-pack`. Web adds:

| Code | Check | Level |
|---|---|---|
| WHP-02 | The search for place, dates and people is on the home page in full view, not pushed down by a large picture nor covered by the cookie notice; a single small property may lead with the place itself but still offers dates and people, not only "Book now" | M |
| COM-05 | Places and rates can be compared side by side for the same dates and people, with the same total | m |
| BOOK-01 | Places have a map and a list with the same results; distance is measured to a point the visitor chooses | M |
| BOOK-02 | Tours and timed entry: free times by date, duration, meeting point on a map, language, smallest and largest group, limits of age or fitness; times are local to the place | M |
| PERF-03 | Prices and availability that arrive late do not move rooms, dates or buttons under the finger | M |
| TRVL-NAV-01 | Dates, people and filters stand in the address or are restored, so that back, reload, a second tab and a shared link show the same offer | M |
| TRVL-NAV-02 | Moving to a hosted booking engine keeps dates, people, language, currency and the look, and the way back works | M |
| TRVL-TKT-03 | Tours and tickets show a price in the list for the chosen date; ticket types say who qualifies and what proof is needed | M |
| TRVL-INFO-01 | A property page answers without a call: exact place, arrival and departure times, parking, transport, breakfast, children, pets, access, contact | M |
| TRVL-INFO-02 | Accessible rooms are described with facts (door width, step-free way, shower, bed height) and can be booked online in the same way as others | C |
| TRVL-INFO-03 | Name of the operator, and on rentals the registration number where the market asks for it, stand on the listing | M |
| TRVL-MYB-01 | A guest without an account reaches the booking with a reference and one more fact, and can change, cancel and print it; reference and surname alone do not open passport or payment data | C |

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

## File: `references/xnm.md`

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
