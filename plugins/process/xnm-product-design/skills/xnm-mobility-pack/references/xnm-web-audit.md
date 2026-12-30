# Web Audit: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Dispatch consoles and fleet management on a large screen, tracking pages opened from a message, booking on the web, sign-up pages for drivers. For consoles read `work-applications.md` in the references of `xnm-web-audit` too. The app pack's groups apply to web with the same codes: BOOK, FARE, TRACK and DLV for booking and tracking, SAFE, PRIV and ACC everywhere.

## Inputs to ask for
Who sits in front of it, and whether that person assigns jobs or only looks after people and vehicles; vehicles and jobs for each person at a quiet and at a busy hour; how old positions are; which thresholds exist and who set them; what happens at the end of a shift; whether part of the jobs comes from another platform.

## Checks: dispatch and fleet
| Code | Check | Level |
|---|---|---|
| MOB-DSP-01 | The first view is what needs a person now, in order of consequence, not a map full of vehicles. When nothing waits, it says so and as of when | M |
| MOB-DSP-02 | Each case says what happened, to whom, since when, how old the data is, what is at stake, and the next step. A normal state such as a free vehicle is not a case | C |
| MOB-DSP-03 | Each case has an owner. Two people do not call the same driver, and nobody believes that the other did | C |
| MOB-DSP-04 | Thresholds (late, idle, no signal) stand on a stated reason, can be set, and a false alarm can be marked. The number of alarms at a busy hour has been estimated and can be handled by the people on duty | M |
| MOB-MAP-01 | Map and list are one: same filter, same selection, same count. Everything the map tells is in the list too | M |
| MOB-MAP-02 | On the map live, old and lost positions differ by more than colour; clusters give numbers and do not hide a case that needs somebody | C |
| MOB-ASG-01 | A proposed driver comes with its reasons (distance, time left, capacity, demand of the job) and with what speaks against it. Choosing otherwise is possible and can carry a reason | M |
| MOB-ASG-02 | Assigning warns before it breaks a limit: driving time, capacity, vehicle type, licence, overlap. A hard limit and a warning look different | C |
| MOB-ASG-03 | Taking a job away or moving it shows what the driver, the customer and the plan will see, and arrives as one change, not as "cancelled" and "new" | C |
| MOB-ASG-04 | Where another platform assigns, the console does not offer a control that it does not have | M |
| MOB-MSG-01 | A message to a driver shows sent, received, and read or answered, with the time. Urgent words are not sent to a moving driver as text to read | C |
| MOB-INC-01 | An accident opens one record: people first, then place, vehicle, load, steps taken and by whom. It can be begun with almost nothing known | C |
| MOB-SHF-01 | At the end of a shift the open cases are handed over by name, with what was promised to whom; the next person confirms them | M |
| MOB-MON-01 | Drivers' positions are seen only during work and for a stated purpose; looking at past routes leaves a trace; no score is shown without what it rests on, and none claims to measure mood or character | C |
| MOB-WTRK-01 | A tracking page from a message works without an account, on a small phone and in a weak network, shows only this delivery, and stops working after a stated time. Its link cannot be guessed, and changing the delivery asks for more than the link | C |
| MOB-WTRK-02 | The page can be told from a fraudulent one: sender's name, no request for a card or a password to "release" a parcel, and a way to reach it from the official site | M |

## The checks of the skill in this field
| Code | Check | Level |
|---|---|---|
| BOOK-01 | A pick-up or parcel point: list and map, distance, opening hours, free capacity, step-free access | M |
| COM-01 | Fees for waiting, tolls, weight, remote areas and redelivery appear before confirming | C |
| A11Y-04 | The map can be moved and zoomed with buttons and keys, and the task can be done without it | C |

## The same problem, two codes
Where both describe one problem, report it once, cite both codes and keep the stricter level.

| Check of the skill | Here |
|---|---|
| `EFFI-01` | `MOB-DSP-01` |
| `EXCP-01`, `EXCP-02` | `MOB-DSP-02`, `MOB-DSP-03` |
| `EXCP-03` · `DATA-02` | `MOB-ASG-02` |
| `DATA-01` | `MOB-DSP-03` |
| `GRID-05`: the age of a position, speed or arrival time; unknown is not zero | `MOB-DSP-02`, `MOB-MAP-02` |
| `DATA-07` | `MOB-MON-01`, `MOB-INC-01` |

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
