# xnm-mobility-pack

> Mobility and delivery industry pack: what ride booking, taxi, driver and courier apps, parcel and food delivery, and fleet dispatch add to each general skill. Loaded on top of a general skill when the request says --mobility or --delivery. Not a skill to run alone. Not for displays built into a vehicle, for the machine in robot delivery (use xnm-robotics-pack), nor for flights, stays and packages (use xnm-travel-pack).

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Mobility and delivery pack

The general skills of this library are written for any industry. This pack holds what mobility and delivery add to them: apps and websites with which people book a ride, drive or deliver for work, send and receive goods, and dispatch vehicles. It is not a skill to run on its own. Displays built into a vehicle, and the behaviour of machines that drive themselves, are not covered. Scope is global: where law differs by market, the files name laws of the EU, UK, US, India, Singapore, Vietnam and China as starting points; in this field cities often have rules of their own.

## How to use it
1. Run the general skill the task calls for.
2. Open the file in this pack named after that skill (table below); if there is none, open `references/domain-brief.md` and apply it on top of the skill: extra inputs to ask for, extra checks and codes, vocabulary, law. Where the skill and the pack differ, the stricter one applies. Codes: a bare skill code in a pack file (`ACT-01`) is that same check in this field's wording, and replaces the skill's wording and level. A code with this pack's tag (`MOB-FARE-01`) is the pack's own check and adds to the skill. Report each problem once. When two packs, or a pack and the skill, describe the same problem under different codes, report it once, cite every code, and keep the strictest level.
3. In the report, state that the mobility and delivery pack was applied.

Name the role first (rider, driver or courier, sender or recipient, dispatcher, fleet manager): each file says which checks belong to whom. A shop with delivery also takes the e-commerce pack, a consumer payment inside the app the fintech pack.

Legal points are risks for legal and compliance to confirm. Look up every law, date and threshold in the current source for the target market before it goes into a report.

## Files
| General skill | Pack file |
| --- | --- |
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
| `xnm` (choosing a skill) | `references/xnm.md` |
| any other general skill | `references/domain-brief.md` |
| `xnm-ux-writing`, `xnm-writing-review`, `xnm-figma-english-editor` | `references/xnm-ux-writing.md` |

---

## File: `references/domain-brief.md`

# Domain brief: mobility and delivery pack

This file is the pack's fallback. A general skill that has no file of its own in this pack (for example an interview guide, a roadmap, an ideation session, an information architecture) reads this brief and applies it. Scope: apps and websites with which people book, drive, deliver, receive and dispatch: ride booking and taxi, driver and courier apps, parcel, grocery and food delivery, fleet and dispatch consoles. Not covered: displays built into a vehicle, and the behaviour of machines that drive themselves.

## People and roles
Rider, person who books for somebody else, passenger who did not book, driver, courier on two wheels or on foot, sender, recipient, shop or kitchen that hands over, dispatcher who assigns, fleet manager who looks after drivers and vehicles, support and safety staff. One trip is seen by several of them at once: what one does changes what another sees. Name the role before anything is designed. A dispatcher decides who takes a job; a fleet manager often does not, because a platform or another office does.

## Contexts and moments that matter
Rider: at the kerb, at night, in rain, with luggage or children, low battery, foreign city. Driver and courier: on the road, glove or wet hand, sun on the screen, weak network, paid by the job. Recipient: not at home, in a meeting, behind a door code. Dispatcher: many jobs at once, interrupted, tired at the end of a shift. The hard moments are the handovers: finding each other at pick-up, a change on the way, the parcel at the door, the shift that ends.

## Sensitive data
Live location and trip history show home, work, faith, health and relationships. Also names, phone numbers, door codes, photos of homes, recordings, identity documents, earnings and ratings of workers. Three questions for each: who sees it, until when, and what happens to it after the trip.

