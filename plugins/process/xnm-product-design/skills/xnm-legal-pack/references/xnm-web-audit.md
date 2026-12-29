# Web Audit: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

This pack helps a design team spot where the law touches the interface and prepare good questions for counsel. It does not say what the law requires in a given case, and a design that passes these checks is not thereby lawful.

## Scope
Consumer-facing websites and web apps: marketing pages, sign-up, checkout, account, user content, AI features.

## Checks
The app pack's groups TRM, PRC, SUB, WDR, DP, ADV, MKT, AIT, UGC, AGE, LNG, IP and REG apply to web with the same codes. Web adds:

| Code | Check | Level |
|---|---|---|
| LGL-IMP-01 | Imprint or legal notice with trader identity, address, contact and registration details where the market requires one, reachable from every page | M |
| LGL-ORD-01 | The final order button states the obligation to pay in the words the market expects, and the order summary is on the same view | C (EU) |
| LGL-CMP-01 | Comparisons, rankings and "best" claims disclose the criteria and any payment that affects placement | M |
| LGL-REV-01 | Reviews state whether and how they are verified; fake or suppressed reviews are designed out | M |
| LGL-CLM-01 | Factual, environmental and performance claims on the page can be substantiated and carry their conditions next to the claim | M |
| A11Y-L2 | An accessibility statement exists where required, says the conformance level, known gaps and a contact route, and is linked from every page | M |
| A11Y-L3 | Legal texts, contracts and invoices offered for download are accessible documents, not scanned images | M |
| COOK-L1 | Cookie and tracking choices follow the privacy pack; here, check only that the banner does not hide legal links or the withdrawal function | m |
| LGL-GEO-01 | Where content or offers are blocked or changed by country, the user is told why, and consumers within one market are not treated differently where the law forbids it | m |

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
