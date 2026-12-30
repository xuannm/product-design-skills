# Design Benchmark Research: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Targets
The leading ride booking app and the leading taxi company app in each target market; a delivery app with live tracking; a parcel carrier known for its delivery windows; a driver or courier app; for consoles two or three fleet or dispatch products. The rider side and the worker side of one service are two profiles. Leaders differ by city, so choose for each market.

## Sources
Store listings and release notes for both the customer and the driver app; help pages for drivers, which describe screens that outsiders do not see; terms on fares and cancellation; rules of the licensing authority; safety reports of operators; driver forums and store reviews, with their bias stated; public usability research. Do not book a real trip or order only to take pictures without the user's approval, never cancel on a driver to see the screen, and remove names, faces, plates and addresses from captures. Say what could not be seen.

## What published research supports
Use these as reasons to look, not as rules, and say how far they reach.

| Finding | Reach | Source |
|---|---|---|
| Longer first waiting estimates made more people give up in a field experiment on a ride platform (1,425,745 rides; for example 4 instead of 2 minutes: 6.2% more). A difference of one minute had no measurable effect. This is a temptation to understate: honest estimates are a decision, not a by-product | One platform | Management Science 2022, doi 10.1287/mnsc.2022.4448 |
| Showing the work that is being done can raise the value people see in a service while they wait | Simulated travel and dating websites, not rides | Buell and Norton, Management Science 2011, doi 10.1287/mnsc.1110.1376 |
| Drivers rated by averages feared losing work and felt blamed for price, traffic and faults of the position; many could not use surge information, because it changed too fast | 21 drivers and 12 passengers in the US, 2015 | Lee and others, CHI 2015, "Working with Machines" |
| 40% of the couriers and drivers who used an app for work found it distracting while driving or riding | UK, 200 survey answers and 48 interviews, 2018 | https://www.ucl.ac.uk/news/news-articles/0818/200818-gig-economy-drivers-traffic-collisions |
| For blind passengers a ride succeeds through passenger, driver and app together, not through the app alone | Interviews and observation in India | Kameswaran and others, CSCW 2018, "We can go anywhere" |
| People given a shipping speed work out the date themselves and come to different answers; a shown date is taken as a promise | Shop checkout | https://baymard.com/research-articles/shipping-speed-vs-delivery-date |

For looks at a phone while driving, the US guidelines proposed in 2016 for portable devices (voluntary, not found in a final version) name what to lock: typing, video, moving text, reading of messages; and carry over 2 seconds for a single look and 12 seconds for a task: https://www.federalregister.gov/documents/2016/12/05/2016-29051/visual-manual-nhtsa-driver-distraction-guidelines-for-portable-and-aftermarket-devices. For the load of alarms, IEC 62682 and EEMUA 191 speak of about one in ten minutes for each operator in normal running; they are written for process plants, so use them to ask the question, not as a limit for dispatch.

## Extra profiling criteria
Choosing and correcting the pick-up point; price before booking and what changes it; words and picture of a raised price; waiting and cancelling; finding the vehicle; tracking and lost signal; safety functions and where they stand; accessible rides; changes on the way; proof and failed delivery; what a driver sees before accepting; earnings and deductions; breaks; appeal against a suspension; for consoles: what stands first, assignment, ownership of cases, handover.

## Technical constraints
Accuracy and frequency of positions, tunnels and tall buildings; map, address and routing data and their licence; quality of arrival estimates; background location and battery rules of the phone systems; masked calls; payment authorisation before the final price is known; telematics units; jobs and data that belong to another platform.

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
