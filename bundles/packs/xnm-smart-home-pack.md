# xnm-smart-home-pack

> Smart home industry pack: what connected devices in a home (light, heating, locks, cameras, alarms, energy, automations, shared access) add to each general skill. Design checks only, no product safety approval. Loaded on top of a general skill when the request says --smart-home. Not for finding or renting a home or running a building (use xnm-property-pack), nor for robots that move (use xnm-robotics-pack). Not a skill to run alone.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Smart home pack

The general skills of this library are written for any industry. This pack holds what the smart home adds to them: connected devices in a home (light, heating and cooling, appliances, locks, cameras, alarms, energy, automations) and the apps, panels and voice that control them. It is not a skill to run on its own. Where the devices belong to a landlord or a building, or the product opens shared doors, take `xnm-property-pack` as well. Scope is global: where law differs by market, the domain brief names laws and regulators of the US, EU, UK, China, India and the Gulf as starting points.

## How to use it
1. Run the general skill the task calls for.
2. Open the file in this pack named after that skill (table below); if there is none, open `references/domain-brief.md` and apply it on top of the skill: extra inputs to ask for, extra checks and codes, vocabulary, law. Where the skill and the pack differ, the stricter one applies. Codes: a bare skill code in a pack file (`ACT-02`) is that same check in this field's wording, and replaces the skill's wording and level. A code with this pack's tag (`SMH-HH-03`) is the pack's own check and adds to the skill. Report each problem once. When two packs, or a pack and the skill, describe the same problem under different codes, report it once, cite every code, and keep the strictest level.
3. In the report, state that the smart home pack was applied.

Law stands in one place, the domain brief; the other files point to it. Legal points are risks for legal and compliance to confirm. Look up every law, date and threshold in the current source for the target market before it goes into a report.

## Files
| General skill | Pack file |
| --- | --- |
| `xnm-mobile-app-audit` | `references/xnm-mobile-app-audit.md` |
| `xnm-web-audit` | `references/xnm-web-audit.md` |
| `xnm-states-and-feedback-design` | `references/xnm-states-and-feedback-design.md` |
| `xnm-onboarding-design` | `references/xnm-onboarding-design.md` |
| `xnm-notification-design` | `references/xnm-notification-design.md` |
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

## File: `references/xnm-abnormal-case-finder.md`

# Abnormal Case Finder: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Situation dimensions: smart home values
| Dimension | Examples of abnormal values |
|---|---|
| V1 Product state | Device was moved to another room or house; put back to factory state by a child; belongs to a former owner; mounted upside down |
| V2 Power | Power cut and return (do all lights go on at 3 a.m.?); wall switch turned off so that the lamp is gone; battery low in frost |
| V3 Connectivity | Internet gone but home network there; router replaced; two networks; hub far away; maker's service down or closed for good |
| V4 Connected devices & OS | Two platforms with different rules for one lamp; radio standard not supported; permission withdrawn by an update of the phone |
| V5 User / profile | Guest without the app; child; person with dementia; flatmate leaves; owner dies; separated partner still in the account; cleaner once a week |
| V6 Data | Sensor stuck on one value; impossible temperature; clock of the device wrong; 200 devices; two called "lamp" |
| V7 Time | Clock change, sunset in the far north, holiday at another time zone, rule across midnight, command that arrives ten minutes late |
| V8 Concurrency | Two people set the heating against each other; a rule undoes what a hand did; voice reaches devices in two rooms; two rules in a circle |
| V9 System | Update fails half way; update removes a function; the new phone does not know the home |
| V11 Display environment | Panel in a dark bedroom; status light that disturbs sleep; glare on the panel in the hall |
| V12 Input | Wet, full or gloved hands; voice of a child, of the television, with an accent, of somebody who cannot speak |
| V13 Safety & security | Command from afar while a child stands at the oven or under the garage door; stranger shouts through the window to the voice assistant; code passed on; camera taken over |
| V14 Home | Animal sets off movement; party; long absence with frost; smoke from cooking; evacuation; moving out; tenant finds the landlord's devices |

For each automation ask three things: what if it does not run, what if it runs at the wrong time, and what if nobody is there to notice?

---

## File: `references/xnm-accessibility-review.md`

