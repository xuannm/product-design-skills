# xnm-property-pack

> Property industry pack: what finding, buying, selling and renting a home, and living in a managed building (charges, repairs, visitors, access) add to each general skill. Loaded on top of a general skill when the request says --property. Not for hotels and holiday stays (use xnm-travel-pack), nor for controlling devices in a home (use xnm-smart-home-pack). Not a skill to run alone.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Property pack

The general skills of this library are written for any industry. This pack holds what property adds to them: property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps with charges, repairs, visitors and access). It is not a skill to run on its own. A resident app that also controls devices inside the home, or a door of the home, takes `xnm-smart-home-pack` as well. Scope is global: where law differs by market, the domain brief names laws and regulators of the US, EU, UK, China, India and the Gulf as starting points.

## How to use it
1. Run the general skill the task calls for.
2. Open the file in this pack named after that skill (table below); if there is none, open `references/domain-brief.md` and apply it on top of the skill: extra inputs to ask for, extra checks and codes, vocabulary, law. Where the skill and the pack differ, the stricter one applies. Codes: a bare skill code in a pack file (`ACT-02`) is that same check in this field's wording, and replaces the skill's wording and level. A code with this pack's tag (`PROP-BILL-01`) is the pack's own check and adds to the skill. Report each problem once. When two packs, or a pack and the skill, describe the same problem under different codes, report it once, cite every code, and keep the strictest level.
3. In the report, state that the property pack was applied.

Law stands in one place, the domain brief; the other files point to it. Legal points are risks for legal and compliance to confirm. Look up every law, date and threshold in the current source for the target market before it goes into a report.

## Files
| General skill | Pack file |
| --- | --- |
| `xnm-mobile-app-audit` | `references/xnm-mobile-app-audit.md` |
| `xnm-web-audit` | `references/xnm-web-audit.md` |
| `xnm-search-ux-review` | `references/xnm-search-ux-review.md` |
| `xnm-form-design` | `references/xnm-form-design.md` |
| `xnm-heuristic-evaluation` | `references/xnm-heuristic-evaluation.md` |
| `xnm-abnormal-case-finder` | `references/xnm-abnormal-case-finder.md` |
| `xnm-persona-jtbd` | `references/xnm-persona-jtbd.md` |
| `xnm-use-case-writer` | `references/xnm-use-case-writer.md` |
| `xnm-spec-writer` | `references/xnm-spec-writer.md` |
| `xnm-spec-traceability` | `references/xnm-spec-traceability.md` |
| `xnm-usability-test-plan` | `references/xnm-usability-test-plan.md` |
| `xnm-ux-metrics-heart` | `references/xnm-ux-metrics-heart.md` |
| `xnm-design-benchmark-research` | `references/xnm-design-benchmark-research.md` |
| `xnm-cognitive-walkthrough-goms` | `references/xnm-cognitive-walkthrough-goms.md` |
| `xnm-design-critique-session` | `references/xnm-design-critique-session.md` |
| `xnm-design-system-lint` | `references/xnm-design-system-lint.md` |
| `xnm-ui-pixel-qa` | `references/xnm-ui-pixel-qa.md` |
| `xnm-design-build-parity` | `references/xnm-design-build-parity.md` |
| `xnm-review-orchestrator` | `references/xnm-review-orchestrator.md` |
| `xnm-review-publisher` | `references/xnm-review-publisher.md` |
| `xnm-accessibility-review` | `references/xnm-accessibility-review.md` |
| `xnm-persuasive-design-review` | `references/xnm-persuasive-design-review.md` |
| `xnm-rtl-ltr-bidi-review` | `references/xnm-rtl-ltr-bidi-review.md` |
| `xnm-translation-check` of the plugin `xnm-globalization` | `references/xnm-translation-check.md` |
| `xnm-ux-writing`, `xnm-writing-review`, `xnm-figma-english-editor` | `references/xnm-ux-writing.md` |
| any other general skill | `references/domain-brief.md` |

---

## File: `references/domain-brief.md`

# Domain brief: property pack

This file is the pack's fallback. A general skill that has no file of its own in this pack (for example an interview guide, a roadmap, an ideation session, an information architecture) reads this brief and applies it. Scope: property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps).

