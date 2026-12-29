# Mobile App Audit: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

This pack helps a design team spot where the law touches the interface and prepare good questions for counsel. It does not say what the law requires in a given case, and a design that passes these checks is not thereby lawful.

## Scope
Any consumer-facing app: sign-up and terms, purchases and subscriptions, marketing messages, user content, AI features, accessibility, children. Combine with the privacy pack for personal data and with an industry pack for sector law.

## Inputs to ask for
- Target markets; whether users are consumers, businesses or both; whether children are likely users.
- What is sold or contracted in the app, and through which billing (store billing or own).
- Legal texts in force and their versions; who in legal owns each.
- Whether the product is a platform for other people's content, goods or services.

## Checks
| Code | Check | Level |
|---|---|---|
| LGL-TRM-01 | Terms are presented before the person is bound, by an explicit act next to a clear statement ("By creating an account you agree to…" with working links); terms hidden in a footer do not count as agreed | C |
| LGL-TRM-02 | Acceptance of terms is separate from optional consents (marketing, data uses); one tap does not agree to everything | C |
| LGL-TRM-03 | The accepted version, time and act are recorded, and the person can read the current and accepted terms later inside the app | M |
| LGL-TRM-04 | A material change to terms or price is announced before it applies, with what changes and the person's options | M |
| LGL-PRC-01 | The full price, including taxes and mandatory fees, is shown before commitment; no fee first appears at the last step | C |
| LGL-PRC-02 | A free trial or introductory price states when it ends, what is charged then, and how to cancel, at the point of sign-up | C |
| LGL-PRC-03 | An announced price reduction is measured against a genuine earlier price as the market requires (in the EU: the lowest price applied in at least the 30 days before the reduction); "was" prices, strike-throughs and percentages follow the same rule | C |
| LGL-SUB-01 | Cancelling a subscription is available where and how it was bought, takes no more steps than subscribing, and is confirmed | C |
| LGL-SUB-02 | Renewal reminders and receipts are sent as the market requires, and the next charge date is visible in the account | M |
| LGL-WDR-01 | Where a statutory right to withdraw applies, the online withdrawal function is easy to find throughout the period, and receipt is acknowledged | C (EU) |
| LGL-DIG-01 | Where digital content or a service starts at once and that ends a statutory right to withdraw, the consumer's express request and acknowledgement are collected as a separate act, and confirmed on a durable medium | M |
| LGL-GAR-01 | Statutory rights for faulty goods or services are not presented as a paid extra, and a commercial guarantee or care plan states what it adds to them, its length and its conditions | M |
| LGL-DP-01 | No deceptive design: false urgency or scarcity, confirm-shaming, sneaked items, forced continuity, disguised ads, a harder path to decline than to accept, nagging | C |
| LGL-ADV-01 | Advertising, sponsored results and paid placements are labelled where they appear; endorsements and incentivised reviews are disclosed | M |
| LGL-MKT-02 | Marketing messages (email, SMS, push) are sent only with the permission the market requires, each carries a working opt-out, and transactional messages are kept separate | M |
| LGL-AIT-01 | A person talking to an AI system is told so at the start, unless it is obvious; a hand-over to a human is offered where the matter is consequential | C (EU) |
| LGL-AIT-02 | AI-generated or AI-altered images, audio, video and text shown to users are labelled as such where the law requires | M |
| LGL-AIT-03 | AI output that could be taken as professional advice (legal, medical, financial) states its limits where it appears | M |
| LGL-UGC-01 | Where users post content: a way to report illegal or harmful content from each item, a notice to the poster when content is removed with the reason, and a way to contest | M |
| LGL-UGC-02 | Rules for content and conduct are available in plain language before posting | m |
| LGL-AGE-01 | Where the service is restricted by age or likely to attract children: age is established in a way proportionate to the risk, and the experience for minors follows the stricter rules of the market | C |
| A11Y-L1 | The product is in scope of an accessibility law in a target market or not: decided and recorded; if in scope, the conformance target is stated and an accessibility statement is planned | C |
| LGL-LNG-01 | Legally required information (terms, price, safety, withdrawal) is in the language the market requires | M |
| LGL-IP-01 | Fonts, icons, images, maps, sounds and code in the design are licensed for this use, with attributions shown where the licence requires | M |
| LGL-IP-02 | The design does not imitate another product's distinctive look, name or marks closely enough to confuse | M |
| LGL-REG-01 | Company identity, contact details and the regulator or dispute route the market requires are reachable from the app | m |
| LGL-ACC-01 | Where accessibility law applies to the product (for example the European Accessibility Act for many consumer services, public-sector rules, disability discrimination law), an accessibility statement and a feedback route exist and are reachable; conformance itself is checked by `xnm-accessibility-review` | M |
| LGL-SUS-01 | Restricting, suspending or closing a user's account states the reason, what the user can still do (including retrieving their data and any balance), and how to contest the decision | M |
| LGL-CHN-01 | Mechanics based on chance or on paid random rewards (prize draws, loot boxes, spin-to-win) state the odds and the conditions, are kept from under-age users as the market requires, and are flagged for counsel as possibly regulated | C |
| LGL-INV-01 | Receipts and invoices carry what the market requires (seller identity and tax number, date, items, tax breakdown) and stay available to the buyer for the required period | m |