# Accessibility review: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| SMH-AX-01 | Every main function has at least two ways that ask for different abilities (touch and voice, button and app); none rests on speech alone or sight alone | C |
| SMH-AX-02 | Alarm and doorbell reach people who do not hear or do not see: sound, light, vibration, and connection to a person's own aids | C |
| SMH-AX-03 | States on the device are not told by the colour of one light alone; blinking has a text in the app and the guide | M |
| SMH-AX-04 | Tiles are read out with name, room, state and value, in that order; a change of state is announced without moving the focus | M |
| SMH-AX-05 | Sliders and colour wheels have steps, buttons or an entry of the value | M |
| SMH-AX-06 | Set-up can be done sitting, with one hand, without reading a tiny code and without a time limit, or somebody else can do it without taking over the account | M |
| SMH-AX-07 | Where a person depends on it, failure is planned with them: what works on, who is told, how to get help | C |

Levels are a starting point: raise to C where the problem blocks a task for some users.

---

## File: `references/xnm-cognitive-walkthrough-goms.md`

# Cognitive Walkthrough & GOMS: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Personas for the walkthrough: a guest in the dark hall; the member of the household who did not install it; a child; an older person with a tremor; the owner far away with a poor connection.
- Walk through each task twice, with and without the phone. If the second fails for light, heat or door, stop: that is the finding.
- Question on feedback: from where the person stands, can they see that it worked? In another room or away from home the interface is the only witness.
- Compare in seconds with the plain way: wall switch, key, dial. Phone out, unlock, find the app, wait, tap is mostly slower; the benefit then has to lie elsewhere (from afar, several at once, by itself).
- For automations model the time to repair too: how long until somebody finds which rule turned the light off?

---

## File: `references/xnm-design-benchmark-research.md`

# Design Benchmark Research: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Targets
Platforms that join devices, makers' own apps in the same category, systems fitted by installers, open systems run by enthusiasts, energy suppliers' apps, alarm services. Compare with the plain thing too: wall switch, key, thermostat with a dial. From outside help: remote control of vehicles (delayed, confirmed commands) and industrial control rooms (alarm by priority).

## Sources
Store pages with release notes and reviews by date (after an update, after an outage), public manuals and support pages, lists of certified products, forums of users, tests by consumer organisations, security advisories, status pages of services. The interface shows only half: buy or borrow the device, or say that behaviour was not seen.

## Extra profiling criteria
Time until first use; what works without network and account; how an unconfirmed state looks; roles and removal; guest access; how rules are worded, tested and explained; sign of recording on the device; alarm on device and phone; hand against rule; moving and selling; period of updates; subscription and what it locks.

## Technical constraints
Radio and range, battery devices that sleep and answer late, number of devices, states from several platforms, limits on running in the background on phones, platform rules for critical alerts, certification for alarms and locks.

## Law and standards by market
The section "Law and standards" of `references/domain-brief.md`.

---

## File: `references/xnm-design-build-parity.md`

# Design–Build Parity: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Compare with real devices or a simulator that delays, loses and contradicts; a demo home that always obeys proves little.
- PAR-02: a state that the build shows as sure and the design as "not confirmed" is C.
- Measure on the build: time from the tap to the answer of the control and to the confirmation, near and from afar.
- Compare app, panel, voice and light on the device for the same state at the same moment.
- Captures show an invented home: no real rooms, addresses, network names, serial numbers or pairing codes.

---

## File: `references/xnm-design-critique-session.md`

# Design Critique Session: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Have somebody there who lives with the product and did not install it, and somebody from product safety for heat, water, gas, doors or alarms; or record that neither was there.
- Hold the design against three evenings: everything works; the network is down; two people want different things.
- Ask of each "smart" function what the plain version does better, and what it costs those who did not ask for it.
- Ranking: danger to people, then access and being watched, then a true state, then control by hand, then comfort, then saving.

---

## File: `references/xnm-design-system-lint.md`

# Design System Lint: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| DS-07 | Device components have on, off, on its way, not confirmed, not reachable, run by a rule, needs care and danger as states | C |
| SMH-DS-01 | Danger, warning and "active" have tokens of their own; the colour for heating or "on" is not the one for danger | M |
| SMH-DS-02 | Setting and actual value have their own text styles and positions, the same for all devices | M |
| SMH-DS-03 | Panel and night modes exist: low light, readable from 2 to 3 metres, large areas | M |
| DS-11 | Symbols of device types and states come from one set; "locked" and "unlocked" differ by more than the bow of the padlock | M |