## People and roles
Buyer (often once or twice in a life), seller, tenant looking for a home, tenant or owner living in one, landlord with one flat, professional landlord, agent, building or community manager, owners' association, caretaker, contractor, guest, courier, a relative who pays or decides from another place. One person can hold several of these roles at the same time.

## Contexts and moments that matter
Two different rhythms meet in one product. Finding a home is rare, long and stressful: weeks of comparing, many people deciding together, the largest sum most people ever commit. Living there is frequent and small: a bill, a visitor at the gate, a lift that does not work. Then the bad days: water through the ceiling at night, no heating, a rent that cannot be paid, a deposit that is not returned.

## Sensitive data
Address, floor plan and the hours when nobody is home; identity papers, payslips and bank statements in an application; reason for a move (separation, violence, eviction); payment arrears; entry logs and camera pictures; children and disability in a household. A listing photo can show who lives there and what they own.

## Research evidence to start from
- MeasuringU, 269 users of five US listing sites and 49 think-aloud sessions (2022): listings that were wrong or no longer available were the main damage to trust; all five sites had problems with filters; how well a property is represented, the quality of photos and information about the neighbourhood were among the strongest drivers of the rating. https://measuringu.com/real-estate-benchmark-2022/ One country and a self-reported part: check it in the target market.
- Berrypicking (Bates, 1989) describes the search well: the question changes with what people see, so that saved searches, notes and comparison matter as much as the first filter.

## Doing research in this field
Recruit by stage (looking, moving, living, leaving) and by role, and include people who were refused a home. Couples and families decide together: interview the household as well as the person who holds the phone. Never take a real address, a tenancy contract or identity papers into a recording. A tenant may fear their landlord: keep the commissioning party out of reach of single statements, and say so in the consent.

