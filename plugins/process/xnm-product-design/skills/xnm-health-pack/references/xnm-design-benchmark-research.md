# Design Benchmark Research: health pack

Additions for health products (patient apps and portals, telehealth, records, medication and condition management, wellness, clinician tools). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Targets
National or regional patient portals; the patient apps of large provider groups; telehealth services; pharmacy apps; condition-management apps with regulatory clearance; leading wellness apps for interaction patterns. Health systems differ by country (single payer, insurance-based, out-of-pocket), so compare within a market before comparing across.

## What published research supports
Use these as reasons to look, not as rules, and say how far they reach.

| Finding | Reach | Source |
|---|---|---|
| 95.7% wanted to see their results at once, even before the clinician. More worry was reported by 16.5% of those with an abnormal result, 5.0% with a normal one: offer choice and context, not a general delay. HLTH-RES-03 | 8,139 portal users at four US centres; 18.8% answered | https://pmc.ncbi.nlm.nih.gov/articles/PMC10028486/ |
| A second mark on the scale, "many doctors are not concerned until here", lowered the wish for urgent care for values just outside the range (35% against 48 to 58% for a liver value), but not for every test. HLTH-RES-02 | 1,618 US adults, invented results. The mark needs a clinical owner | https://www.jmir.org/2018/3/e98/ |
| A language model alone named the condition in 94.9% of cases; people using it did so in fewer than 34.5%, no better than those without it. Test the person with the AI, never the model alone. HLTH-AI-01 | 1,298 UK adults, invented cases | https://pmc.ncbi.nlm.nih.gov/articles/PMC12920132/ |
| Symptom checkers put the right diagnosis first in 19 to 38% and gave the right urgency in 49 to 90%. HLTH-INFO-02 | Review of 10 studies, 2022 | https://pmc.ncbi.nlm.nih.gov/articles/PMC9385087 |
| Of 46 insulin calculators, 91% did not check the input, 59% calculated with values missing, 67% could give a wrong dose. HLTH-SAFE-08 | App stores in 2015; the apps have changed, the errors to look for have not | https://pmc.ncbi.nlm.nih.gov/articles/PMC4433091 |
| 68% of hospitals offered a carer's account for adults, but in 45% of those asked, staff advised sharing the password; 19% let the patient limit what the carer sees. HLTH-PHI-05 | 102 US hospitals, 2018 | https://pmc.ncbi.nlm.nih.gov/articles/PMC7199170 |
| Orders for the wrong patient were fewer where the record showed a photo: 133 against 186 per 100,000. HLTH-SAFE-05 | 2.56 million orders in one US emergency setting; a link, not proof of cause | https://pmc.ncbi.nlm.nih.gov/articles/PMC7658731 |
| 98.6% of US hospital home pages sent data to third parties. HLTH-TRK-01 | About 3,750 home pages, 2021 | https://www.healthcaredive.com/news/study-finds-ubiquitous-third-party-tracking-on-hospital-websites-comprom/646744/ |

## Sources
Store listings and release notes; public help pages; regulator databases of cleared or certified digital health products; published usability and clinical evaluation papers; national design systems for health services (for example the NHS service manual); pattern libraries. Most screens sit behind patient identity: say what could not be seen, and never use real patient accounts to capture screens.

## Extra profiling criteria
Identity proofing and sign-in; proxy and carer access; booking and rebooking; presentation of results and records; medication and reminders; messaging with clinicians and expected reply times; telehealth set-up; consent and data-sharing controls; accessibility and reading level; language support; how urgent situations are handled.

## Technical constraints
Integration with the record system and its data model (FHIR resources, coding systems); identity services; latency of results; device and sensor accuracy; offline use in clinics; audit logging; medical device change control if applicable.

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