## Doing research in this field
Never have a participant use a prototype while driving or riding: stop first, or use a passenger, a parked vehicle or a simulation. Riding along needs the consent of the driver and of any passenger. Pay workers for the time they do not earn. Do not recruit drivers through their manager only, and say what the employer will not learn. Talk to people who were refused, stranded or suspended, not only to active users. Job adverts and forums tell what work is asked for and complained about, not how it is done.

## Law and regulation (risks to confirm, never findings)
Taxi and private hire licensing, price display, driving and rest times, phone use while driving, equal access for disabled passengers, protection of people who work through platforms, location data and monitoring at work, age checks at the door. All differ by country and often by city. Starting points by market: `xnm-design-benchmark-research.md` in this pack.

## Vocabulary
Pick-up and drop-off point, estimated time of arrival, upfront fare, metered fare, dynamic price, waiting fee, no-show, offer, acceptance, dispatch, dead mileage (driving without a passenger or load), proof of delivery, failed attempt, delivery window, shift, idle, exception.

## Applying it by type of work
- Research: follow one trip through all roles; compare what each believed at the same minute.
- Strategy and prioritisation: safety first, then keeping a promise, then speed. Watch both sides: a gain for riders that costs drivers unpaid time comes back as cancellations.
- Flows and models: draw the trip as one life cycle with an owner for each change of state, and add the exits: nobody found, no-show, refused, broken down, returned.
- Design and IA: the present state, what happens next and who must act stand first; the map supports them.
- Notifications: one message for each change a person must act on; the arrival also by sound or vibration.
- Experiments and persuasion: never test on safety features, on the wording of danger, or on what a driver is paid without saying so.

## What a specialist must still check
Transport licensing, labour status and pay, driving and rest time rules, safety and emergency procedures with the people who answer the calls, data protection, insurance, accessibility with disabled passengers and drivers.

## In the report
Say that the mobility and delivery pack was applied through its domain brief and that the pack has no checks specific to the skill that was run.

---

## File: `references/xnm-abnormal-case-finder.md`

# Abnormal Case Finder: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Situation dimensions: mobility and delivery values
| Dimension | Examples of abnormal values |
|---|---|
| V1 Product state | Two apps for work open at once; the app is killed by the system during a trip; the driver's phone falls out of the holder; vehicle changed during the shift |
| V2 Power | Rider's phone dies before pick-up or during the trip; driver's phone too hot or not charging |
| V3 Connectivity | Tunnel, underground car park, border; position jumps to the next street; the server confirms a cancellation after the trip began; map data missing |
| V4 Connected devices & OS | Location only "approximate" or withdrawn during the trip; vehicle tracker and phone say different places; scanner or payment terminal fails |
| V5 User / profile | Booked for a child, a guest or a patient; passenger is not the one who booked; somebody else drives under the account; new courier on the first day; recipient has no smartphone |
| V6 Data | Two streets of the same name; new building with no address; pin in a river or on a motorway; no number plate; address in another script; empty note; job with 40 stops |
| V7 Time | Booked across the change of the clock or midnight; price expires during confirmation; early arrival; delivery window ends in traffic; driving time runs out during a trip |
| V8 Concurrency | Rider cancels as the driver accepts; two dispatchers assign one job; destination changed during a turn; second offer during a call; driver ends the shift while a job arrives |
| V10 Language & region | Trip leaves the licensed area or the country; driver and rider share no language; tolls in another currency; number plate in another script |
| V11 Display environment | Direct sun, night, rain on the glass, polarised glasses, phone in a holder at arm's length |
| V12 Input | Gloves, wet fingers, one hand with a parcel; blind passenger; deaf driver; voice in traffic noise |
| V13 Safety & security | Accident; threat by either side; wrong person gets in; stolen parcel; false driver; fraud message about a parcel; person feels followed after a trip; emergency button pressed by mistake |
| V14 Trip and handover | Nobody at the pick-up; more people or luggage than seats; vehicle breaks down with a passenger; passenger asleep or ill; item left behind; refused wheelchair or assistance dog; parcel damaged, refused, left at the wrong door; part of the order missing; cash short; goods that need cooling run late |