---

## File: `references/xnm-heuristic-evaluation.md`

# Heuristic Evaluation: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Set A: check questions for the smart home
| # | Check question |
|---|---|
| N1 | Is this the real state, how old is it, and who or what caused it? |
| N2 | Are things called as people in this home call them, not by model or radio? |
| N3 | Can one stop, override and undo at once, also something done by a rule? |
| N4 | Do app, voice, panel and wall switch use the same names, and do the same thing? |
| N5 | Is it hard to open the wrong door, to switch off heating in frost, to delete the home? |
| N7 | Is there a quick way for each day, and is it still understandable for a guest? |
| N9 | Does an error say what to do in the room, and not only that a server did not answer? |

## Set D: heuristics of the field
| # | Heuristic |
|---|---|
| D1 | The home works first: without network, phone, account and maker |
| D2 | No smart version is worse than the plain one: a light is not slower than its switch |
| D3 | Everybody who lives here counts, not only the one who installed it |
| D4 | It acts little by itself, says why, and gives way to the hand |
| D5 | Watching is visible to those who are watched |
| D6 | Access can be taken back, wholly and at once |
| D7 | Danger is told by the device, not by the cloud |
| D8 | It lasts: moving, selling, a new phone and the end of the maker's service are designed |

## Severity
Level 4: danger is not told or shown wrongly, a door state is false, somebody can be locked in or out, a former user keeps access, or somebody is watched without being able to see it.

---

## File: `references/xnm-mobile-app-audit.md`

# Mobile App Audit: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Apps, panels and voice for devices in the home: light, heating and cooling, blinds, plugs and appliances, locks and doorbells, cameras, alarms and sensors, energy (solar, battery, charging point), and the platforms that join them. Not covered: robots that move through the home (`xnm-robotics-pack`; take both when a robot is part of a scene, a rule or the shared access), medical devices (`xnm-health-pack`), and the building around the flat (`xnm-property-pack`). If the devices belong to a landlord or a building, take both packs.

## Inputs to ask for
- List of device types with the worst thing each can do when it acts wrongly, late, or not at all.
- What works locally, what needs the maker's servers, how a state comes back, and after how long it counts as old.
- Who lives with it: owner, members, guests, children, landlord; how each gets and loses access.
- Which other systems can control the same device (voice, another platform, wall switch).
- Period of security updates, and what still works after it.

