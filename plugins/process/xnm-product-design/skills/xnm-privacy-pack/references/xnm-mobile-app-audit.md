# Mobile App Audit: data privacy pack

Additions for products that collect or use personal data (accounts, permissions, consent and cookies, sharing, tracking, personalisation, AI features, children's data). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Any app that collects, infers, stores or shares personal data: accounts, profiles, location, contacts, photos, sensors, identifiers, analytics, advertising, personalisation, AI features. Combine with an industry pack where one applies.

## Inputs to ask for
- The data inventory for the flow: what is collected, for which purpose, on which legal basis, kept how long, shared with whom, sent to which countries.
- Target markets and whether children or other vulnerable groups are likely users.
- Third-party SDKs in the app and what each collects.
- Whether a data protection impact assessment exists, and who the privacy owner is.

## Checks
| Code | Check | Level |
|---|---|---|
| PRIV-01 | Viewing and exporting personal data is a legal right in many markets (in the EU, the rights of access and of portability under the GDPR): where one applies, a missing route is at least Major, the export is in a format a person can open, and counsel confirms what the market requires | M |
| PRIV-03 | Each OS permission is requested in context, at the moment of need, after a short explanation of the benefit; the feature degrades gracefully when it is refused, and the app does not ask again on every launch | M |
| PRIV-04 | Account and data deletion can be started inside the app, states what is deleted, what is kept and why, and how long it takes | C |
| PRV-MIN-01 | Every field and permission asked for is needed for a stated purpose; optional data is marked optional and can be skipped | M |
| PRV-MIN-02 | Precision matches the need: approximate location, a year instead of a birth date, a nickname instead of a legal name, where the purpose allows | M |
| PRV-NTC-01 | A short, layered notice at the point of collection says what, why and who receives it, with a link to the full policy; the policy alone is not the notice | M |
| PRV-NTC-02 | The privacy policy is reachable in two steps from anywhere in the app, in the app's language, without signing in | M |
| PRV-CNS-01 | Consent is a clear, separate, affirmative act: no pre-ticked boxes, no consent bundled with terms, one choice per purpose | C |
| PRV-CNS-02 | Refusing is as easy and as visible as accepting, and refusal does not block features that do not need the data | C |
| PRV-CNS-03 | Consent can be withdrawn as easily as it was given, from a settings screen the user can find, with immediate effect | C |
| PRV-CNS-04 | Sensitive data (health, biometrics, precise location, beliefs, sexuality, children's data, financial details) has its own explicit choice and its own explanation | C |
| PRV-TRK-01 | Tracking for advertising or cross-app profiling starts only after the choice the platform and the law require, and the pre-prompt does not mislead | C |
| PRV-TRK-02 | Analytics and crash reporting are disclosed, limited to what is needed, and can be turned off where the law gives that right | M |
| PRV-TRK-03 | Session recording, heatmaps and screen capture tools mask typed input, payment and identity fields and any screen with sensitive content by default; masking is checked in the recording, not assumed from configuration | C |
| PRV-RGT-01 | Access, correction, export, deletion and objection are available from one "your data" area, with status and expected time for each request | M |
| PRV-RGT-02 | Opt-out of sale, sharing and targeted advertising is offered where state law requires it, and a universal opt-out signal is honoured and shown as honoured | C (US) |
| PRV-RGT-03 | A request about personal data shows its status and the date by which it will be answered; the export arrives in a format a person can open, with an explanation of each part | M |
| PRV-HUB-01 | One privacy area shows every choice the user has made with its current state (permissions, consents, sharing, marketing), and a change takes effect at once and is confirmed | M |
| PRV-SHR-01 | Each sharing with another person, app or company shows who receives what before it happens, and can be reviewed and revoked later | C |
| PRV-SHR-02 | Defaults are private: profiles, activity, location and contact discovery are off or limited until the user chooses | C |
| PRV-VIS-01 | Personal data is not exposed to bystanders or other apps: notification previews, lock screen, app switcher, clipboard, screenshots of sensitive screens | M |
| PRV-VIS-02 | Location, camera, microphone and contact access is indicated while in use; background or "always" access is asked for only when a feature the user turned on needs it, and says why | M |
| PRV-INC-01 | A notice about a security incident says in plain words what happened, which of the person's data was involved, what the organisation has done and what the person should do, with a route to help; the template exists before it is needed | M |
| PRV-CHD-01 | Where children are likely users: age is established in a way that fits the risk, parental consent is obtained where required, defaults are the most protective, and there is no profiling or nudging for more data | C |
| PRV-ADM-01 | A decision made by an algorithm about the person (eligibility, price, ranking, moderation) is disclosed, with the main factors and a way to contest or reach a human | M |
| PRV-AI-02 | For AI features: the user is told what content is sent to a model, whether it is used for training, and how to opt out or delete it | C |
| PRV-RET-03 | Retention is stated in plain terms, and inactive accounts and old data are deleted as stated | m |
| PRV-DP-01 | No privacy dark patterns: confirm-shaming, hidden refusal, repeated nagging after a no, misleading toggles, a longer path to protect privacy than to give it up | C |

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
