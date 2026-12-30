# Domain brief: smart home pack

This file is the pack's fallback. A general skill that has no file of its own in this pack (for example an interview guide, a roadmap, an ideation session, an information architecture) reads this brief and applies it. Scope: smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home).

## People and roles
The person who chose and installs the devices, the others in the household who never asked for them, children, older relatives, guests, a cleaner or carer with a key, a flatmate, a landlord or manager who supplied the devices, the next owner of the home, an installer, a neighbour whose door is in the picture of a camera. The account holder and the people affected are rarely the same.

## Contexts and moments that matter
Most use is a glance, a switch, a word across the room, with hands full or in the dark. Trouble comes when nobody expects it: the network is down, the heating is cold at 5 a.m., an alarm sounds at night, somebody stands in front of a lock with an empty phone, a couple separates, a maker ends the service. A device stays for ten years or more; the phone that controls it is replaced several times.

## Sensitive data
Presence and absence, sleep, voices, pictures of rooms and visitors, who opened which door and when, energy use (which shows habits), health signs from sensors, the plan of the home. Data concerns people who agreed to nothing.

## Research evidence to start from
- Geeng and Roesner, CHI 2019, 18 people in homes with several users: the one who selects and installs holds knowledge, access and control, the others depend on that person. The authors recommend controls without the app, set-up for the whole household, a mode for visitors and easy removal of old accounts.
- Zeng and Roesner, USENIX Security 2019, a month in seven households: people tried fine-grained rights and went back to the simplest setting; trust mattered more than restrictions; voice went around the access control. https://files.usenix.org/s3fs-public/cdn/sec19-zeng.pdf So: few roles with good defaults, not a table of rights.
- Yang and Newman, UbiComp 2013, 23 people with a learning thermostat: they could not tell why it acted, it learned from exceptions, and they worked around it. Proposals: mark an exception, explain in small pieces where the thing happens. https://www.mwnewman.people.si.umich.edu/fulltext/ubicomp2013-learningtherm.pdf
- Huang and Cakmak, UbiComp 2015, and Brackenbury and others, CHI 2019 (153 participants): people mix up events ("when it starts to rain") and states ("while it rains"), and foresee wrongly what a rule with a fault will do. https://par.nsf.gov/biblio/10106413
- Alshehri, Ben Salem and Ding, 2020: devices as a means of control by a violent partner; access of former users that cannot be withdrawn reliably is the core. https://arxiv.org/pdf/2008.06612 Advice services warn that locking somebody out can make them more dangerous: https://www.techsafety.org/smart-home

The samples are small and mostly from North America, with many keen users. Use them as questions for your own homes.

## Doing research in this field
Go into homes, and speak with those who did not install anything, alone as well. Test for weeks: the first day shows set-up, the fourth week shows what was switched off. Get consent from everybody in reach of a sensor, guests included. Do not let a test depend on real heating, locks or alarms without a second way. Have a plan for the case that a session shows control or violence in a relationship.

## Law and standards (starting points for searching; risks for legal and product safety to confirm, never findings)
- **EU, security:** Cyber Resilience Act, Regulation (EU) 2024/2847: makers report exploited weaknesses and severe incidents since 11 September 2026; the main duties apply from 11 December 2027 (https://commission.europa.eu/news-and-media/news/safer-and-more-secure-digital-products-2026-09-11_en). Radio equipment: the security requirements under Delegated Regulation (EU) 2022/30.
- **EU, data:** Data Act, Regulation (EU) 2023/2854: products placed on the market from 12 September 2026 give users access to their data by design; what data arises and how to reach it is told before the contract (Article 3; https://www.matheson.com/insights/the-data-act-access-by-design-requirement-comes-into-force/). GDPR; the exception for private households does not cover the maker, and a camera towards the street can fall outside it.
- **UK:** product security regime since 29 April 2024: no universal default passwords, a contact for security issues, and the minimum period of security updates published (https://www.gov.uk/guidance/regulations-consumer-connectable-product-security). The data protection authority published guidance on consumer connected products in June 2026, with sections on several users, children and information on small or missing screens (https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/online-tracking/guidance-for-consumer-internet-of-things-products-and-services/).
- **US:** the Cyber Trust Mark is a voluntary label and was not yet in operation in November 2026 (https://www.cooley.com/news/insight/2026/2026-11-10-fcc-advances-us-cyber-trust-mark-program). State laws on connected devices, recording of conversations and biometric data; COPPA for voice and video of children.
- **India:** DPDP Act. **China:** PIPL, rules on data and cameras. **Gulf:** radio approval and, in several states, rules on private cameras.
- **Standards:** ETSI EN 303 645 (basic security of consumer devices, among it deletion of user data and working on when the network fails); IEC 60335-1 for household appliances: safe operation does not rest on remote communication, and the control at the appliance comes first (https://www.ul.com/services/iec-60335-1-ed-6-annex-u-cybersecurity-requirements-connected-appliances); product and building rules for smoke and carbon monoxide alarms, locks on escape routes, gas and powered doors; the Matter standard for set-up and sharing between systems (version 1.6, June 2026: https://csa-iot.org/newsroom/press-releases/matter-1-6-enables-more-intuitive-setup-multi-ecosystem-experiences-and-context-driven-control/); WCAG for app and web.

Sources checked December 2026.

## Vocabulary
Device, hub or controller, room, scene (several settings at once), automation or routine (a rule that acts by itself), presence, home and away, local and remote, owner, member and guest, pairing, update, end of support. "Offline" can mean three things: the phone, the home or the device. Say which.

## Applying it by type of work
- Research and personas: the household is the unit; name the person who installs and at least one who does not.
- Strategy and prioritisation: working without network, removal of access and life after the end of support come before new device types.
- Design and IA: order by room and by what people do, not by brand or radio. The wall switch stays the first interface.
- Experiments: never on alarms, locks, heat or access; energy savings are claimed only when measured against a baseline.

## What a specialist must still check
Electrical, fire and gas safety, escape routes, certification of alarms and locks, security testing, data protection for sound and picture, the installer's rules of the country.

## In the report
Say that the smart home pack was applied through its domain brief and that the pack has no checks specific to the skill that was run.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