## Checks
| Code | Check | Level |
|---|---|---|
| SMH-STA-01 | What is shown is the state reported by the device, not the command sent: sent, confirmed and failed differ, and a value without recent contact carries its age | C |
| SMH-STA-02 | "Locked", "closed", "off" and "armed" appear only after confirmation by a sensor; without it the text says "not confirmed", with a way to check | C |
| SMH-STA-03 | A change made at the switch, by voice, by a rule or by somebody else appears in the app without reloading | M |
| SMH-STA-04 | It says which link is broken: this phone, the home network, the hub, the device or the service, and what still works | M |
| SMH-CTL-01 | Light, heating, lock and alarm can be operated without phone, account or network, by a person who has never seen the app | C |
| SMH-CTL-02 | The most frequent controls are reached in one or two actions and answer at once; when the device needs longer, the control shows that it is on its way | M |
| SMH-CTL-03 | Setting and actual value are told apart ("set to 21, now 18"), with the time expected where it is known | M |
| SMH-CTL-04 | Acting on several devices names them, says which one did not follow, and does not call the whole done | M |
| SMH-SAFE-01 | What can burn, flood, crush or let somebody in (oven, heater, water valve, garage door, lock) needs more than one tap from afar, shows the state on site where it can, and offers "stop" at once | C |
| SMH-SAFE-02 | A smoke, gas or carbon monoxide alarm sounds by itself, without app and network; the app says where, what to do first and whom to call, and does not make silencing the first action | C |
| SMH-SAFE-03 | Nobody can be locked in: from inside every door on the escape route opens by hand, whatever a rule or an app says | C |
| SMH-SAFE-04 | Cooling, freezing and overheating have limits that no scene, rule or saving mode can pass (frost, children, animals, medicine in the fridge) | C |
| SMH-SAFE-05 | A sensor with an empty battery, without contact or past its life says so in time, and never looks like "all is well" | C |
| SMH-AUT-01 | A rule reads as a sentence with when, only if, then and how it ends; events and states are told apart in words ("when it gets dark", "while it is dark") | M |
| SMH-AUT-02 | Before saving, the rule says what it would have done in the last days, or can be tried out; conflicts and loops with other rules are named | M |
| SMH-AUT-03 | For everything that happened by itself: what, when and why ("lights off: nobody moved for 20 minutes"), with "undo" and "not like this again" where one sees it | M |
| SMH-AUT-04 | The hand goes before the rule: after somebody acts by hand the automation waits, and it says until when | C |
| SMH-AUT-05 | A learning system lets one mark an exception, shows what it has learned, and can be put back without losing the device | M |
| SMH-HH-01 | Each person has their own access; nobody has to share a password. The usual roles are few: owner, member, guest for a time | C |
| SMH-HH-02 | There can be more than one owner; the product does not make the installer the only one who can see, change and remove | M |
| SMH-HH-03 | Withdrawing access works at once and everywhere: app, voice, codes, linked services, signed-in devices; what is still open is listed | C |
| SMH-HH-04 | Everybody in the home can see which devices listen, watch or locate, who can access them from afar, and who did what lately | C |
| SMH-HH-05 | There is a way out after a separation or in case of misuse: check who has access without telling them, keep evidence, warn before a step that the other will notice, and name help | C |
| SMH-CAM-01 | Camera and microphone show on the device itself when they record or somebody looks on; there is a hardware or clearly visible way to switch them off | C |
| SMH-CAM-02 | Recording areas can be limited so that street, neighbours, bedroom and bath stay out; sound is a choice of its own; the time of keeping is stated | C |
| SMH-SET-01 | Set-up says before it starts what is needed (network, tools, 10 minutes, second person, electrician), shows progress, and after a failure goes on from the step reached | M |
| SMH-SET-02 | Work on mains power, gas, water or locks: the app says who may do it and does not lead a layman through it | C |
| SMH-LIFE-01 | Moving, selling, giving back: one path removes the home from the account and the person from the device, with proof; a used device does not show the former owner's data, and the former owner cannot reach it | C |
| SMH-LIFE-02 | Until when security updates come, and what works after that, stands in the app and before purchase; the end is announced in time | C |
| SMH-LIFE-03 | An update does not start while the device is needed (heating in frost, lock, alarm), says what changes, and never takes away a function in silence | M |
| SMH-ENE-01 | Energy: use, cost and saving have period, tariff and basis; an estimate is called one; advice names the effect on comfort | M |
| ACT-02 | Every reading and camera picture carries its time; an old picture is never shown as live | C |
| ACT-03 | Opening a door, disarming, giving access or switching off an alarm from afar needs re-authentication, and the household is told | C |
| ACCT-01 | The home stays under control when the owner's phone is lost, the owner is away or has died | C |
| NOTIF-02 | Danger, security of the home, device care and marketing are four classes; the first cannot be lost by muting the others | C |

## Law
The section "Law and standards" of `references/domain-brief.md`.

---

## File: `references/xnm-notification-design.md`

# Notification Design: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Classes
| Class | Examples | Channel |
|---|---|---|
| Danger to life | Smoke, carbon monoxide, gas, water, frost | Device itself, loud; message to everybody in the home, breaking through silence where the platform allows it |
| Security of the home | Door open, forced entry, unknown access | Message at once to those concerned |
| Somebody at the door | Bell, parcel | Short, loses its value after a minute |
| Care | Battery, filter, update | Collected, in daytime |
| Interesting | Energy report, tips | In the app; opt in |

## Checks
| Code | Check | Level |
|---|---|---|
| NTFD-02 | Movement and "camera has seen something" do not interrupt by default; what interrupts is chosen by person, place and time | M |
| NTFD-05 | One cause, one message: ten sensors in one draught are one event; the same event does not reach five people who all have to look | M |
| NTFD-07 | The lock screen shows no picture from inside, no absence and no access code | C |
| SMH-NTF-01 | A danger message says place, what first, whether somebody has reacted, and gives the emergency number of the country where the home is | C |
| SMH-NTF-02 | The product counts on messages not arriving: danger does not depend on a push message, and the person is told so | C |
| SMH-NTF-03 | "Seen", "taken care of" and "over" are told to everybody who was alarmed | M |
| SMH-NTF-04 | Messages about other people ("Anna has come home") need the consent of that person, and she sees that they are sent | C |

