# Law and standards for robots

Starting points for searching. Everything here is a risk for the safety engineer, the regulatory owner or counsel to confirm, never a finding of violation. The pack does not judge conformity, risk assessment or the performance of a safety function. State of 30 December 2026.

"Page" means the publisher's own page was read, not the standard itself: these texts are sold. Ask the team for the edition it works to.

## Which standard belongs to which robot
| Robot | Standard | State | Seen |
|---|---|---|---|
| Industrial robot | ISO 10218-1:2025 | Published February 2025, replaces 2011 | Page: https://www.iso.org/standard/73933.html |
| Its application and cell, collaborative use included | ISO 10218-2:2025 | Published February 2025, replaces 2011. The content of ISO/TS 15066 went into the 2025 edition, according to ANSI | Page: https://www.iso.org/standard/73934.html · https://blog.ansi.org/ansi/iso-10218-1-2025-robots-and-robotic-devices-safety/ |
| Service robots, private and commercial | ISO 13482, second edition | At the stage "under publication" since November 2026; replaces 2014. The 2014 edition was about personal care robots, the new one is about service robots. Check whether it is out | Page: https://www.iso.org/standard/83498.html |
| Driverless trucks and transport robots in works | ISO 3691-4:2023 | Published; a revision is at the draft stage. Places open to the public are excluded | Page: https://www.iso.org/standard/83545.html |
| Legged and balancing robots in industry | ISO 25785-1 | Committee draft, not a standard yet | Page: https://www.iso.org/standard/91469.html |
| Robotic surgery | IEC 80601-2-77:2019 with amendment 2023 | To be revised | Page: https://www.iso.org/standard/68473.html |
| Rehabilitation robots | IEC 80601-2-78:2019 with amendment 2024 | To be revised | Page: https://www.iso.org/standard/68474.html |
| Words | ISO 8373:2021, vocabulary | Not opened | https://www.iso.org/standard/75539.html |
| Emergency stop | ISO 13850, IEC 60204-1 | Not opened; read through the position of a German institute for occupational safety: with wireless or detachable devices, measures against taking an inactive one for an active one | https://dguv.de/medien/ifa/en/pra/maschinenschutz/ifa-position-on-active-and-inactive-emergency-stop-devices.pdf |

A humanoid in a home, a warehouse and a hospital falls under different rows. The place and the use decide, not the shape.

## What touches the interface
| Rule | What it means for the design | How it was checked |
|---|---|---|
| A touch panel does not replace a required emergency stop device | ROBO-STOP-02 | Makers of such devices say so in a trade journal: https://www.controldesign.com/safety/safety-components/article/55038146/what-are-the-different-acceptable-types-of-e-stop-devices. The clause was not seen |
| EU Machinery Regulation 2023/1230, applies from 20 January 2027 | Annex III: releasing an emergency stop only permits a restart (1.2.4.3); a failed wireless connection must not lead to a hazard (1.2.1); the interface suits the foreseeable operators, and machinery that acts by itself communicates with them in a way they understand (1.1.6); stress from sharing the space counts (1.3.7) | Excerpts in a copy of the annex: https://ai-resources.eu/atti-normativi/ue/macchine/allegati/allegato-03/. The official text did not open: https://eur-lex.europa.eu/eli/reg/2023/1230/oj |
| The same, supervisory function for autonomous mobile machinery (3.2.4) | Where it is required: the supervisor is alerted and informed, and can from afar only stop, start or bring the machine to a safe place, and only while seeing it, directly or by camera. A dashboard with a "Go" button is not enough | Two commentaries, not the text: https://getreadycompliance.eu/autonomous-machinery-eu-machinery-regulation/ · https://www.maxwell-robotics.de/blog/robot-dog-payload-eu-machinery-regulation |
| EU Cyber Resilience Act | Makers of connected products report exploited vulnerabilities since 11 September 2026; the main duties follow on 11 December 2027. The design needs a place for updates, their end date and security notices | https://digital-strategy.ec.europa.eu/en/policies/cra-reporting for the first date; confirm the second |
| EU AI Act | People are told that they deal with an AI (Article 50, from August 2026). Dates for high-risk systems were moved to December 2027 and August 2028, and machinery is treated apart | A law firm's report on the agreement: https://www.gibsondunn.com/eu-ai-act-omnibus-agreement-postponed-high-risk-deadlines-and-other-key-changes/. Confirm in the Official Journal |
| Drones, EU open category | Below 120 m; distances to people by class; registration and remote identification | https://www.easa.europa.eu/en/node/119320 |
| Drones beyond the line of sight, US | Part 108: proposed in August 2025, cleared by the White House with changes in December 2026, not published on 24 December 2026. It names an operations supervisor and a flight coordinator. Until it applies, the present rules and waivers hold | https://avweb.com/aviation-news/part-108-clears-white-house-review/ |
| Several drones for one pilot, US | Under Part 107 one person may not fly or be pilot in command of more than one small drone at the same time (14 CFR 107.35); exceptions need a waiver. Other markets: look up | https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107/subpart-B/section-107.35 for the rule; the waiver: confirm |
| Work on industrial robots, US | Teaching at reduced speed, 250 mm/s or less, with an enabling device held in the middle position; many accidents happen in set-up, programming and maintenance, not in normal running | https://osha.gov/otm/section-4-safety-hazards/chapter-4 |

## Not checked, ask the specialist
Robots on pavements (rules differ by city and state), radio and battery rules, product liability, rules for toys and children, monitoring of employees by robots and their cameras, medical device classes (with `xnm-health-pack`), aviation rules outside the EU and the US, and every market not named here.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
