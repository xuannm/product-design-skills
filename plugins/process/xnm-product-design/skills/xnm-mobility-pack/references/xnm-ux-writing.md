# UX Writer: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the references of every `xnm-ux-writing` skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
Rider and driver apps, tracking pages, push and text messages, spoken messages to drivers, dispatch consoles. Marketing copy is out of scope unless asked.

## Checks against real conditions
- States of a trip: requested is not matched, matched is not on the way, "arriving" needs a fresh position, arrived is not met.
- States of a delivery: handed to the carrier is not on its way to you, attempted is not delivered, delivered names the place.
- Time: "about 6 minutes" for an estimate, a clock time for a promise. "Soon" and "shortly" say nothing.
- Price: "estimate", "fixed" and "from" are kept apart. A raise is named as a raise, with the amount.
- "Reserved" is used only when a vehicle is really held.
- Cause: say "the driver cancelled" only when it is known and useful, and never blame a person for a fault of the system.
- Working time: "Time for a break: 3 h 45 min of driving counted" and not "You broke the law".

## Risk level 1 strings
Besides the general kinds: emergency and safety texts, prices and fees, cancellation, everything a driver hears or reads on the road, reasons for refusal, restriction and suspension, consent to location, age and identity checks at the door.

## Copy guide additions
- To find each other, name what can be seen: "White van, plate ending 482, at the north exit". Plate in the form in which it stands on the vehicle.
- The emergency button says what it does: "Call emergency services", not "SOS help". Before that and after it no long texts.
- To a moving driver: the action first, then the place, at most one idea in a message, understandable by ear alone.
- When something goes wrong: what happened, what happens now without the person, what they can do, what it costs. "No driver found. You have not been charged. Try again or book for later."
- Lock screen: no full address, no contents of a parcel, no code beside the address.
- To workers: a reason and a way to a person. "Your account is on hold because your licence expired on 3 May. Upload the new one; checking takes up to one day. Your earnings will be paid as usual."
- Tracking messages: sender, what changed, one action. No request for payment data in a message.
- All examples here are invented.

## Vocabulary
| Term | Plain wording |
|---|---|
| Surge, dynamic pricing | Higher price now, because many people want a ride |
| Upfront fare | Price agreed before the ride |
| No-show | Nobody came to the pick-up point |
| ETA | Arrives at 14:20, or: in about 6 minutes |
| Proof of delivery | Photo, code or name that shows where the parcel went |
| Failed attempt | We could not hand it over |
| Dead mileage | Driving without a passenger or load |
| Deactivation | Your account is closed, or: on hold |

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
