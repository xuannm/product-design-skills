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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