---

## File: `references/xnm-onboarding-design.md`

# Onboarding Design: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## What is special
The first person sets up a thing; everybody after joins a home that already works. Two onboardings are needed, and a third for the person who takes over the home.

## Checks
| Code | Check | Level |
|---|---|---|
| ONBD-01 | First value is that the device does its job in the room (light goes on, room gets warm), not that an account exists | M |
| ONBD-02 | Account, subscription, cloud and linked services come after the first working use, where the device can work without them | M |
| ONBD-05 | Bluetooth, local network, location, camera and microphone are each asked for at the step that needs them, with the reason; a refusal leads to a named second way | M |
| ONBD-08 | A person who joins gets access without the password of the first, sees what they can do and what is recorded, and can operate the main things without the app | C |
| SMH-ONB-01 | Pairing has a second way beside code, radio or camera: number to type, button, help by a person; codes are readable after mounting, or the app asks to keep a photo | M |
| SMH-ONB-02 | A failure names the likely cause in the home (wrong network, too far, already belongs to another account) and the next step, not a number alone | M |
| SMH-ONB-03 | A device gets a room and a name as people say it, and the product warns of names that sound alike for voice | m |
| SMH-ONB-04 | The proposed automations are few, off by default where they can disturb or endanger, and say what they will do in this home | M |
| SMH-ONB-05 | A device that belonged to somebody else can be taken over only after release; the way to do that is explained to both sides | C |

---

## File: `references/xnm-persona-jtbd.md`

# Persona & JTBD: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Starting personas (provisional; verify with research in homes)
| Code | Group | Points to watch |
|---|---|---|
| P1 | The one who sets it up | Enjoys it, knows it all, becomes the help desk of the household |
| P2 | The one who lives with it | Wants light when it is dark; judges the product by the days it fails |
| P3 | Parent | Safety, sleep, children's use, noise at night |
| P4 | Older person who lives alone | Warmth, falls, scams; help from afar against the feeling of being watched |
| P5 | Relative or carer at a distance | Wants to know that all is well without seeing everything |
| P6 | Person with a disability | Voice, switch or automation is the way to live alone, not a gadget: failure is a loss of independence |
| P7 | Tenant or flatmate | Did not choose the devices, cannot drill, will move out |
| P8 | Guest, cleaner, babysitter | Needs three functions for two hours, without an account |
| P9 | Installer or building technician | Many homes, handover, calls months later |
| P10 | Person controlled through devices | Does not know who sees what; a change can be dangerous |

## Job story example
"When I come home with a sleeping child on my arm, I want the hall light low and the door locked behind me without touching my phone, so that nobody wakes up and I know that we are safe."

## Journey map
Stages: idea and compatibility / buy / install / first week / everyday / others join / something fails / extend / hand over or throw away. Draw it for the household: one line for the person who installs, one for somebody who does not.

---

## File: `references/xnm-persuasive-design-review.md`

# Persuasive design review: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| SMH-PD-01 | No function that was there at purchase moves behind a subscription; what is free for a time says so before purchase | C |
| SMH-PD-02 | Messages on burglary, fire or neighbours' alarms are not used to sell; numbers on risk have source and place | C |
| SMH-PD-03 | "You save 20%" names the basis, the period and the effect on comfort; comparison with neighbours informs and does not shame | M |
| SMH-PD-04 | Refusing cloud, voice training or sharing of data takes away only what truly needs it, and says what that is | C |
| SMH-PD-05 | A control programme of an energy supplier says who may switch what, when, how much is paid, and how to say no in the moment | C |
| SMH-PD-06 | Watching children, a partner or staff is not advertised as care | M |

Levels are a starting point: raise to C where the claim is false, the exit is blocked, or the person is in a vulnerable situation.

---

## File: `references/xnm-review-orchestrator.md`

# Review Orchestrator: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
The device with its lights, sounds and buttons, wall switch, app, widget and watch, panel, voice, message, packaging and quick guide, support page, installer's console.