## Law by market (starting points; counsel to confirm. Nothing here is legal advice)
- Consumer protection and dark patterns. EU: Unfair Commercial Practices Directive, Consumer Rights Directive (pre-contract information, the order button, the online withdrawal function applying since 19 June 2026), Unfair Contract Terms Directive, Omnibus Directive, Digital Services Act (ban on deceptive interface design for online platforms). UK: Digital Markets, Competition and Consumers Act 2024. US: FTC Act section 5, ROSCA and state automatic-renewal laws (the FTC's 2024 click-to-cancel rule was vacated in July 2025 and rulemaking restarted in 2026), state dark-pattern provisions in privacy laws. India: Consumer Protection Act 2019 and the 2023 dark patterns guidelines. China: the consumer rights law and the E-Commerce Law.
- Accessibility. EU: European Accessibility Act (products and services in scope since 28 June 2025), EN 301 549, the Web Accessibility Directive for the public sector. US: ADA, Section 508, and sector rules such as the HHS Section 504 rule. UK: Equality Act 2010 and the public sector accessibility regulations. Also Canada (ACA, AODA), Australia (DDA), India (RPwD Act). The usual technical reference is WCAG 2.1 or 2.2 level AA.
- AI transparency. EU AI Act Article 50 has applied since 2 August 2026: people must be told when they interact with an AI system, synthetic content must be marked, deepfakes disclosed. Generative systems already on the market before that date had until 2 December 2026 for the marking obligation. Obligations for high-risk systems were postponed to December 2027 and August 2028. Check the US state laws on chatbots and AI disclosure, and China's rules on labelling generated content.
- Contracts and consent to terms: how assent is recorded (EU and UK rules on distance contracts, US case law on clickwrap and browsewrap, the E-SIGN Act and UETA, eIDAS for electronic signatures in the EU).
- Online platforms and user content: Digital Services Act (notice and action, statement of reasons, recommender transparency, advertising labels, protection of minors), UK Online Safety Act, US section 230 and the DMCA takedown process, India's IT Rules.
- Advertising and endorsements: FTC Endorsement Guides, EU and UK rules on labelling commercial content and influencer marketing.
- Marketing messages: CAN-SPAM and TCPA (US), ePrivacy and PECR (EU, UK), CASL (Canada).
- Children and age: COPPA, the UK Age Appropriate Design Code, age-assurance duties under the DSA and the Online Safety Act, US state laws on minors and social media.
- Language: Quebec's Charter of the French Language, national rules requiring consumer information in the local language.
- Intellectual property: licences of fonts, icons, images, maps and open-source components; trade mark and trade dress when imitating another product's design.
- Personal data: see the privacy pack.

Sources checked December 2026 for the dated items: https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force · https://chambers.com/articles/three-months-into-the-eu-withdrawal-button-regime-operational-impacts-for-online-traders · https://www.gibsondunn.com/wp-content/uploads/2026/02/ftc-restarts-negative-option-rulemaking-after-eighth-circuit-vacatur-enforcement-under-rosca-continues.pdf
---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