## Look at both sides
For each case write what every role sees at that minute: rider or recipient, driver or courier, dispatcher, support. A case is solved only when none of them waits for another without knowing it.

---

## File: `references/xnm-accessibility-review.md`

# Accessibility review: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| MOB-AX-01 | Everything the map tells (where, how far, which side, which state) is in text that a screen reader reaches, and changes are announced without a flood of messages. | C |
| MOB-AX-02 | Finding the vehicle works without seeing the number plate or its colour: contact with the driver, a sound or light signal, or a direction in words. | C |
| MOB-AX-03 | Contact works in text as well as by voice, on both sides, with ready sentences. | M |
| MOB-AX-04 | Free waiting time and time to answer an offer can be longer for people who need more, without a fee. | C |
| MOB-AX-05 | Needs (step-free, ramp, animal, help at the door) can be saved and are explained by their effect, not by a diagnosis. The person knows when the driver sees them. | M |
| MOB-AX-06 | At the door there is another way than a signature or a code on a screen, and a parcel point says whether it can be reached step-free. | M |
| MOB-AX-07 | Drivers and couriers are users too: sound has a visible or felt equivalent, text can grow in the holder, one hand is enough. | M |

Levels are a starting point: raise to C where the problem blocks a task for some users.

---

## File: `references/xnm-cognitive-walkthrough-goms.md`

# Cognitive Walkthrough & GOMS: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Personas for the walkthrough: a rider at night in a foreign city; an older person booked in by a relative; a new courier on the first day; a driver in the last hour of a shift; a dispatcher called away in the middle of a case.
- Walk the same trip once for each role. At every step also ask: what does the other side see now, and does it fit?
- For drivers and couriers, count looks and touches, not only time. Mark each step as possible while moving, only at a stop, or by voice. A GOMS time is not evidence that a step is safe while driving.
- Do not propose removing the steps that prevent a wrong pick-up, a wrong parcel or an accidental emergency call; make them short.
- For dispatchers, add the way back into a case after an interruption: what must be remembered, and from which screen?

---

## File: `references/xnm-design-benchmark-research.md`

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

## File: `references/xnm-design-build-parity.md`

# Design–Build Parity: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Capture with invented trips, people, plates and addresses only. Never follow a real vehicle for a capture.
- Compare on a moving position, not on a still picture: replay a recorded or simulated route with a gap in the signal, a jump and a detour.
- PAR-02: a wrong price, number plate, address, arrival time or emergency text in the build is C.
- Check on the phones that drivers really have: older, in a holder, in sun, with the system's battery saving on.
- Sound, vibration and spoken text belong to the comparison for the driver app.

---

## File: `references/xnm-design-critique-session.md`

# Design Critique Session: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Have somebody in the session who drives, delivers or dispatches, or record that nobody was. A manager does not speak for them.
- Goals name the role, the place and the moment (at the kerb, moving, at the door, end of the shift), and what the other side sees.
- Put the bad day on the table next to the ideal trip: no signal, late, nobody there, an accident.
- Ranking: safety of people, then a kept promise (price, time, place), then fairness to both sides, then speed.

---

## File: `references/xnm-design-system-lint.md`

# Design System Lint: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| DS-05 | The driver app has its day and night modes complete, map style included; switching does not dazzle | M |
| DS-06 | Texts and markers on the map keep their contrast on every map style, over roads, water and parks | M |
| DS-11 | Trip and vehicle states use the standard markers, each with shape or text beside the colour | M |
| MOB-DS-01 | Components exist for trip state, arrival time with the age of its data, driver and vehicle card, number plate, offer, stop list, price with its parts, and emergency action | M |
| MOB-DS-02 | The colour and form of the emergency action are used for nothing else, and a raised price does not look like a danger | M |
| MOB-DS-03 | Driver controls have a size of their own for use in a holder, larger than the platform's minimum, set by the team and tested | M |

---

## File: `references/xnm-heuristic-evaluation.md`

