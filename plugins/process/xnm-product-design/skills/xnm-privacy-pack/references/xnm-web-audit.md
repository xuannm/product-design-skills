# Web Audit: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Any website or web app that sets cookies or similar technologies, collects personal data through forms and accounts, or embeds third-party content.

## Checks
The app pack's groups MIN, NTC, CNS, RGT, SHR, CHD, ADM, AI, RET and DP apply to web with the same codes. Web adds:

| Code | Check | Level |
|---|---|---|
| PRV-COOK-01 | No non-essential cookie, pixel or script loads before the choice the law of the market requires; the design shows the page working before consent | C |
| PRV-COOK-02 | The consent banner offers accept and refuse at the same level, in the same style, on the first layer; no colour or size trick favours accept | C |
| PRV-COOK-03 | Choices by purpose are available without a maze; "legitimate interest" toggles are not pre-set on in a hidden layer | M |
| PRV-COOK-04 | The choice can be changed at any time from a persistent link; the banner does not return on every visit after a refusal | M |
| PRV-COOK-05 | The banner does not block reading legal notices or reaching the content with a keyboard and a screen reader | M |
| PRV-GPC-01 | A universal opt-out signal from the browser is recognised and the result is shown to the user where state law requires it | C (US) |
| PRV-FORM-02 | Each form states why data is asked for, marks optional fields, and does not ask for more than the task needs; marketing consent is separate and unticked | M |
| PRV-FORM-03 | Personal data never travels in URLs or page titles, and form values are not sent to analytics or session-replay tools | C |
| PRV-EMB-01 | Embedded maps, videos, fonts and social widgets do not contact third parties before the user chooses, or use a privacy-preserving mode with a click to load | M |
| PRV-ACC-04 | Rights requests can be made without creating an account and without proving more identity than the risk requires | M |
| PRV-SRCH-02 | Site search terms and pages viewed about sensitive topics are not shared with advertisers | C |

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