## Chains
- Start with the list of devices and their worst effect; it decides the depth.
- For everything that acts from afar: `xnm-states-and-feedback-design` and `xnm-abnormal-case-finder` with this pack before the look of the screens.
- Life in the home cannot be judged from screens: name what only a visit or a test over weeks can show.

## Topics triggered by what the inventory finds
| Seen in the design | Add |
|---|---|
| Tiles, switches, scenes | groups STA, CTL · `xnm-microinteraction-design` |
| Rules, learning, assistant | group AUT · `xnm-ai-experience-review` · `xnm-business-rules-decision-model` for conflicts |
| Lock, garage, oven, water, alarm | group SAFE · `xnm-notification-design` |
| Members, guests, sharing | group HH · `xnm-privacy-pack` |
| Camera, microphone, location | groups CAM, HH · `xnm-privacy-pack` · `xnm-legal-pack` |
| Pairing | group SET · `xnm-onboarding-design` |
| Energy, tariffs | group ENE · `xnm-data-visualization-design` |
| Building, landlord, shared doors | `xnm-property-pack` |

## Merge order
Danger to people, then access and being watched, then false state, then no control by hand, then task blockers.

---

## File: `references/xnm-review-publisher.md`

# Review Publisher: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Labels: `product-safety`, `access-control`, `state-accuracy`, `privacy`, `works-offline`. Findings on danger also go to product safety, those on access to the security team, by their own ways and not only as a design ticket.
- Do not publish a weakness that lets somebody into a home in an open tracker or in a picture; give it to the security contact first.
- Captures: no real pairing codes, network names, camera pictures or times of absence.

---

## File: `references/xnm-rtl-ltr-bidi-review.md`

# RTL / LTR / Bidi Review: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Must not mirror
Signs on the device itself and its picture in the app, dials that turn clockwise, plus and minus where the device has them fixed, plans of the home, direction of blinds and doors, wiring pictures, camera pictures.

## Checks
| Code | Addition | Level |
|---|---|---|
| BIDI-02 | The picture of a device, a plan or a wiring diagram is mirrored | C |
| BIDI-03 | A slider for brightness or temperature runs against the reading direction although the device has no fixed one | M |
| BIDI-04 | "21.5 °C", ranges, network names, model numbers or pairing codes are reordered in a mixed string | C |

---

## File: `references/xnm-spec-traceability.md`

# Spec Traceability: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Add columns for the worst effect of the function and for its control on site; a function with danger and no requirement for the case without network is C.
- Trace every kind of access (app, code, voice, linked service, installer) to the requirement and the screen that withdraws it.
- TRACE-06: the state list adds command on its way, not confirmed, value old, not reachable (phone, home, device), run by a rule, changed by hand, battery low, support ended.

---

## File: `references/xnm-spec-writer.md`

# Spec Writer: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Sections to add
- **Table of devices:** functions, worst effect, control on site, local or through the service, how the effect is confirmed, after how long a value is old.
- **Behaviour when something is missing:** network, service, hub, power, battery, phone. For each: what works, what is shown, what happens on return.
- **Order of control:** hand, safety limit, rule, energy programme, voice, other platform. Who wins, for how long.
- **Roles and removal:** rights by role; everything that ends when access is withdrawn, with the time that takes.
- **Automations:** trigger as event or state, condition, action, end, repeat, conflict.
- **Record of events:** what is kept, for whom it can be seen, for how long, and that no one can wipe out their own traces alone.
- **Life of the product:** set-up, new phone, moving, sale, factory state, end of support.

## Rules
- Times are numbers: answer of the control, confirmation, when a value becomes old, how fast a withdrawal reaches the lock.
- Limits for frost, heat, water, gas and locks come from product safety, not from design.

---

## File: `references/xnm-states-and-feedback-design.md`

# States and Feedback Design: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## States every device needs
| State | What the person must be able to tell |
|---|---|
| On, off, value | Setting and actual value; since when |
| Command on its way | Which command; what holds until it is confirmed |
| Not confirmed | The last sure state with its time, and how to check on site |
| Not reachable | Which link is broken; whether the device goes on by itself |
| Run by a rule | Which rule, and until when a change by hand holds |
| Used by somebody else | That it was changed, by whom where that is fitting |
| Needs care | Battery, filter, cleaning, sensor at the end of its life, with days left |
| Danger | Where, what first, whom to call |
| Update, end of support | What works meanwhile, what will stop |

