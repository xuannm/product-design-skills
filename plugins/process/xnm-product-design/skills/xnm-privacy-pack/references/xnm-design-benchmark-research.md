# Design Benchmark Research: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Targets
Products praised or penalised for their privacy design in the same category; a privacy-first challenger; the platform's own apps as a reference for permission and consent patterns.

## Sources
The live consent, permission, settings and deletion flows; privacy policies and their change history; App Store privacy labels and Google Play Data safety sections; published enforcement decisions and fines by data protection authorities (a strong source of what regulators consider wrong); regulator guidance with design examples; academic and NGO audits of dark patterns. Record the date and the country version: consent flows differ by region.

## Extra profiling criteria
Sign-up data asked for; timing and wording of permission requests; consent banner layers and symmetry of choices; defaults for sharing and visibility; where privacy settings live and how many steps they take; rights requests and deletion; handling of children; transparency of AI and personalisation; what the product says it does with data against what its labels declare.

## Technical constraints
What consent management, tag management and SDKs allow; regional configuration; data residency; identity and age assurance options; platform rules on tracking and deletion.

## Law by market (starting points; privacy counsel or the data protection officer to confirm)
- EU and EEA: GDPR (lawful basis, consent conditions, transparency, data subject rights, data protection by design and by default, impact assessments, automated decisions); ePrivacy Directive for cookies and similar technologies. A reform of the cookie and consent rules (the "Digital Omnibus" on data) was still in negotiation in late 2026 and is not law: the existing rules apply. EU AI Act transparency duties apply to AI features (see the legal pack).
- UK: UK GDPR, Data Protection Act 2018, Data (Use and Access) Act 2025, PECR for cookies and marketing, the Age Appropriate Design Code.
- US: no federal comprehensive law. Twenty states had comprehensive privacy laws in effect in 2026 (more follow in 2027), and twelve of them require honouring a universal opt-out signal such as Global Privacy Control. California's CCPA/CPRA adds rules on opt-out, sensitive data, dark patterns and automated decision-making. Sector laws: HIPAA (health), GLBA (finance), FERPA (education), VPPA (video), state biometric laws such as Illinois BIPA, state consumer health data laws. Children: COPPA, whose amended rule has required compliance since 22 April 2026 (separate parental consent for disclosure to third parties, retention limits).
- India: DPDP Act 2023 with the DPDP Rules 2025, phased in: consent manager provisions from November 2026, the main obligations (notice, consent, security, breach reporting, children) from May 2027.
- China: PIPL (separate consent for sensitive data, sharing and cross-border transfer), Data Security Law, rules on minors and on app permissions.
- Brazil: LGPD. Canada: PIPEDA and Quebec's Law 25. Japan: APPI. South Korea: PIPA. Gulf: the Saudi PDPL, the UAE federal data protection law and the free-zone regimes. Check each target market; this list is not complete.
- Platform rules that act like law for apps: Apple's App Tracking Transparency, privacy nutrition labels and account deletion requirement; Google Play's Data safety form and account deletion requirement.
- Standards and guidance: ISO/IEC 27701, ISO 31700 (privacy by design for consumer goods and services), EDPB guidelines on consent, on dark patterns and on data protection by design, the NIST Privacy Framework.

Sources checked December 2026 for the dated items: https://www.europarl.europa.eu/legislative-train/spotlight-JD26/file-digital-package · https://www.enzuzo.com/blog/us-state-privacy-laws · https://www.hunton.com/privacy-and-cybersecurity-law-blog/coppa-rule-amendment-compliance-deadline-approaches · https://chambers.com/articles/s-r-data-india-s-digital-personal-data-protection-regime-takes-effect
---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