# Heuristic Evaluation: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Set A: check questions for mobility and delivery
| # | Check question |
|---|---|
| N1 | Is it clear what is happening now, what comes next, who has to act, and how old this knowledge is? |
| N2 | Do places have the names people use there (entrance, gate, shop), and not only coordinates and codes? |
| N3 | Can a booking, a stop, an offer or a "delivered" be taken back, until when, and at what cost? |
| N5 | Are a wrong pick-up point, a wrong vehicle, a wrong parcel and a double booking made hard? |
| N6 | At the kerb and at the door, is everything needed on one screen, without searching in messages? |
| N9 | When nobody comes, the signal is lost or the payment fails, does it say what to do now, here? |

## Set D: heuristics of the field
| # | Heuristic |
|---|---|
| D1 | One trip, one truth: all roles see the same state, or it is said why not |
| D2 | Honest time: an estimate is an estimate, its age is seen, and a delay is told before it is noticed |
| D3 | Eyes on the road: nothing asks a moving person to read, type or hurry |
| D4 | The price said is the price paid, or the change was agreed to |
| D5 | Help is near and says what it does |
| D6 | Fair to both sides: rules, ratings and decisions can be understood and questioned |
| D7 | Location is lent: for this trip, for these people, for this long |
| D8 | Exceptions before overview: people who look after many are led to what needs them |

## Severity
A problem that can put a person in danger, send them to the wrong vehicle, leave them stranded, or distract somebody who drives is level 4. A price higher than agreed, or work lost without a reason and a way to a person, is at least level 3.

---

## File: `references/xnm-mobile-app-audit.md`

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

## File: `references/xnm-persona-jtbd.md`

# Persona & JTBD: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Starting personas (provisional; verify with research)
| Code | Group | Points to watch |
|---|---|---|
| P1 | Commuter | Same trip every day, compares price and time, no patience for steps |
| P2 | Rider at night or alone | Safety, being seen at the kerb, sharing the trip |
| P3 | Visitor | Foreign language and money, airport, weak network, fear of being cheated |
| P4 | Person who books for others | Parent, assistant, hotel, clinic: is not there when it goes wrong |
| P5 | Disabled passenger | Refusals, waiting, finding the vehicle, explaining oneself again and again |
| P6 | Full-time driver | Income by the hour, unpaid kilometres, ratings, breaks, own vehicle or not |
| P7 | Occasional courier | Learns while working, several apps, bicycle or scooter, exposed to weather and traffic |
| P8 | Recipient | Not at home, wants a time that holds; often no account |
| P9 | Sender or shop | Handover, proof, complaints of own customers |
| P10 | Dispatcher | Assigns jobs, many at once, phone and radio, knows drivers by name |
| P11 | Fleet manager | People and vehicles, accidents, papers; may have no say in who gets which job |

Do not build one persona "driver": employed, self-employed and occasional drivers want different things. Dispatcher and fleet manager are two roles even when one person has both.

## Job story example
"When my ride is three minutes away and I stand at a station with four exits, I want to know which one the driver will reach, so that we do not search for each other and I do not pay for waiting."

## Journey map
Stages for a rider: need / choose and book / wait / find each other / ride / arrive and pay / afterwards. For a driver: start of work / wait / judge an offer / go to the pick-up / hand over / finish / settle. Lay them side by side and mark the minutes in which one waits for the other.

---

## File: `references/xnm-persuasive-design-review.md`

# Persuasive design review: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| MOB-PD-01 | "Price rising", "few drivers near" and countdowns come from real data that the team can show. | C |
| MOB-PD-02 | The cheapest suitable ride is as easy to find as the one the operator prefers; a dearer class is not chosen in advance. | M |
| MOB-PD-03 | Tips: no amount chosen in advance, no guilt, no suggestion that the service depends on it. | M |
| MOB-PD-04 | Drivers and couriers are not pushed to go on when they want to stop: no "you are almost at your goal" at sign-off, no streak that a break destroys. | C |
| MOB-PD-05 | An offer to a driver does not hide what speaks against it (long way, low pay, unpaid return). | C |
| MOB-PD-06 | A price that differs from person to person because of personal data is not presented as the general price. | C |
| MOB-PD-07 | Safety functions are never part of a paid plan or an advertisement. | C |

