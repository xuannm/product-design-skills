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
| LGL-PRC-04 | A price set for this person from personal data is disclosed beside the price, in the fixed words where the market prescribes them | C (New York), M elsewhere |
| LGL-SUB-01 | Cancelling a subscription is available where and how it was bought, takes no more steps than subscribing, and is confirmed | C |
| LGL-SUB-02 | Renewal reminders and receipts are sent as the market requires, and the next charge date is visible in the account | M |
| LGL-WDR-01 | Where a statutory right to withdraw applies, the online withdrawal function is easy to find throughout the period, and receipt is acknowledged | C (EU) |
| LGL-DIG-01 | Where digital content or a service starts at once and that ends a statutory right to withdraw, the consumer's express request and acknowledgement are collected as a separate act, and confirmed on a durable medium | M |
| LGL-GAR-01 | Statutory rights for faulty goods or services are not presented as a paid extra, and a commercial guarantee or care plan states what it adds to them, its length and its conditions | M |
| LGL-DP-01 | No deceptive design: false urgency or scarcity, confirm-shaming, sneaked items, forced continuity, disguised ads, a harder path to decline than to accept, nagging | C |
| LGL-ADV-01 | Advertising, sponsored results and paid placements are labelled where they appear; endorsements and incentivised reviews are disclosed | M |
| LGL-ADV-02 | An ad that covers content closes with one tap on a real, visible control, within the time the market allows; no false or hidden close button; it can be reported | M (C in Vietnam) |
| LGL-MKT-02 | Marketing messages (email, SMS, push) are sent only with the permission the market requires, each carries a working opt-out, and transactional messages are kept separate | M |
| LGL-AIT-01 | A person talking to an AI system is told so at the start, unless it is obvious; a hand-over to a human is offered where the matter is consequential | C (EU, Vietnam, South Korea; elsewhere M) |
| LGL-AIT-02 | AI-generated or AI-altered images, audio, video and text shown to users are labelled as such where the law requires | M |
| LGL-AIT-03 | AI output that could be taken as professional advice (legal, medical, financial) states its limits where it appears | M |
| LGL-AIT-04 | The AI notice is in words at the point of contact, not only in the terms or in a name like "assistant"; it reaches people who enter in the middle, by voice or through an agent; in companion services it returns in long sessions, with a reminder to take a break where the market asks for it, and leaving is never hindered | M |
| LGL-AIT-05 | A conversational AI that people may confide in has a designed response to signs of self-harm: help for the person's country stands first and is reachable in one tap | C |
| LGL-AIT-06 | The label of generated content is seen at first exposure, is read by assistive technology, and stays when the content is shared, embedded or downloaded; where people upload content, they can declare that it is generated | M |
| LGL-UGC-01 | Where users post content: a way to report illegal or harmful content from each item, a notice to the poster when content is removed with the reason, and a way to contest | M |
| LGL-UGC-02 | Rules for content and conduct are available in plain language before posting | m |
| LGL-UGC-03 | Removal of an intimate image shared without consent, generated ones included, can be asked for from the item and without an account; the request is confirmed, handled within the time the market sets, and the outcome is told | C |
| LGL-AGE-01 | Where the service is restricted by age or likely to attract children: age is established in a way proportionate to the risk, and the experience for minors follows the stricter rules of the market | C |
| LGL-AGE-02 | For minors the calm and private setting is the default: private account, no autoplay, streaks or endless loading, quiet at night; states exist for age unknown, parent refuses, limit age reached, and an adult wrongly taken for a child | C |
| A11Y-L1 | The product is in scope of an accessibility law in a target market or not: decided and recorded; if in scope, the conformance target is stated and an accessibility statement is planned | C |
| LGL-LNG-01 | Legally required information (terms, price, safety, withdrawal) is in the language the market requires | M |
| LGL-IP-01 | Fonts, icons, images, maps, sounds and code in the design are licensed for this use, with attributions shown where the licence requires | M |
| LGL-IP-02 | The design does not imitate another product's distinctive look, name or marks closely enough to confuse | M |
| LGL-REG-01 | Company identity, contact details and the regulator or dispute route the market requires are reachable from the app | m |
| LGL-ACC-01 | Where accessibility law applies to the product (for example the European Accessibility Act for many consumer services, public-sector rules, disability discrimination law), an accessibility statement and a feedback route exist and are reachable; conformance itself is checked by `xnm-accessibility-review` | M |
| LGL-SUS-01 | Restricting, suspending or closing a user's account states the reason, what the user can still do (including retrieving their data and any balance), and how to contest the decision | M |
| LGL-CHN-01 | Mechanics based on chance or on paid random rewards (prize draws, loot boxes, spin-to-win) state the odds and the conditions, are kept from under-age users as the market requires, and are flagged for counsel as possibly regulated | C |
| LGL-INV-01 | Receipts and invoices carry what the market requires (seller identity and tax number, date, items, tax breakdown) and stay available to the buyer for the required period | m |

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only. Turning them into a design for several markets: `references/design-by-market.md`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