## Checks
| Code | Check | Level |
|---|---|---|
| STF-04 | The control answers at once; the confirmed state follows. An optimistic switch jumps back visibly and says why when the device does not follow | C |
| STF-11 | "No movement", "sensor not reachable" and "sensor off" are three different states | C |
| STF-13 | "Try again" for door, garage, oven or water first reads the state: a second command can open what was just closed | C |
| SMH-STF-01 | The state can be read in the room too: light, sound or position on the device, for people without the app | M |
| SMH-STF-02 | The overview of the home starts with what is not as it should be (window open, door not confirmed, sensor silent), not with a wall of tiles | M |
| SMH-STF-03 | Several systems control one device: the interface shows the last confirmed state, whoever caused it | M |

---

## File: `references/xnm-translation-check.md`

# Translation Check: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| L10N-05 | Temperature, energy, currency and time format follow the home; a set value is converted by the software with the steps of the device, never by translation | C |
| SMH-L10N-01 | Danger texts and warnings for mains power, gas and water are taken from the approved text of the market and checked by an expert | C |
| SMH-L10N-02 | Names of functions are the same in app, on the device, in the guide and in what voice understands in that language | M |
| SMH-L10N-03 | A rule stays right as a sentence: "when" and "while" are different words in translation too, and word order does not change the condition | C |

---

## File: `references/xnm-ui-pixel-qa.md`

# UI Pixel QA: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| PX-08 | Room name, device name, value with unit and state are not cut off; two devices whose names begin alike can be told apart | M |
| PX-07 | Nothing covers a danger notice, "stop" or the time stamp of a camera picture | C |
| PX-06 | State, value and switch stand in the same place on every device tile | M |
| SMH-PX-01 | Controls for "open" and "close", or "arm" and "disarm", lie far enough apart that a thumb in motion does not hit the wrong one | M |

---

## File: `references/xnm-usability-test-plan.md`

# Usability Test Plan: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Three tests, not one: set-up at home with the person's own network; everyday use with somebody who did not install it; and two to four weeks of living with it (`xnm-diary-study`).
- Include people who use voice, large text or a switch every day, older people, and a guest who gets no explanation.
- Tasks to cover: first set-up with one planted failure; light and heating without the phone; find out why something went on by itself; write a rule and foretell what it does; add a guest and remove them; find out whether the door is locked while on the way; react to an alarm; hand over the home.
- For rules let the participant foretell before running it: "It is 7 p.m. and already dark. What happens?" Count right predictions, not saved rules.
- Planted faults: network off, sensor silent, command that is not confirmed, somebody else changes the value. The simulated home says clearly what is simulated.
- Alarm: announce that a test alarm will come, keep neighbours and real services out of it, and never test with real smoke, gas or a locked escape route.
- Measures: correct belief about the state (is the door locked?), time to a safe state, help needed from the person who installed it, what was switched off after two weeks.

---

## File: `references/xnm-use-case-writer.md`

# Use Case Writer: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Template fields
```
Primary actor: Owner | Member | Guest | Child | Installer | Landlord or manager | Rule or system
Also affected: who is in the room, at the door, in the picture
Trigger: hand on site | app | voice | rule | another system
Place of the actor: in the room | at home | away
Path: local | through the maker's service      <- behaviour when it is missing
Confirmed by: sensor | report of the device | nothing
```

## Writing rules
- A use case with a physical effect has two results: the command and the confirmed effect. Write what holds in between.
- Exception flows cover: not reachable, not confirmed, acted on by somebody else, person nearby in danger, access withdrawn while it runs.
- An automation is a use case with the rule as actor; it names who is told and how it is stopped.

## Review
| Code | Addition | Level |
|---|---|---|
| UC-02 | Control from afar without a flow for "not confirmed" | C |
| SMH-UC-01 | People affected who are not the actor are not named | M |

---

## File: `references/xnm-ux-metrics-heart.md`

# UX Metrics (HEART): smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## HEART signals
| Dimension | Suggested signals |
|---|---|
| Happiness | Asked of a member who did not install it, apart from the owner; "Would you miss it?" after four weeks |
| Engagement | Commands that worked at the first try. A good automation lowers use of the app: less is not worse |
| Adoption | Homes with a second active person; devices still in use 90 days after set-up |
| Retention | Automations still on after 30 days; devices removed, and why |
| Task success | Set-up finished without help, share and time; commands confirmed by the device, share and slowest tenth |