Levels are a starting point: raise to C where the claim is false, the exit is blocked, or the person is in a vulnerable situation.

---

## File: `references/xnm-review-orchestrator.md`

# Review Orchestrator: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
Rider app · driver or courier app · recipient's tracking page · booking on the web · dispatch console · fleet management · messages (SMS, push, email). Displays built into a vehicle are not covered.

## Chains
- Every chain starts with the role, and with who may assign, cancel and change a price.
- One trip on several surfaces: first compare the states across them (`xnm-abnormal-case-finder`, `xnm-state-machine-model`), then audit each surface.
- A driver app: groups JOB, DRV and WORK first. A pretty screen that needs reading on the road has failed.

## Topics triggered by what the inventory finds
| Seen in the design | Add |
|---|---|
| Map, position, arrival time | groups TRACK, MAP · `xnm-accessibility-review` |
| Price, surge, fees, tips | group FARE · `xnm-persuasive-design-review` |
| Emergency button, trip sharing, report | group SAFE · `xnm-writing-review` |
| Offer, earnings, rating, suspension | groups JOB, EARN, WORK · the legal pack |
| Live or past positions of workers | group MON · the privacy pack |
| Proof of delivery, photo, door code | group DLV · the privacy pack |
| List of jobs or alarms | groups DSP, ASG · `xnm-data-visualization-design` |

## Merge order
Safety of people, then distraction on the road, then price and promise, then access and privacy, then fairness to workers, then task blockers.

---

## File: `references/xnm-review-publisher.md`

# Review Publisher: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Jira labels: `safety`, `driver-distraction`, `pricing`, `privacy`, `accessibility`. A finding with danger for people also goes to the person responsible for safety, at once and not with the list.
- Stakeholder summary: safety and distraction first, then price and promise, then the rest. Name the role that each finding concerns.
- Captures show invented people, plates, addresses and routes only; a real position on a map is removed before publishing.

---

## File: `references/xnm-rtl-ltr-bidi-review.md`

# RTL / LTR / Bidi Review: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Must not mirror
- Maps, routes, compass, turn arrows and lane pictures: left and right are those of the road.
- Pictures that show the side on which to get in, and which side of the road traffic uses: they follow the country, not the language.
- Number plates, phone numbers, prices with their currency, and codes.

## Must mirror
- Progress of a trip or a parcel along a line, stop lists with their connectors, the way back.

## Checks
| Code | Addition | Level |
|---|---|---|
| BIDI-02 | A turn arrow, route or side of the vehicle is mirrored | C |
| BIDI-03 | The progress line of a trip runs against the reading direction | M |
| BIDI-04 | A number plate, house number or address in two scripts is put in the wrong order | C |
| BIDI-11 | Spoken directions, street names and plates are read in the right language and order | M |

---

## File: `references/xnm-spec-traceability.md`

# Spec Traceability: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Add a column for the role. A change of state in a trip traces to what each role sees, hears or gets; a role that learns nothing is a gap, unless the spec says so.
- Trace each fee and each price change to its rule, its screen before it is charged, and its line on the receipt.
- Trace each safety function to the procedure behind it: who answers, when, with which information. A button with no procedure is C.
- TRACE-06: the state list adds nobody found, no-show, old position, no signal, changed on the way, interrupted, failed attempt, returned, driving time reached, account restricted.
- Trace each use of a position to its purpose, its audience and its end.

---

## File: `references/xnm-spec-writer.md`

