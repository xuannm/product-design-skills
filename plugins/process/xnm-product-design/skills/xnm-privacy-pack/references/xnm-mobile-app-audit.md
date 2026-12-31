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
| PRV-CNS-05 | Silence, closing a dialog, scrolling on or a default setting is not taken as a yes; who agreed, when, to which text and to which purpose can be shown later | C |
| PRV-TRK-01 | Tracking for advertising or cross-app profiling starts only after the choice the platform and the law require, and the pre-prompt does not mislead | C |
| PRV-TRK-02 | Analytics and crash reporting are disclosed, limited to what is needed, and can be turned off where the law gives that right | M |
| PRV-TRK-03 | Session recording, heatmaps and screen capture tools mask typed input, payment and identity fields and any screen with sensitive content by default; masking is checked in the recording, not assumed from configuration | C |
| PRV-RGT-01 | Access, correction, export, deletion and objection are available from one "your data" area, with status and expected time for each request | M |
| PRV-RGT-02 | Opt-out of sale, sharing and targeted advertising is offered where state law requires it, and a universal opt-out signal is honoured and shown as honoured | C (US) |
| PRV-RGT-03 | A request about personal data shows its status and the date by which it will be answered; the export arrives in a format a person can open, with an explanation of each part | M |
| PRV-HUB-01 | One privacy area shows every choice the user has made with its current state (permissions, consents, sharing, marketing), and a change takes effect at once and is confirmed | M |
| PRV-SET-01 | Privacy choices survive an update, a new sign-in and a new device; a changed default does not overwrite a choice already made | C |
| PRV-SHR-01 | Each sharing with another person, app or company shows who receives what before it happens, and can be reviewed and revoked later | C |
| PRV-SHR-02 | Defaults are private: profiles, activity, location and contact discovery are off or limited until the user chooses | C |
| PRV-VIS-01 | Personal data is not exposed to bystanders or other apps: notification previews, lock screen, app switcher, clipboard, screenshots of sensitive screens | M |
| PRV-VIS-02 | Location, camera, microphone and contact access is indicated while in use; background or "always" access is asked for only when a feature the user turned on needs it, and says why | M |
| PRV-INC-01 | A notice about a security incident says in plain words what happened, which of the person's data was involved, what the organisation has done and what the person should do, with a route to help; the template exists before it is needed | M |
| PRV-CHD-01 | Where children are likely users: age is established in a way that fits the risk, parental consent is obtained where required, defaults are the most protective, and there is no profiling or nudging for more data | C |
| PRV-AGE-01 | Where the store or the system gives an age signal, the app uses it, does not ask for the birth date again, keeps no more of it than needed, and has a state for each bracket, for a parent's refusal and for no signal | M |
| PRV-ID-01 | A photo or video of an identity document is asked for only where a law or the risk requires it, with the reason and a less revealing alternative; never to verify a social network account in Vietnam | M (C in Vietnam) |
| PRV-ADM-01 | A decision made by an algorithm about the person (eligibility, price, ranking, moderation) is disclosed, with the main factors and a way to contest or reach a human | M |
| PRV-ADM-02 | Before a system decides, or helps to decide, on money, work, housing, education or health, the person is told the specific purpose and how it works; there is a way to opt out or to have a human review the result; a refusal gives the main reasons and a way to correct wrong data | C |
| PRV-AI-02 | For AI features: the user is told what content is sent to a model, whether it is used for training, and how to opt out or delete it | C |
| PRV-RET-03 | Retention is stated in plain terms, and inactive accounts and old data are deleted as stated | m |
| PRV-DP-01 | No privacy dark patterns: confirm-shaming, hidden refusal, repeated nagging after a no, misleading toggles, a longer path to protect privacy than to give it up | C |

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only. Turning them into a design for several markets: `references/design-by-market.md`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