## Measures the field requires
- Share of time in which light, heating and locks could be operated, counted from the home and not from the server.
- Actions by rules that a hand undid within five minutes: the best sign of a wrong automation.
- Shown state against true state for locks and doors, in samples on site.
- False alarms for each home and month, and alarms switched off afterwards.
- Time until a withdrawn access really ends; accounts of former users still active.
- Energy saving only against a baseline that takes weather into account, with its uncertainty.

Events from a home show how people live: count on the device or in sums, keep briefly, and do not make single persons visible.

---

## File: `references/xnm-ux-writing.md`

# UX Writer: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the references of every `xnm-ux-writing` skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
App, device with few signs, panel, voice, message, quick guide, alarm voice. Voice: short, one fact, no names or absences read out loud to the room without request. On the device: a sign or a light needs the same word everywhere.

## Checks against real conditions
- Sent is not done; closed is not locked; armed is not safe; "no alarm" is not "no danger".
- "Home secure" and "all is well" are promises. Name what was checked: "3 doors locked, 1 window not reachable".
- "Offline" always with what: "Your phone has no network" or "The lamp does not answer".
- What a rule did is said with its cause: "Heating lowered: window open since 14:10".
- In danger: place, first action, call. "Smoke in the kitchen. Leave the home. Call the fire service." Then details.

## Risk level 1 strings
Besides the general kinds: smoke, gas, water and frost, state of doors and alarm system, warnings before control from afar, camera and microphone, giving and withdrawing access, deletion and factory state, end of support, work on mains power.

## Copy guide additions
- Names of rooms and things as the household says them; model numbers only for support.
- Actions with their object: "Unlock front door", not "Open".
- Rules as spoken sentences: "When the sun sets, turn on the hall light. Turn it off at 11 p.m."
- About others in the home neutral, without suspicion: "Changed at the wall switch".
- No jokes in alarms, failures and cold rooms.
- After withdrawing access: what has ended, what has not yet, and what the other person sees.

## Vocabulary
| Term | Plain wording |
|---|---|
| Hub, controller | The box that connects your devices |
| Pairing, commissioning | Adding a device |
| Scene | Several settings at once |
| Automation, routine | Something your home does by itself |
| Factory reset | Erase everything on the device, as if new |
| End of support | From this date there are no more security updates |

## Law
The section "Law and standards" of `references/domain-brief.md`.

---

## File: `references/xnm-web-audit.md`

# Web Audit: smart home pack

Additions for smart home products (apps, panels and voice for light, heating, locks, cameras, alarms, energy and automations in a home). Apply them on top of the skill; where the two differ, the stricter one applies. A bare code is the skill's own check in this field's wording; a code with the tag `SMH-` is the pack's own check and adds to the skill. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Product and support pages, compatibility finders, shops for devices, web views of the home, consoles for installers and for landlords with many homes.

## Checks
The app file's groups STA, CTL, SAFE, AUT, HH, CAM, SET, LIFE and ENE apply to a web view of the home with the same codes. The web adds:

| Code | Check | Level |
|---|---|---|
| SMH-BUY-01 | Before purchase: what else is needed (hub, neutral wire, subscription, phone version), what works without the maker's service, and what a subscription adds or takes away later | C |
| SMH-BUY-02 | "Works with" says what works: on and off only, or all functions; and with which version | M |
| SMH-BUY-03 | Period of security updates, data that arises, and the capabilities camera, microphone and location stand on the product page, not only in a document | C |
| SMH-SUP-01 | Help is found by what is seen ("blinks red three times") and by the model as it is printed on the device, without signing in | M |
| SMH-SUP-02 | Pages for devices no longer sold or supported stay, with date and options | M |
| SMH-PRO-01 | An installer's access to a customer's home is given by the customer, for a time, seen and ended by the customer | C |
| SMH-PRO-02 | A landlord's or manager's console shows what running the building needs (fault, leak, frost), not presence, habits or pictures from inside a home | C |
| SMH-PRO-03 | An action on many homes shows how many and which, is tried on a few first, and leaves out what residents have set by hand unless there is danger | C |

## Law
The section "Law and standards" of `references/domain-brief.md`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