# Spec Writer: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Sections to add
- Life cycle of the trip or delivery: states, who or what causes each change, what every role sees, and what a cancellation costs at each point.
- Position: how often, how exact, when it counts as old, how old and lost look, what is computed from it, who sees it and until when.
- Arrival time: source, rounding, how often it may change, when a delay is told.
- Price: parts, rule for a raise and its limit, validity of the offered price, what may change it, rounding, receipt.
- Assignment: who or what decides, by which criteria, time to answer, what a refusal leads to, how a person can step in.
- Driver use: for each function whether it works while moving, only at a stop, or by voice, and how the app knows.
- Safety: for each function the trigger, whom it reaches, the data sent, the hours, the fallback with no network, and the procedure of the people behind it.
- Work without network: what is kept, what may be done, the order in which it is sent, who wins in a conflict.
- Working time: how it is counted, when it warns, who may correct it, the rule of each market and its source.

## Rules
- Every threshold (late, idle, old position, detour) has a value, a reason and an owner. A guess is marked as provisional.
- A decision that costs somebody work or money names the person who can review it.

---

## File: `references/xnm-translation-check.md`

# Translation Check: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| L10N-05 | Kilometres or miles, 12 or 24 hours, currency and address order follow the market; an arrival time names its time zone where a trip crosses one | C |
| MOB-L10N-01 | Emergency texts, spoken directions and refusal reasons are checked by a native speaker who knows the local procedure; the emergency number is the one of the place, not of the language | C |
| MOB-L10N-02 | Street, station and gate names stay as they are on the signs, with the reading beside them where needed | M |
| MOB-L10N-03 | "Estimate", "fixed price", "reserved" and "on the way" keep their exact strength; none becomes a promise in translation | C |
| MOB-L10N-04 | Words for the driver's status (partner, employee, contractor) are those that legal has approved for the market | M |
| MOB-L10N-05 | Ready sentences between driver and passenger fit when both sides read them in different languages | M |

---

## File: `references/xnm-ui-pixel-qa.md`

# UI Pixel QA: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| PX-07 | No sheet, banner or map control covers the number plate, the next turn, the pick-up pin or the emergency action | C |
| PX-08 | Number plate, price, arrival time and house number are never cut or broken across lines; a long street name is cut so that the house number stays | C |
| MOB-PX-01 | Break test with a long address in two lines, a price with many digits, a driver's name of 40 characters and a list of 40 stops | M |
| MOB-PX-02 | Markers that lie on each other can be told apart and touched one by one | M |

---

## File: `references/xnm-usability-test-plan.md`

# Usability Test Plan: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Safety first: nobody operates a prototype while driving or riding in traffic. Use a parked vehicle, a passenger seat or a simulated route, and say in the report that use on the road was not tested.
- Test the two sides together at least once: a rider and a driver with linked prototypes, or a moderator who plays the other side by a script.
- Simulate the world: a moving position, a lost signal, a late driver, a wrong entrance. A prototype that always arrives on time tests nothing.
- Recruit by role and by experience of trouble: refused, stranded, new on the job, disabled, without fluent language. Pay working drivers and couriers for lost earnings, and promise that the employer does not see their results.
- Tasks to cover: set a pick-up point at a large station, understand a raised price, find the right vehicle, change the destination, get help, report a lost item; judge an offer, take a break, question a deduction; handle a failed delivery; find and take over the most urgent case, hand over a shift.
- Never place a real emergency call. Agree on a dummy, and tell the participant beforehand.
- Measures: wrong pick-up points, time to find each other, understanding of price and fees (ask what they would pay), number and length of looks for driver tasks at a standstill (a comparison between designs, not proof of safety), cases missed by a dispatcher.

---

## File: `references/xnm-use-case-writer.md`

# Use Case Writer: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Template fields
```
Primary actor: Rider | Booker for another person | Driver | Courier | Sender | Recipient | Dispatcher | Fleet manager | Support | System
Other side: what this role sees, hears or has to do at the same time
States allowed: trip or delivery state · moving or stopped · on duty, on a break or off · position live, old or lost · network or none   ← state how behaviour differs
Who decides: person | rule | another platform
Money: price, fee or pay that changes through this use case, or none
```

## Writing rules
- A use case that changes a trip names the effect on every other role.
- Driver and courier use cases say whether each step may be done while moving.
- Exception flows cover: no signal, old position, nobody there, cancelled at the same moment, wrong place, danger, driving time reached.

