# Mobile App Audit: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

**Contents:** scope · inputs · checks for the customer, for driver and courier, for delivery · the skill's own checks in this field · states · law by market

## Scope
Rider and taxi booking apps, driver and courier apps, delivery tracking and recipient apps, mobile tools for fleet managers. Dispatch consoles on a large screen: `xnm-web-audit.md` in this pack. Not covered: displays built into a vehicle. The groups BOOK to RATE concern the customer, JOB to WORK the driver or courier, DLV both sides of a delivery: check only those the product has.

## Inputs to ask for
- Which role the screens serve, and what that role may decide; who assigns jobs.
- Fare model (metered, upfront, by offer), what may change a price after booking, cancellation and waiting fees.
- How often a position arrives, when it counts as old, and what is known when the network is gone.
- What the emergency button does: whom it reaches, in which places and hours, and what is sent.
- Status of the drivers (employed, self-employed), cities and licences, rules on driving time.

## Checks: customer
| Code | Check | Level |
|---|---|---|
| MOB-BOOK-01 | The pick-up point is confirmed by the user as a place a vehicle can stop at: name or entrance, side of the road, and a note for the driver. A weak position is shown as an area, not as an exact pin, and large sites offer named points | M |
| MOB-BOOK-02 | Address search, saved places and a typed address do the whole job; moving the map under a pin is never the only way | M |
| MOB-BOOK-03 | Booking for somebody else: the passenger's name and number, what this person gets to see, and who pays and who is called are settled | M |
| MOB-BOOK-04 | A ride booked for later says whether a vehicle is reserved or only searched for at that time, and what happens if none is found | C |
| MOB-FARE-01 | Before confirming: the price or the range, whether it is fixed or an estimate, what it includes (tolls, booking fee, luggage), and what may still change it | C |
| MOB-FARE-02 | A raised price is said in words before confirming, with the new amount. The reason given is true, and waiting or a cheaper choice is offered where there is one. No countdown that does not come from the real validity of the price | C |
| MOB-FARE-03 | Cancellation, waiting and no-show fees are stated before booking, and again with the amount at the moment they would be charged. No fee when the driver or the operator caused the cancellation | C |
| MOB-FARE-04 | A new stop, destination or route on the way shows the new price before it is accepted. The receipt lists the parts and explains a difference from the first price | C |
| MOB-MATCH-01 | While a driver is searched for: that it is still searching, an honest estimate, and a free way out. An estimate that grows is corrected, not reset; when nobody is found the product says so and offers a next step | M |
| MOB-ID-01 | To find the right vehicle: number plate first and largest, then make, model and colour in words, driver's name and photo. A changed driver or vehicle is announced before arrival, not swapped in silence | C |
| MOB-ID-02 | A check before getting in (a code, or the driver says the passenger's name) works with no network and in the dark, and says what to do when it does not match | M |
| MOB-TRACK-01 | The present state and the arrival time are readable without the map. The time is a clock time or minutes, updates calmly, and a delay is told with its new time | M |
| MOB-TRACK-02 | An old position looks old: time of the last signal, no smooth movement that was not measured, never "arriving" from a lost signal | C |
| MOB-TRACK-03 | The arrival is told by sound or vibration as well as by text, with the waiting time that is free | M |
| MOB-SAFE-01 | Help in danger is one step away on every screen of a running trip, also from the lock screen where the system allows it. It says whom it calls before it is pressed, and shows place and number plate to read out | C |
| MOB-SAFE-02 | Without network or outside the service area the emergency route falls back to a normal phone call, and the app does not claim that help is on the way unless somebody confirmed it | C |
| MOB-SAFE-03 | Sharing a trip: who sees it, what they see and when it ends are clear; it ends with the trip and can be stopped at once | M |
| MOB-SAFE-04 | After an unusual stop or detour the app asks calmly whether all is well. No answer has a defined next step | M |
| MOB-SAFE-05 | A person can report a driver, a passenger or a recipient without the other learning who did it, during the trip or later, and hears what follows | C |
| MOB-PRIV-01 | Driver and customer reach each other without seeing private numbers. After the trip neither sees the other's exact address or live position | C |
| MOB-PRIV-02 | Location is asked for while the app is in use; background location is asked for only when a function needs it, with the reason. Typing an address works without the permission | M |
| MOB-ACC-01 | A wheelchair-accessible vehicle, help at the door, an assistance animal or contact by text can be asked for at booking, with an honest answer on availability, at no higher price. The user decides when the driver learns of it, and a refusal can be reported at once | C |
| MOB-PAY-01 | Cash, card and business account: what is owed to whom and when is clear before the ride; a failed payment at the end does not hold the passenger in the vehicle | M |
| MOB-RATE-01 | A rating asks about what the driver can influence, apart from price, traffic and app. A tip comes after the service, with "no tip" as easy as the rest, and it says who gets it | M |
| MOB-END-01 | From a finished trip one reaches: receipt, lost item, wrong fare, safety report. Each says when an answer comes | M |

## Checks: driver and courier
| Code | Check | Level |
|---|---|---|
| MOB-JOB-01 | An offer shows, before it is accepted: pay without tip, distance and time to the pick-up and of the job, direction or area, and special demands (stairs, weight, cash, age check) | C |
| MOB-JOB-02 | There is enough time to judge an offer without looking at the screen for long, and it says what a refusal or silence leads to. Waiting is never answered with a louder or faster alarm | C |
| MOB-DRV-01 | While moving, the app asks only for short looks and single large touches: no typing, no reading of messages, no moving text, no video. The rest waits for a stop or is read aloud | C |
| MOB-DRV-02 | Next stop, address and one main action are readable in the holder at arm's length, in sun and at night, with one hand | M |
| MOB-DRV-03 | Changes on the way (new stop, cancelled, new route) are told by sound and in few words, and never remove the present direction without notice | C |
| MOB-DRV-04 | Steps such as "arrived", "picked up" and "delivered" can be corrected for a short time. They are not completed by position alone where money or a promise hangs on them | M |
| MOB-DRV-05 | With no network the present job stays complete: addresses, notes, codes, contact, proof. What waits to be sent is seen, and nothing is entered twice | C |
| MOB-WORK-01 | Working, on a break and off are unmistakable. Off means no offers and no position sent. "Finish after this job" exists | C |
| MOB-WORK-02 | A driving or rest time limit warns in time to find a stop, says how it was counted, and lets an error be reported. It says "check" where the law leaves room, not "violation" | C |
| MOB-EARN-01 | Earnings by job: what the customer paid where it may be shown, the share, deductions, tips, adjustments with a reason; pending and paid are told apart | C |
| MOB-EARN-02 | A bonus states its conditions, progress and end from the start. It does not push past a break or a time limit | C |
| MOB-WORK-03 | A warning, restriction or suspension gives the reason in words, the event behind it, how long it lasts, what happens to earned money, and a way to a person who can change it | C |
| MOB-WORK-04 | A document that expires is announced early, with upload, review time and the effect on work; a failed identity check has another way and is never demanded while driving | M |

## Checks: delivery
| Code | Check | Level |
|---|---|---|
| MOB-DLV-01 | The arrival is a date and a time window for this address, not a speed ("2 days"). It narrows as the time comes near, and a missed window is told before it ends | M |
| MOB-DLV-02 | The recipient can still change what is possible (place to leave it, neighbour, other day) and sees until when | M |
| MOB-DLV-03 | Address details that couriers need (entrance, floor, code, lift, who receives) are fields of their own, shown at the door and not during the ride. Codes are hidden after delivery | M |
| MOB-DLV-04 | The courier's position is shown to the recipient only when this parcel is one of the next, without the addresses of others | C |
| MOB-DLV-05 | Proof fits the risk: a photo shows parcel and place without faces, a code for valuable goods, an age check without storing the document. Refusal has a way of its own | M |
| MOB-DLV-06 | "Delivered" names time, place and proof, and leads to "I did not get it" | C |
| MOB-DLV-07 | Nobody there, wrong address, refused, damaged, unsafe place: each has one choice for the courier, a result for the recipient, and an owner for the next step | C |
| MOB-DLV-08 | Several parcels or a missing part are counted at handover, and the recipient sees what is still to come | M |

## The checks of the skill in this field
| Code | Check | Level |
|---|---|---|
| ACT-02 | Position and arrival time carry the time of the last signal; old and live are told apart | C |
| ACT-05 | A second tap on "Book" or "Accept" never makes a second trip or job | C |
| ACT-06 | With no network a rider still sees driver, number plate and pick-up point | C |
| PLAT-06 | Sliding to accept, arrive or finish has a button that does the same, with protection against an accidental touch | M |
| NOTIF-01 | Safety, then trip or job, then money, then marketing; an offer to a driver sounds different from a message | M |

## Situations and states
Searching · nobody found · matched · driver on the way · arrived, waiting · no-show · on the trip · changed on the way · interrupted (breakdown, accident) · finished · disputed. For a delivery also: collected · next stops · failed attempt · held · on its way back · returned.

## Law and standards by market (starting points; legal to confirm)
- First questions for every product: is the operator a carrier, a licensed taxi or private hire operator, or an intermediary, and are drivers and couriers employees, self-employed or a class between? Licensing, liability, price rules and what the app must show follow from these answers and differ by country and often by city.
- EU: Platform Work Directive (EU) 2024/2831: limits on the data automated systems may process about people who work through a platform (Article 7), information on how those systems work (Article 9), human oversight (Article 10), explanation and human review of significant decisions such as a suspension (Article 11). Member states had until 2 December 2026 to transpose it and many had not, so check each country. GDPR (location data, automated decisions, monitoring at work); Consumer Rights Directive and Unfair Commercial Practices Directive for prices; European Accessibility Act: for urban, suburban and regional transport it covers only interactive self-service terminals, so check which services of the product fall under it, e-commerce included. A Commission proposal of 13 May 2026 on multimodal digital mobility services was not law when checked.
- UK: Equality Act 2010 as amended in 2022: no refusal and no extra charge for disabled passengers or assistance dogs, duties of assistance for drivers, and duties of private hire operators. National licensing standards for England are under consultation until 8 March 2027. UK GDPR.
- US: rules are mostly state and city. ADA and the DOT rules in 49 CFR Part 37 (service animals, stowable wheelchairs, no higher fare). 49 CFR 392.80 and 392.82 for drivers of commercial motor vehicles (no texting, no hand-held phone). Colorado requires ride and delivery companies to show drivers pay, distance, time and direction before they accept, and ride companies to show both sides after the trip what the customer paid and what the driver got; other states and cities have pay and transparency rules of their own. New York requires a notice beside a price set by an algorithm using personal data, with an exception for location used only to work out a fare from distance and time.
- India: Motor Vehicle Aggregator Guidelines 2025 (limits on dynamic fares, cancellation charges, driver share, complaint handling), put into force by each state; amendments followed on tipping and the choice of a driver of the same gender. DPDP Act.
- Singapore: Platform Workers Act, in force since 1 January 2025.
- Vietnam: Decree 158/2024/ND-CP on road transport, amended since (what a passenger is told before a taxi ride whose fare is calculated by software; minimum breaks); the Law on Road Traffic Order and Safety, Article 64 (no more than four hours of continuous driving, with an exception for force majeure and objective obstacles, in the version in force since 1 July 2026); Law on Personal Data Protection 91/2025/QH15 (location data, monitoring of workers).
- China: the rules on online ride booking services, on algorithms and on workers of platforms; PIPL.
- Everywhere: driving and rest times, phone use while driving, taxi and private hire licensing, food safety, age checks for alcohol and medicine, dangerous goods.
- Formats that shape the design: GTFS and GTFS Realtime for public transport, GBFS for shared vehicles, MDS between operators and cities.

Sources checked December 2026 for the dated items: https://eur-lex.europa.eu/eli/dir/2024/2831 · https://www.lexisnexis.co.uk/legal/news/commission-calls-for-implementation-of-the-platform-work-directive · https://www.legislation.gov.uk/eudr/2019/882/chapter/I/data.html · https://oeil.europarl.europa.eu/oeil/en/document-summary?id=1901774 · https://www.gov.uk/government/consultations/national-standards-for-taxi-and-private-hire-vehicle-licensing · https://leg.colorado.gov/bills/SB24-075 · https://www.governor.ny.gov/news/protecting-new-yorkers-secret-online-price-hikes-governor-hochul-announces-nation-leading · https://www.mom.gov.sg/newsroom/press-releases/2024/1217-commencement-of-platform-workers-act-from-1-jan-2025 · https://hethongphapluat.com/nghi-dinh-158-2024-nd-cp-quy-dinh-ve-hoat-dong-van-tai-duong-bo/dieu-6 · https://daibieunhandan.vn/luat-sua-doi-bo-sung-mot-so-dieu-cua-10-luat-co-lien-quan-den-an-ninh-trat-tu-tiep-tuc-quy-dinh-thoi-gian-lai-xe-lien-tuc-khong-qua-4-gio-10399958.html

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