## Law and regulation (starting points for searching; risks for legal to confirm, never findings)
- **Equal access to housing.** US: the Fair Housing Act covers advertising, targeting, screening and steering. In April 2026 the housing department withdrew eight guidance documents, among them the one on digital advertising (https://infobytes.orrick.com/2026-04-10/hud-withdraws-eight-fair-housing-guidance-documents-as-part-of-deregulatory-review/); the Act itself was not withdrawn, and state law can go further. UK: Equality Act 2010. EU: directives on equal treatment and national law.
- **Full price in the advert.** US: the federal fee rule of 2025 covers short stays and live-event tickets, not long-term rent; the FTC began a step towards a rule on rental fees in January 2026, and states such as Colorado (since 1 January 2026), Massachusetts, Virginia and Minnesota have price rules of their own (https://www.arnoldporter.com/en/perspectives/advisories/2026/02/ftc-prioritizes-hidden-fees-in-housing-rental-markets-amidst-broader-state-scrutiny-of-junk-fees?pdf=1).
- **UK (England), private renting.** Renters' Rights Act 2025, main changes since 1 May 2026: an advert states one rent, not a range, and higher offers must not be invited or accepted; at most one month of rent in advance, after signing; no refusal because of children or benefits; new tenancies are periodic (https://www.gov.uk/guidance/renters-rights-act-overview-for-tenants · https://www.gov.uk/guidance/renting-out-your-property-guidance-for-landlords-and-letting-agents/rental-bidding-a-guide-for-landlords). Also the Tenant Fees Act 2019 and deposit protection.
- **UK, information in listings.** The guidance on material information was withdrawn in 2025; the duty not to leave out what a buyer or tenant needs stands in the Digital Markets, Competition and Consumers Act 2024 (https://www.propertymark.co.uk/resource/material-information-guidance-withdrawn-as-the-digital-markets-competition-and-consumers-act-takes-over.html).
- **UK (England), repairs in social housing.** Awaab's Law: emergency hazards within 24 hours; significant damp and mould investigated within 10 working days and made safe within 5; more hazards since 30 November 2026 (https://england.shelter.org.uk/professional_resources/news_and_updates/whats_changing_under_phase_2_of_awaabs_law).
- **EU.** Energy performance indicator and class stated in online and offline adverts, search portals included (Directive (EU) 2024/1275, Article 20(4); to be in national law by 29 May 2026: check each member state). Short lets on platforms: registration numbers under Regulation (EU) 2024/1028, applying since 20 May 2026. GDPR; the European Accessibility Act where a contract is concluded online with consumers.
- **US, buying.** Since August 2024 the practice rules of the national agents' association ask for a written agreement with a buyer before a tour, live virtual tours included (https://nar.realtor/sites/default/files/2024-10/nar-settlement-faq-2024-10-29.pdf). RESPA and TILA for loans and settlement costs; FCRA for tenant screening.
- **Entry systems.** Example: the Tenant Data Privacy Law of New York City asks for express consent, the least data, and destroying authentication data within 90 days, and forbids using it to evict or harass (https://www.nyc.gov/site/hpd/services-and-information/tenant-data-privacy-law.page). Biometric data is a special category in many countries.
- **India:** Real Estate (Regulation and Development) Act 2016; the registration number of the project belongs in its advertising (https://rera.ap.gov.in/RERA/Views/AdvertisementGuidelines.aspx). **China:** the Housing Rental Regulations, in force since 15 September 2025; brokers inspect a home before they list it and show their prices (https://english.www.gov.cn/policies/latestreleases/202507/21/content_WS687e2340c6d0868f4e8f4510.html). **Gulf:** advertising permits, for example that of the Dubai Land Department (https://dubailand.gov.ae/en/eservices/request-a-real-estate-permit).

Sources checked December 2026.

## Vocabulary
Listing, viewing, offer, reservation, deposit (held and returned) against fee (kept), service charge, tenancy, lease, handover, inventory, arrears, common area, owners' association, work order, access pass. The same word can mean different law in two markets ("deposit", "freehold", "net area"): define it where it first appears.

## Applying it by type of work
- Research and personas: separate the one who looks, the one who pays and the one who will live there.
- Strategy and prioritisation: hazards, access to the home and money are fixed constraints; convenience features come after them. Measure trust in listings before the number of enquiries.
- Design and IA: finding a home and living in it are two modes with different main tasks. After moving in, bills, repairs, visitors and documents come first, and adverts for other homes do not.
- Experiments: never test a variant that hides a cost, invents demand, or shows different homes or prices by a protected characteristic or a stand-in for it.

## What a specialist must still check
Housing, consumer and equality law of the market; licence and advertising permits; handling of deposits and client money; data protection for screening, cameras and entry logs; fire safety and escape.

## In the report
Say that the property pack was applied through its domain brief and that the pack has no checks specific to the skill that was run.

---

## File: `references/xnm-abnormal-case-finder.md`

# Abnormal Case Finder: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Situation dimensions: property values
| Dimension | Examples of abnormal values |
|---|---|
| V1 Product state | Home let while the user fills in the application; listing withdrawn, doubled or copied by a fraudster; price changed after saving; agent has left the firm |
| V2 Power | Power cut at gate, lift and intercom; phone empty in front of the door |
| V3 Connectivity | No network in basement garage, lift or stairwell; entry system cut off from its server |
| V5 User / profile | Separated couple with one account; subtenant; tenant who died; owner abroad with a stand-in; one person who is owner here and tenant there; resident under guardianship; guest without a smartphone |
| V6 Data | Two flats with the same number in two blocks; address without a house number; size in another unit; meter replaced in the period; negative balance; 0 as "price on request" |
| V7 Time | Moving in and out on one day; contract ends on a holiday; pass that crosses midnight or the clock change; report at 3 a.m.; viewing in another time zone |
| V8 Concurrency | Two applicants accept at once; two people of a household report the same leak; one shared room booked twice; payment made while a reminder goes out |
| V10 Language & region | Resident who does not read the language of the building notice; contract valid only in one language; number of rooms counted differently |
| V13 Safety & security | False landlord asks for a deposit; somebody uses a pass after a separation; courier code passed on; protection order against a former partner; caretaker enters without notice |
| V14 Building | Lift out of order with a wheelchair user on the ninth floor; gas or water shut off; evacuation; contractor does not come; repair declared done and not done; responsibility disputed between owner, tenant and association |

Ask in every flow: what if the relationship ends (sold, moved, separated, evicted, died) while this is still running?

---

## File: `references/xnm-accessibility-review.md`

# Accessibility review: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| PROP-AX-01 | Accessibility of the home itself (step-free, door width, lift, bathroom) can be filtered and is stated as measured, as "said by the lister" or as not known; "not known" is never shown as "no" or "yes" | C |
| PROP-AX-02 | Everything on the map can be done in the list: area, distance, choice, comparison | C |
| PROP-AX-03 | Photos and floor plans have a text that helps to decide (rooms, their order, light, steps), not "image 7" | M |
| PROP-AX-04 | Door, intercom and lift work for people who do not hear, see, speak or reach high: light and sound together, enough time, a second way | C |
| PROP-AX-05 | Contracts, bills and notices are readable by screen reader, or there is a text version with the same content | M |
| PROP-AX-06 | An emergency can be reported without speaking and without writing | C |

Levels are a starting point: raise to C where the problem blocks a task for some users.

---

## File: `references/xnm-cognitive-walkthrough-goms.md`

# Cognitive Walkthrough & GOMS: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Personas for the walkthrough: a first-time tenant who does not know the terms; two people who decide together on two phones; a resident with wet hands and water on the floor; a guest at the gate with bags and no app; a manager on the telephone.
- Ask at each step with money or a signature: does the person know whether this binds them, and to what?
- Do not count away the steps that show the total cost, check who the other side is, or confirm a pass. Count steps down for the repeated work: another viewing, the monthly payment, the same guest every Friday, the manager's next case.
- Model the entrance in seconds: phone out, unlock, app, pass, door. If a key is faster, say so.

---

## File: `references/xnm-design-benchmark-research.md`

# Design Benchmark Research: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Targets
National listing portals, portals run by agents, platforms for direct letting, developers' sites, resident and building apps, tools for property managers, public registers of prices, energy and permits. Compare inside a market first: who pays, what must be shown, and what "rent" includes differ by country. Two examples from outside help: marketplaces for used cars (trust in a single item) and parcel services (state and time of a visit).

## Sources
Store pages and release notes, public help pages, open listings, regulators' guidance, consumer organisations, complaint boards of residents, published benchmarks such as the MeasuringU study named in `references/domain-brief.md`. Resident apps mostly sit behind a contract: say what could not be seen, and do not enter with somebody else's access or send false enquiries to real agents.

## Extra profiling criteria
State and age of a listing; place where the total cost first appears; label of paid placement; map and list; saved and shared homes; what is asked in the first enquiry; protection against fraud; emergency route; states of a repair; visitor pass without an app; what happens on moving out.

## Law and standards by market
The section "Law and regulation" of `references/domain-brief.md`.

---

## File: `references/xnm-design-build-parity.md`

# Design–Build Parity: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Compare with live-like data: long addresses, a home without photos, 60 photos, a price on request, a home that is gone.
- PAR-02: a compulsory cost, a state of a listing or an emergency number that is missing or different in the build is C.
- Check gate, intercom and lift screens on the device and in the light of the place, by day and by night, not only on the phone.
- Use invented homes and people; blur house numbers, number plates and faces in captures of real buildings.

---

## File: `references/xnm-design-critique-session.md`

# Design Critique Session: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Have somebody in the room who answers for the weaker side (tenant, applicant, resident), and somebody from operations who takes the calls at night, or record that neither was there.
- The goal names the role, the stage of the move and what is at stake: money, access, a hazard, a decision about a person.
- Bring one true-to-life bad listing and one bad day (leak, lock-out, arrears) and hold the design against both.
- Ranking: safety and access, then fair treatment, then truth and total cost, then privacy, then convenience.

---

## File: `references/xnm-design-system-lint.md`

# Design System Lint: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| PROP-DS-01 | Components exist for price with its period and what it includes, home card, state of a listing, cost breakdown, repair with its state, visitor pass, notice by urgency | M |
| PROP-DS-02 | The states available, under offer, let and withdrawn differ by text and form, in list, map and detail alike | M |
| PROP-DS-03 | The colour of a danger notice is used for nothing else, neither "new" nor "price reduced" | M |
| DS-11 | Symbols for lift, step-free, parking, pets and furnished come from one set and have a text beside them | m |

---

## File: `references/xnm-form-design.md`

# Form Design: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Forms of this field
Enquiry, viewing, rental application, offer, repair report, meter reading, visitor registration, moving out.

## Checks
| Code | Check | Level |
|---|---|---|
| FMD-15 | Conditions that exclude (income multiple, start date, number of people, pets) stand before the application and before any document is uploaded or fee paid | C |
| FMD-01 | An enquiry asks for name, contact and message. Income, employer and identity papers belong to a later step and only for those who apply | C |
| PROP-FMD-01 | Two or more people can fill in one application, each their own part, without seeing the papers of the other | M |
| PROP-FMD-02 | Documents: accepted kinds, what to black out, who reads them, when they are deleted; an alternative for people without payslips (self-employed, students, newcomers) | C |
| PROP-FMD-03 | A question on family, origin, religion, health or pregnancy is not asked; where an answer helps the applicant (accessible flat, support), it is optional and says why | C |
| PROP-FMD-04 | A repair report can be sent with one photo and one sentence; the category is suggested, never a condition for sending | M |
| PROP-FMD-05 | A meter reading shows the last value and its picture, warns of an implausible jump and lets it pass with a photo | M |

---

## File: `references/xnm-heuristic-evaluation.md`

# Heuristic Evaluation: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Set A: check questions for property
| # | Check question |
|---|---|
| N1 | Is it clear whether a home is still available, a viewing confirmed, a repair assigned, a payment received? |
| N2 | Are contract and building terms in words a first-time tenant understands, and with the meaning they have in this market? |
| N3 | Can an application, an offer or a visitor pass be withdrawn, and does the product say from when it cannot? |
| N5 | Are payments to the wrong person, an expired pass and a reservation by mistake made hard? |
| N6 | Does the product keep what was seen, visited and decided, over weeks and between two people? |
| N10 | At night with water coming in: is the number to call on the first screen, and does it work without signing in? |

## Set D: heuristics of the field
| # | Heuristic |
|---|---|
| D1 | The listing is a promise: true, current, complete, and signed by somebody |
| D2 | The whole cost: to move in, each month, on leaving |
| D3 | Everybody sees the same homes at the same terms |
| D4 | The weaker side is not left alone: a tenant, an applicant, a buyer of a home not yet built can check, object and leave |
| D5 | A home is private: who lives there, when, and with whom is shown to nobody without need |
| D6 | The door opens: no person is locked in or out by a phone, a network or a contract dispute |
| D7 | One household, several people: what one saved, paid or reported, the other can find |

## Severity
Level 4: somebody can be locked in or out, a hazard report can get lost, money can go to somebody not verified, a compulsory cost is hidden, or a person is sorted out by a protected characteristic.

---

## File: `references/xnm-mobile-app-audit.md`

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

## File: `references/xnm-persona-jtbd.md`

# Persona & JTBD: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Starting personas (provisional; verify with research in the market)
| Code | Group | Points to watch |
|---|---|---|
| P1 | First-time buyer | Does not know the steps, fears the hidden cost and the mistake that cannot be undone |
| P2 | Tenant under pressure | Many applications, quick answers needed, open to fraud and to unfair terms |
| P3 | Family that moves | School, commute and size decide; two adults compare on two phones |
| P4 | Newcomer or person without local papers | No credit history, other language, often refused without a reason |
| P5 | Seller or landlord with one home | Seldom does this, wants certainty about people and payments, does not know the duties |
| P6 | Agent or building manager | Hundreds of cases, telephone in hand, lives on lists and exceptions |
| P7 | Resident with everyday needs | Opens the app twice a month: bill, parcel, visitor, repair |
| P8 | Older resident or resident with a disability | Lift, light, door and heating are conditions of staying, not comfort |
| P9 | Caretaker or contractor | Gloves, ladder, poor network, needs address, access and the fault in one view |

## Job story example
"When water comes through the ceiling and nobody answers the office number, I want to know that somebody is on the way and what I should turn off, so that the damage stops and I am not blamed for it."

## Journey map
Stages: think of moving / look and compare / view / apply or offer / sign and pay / move in / live / something breaks / renew, change or leave. Mark where the person is handed on (portal, agent, landlord, notary or lawyer, bank, building manager) and what gets lost there. The end of the journey (deposit, data, passes) is the stage most often forgotten.

---

## File: `references/xnm-persuasive-design-review.md`

# Persuasive design review: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| PROP-PD-01 | "Five people are looking at this home" and "last chance" are true, current and about this home; otherwise they are left out | C |
| PROP-PD-02 | Applicants are not led to offer more than the advertised rent, or to compete without knowing the terms; in some markets this is forbidden | C |
| PROP-PD-03 | A price anchor ("before", "market value") names its date and basis | M |
| PROP-PD-04 | Loan, insurance, mover or furniture is not preselected and is not presented as a condition of the home | C |
| PROP-PD-05 | The product says whom the agent works for and what they earn from the person's choice | M |
| PROP-PD-06 | No pressure to sign, to waive a survey or to pay a reservation in the same session; there is a way to take the papers home | C |
| PROP-PD-07 | Reminders of arrears inform and offer a way; they do not shame, threaten or show the debt to others | C |

Levels are a starting point: raise to C where the claim is false, the exit is blocked, or the person is in a vulnerable situation.

---

## File: `references/xnm-review-orchestrator.md`

# Review Orchestrator: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
Listing portal, app for seekers, agent and landlord tools, resident app, screen at gate, intercom and lift, paper notice, message and email, telephone at night.

## Chains
- Ask first: finding a home, living in it, or managing it? A review of all three at once finds little in each.
- Before an audit of a portal: five listings through PROP-LST-01 to 08. If the content is not true, the interface is not the first problem.
- For a resident app: `xnm-abnormal-case-finder` with this pack, then the audit.

## Topics triggered by what the inventory finds
| Seen in the design | Add |
|---|---|
| Listings, map, filters | groups LST, FND · `xnm-search-ux-review` |
| Application, scoring, documents | groups APP, FMD · `xnm-form-design` · `xnm-privacy-pack` · `xnm-legal-pack` |
| Reservation, deposit, payment | groups CTR, BILL · `xnm-persuasive-design-review` · `xnm-fintech-pack` |
| Doors, visitors, cameras | group ACC · `xnm-privacy-pack` |
| Heating, light or alarm in the home | `xnm-smart-home-pack` |
| Repairs, notices | groups REP, COM · `xnm-notification-design` |

## Merge order
Danger and access, then unequal treatment, then money and truth of the listing, then privacy, then task blockers.

---

## File: `references/xnm-review-publisher.md`

# Review Publisher: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Labels: `safety-access`, `equal-treatment`, `cost-transparency`, `listing-quality`, `privacy`. A finding on access or hazards also goes to the person who runs the building; one on listing content goes to those who publish it, not only to design.
- Captures: no real address, name, face, number plate or contract. A floor plan together with an address is personal.
- Points on law go to legal as open questions, with the market named.

---

## File: `references/xnm-rtl-ltr-bidi-review.md`

# RTL / LTR / Bidi Review: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Must not mirror
Floor plans, maps, photos and virtual tours: a mirrored floor plan is another flat. Compass, street and block numbers, plot numbers, access codes and meter readings stay left to right.

## Checks
| Code | Addition | Level |
|---|---|---|
| BIDI-02 | A floor plan, a map or the arrow to an entrance is mirrored | C |
| BIDI-04 | Address, flat number, access code, or price with currency and period is reordered in a mixed string | C |

---

## File: `references/xnm-search-ux-review.md`

# Search UX Review: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## What is special
People do not look for a known item. They trade location against price against size, and change the question while they look. The search is right when it shows the trade, not when it returns few results.

## Checks
| Code | Check | Level |
|---|---|---|
| SRX-08 | No results names the one or two filters that exclude most, with the number of homes each would bring back | M |
| SRX-09 | Price filters use the total each month or the full price, and say which; a home without a value for a filter ("pets: not stated") is not dropped in silence | C |
| SRX-10 | The default order is explained; paid placement and the portal's own homes do not pass as "best match" | M |
| SRX-15 | Sponsored homes are labelled in the list and on the map | M |
| PROP-SRX-01 | Place can be entered as people think of it: district, street, school, station, travel time to work, an area drawn on the map; every one of them has a way without a map | M |
| PROP-SRX-02 | A saved search says what it watches and how often it reports; price change, new home and home gone are different messages, and it ends by itself after a stated time or on one tap | M |
| PROP-SRX-03 | Similar homes offered instead are marked with what differs ("40 more each month, 10 minutes further") | m |
| PROP-SRX-04 | The same home published by several agents is joined, or marked as the same home, with both prices visible | M |
| PROP-SRX-05 | Suggestions and filters contain no criterion that sorts by a protected characteristic; figures on crime, schools or population carry source and date and are not turned into one score | C |

---

## File: `references/xnm-spec-traceability.md`

# Spec Traceability: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Add a column for the market rule behind a requirement (compulsory fact, fee limit, time to repair) with its source and the person who confirmed it; a rule with no screen is C.
- Trace every compulsory cost to the first screen that shows it, and every pass to the screen that withdraws it.
- TRACE-06: the state list adds home gone, price changed, person not verified, pass expired, no network at the door, nobody has reacted, contract ended.

---

## File: `references/xnm-spec-writer.md`

# Spec Writer: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Sections to add
- **Listing data:** for each field the source, who may change it, how it is checked, how old it may be, and what is shown when it is missing. The life of a listing from draft to archived, with who is told at each change.
- **Costs:** each cost with its kind (compulsory, optional, returned), time, payer and the place where it first appears.
- **Roles and homes:** person, household, home, contract and building as separate things; one person with several homes and roles; what happens to each at the end of a contract.
- **Repairs:** classes of urgency with examples, time to answer and to repair, who is on call, how it goes up when time runs out.
- **Access:** kinds of pass, validity, withdrawal and how fast it takes effect, behaviour without network and power, what is logged, for how long, who sees it.
- **Selection of applicants:** criteria, order, who decides, record of the reason, and how a decision is questioned.

## Rules
- No requirement leaves the reading of a law (deposit limits, notice, compulsory facts in a listing) to design or development: it cites the approved source and market.
- "In real time" is a number: how long after a home is let may it still be shown?

---

## File: `references/xnm-translation-check.md`

# Translation Check: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| L10N-05 | Size, currency, count of rooms and naming of floors (ground, first) follow the market of the home, not the language of the reader; a conversion stands beside the original | C |
| PROP-L10N-01 | Contract and legal terms keep the local term beside the translation, and say which language version is valid | C |
| PROP-L10N-02 | Danger notices and instructions in an emergency exist in the languages really spoken in the building and are checked by a person | C |

---

## File: `references/xnm-ui-pixel-qa.md`

# UI Pixel QA: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| PX-08 | Price, period, currency, address or time of an appointment is never cut off or separated from its unit | C |
| PX-07 | On the map, price markers that lie on each other are grouped, and none covers the own position or the controls | M |
| PX-11 | Photos of a home are cropped, never stretched: a stretched room is a false statement on its size | M |
| PROP-PX-01 | A home card holds the longest address, a seven-digit price and three labels without pushing the state of the listing out of view | M |

---

## File: `references/xnm-usability-test-plan.md`

# Usability Test Plan: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Recruit by stage and role: people who moved in the last six months, who are looking now, who have lived in a managed building for a year, plus agents or managers if they share the flow. Include somebody who decides together with another person, and test one session with both.
- Use an invented city district with 30 to 50 plausible homes, with planted trade-offs and two false notes (a home that is gone, a fee that appears late). With five sample homes nobody searches the way they do in life.
- Tasks to cover: find a home for a given household and defend the choice; tell what it costs to move in and each month; book and move a viewing; spot the false listing; report a leak at night; let a guest in while away; understand a bill that has risen; move out.
- Measures: named total cost against true total cost, false listings recognised, time until an emergency reaches a person, comprehension of what is binding (the participant explains it in their own words).
- At the entrance test in place: bags in hand, rain, glare, an empty phone, a guest who does not know the building.
- Never use a participant's own contract, address or papers. Do not play an eviction or arrears with somebody who may be living through one.

---

## File: `references/xnm-use-case-writer.md`

# Use Case Writer: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Template fields
```
Primary actor: Seeker | Buyer | Tenant | Owner | Landlord | Agent | Building manager | Contractor | Guest | System
On behalf of: household member, absent owner, person under guardianship   <- and how the right to act is shown
Home: listing | reserved | let or sold | occupied | notice given | empty
Money: amount, who holds it, when it is returned
Access: which doors, whom, from when to when, who can withdraw it
```

## Writing rules
- A use case with money or a contract names the point from which it binds, and how to get out before and after it.
- A use case with a door has a flow for no phone, no network and no power.
- Exception flows cover: home gone, person not verified, two people decide differently, nobody reacts in time, relationship ended.

## Review
| Code | Addition | Level |
|---|---|---|
| UC-02 | A repair, access or payment use case without a flow for "nobody reacts" and a named person who then has to | C |
| PROP-UC-01 | It is not stated for which home, in which role, and on whose behalf the actor acts | C |

---

## File: `references/xnm-ux-metrics-heart.md`

# UX Metrics (HEART): property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## HEART signals
| Dimension | Suggested signals |
|---|---|
| Happiness | "The home was as shown", asked after a viewing; satisfaction after a repair is closed |
| Engagement | Homes compared and shared, notes, viewings; not time in the app |
| Adoption | Residents who used bill, repair or visitor pass once in the first 60 days, split by age and language |
| Retention | Before the move: return in the same search. After it: use when there is an occasion. Leaving after a home was found is success |
| Task success | Enquiries answered, viewings that took place, repairs closed without being reopened, guests let in at the first try |

## Measures the field requires
- Truth of listings: share that was no longer available or differed at the viewing; hours until it was taken down.
- Difference between the cost shown first and the cost in the contract.
- Fairness: answers, refusals and waiting time compared between groups, where the law allows collecting it; otherwise tests with matched enquiries, planned with legal.
- Time from an emergency report to a person, by hour of the day. The median hides the night: report the slowest tenth as well.
- People locked out, passes still valid after moving out, fraud reports for each 1,000 enquiries.

The number of enquiries alone rewards listings that are too good to be true.

---

## File: `references/xnm-ux-writing.md`

# UX Writer: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the references of every `xnm-ux-writing` skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
Listing, message, email, contract summary, bill, notice in the lift, intercom, telephone script. A notice in the stairwell is read by guests and neighbours: no names, no flat numbers, no debts.

## Checks against real conditions
- Requested is not confirmed; reserved is not bought; received is not assigned; assigned is not on the way.
- "Available", "free" and "included" are statements of fact: name date and scope, or leave them out.
- "Deposit" only for money that can come back. What is kept is a fee.
- Never word a listing by the wished-for tenant ("ideal for a young couple", "no children"); describe the home.
- In danger: first what to do, then what happened, then who is coming.

## Risk level 1 strings
Besides the general kinds: costs and conditions, what is binding, notice periods, hazard and evacuation texts, refusals, arrears, entry into a home, consent to cameras and logs.

## Copy guide additions
- Always the period with the price: "1,150 a month, heating included".
- Facts before adjectives: "south-facing, second floor, no lift" instead of "charming".
- Say who does the next step and by when: "The caretaker calls you before 6 p.m. today."
- A refusal is short, respectful and gives the reason that can be given, with the way to object.

## Vocabulary
| Term | Plain wording |
|---|---|
| Service charge | Monthly payment for the shared parts of the building |
| Arrears | Rent that has not been paid yet |
| Inventory | List of what is in the home and its condition on the day you move in |
| Periodic tenancy | A tenancy without an end date |
| Work order | The repair job |

## Law
The section "Law and regulation" of `references/domain-brief.md`.

---

## File: `references/xnm-web-audit.md`

# Web Audit: property pack

Additions for property products (listing portals, buying and renting, agents' and landlords' tools, resident and building apps). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `PROP-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Listing portals, agents' and developers' websites, landlord and tenant portals, resident portals, back offices for letting and building management.

## Checks
The app file's groups LST, FND, VIEW, APP, CTR, BILL, REP, ACC and COM apply to the web with the same codes. The web adds:

| Code | Check | Level |
|---|---|---|
| PROP-SEO-01 | A page of a home that is gone says so at once and offers similar homes; it does not collect enquiries as if it were available | M |
| PROP-LEAD-01 | An enquiry form says who gets the data (this agent, several partners, a lender) before it is sent; reading price, size or floor plan needs no telephone number | C |
| PROP-DEV-01 | For a home not yet built: what is planned and what is agreed are told apart, with the date of completion, who is responsible, the permit or registration number and what happens on delay | C |
| PROP-CALC-01 | A cost or loan calculator shows its assumptions, can be changed, includes charges and taxes, and is called an estimate; it is not an offer of a loan | M |
| PROP-VAL-01 | An estimated value shows a range, its date and its basis, and how to correct facts about the home | M |
| PROP-TOUR-01 | A virtual tour or a video has a static alternative (photos, floor plan, text), starts on request and works by keyboard | M |
| BOOK-01 | The list is complete without the map; distance is given as travel time to a place of the user's choice, not only as a straight line | M |
| COM-01 | The total to move in and the total each month are shown on the listing and stay the same up to the contract | C |
| PROP-PERM-01 | In the back office agent, landlord, manager, caretaker and contractor each see what their job needs; a contractor sees the job and the contact, not the file of the tenant | C |

## Law
The section "Law and regulation" of `references/domain-brief.md`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