## Review
| Code | Addition | Level |
|---|---|---|
| UC-01 | Behaviour while moving, or with an old position, is missing | C |
| UC-02 | No flow for nobody there, cancelled by the other side, or danger | C |
| MOB-UC-01 | The effect on the other side is missing | M |
| MOB-UC-02 | The use case assumes a decision (assignment, price) that belongs to another platform or role | M |

---

## File: `references/xnm-ux-metrics-heart.md`

# UX Metrics (HEART): mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## HEART signals
| Dimension | Suggested signals |
|---|---|
| Happiness | Satisfaction after the trip or delivery, apart from the price; feeling safe; satisfaction of drivers and couriers, asked anonymously |
| Engagement | Trips or deliveries for each active person and month; for workers this is income, not engagement: do not raise hours as a goal |
| Adoption | First completed trip; first use of a saved place, trip sharing or a parcel point; couriers who finish their first week |
| Retention | Return after a bad trip compared with a good one; drivers still working after 90 days |
| Task success | Bookings that end in a trip, first-try pick-ups, deliveries at the first attempt, cases a dispatcher solved without a second person |

## Measures the field requires
- Accuracy of the arrival time: promised against real, with the late tail (for example the worst tenth), not only the average.
- Contacts between booking and pick-up ("where are you?"): a sign of a bad pick-up point.
- Cancellations by who, when and why, with the fees charged and paid back.
- Gap between first price and final price, and complaints about it.
- Safety: reports, time to a human answer, false alarms. A rise in reports after a new button can be a success.
- Drivers and couriers: unpaid time and kilometres, pay for each hour on duty, breaks taken, suspensions reversed.
- Waiting and refusals for wheelchair users and people with assistance animals compared with all others.
- Dispatch: age of the oldest case with no owner, alarms for each person and hour, share marked as false.
Show both sides together: a shorter wait for riders that comes from more unpaid driving is a shift, not a gain.

---

## File: `references/xnm-ux-writing.md`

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

## File: `references/xnm-web-audit.md`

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

## File: `references/xnm.md`

# Start: mobility and delivery pack

Additions for mobility and delivery products (ride booking and taxi apps, driver and courier apps, parcel and food delivery, fleet and dispatch consoles). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Which surface is meant
| Words in the request | Surface | What differs |
|---|---|---|
| book, ride, passenger, where is my driver | Rider app or web | Trust, finding each other, price, safety |
| driver, courier, accept a job, earnings, route | Worker app | Short looks, one hand, weak network, pay and fairness |
| parcel, order on its way, recipient, sender | Tracking and handover | Often a web page from a message, no account |
| dispatch, assign, jobs, control room | Dispatch console | Many jobs, exceptions, two people on one job |
| fleet, my drivers, vehicles, monitoring | Fleet management | People and vehicles, not the assignment of jobs, unless the user says so |

"Fleet monitoring" can mean the last two: ask who uses it and what that person may decide, before a map is drawn. A screen built into the vehicle is not covered here: say so.

## Which skill owns which request
- A trip or delivery and its states: `xnm-state-machine-model`. What was forgotten: `xnm-abnormal-case-finder`.
- The way of a rider, a driver and a dispatcher through the same trip: `xnm-journey-map-service-blueprint`.
- Rules of price, cancellation or assignment: `xnm-business-rules-decision-model`.
- Finished screens: `xnm-mobile-app-audit` for the rider and driver apps, `xnm-web-audit` for tracking pages and consoles.
- A shop whose parcel is the last step: the e-commerce pack leads, this pack covers tracking and handover.
- A robot or drone brings the goods: order, tracking and handover stay here; the machine, its state and the people it passes belong to `xnm-robotics-pack`.
- A flight, a stay or a package: `xnm-travel-pack`. The ride to and from it stays here.

## Everyday tasks
1. Find what goes wrong between booking and pick-up.
2. Check whether a driver can use a screen safely.
3. Decide what a dispatcher must see first.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
