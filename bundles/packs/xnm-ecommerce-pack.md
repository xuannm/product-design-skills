# xnm-ecommerce-pack

> E-commerce industry pack: what online shops, marketplaces and subscriptions add to each general skill. Loaded on top of a general skill when the request says --ecommerce. Not a skill to run alone.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# E-commerce pack

The general skills of this library are written for any industry. This pack holds what e-commerce adds to them: e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). It is not a skill to run on its own. Scope is global: where law differs by market, the files name the regulators and laws of the US, EU, UK, China, India, Vietnam and the Gulf as starting points.

## How to use it
1. Run the general skill the task calls for.
2. Open the file in this pack named after that skill (table below); if there is none, open `references/domain-brief.md` and apply it on top of the skill: extra inputs to ask for, extra checks and codes, vocabulary, law. Where the skill and the pack differ, the stricter one applies. Codes: a bare skill code in a pack file (`ACT-01`) is that same check in this field's wording, and replaces the skill's wording and level. A code with this pack's tag (`ECOM-PAY-01`) is the pack's own check and adds to the skill. Report each problem once. When two packs, or a pack and the skill, describe the same problem under different codes, report it once, cite every code, and keep the strictest level.
3. Markets and law: `references/law-and-standards.md`. Published research behind the checks: `references/xnm-design-benchmark-research.md`. Open them only when the task touches them.
4. In the report, state that the e-commerce pack was applied.

Legal points are risks for legal and compliance to confirm. Look up every law, date and threshold in the current source for the target market before it goes into a report.

## Files
| General skill | Pack file |
| --- | --- |
| `xnm-cognitive-walkthrough-goms` | `references/xnm-cognitive-walkthrough-goms.md` |
| `xnm-design-benchmark-research` | `references/xnm-design-benchmark-research.md` |
| `xnm-persona-jtbd` | `references/xnm-persona-jtbd.md` |
| `xnm-usability-test-plan` | `references/xnm-usability-test-plan.md` |
| `xnm-ux-metrics-heart` | `references/xnm-ux-metrics-heart.md` |
| `xnm-design-build-parity` | `references/xnm-design-build-parity.md` |
| `xnm-design-critique-session` | `references/xnm-design-critique-session.md` |
| `xnm-design-system-lint` | `references/xnm-design-system-lint.md` |
| `xnm-heuristic-evaluation` | `references/xnm-heuristic-evaluation.md` |
| `xnm-mobile-app-audit` | `references/xnm-mobile-app-audit.md` |
| `xnm-review-orchestrator` | `references/xnm-review-orchestrator.md` |
| `xnm-review-publisher` | `references/xnm-review-publisher.md` |
| `xnm-rtl-ltr-bidi-review` | `references/xnm-rtl-ltr-bidi-review.md` |
| `xnm-translation-check` of the plugin `xnm-globalization` | `references/xnm-translation-check.md` |
| `xnm-ui-pixel-qa` | `references/xnm-ui-pixel-qa.md` |
| `xnm-web-audit` | `references/xnm-web-audit.md` |
| `xnm-abnormal-case-finder` | `references/xnm-abnormal-case-finder.md` |
| `xnm-spec-traceability` | `references/xnm-spec-traceability.md` |
| `xnm-spec-writer` | `references/xnm-spec-writer.md` |
| `xnm-use-case-writer` | `references/xnm-use-case-writer.md` |
| `xnm-accessibility-review` | `references/xnm-accessibility-review.md` |
| `xnm-persuasive-design-review` | `references/xnm-persuasive-design-review.md` |
| any other general skill | `references/domain-brief.md` |
| `xnm-ux-writing`, `xnm-writing-review`, `xnm-figma-english-editor` | `references/xnm-ux-writing.md` |

---

## File: `references/domain-brief.md`

# Domain brief: e-commerce pack

This file is the pack's fallback. A general skill that has no file of its own in this pack (for example an interview guide, a roadmap, an ideation session, an information architecture) reads this brief and applies it. Scope: online retail and marketplaces.

## People and roles
Browser with no intent yet, goal-directed buyer, bargain hunter, gift buyer, repeat customer, first-time visitor from an ad, marketplace seller, customer after purchase (delivery, return, complaint), support staff.

## Contexts and moments that matter
Mostly mobile, often interrupted; arrival deep on a product page from search or an ad; comparison across tabs and shops; peak periods; delivery and returns as part of the experience.

## Sensitive data
Addresses, payment details, purchase history (which can reveal health, religion or family matters), behavioural tracking for advertising.

## Doing research in this field
Test with participants' own real shopping tasks where possible; a made-up task hides what matters in choice. Do not record real card details. Analytics and reviews are rich sources, with their bias stated.

## Law and regulation (risks to confirm, never findings)
Information and total price before the order, duties, withdrawal and return, guarantees, reviews, reference prices, subscriptions, cookies, accessibility. The rows by market, with dates and sources: `references/law-and-standards.md`.

## Vocabulary
Product listing page, product detail page, variant, basket or cart, guest checkout, order confirmation, returns, unit price, reference price.

## Applying it by type of work
- Research: follow the whole journey to delivery and return, not only to the order button.
- Strategy and metrics: conversion is not the only outcome, because hidden costs raise it too; watch returns, contacts, disputes and repeat purchase.
- Design and IA: category structure, filters and on-site search carry most of the findability; costs and delivery dates appear early.
- Experiments and persuasion: urgency and scarcity must be true; never test a variant that hides cost or makes cancelling harder.

## What a specialist must still check
Consumer law for each market, payment and fraud, merchandising and catalogue data quality.

## In the report
Say that the e-commerce pack was applied through its domain brief and that the pack has no checks specific to the skill that was run.

---

## File: `references/law-and-standards.md`

# Law and standards for online shops

Starting points for searching. Every row is a risk for legal to confirm, never a finding of violation. Read only the rows for the target market: where the goods go to and where the buyer lives, not where the shop is. State of 30 December 2026.

"Official" means a page of the regulator or lawmaker was read. "Secondary" means a law firm or the press: confirm it in the text of the law first.

## What touches the interface
| Market | Rule and state | What it means for the design | Source |
|---|---|---|---|
| EU | Online withdrawal function (Consumer Rights Directive, Article 11a), since 19 June 2026 | ECOM-RET-02 | Secondary: https://chambers.com/articles/three-months-into-the-eu-withdrawal-button-regime-operational-impacts-for-online-traders |
| EU | Notice on the legal guarantee and label for a maker's durability guarantee of more than two years, since 27 September 2026 (Regulation (EU) 2025/1960) | The notice is prominent; the label stands beside the product or opens in full with the first click. The form is fixed, do not redraw it in the house style. ECOM-PDP-06 | Secondary: https://www.noerr.com/en/insights/new-labelling-obligations-for-commercial-guarantees-offered-by-producers-and-legal-guarantee-of-conformity-under-the-empco-directive-action-needed-by-september-2026 |
| EU | Customs duty of €3 per kind of item in parcels up to €150, since 1 July 2026, for a limited time | A basket of several kinds of goods costs several times €3. Say before payment whether it is included and who pays. ECOM-CHK-07 | Official: https://commission.europa.eu/news-and-media/news/ensuring-fairness-and-safety-eur3-customs-duty-low-value-parcels-2026-06-29_en |
| EU | Digital Fairness Act: only a proposal, of 11 November 2026 | No duty yet. Use it to see where the law is heading, never as a requirement | Secondary: https://pitch.law/academy/news/2026-11-digital-fairness-act |
| UK | Price transparency (Digital Markets, Competition and Consumers Act; guidance of November 2025) | The total with every compulsory charge from the first price on; delivery shown with it; a running total in the basket; extras only by an active choice. ECOM-CHK-02, ECOM-CART-02 | Secondary: https://www.osborneclarke.com/insights/uk-cma-finalises-guidance-price-transparency-under-dmcca-and-begins-enforcement-action |
| UK | Subscriptions: new rules for contracts from 1 January 2027 | Key facts apart from the other terms; reminders before a trial turns into payment and about every six months, by e-mail or another lasting form and not by push alone; leaving online as easily as joining; a confirmation of the end within 24 hours; 14 days to change one's mind at the start and again after a trial or a yearly renewal. ECOM-SUB-01, ECOM-SUB-02 | Secondary: https://www.hsfkramer.com/notes/crt/2026-11/new-uk-subscription-contracts-regime-ready-to-go-on-1-january-2027 |
| US | Subscriptions: the federal "click-to-cancel" rule of 2024 was struck down in July 2025; a new attempt began in March 2026, with no proposal by 10 December 2026. ROSCA and state laws apply | Do not cite the 2024 rule. Easy cancelling stays the safe design. ECOM-SUB-01 | Secondary: https://www.gibsondunn.com/wp-content/uploads/2026/02/ftc-restarts-negative-option-rulemaking-after-eighth-circuit-vacatur-enforcement-under-rosca-continues.pdf · https://www.getglued.co/updates/ftc-negative-option-rule-comment-deadline |
| US | The duty exemption for parcels up to $800 is suspended for all countries since 29 August 2025 | Shops from abroad show the duty before payment. ECOM-CHK-07 | Official: https://www.federalregister.gov/documents/2026/06/24/2026-12670/indefinite-suspension-of-the-de-minimis-exemption-for-merchandise-arriving-through-all-modes-other |
| India | E-commerce rules as amended in 2026, from 1 January 2027 | The guidelines of 2023 on 13 dark patterns become binding for platforms, with a yearly self-audit and a certificate on show. ECOM-TRU-01, ECOM-CART-02, ECOM-SUB-01 | Secondary: https://www.barandbench.com/law-firms/view-point/regulation-of-dark-patterns-and-e-commerce-platforms-how-not-to-build-a-case-against-yourself-before-1st-january-2027 |
| Vietnam | E-Commerce Law 122/2025/QH15, since 1 July 2026; platforms already registered have time for their terms until 30 June 2027 | Before ordering: goods, tax, delivery and other costs as separate lines; how ranking works is public; reviews are shown in full and unaltered; sellers, also in live sales, are identified; the accepted terms can be opened later from the account. ECOM-CHK-02, ECOM-REV-01, ECOM-MKT-01 | Text: https://hethongphapluat.com/law-no-122-2025-qh15-dated-december-10-2025-on-electronic-commerce.html |

## Named only: look up before use
- US: FTC Act section 5, INFORM Consumers Act for marketplaces, state privacy laws, CAN-SPAM, ADA.
- EU: Omnibus Directive (a price reduction refers to the lowest price of the previous 30 days; how reviews are checked and results ranked), Unfair Commercial Practices Directive, Digital Services Act (trader identity, ban on dark patterns for platforms), General Product Safety Regulation, Price Indication Directive, GDPR and ePrivacy, European Accessibility Act (shops in scope since 28 June 2025), strong customer authentication at checkout. UK: Consumer Contracts Regulations; rules on fake reviews.
- China: E-Commerce Law, consumer rights law (seven-day return), PIPL. India: E-Commerce Rules 2020, Legal Metrology rules (MRP, origin), DPDP Act. Vietnam: Consumer Protection Law 19/2023 and Decree 55/2024, among others for the right to withdraw. Gulf: e-commerce and consumer law of each state.
- Payments: PCI DSS; 3-D Secure flows.

## Not checked, ask the specialist
Food, medicine, alcohol, batteries and waste, product passports, sale by private persons, VAT and sales tax, and every market not named here.

---

## File: `references/xnm-abnormal-case-finder.md`

# Abnormal Case Finder: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Situation dimensions: e-commerce values
| Dimension | Examples of abnormal values |
|---|---|
| V1 Product state | Out of stock between cart and payment; last item bought by someone else; pre-order; item discontinued; seller suspended |
| V3 Connectivity | Connection drops during payment; return from the bank's 3-D Secure page fails; carrier tracking unavailable |
| V5 User / profile | Guest then signs in with a cart on both; two people share an account; a business buyer needing an invoice; a minor buying an age-restricted item |
| V6 Data | No image; very long title; price 0; price with many digits; 50 variants; quantity above stock; an address with no postcode; a PO box |
| V7 Time | Sale ends during checkout; coupon expired; delivery slot taken; cut-off for same-day delivery passed; return window ended yesterday |
| V8 Concurrency | Double tap on "Place order"; same cart edited on two devices; stock reserved by another checkout |
| V10 Language & region | Delivery to a country not served; currency switch mid-session; duties due on delivery; a restricted product for the destination |
| V13 Safety & security | Suspected fraudulent order; account takeover with saved cards; repeated failed payments |
| V14 Order and money | Partial shipment; split payment; partial refund; refund to an expired card; gift card plus card; return of a discounted bundle; delivery failed, parcel lost or damaged |

## Hard cases
Walk these through when the product has the function. Write what buyer, seller, carrier and support each see at that minute.

| Case | Why it is hard | What the design must answer |
|---|---|---|
| Money taken, no order | Bank and shop disagree; the buyer orders again | Does the order exist, where will the answer appear and by when, when does the money come back |
| Price or stock changes between basket and payment | The buyer decided on another sum | What changed, a new consent, never a silent change in either direction |
| Part of an order goes back | Coupon, "3 for 2", free delivery from a sum | The refund before sending, line by line, and why it is less than the price |
| One basket, three sellers | Three deliveries, three return rules, one payment | Who sends what and when, which rules apply to which line, whom to ask |
| Duty asked for at the door | The buyer believes the shop has cheated or that it is a fraud | What was said before payment, how to tell a real request from a false one, what a refusal costs |
| A trial turns into a subscription | The person forgot, or cancelled in the wrong place (app store or shop) | The reminder in time, where this contract is held, confirmation of the end |
| Age check fails at the door | The buyer is away, somebody else opens | What happens to goods, costs and a second try |
| "Delivered", but nothing is there | The photo shows another door; carrier and shop point at each other | One place to report it, who acts next, by which date |
| A gift is returned | The receiver has no account and must not see the price; the giver should not be told | Return without the buyer's account, credit instead of the card |
| Refund and dispute at the bank run together | The money comes twice or not at all | Which one counts and what the buyer has to do |
| The seller vanishes or is suspended | Open orders, returns, guarantees | What the marketplace takes over, until when |
| Order by an assistant or an automatic reorder | Nobody looked at the price or the variant | Limits set beforehand, confirmation, a way back |

## Pairs that are often forgotten
Order and change of the order · add a coupon and remove it · subscribe, pause, end · save a card and delete it · write a review and correct it · restock alert and its end · deliver and collect a return · guest order and later account.

---

## File: `references/xnm-accessibility-review.md`

# Accessibility review: e-commerce pack

Additions for online retail and marketplaces. Apply them on top of the skill; where the two differ, the stricter one applies. Every code here carries this pack's tag (`ECOM-`) and is the pack's own check: it adds to the skill's checks and never replaces one. Legal points are risks to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| ECOM-AX-01 | Product images have text alternatives that describe what a buyer needs to know; colour and size options have text names. | M |
| ECOM-AX-02 | Filters, sort, galleries and carousels work with a keyboard and announce the change in results. | M |
| ECOM-AX-03 | The whole checkout, including the embedded payment step, can be completed with a keyboard and a screen reader. | M |
| ECOM-AX-04 | Timed offers and baskets that expire can be extended. | M |

Levels are a starting point: raise to C where the problem blocks a task for some users.

---

## File: `references/xnm-cognitive-walkthrough-goms.md`

# Cognitive Walkthrough & GOMS: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Count fields in checkout, not only screens; each field is an M + keystrokes. Compare guest, returning and wallet payment paths.
- Walk the path for a first-time buyer on mobile web with no saved data: that is the worst and the most common case.
- Hick's law on listings and menus: flag long unsorted filter lists and mega-menus.
- Question 4: after "Place order", is it unmistakable that the order went through?

---

## File: `references/xnm-design-benchmark-research.md`

# Design Benchmark Research: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Targets
The leading general marketplace and the leading specialist in the category, in each target market; a direct-to-consumer brand known for its checkout; a quick-commerce or grocery player if delivery slots matter. Local leaders differ by market, so pick per market rather than globally.

## What published research supports
Use these as reasons to look, not as rules, and say how far they reach.

| Finding | Reach | Source |
|---|---|---|
| Buyers who saw the fees only at the end spent about 21% more and were 14% more likely to finish. Conversion rewards hiding the cost: it cannot be the only measure. ECOM-CHK-02 | Large field experiment on one US ticket platform, 2021 | https://newsroom.haas.berkeley.edu/research/buyer-beware-massive-experiment-shows-why-ticket-sellers-hit-you-with-hidden-fees-drip-pricing/ |
| Mild dark patterns more than doubled sign-ups for a doubtful service, aggressive ones nearly quadrupled them. ECOM-CART-02 | US adults, experiment, 2021 | https://chicagounbound.uchicago.edu/law_and_economics/941/ |
| About 70% of baskets are left. Named reasons: extra costs 40%, slow delivery 20%, no trust with the card 19%, forced account 18%, long checkout 17%. ECOM-CHK-01, ECOM-CHK-02 | Mean of 50 studies with different methods; reasons from a US survey, size not stated. Many who leave were only looking | https://baymard.com/blog/cart-abandonment-rate |
| People given a delivery speed work out the date themselves and differ; a shown date is taken as a promise. ECOM-PDP-01 | Shop checkout | https://baymard.com/research-articles/shipping-speed-vs-delivery-date |
| Information on fit (a virtual fitting room) raised sales and lowered returns. ECOM-PDP-04 | Field experiments in clothing; only the summary was read | Gallino and Moreno, 2018, doi 10.1287/msom.2017.0686 |

## Sources
The live sites and apps (most of the funnel is public up to payment); store listings and release notes; help and returns pages; public usability research on e-commerce (for example Baymard Institute); pattern libraries; store reviews for pain points. Stop before paying; say that the payment step was not completed.

## Extra profiling criteria
Search and filtering; product page content and order of information; price and discount presentation; delivery estimate and options; cart behaviour; guest checkout; number of checkout steps and fields; payment methods; order tracking; returns and refunds; reviews; personalisation and recommendations; loyalty; subscription management.

## Technical constraints
Commerce platform and its checkout limits; inventory and price latency; search engine; payment service provider and 3-D Secure; tax and duty calculation; address validation; fulfilment and carrier integrations; performance budgets on mobile networks.

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only.

---

## File: `references/xnm-design-build-parity.md`

# Design–Build Parity: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Compare with real catalogue extremes: no image, very long title, zero stock, sale price, many variants.
- Check the build on a mid-range phone and a slow network; layout shift during load is a parity defect here.
- PAR-02: a wrong price format, tax label or legal button text in the build is C.
- Walk the checkout in the payment provider's test mode; never place a real order.

---

## File: `references/xnm-design-critique-session.md`

# Design Critique Session: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- State the business goal next to the user goal (conversion, basket size, returns rate) and say which the session serves.
- Bring funnel data and the returns reasons; critique the step with the largest drop first.
- Persuasion is in scope: for each urgency, scarcity or default, ask whether it is true and whether the user would feel misled afterwards.

---

## File: `references/xnm-design-system-lint.md`

# Design System Lint: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| DS-07 | Product card, price block (regular, sale, reference, unit price), stock badge, quantity stepper, rating and cart row exist as components with all states, including out of stock and loading | M |
| ECOM-DS-01 | Sale and urgency colours are tokens with sufficient contrast; a discount is never signalled by colour alone | M |
| ECOM-DS-17 | Image containers have fixed aspect ratios per template so listings do not jump | m |

---

## File: `references/xnm-heuristic-evaluation.md`

# Heuristic Evaluation: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Set A: check questions for e-commerce
| # | Check question |
|---|---|
| N1 | Does the user always know what is in the cart, the running total and the step of checkout? Is order status current? |
| N3 | Can items, quantities, address and payment be changed at any step without starting again? Can an order be cancelled? |
| N5 | Are wrong sizes, wrong addresses and double orders prevented? Is the final total confirmed before payment? |
| N6 | Are recent searches, viewed items, saved addresses and payment methods offered instead of re-entry? |
| N8 | Does the product page lead with what decides the purchase, with promotions not crowding it? |

## Set D: commerce-specific heuristics
| # | Heuristic |
|---|---|
| D1 | Total cost known early: no cost appears for the first time at the last step |
| D2 | Honest persuasion: urgency, scarcity and social proof reflect real data |
| D3 | Enough information to decide without leaving the page |
| D4 | Easy exit: cancelling, returning and unsubscribing are as easy as buying |
| D5 | The purchase survives interruption: cart and progress are kept |
| D6 | After the sale counts: tracking, changes and refunds are as well designed as checkout |

## Severity
A problem that makes the user pay more than expected, buy something unintended, or unable to cancel or return is at least level 3.

---

## File: `references/xnm-mobile-app-audit.md`

# Mobile App Audit: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Retail and marketplace shopping apps, grocery and quick commerce, subscriptions and memberships, second-hand and peer-to-peer selling, loyalty apps.

## Inputs to ask for
- Business model: own stock, marketplace, or both; who is the seller of record for each listing.
- Markets, currencies, taxes shown inclusive or exclusive, delivery methods, payment methods per market.
- Return and refund policy; guest checkout allowed or not; subscription products.

## Checks
| Code | Check | Level |
|---|---|---|
| ECOM-DSC-01 | Search tolerates typos and synonyms, shows the query, and a no-results page offers a way forward | M |
| ECOM-DSC-02 | Filters and sort: applied filters are visible and removable; counts update; sponsored results are labelled | M |
| ECOM-PDP-01 | Product page: price with tax treatment, availability, delivery estimate to the user's location, return terms, seller identity, before add-to-cart | C |
| ECOM-PDP-02 | Variants (size, colour) show which are out of stock and never switch the price silently | M |
| ECOM-PDP-03 | A discount shows the reference price it is measured against, and the reference is genuine | C |
| ECOM-PDP-04 | Required choices (size, colour, quantity, personalisation) are clear before "add to cart", and a missing choice is pointed to, not answered with a generic error; a size guide gives measurements in the market's units | M |
| ECOM-PDP-05 | A product that is out of stock stays findable, says so before the product page is opened where possible, and offers a restock alert or an alternative | m |
| ECOM-PDP-06 | The legal guarantee, a guarantee of the maker and a paid extension are told apart; the paid one is never offered as if there were no other protection | M |
| ECOM-CART-01 | The cart is kept across sessions and devices when signed in; changes in price or stock since adding are announced | M |
| ECOM-CART-02 | Nothing is added to the cart that the user did not choose (insurance, donations, memberships) | C |
| ECOM-CHK-01 | Guest checkout exists or the reason for requiring an account is given; account creation can wait until after the order | M |
| ECOM-CHK-02 | The full total with delivery, taxes, duties and fees is shown before payment details are asked for | C |
| ECOM-CHK-03 | Address entry: autocomplete, validation by country format, saved addresses, a clear error for an undeliverable address | M |
| ECOM-CHK-04 | The payment methods that matter in the market are offered, wallets first on mobile; card errors say what to fix | M |
| ECOM-CHK-05 | The order button states the obligation to pay and the amount; the order summary is reviewable beside it | C |
| ECOM-CHK-06 | A failed or interrupted payment says whether an order was created and whether money was taken | C |
| ECOM-CHK-07 | For a cross-border order, who pays import duties and taxes, and roughly how much, is stated before payment; delivery options show a date range for the address, the cost and the order cut-off time | C |
| ECOM-CHK-08 | A discount code says why it does not apply (expired, minimum spend, excluded items), shows what it took off and from which lines, and partial payment by gift card or store credit shows the remaining amount and method | m |
| ECOM-CHK-09 | Age-restricted, prescription or regulated goods state the check that will be made (at order or at delivery) before the user commits | M |
| ECOM-ORD-01 | Order confirmation in app and by message: items, total, delivery estimate, how to change or cancel | M |
| ECOM-ORD-02 | Tracking shows real states with times; a delay is announced with a new estimate and options | M |
| ECOM-ORD-03 | Until dispatch the order shows what can still be changed or cancelled and until when; an order split into several parcels shows each with its own status; a missed delivery states what happens next | M |
| ECOM-ORD-04 | Pick-up in store or at a locker states where, opening hours, how long the order is held and what to bring, with a code that works offline | M |
| ECOM-RET-01 | Return, cancel and refund start from the order, state cost, deadline and refund method, and show refund progress | C |
| ECOM-RET-03 | Before a part of an order is returned, the refund is shown line by line: the share of a discount or bundle, delivery costs, a lost free-delivery threshold, gift card and card | M |
| ECOM-RET-02 | Where a statutory withdrawal right applies, an online withdrawal function is easy to find for the whole period | C (EU) |
| ECOM-SUB-01 | A subscription states price, billing period, renewal date and how to cancel before purchase; cancelling is as easy as subscribing | C |
| ECOM-SUB-02 | A trial or a long renewal is announced in time to act, with date, amount and the way out, by a channel that stays (e-mail, not push alone); after cancelling, the end date and what still arrives are confirmed | C |
| ECOM-REV-01 | Reviews say whether they come from verified buyers; ratings show count and distribution; incentivised reviews are labelled | M |
| ECOM-MKT-01 | On a marketplace each listing shows who sells and who ships, and whether the seller is a business or a private person | C |
| ECOM-TRU-01 | No false urgency or scarcity: timers, "only 2 left" and "5 people are viewing" reflect real data | C |
| ECOM-NOTIF-01 | Order and delivery messages are separate from marketing and cannot be turned off together | M |

## Dark patterns to flag
Drip pricing (it sells more, so a rise in conversion never justifies it), confirm-shaming, pre-selected add-ons, forced account creation, disguised ads, hard-to-find cancel, nagging permission prompts, basket sneaking.

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only.

---

## File: `references/xnm-persona-jtbd.md`

# Persona & JTBD: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Starting personas (provisional; verify with market data)
| Code | Group | Points to watch |
|---|---|---|
| P1 | Goal-directed buyer | Knows the product; wants search, price, delivery date and a fast checkout |
| P2 | Browser | Explores; needs good categories, images, saved items |
| P3 | Deal seeker | Compares prices, uses coupons, sensitive to delivery cost |
| P4 | Researcher of an expensive item | Reads specifications and reviews over several visits and devices |
| P5 | Gift buyer | Different delivery address, gift receipt, deadline |
| P6 | First-time customer of the shop | Low trust; looks for seller identity, returns terms, payment safety |
| P7 | Repeat or subscription customer | Reorder, manage renewals, loyalty |
| P8 | Buyer from another country | Language, currency, duties, delivery limits |
| P9 | Seller on a marketplace | Listing, orders, payouts, disputes |

## Job story example
"When I need something by Friday, I want to see what will arrive in time and what it costs in total, so that I do not find out at the last step that it cannot."

## Journey map
Stages: need / search and compare / decide / checkout / wait and track / receive / use / return or reorder.

---

## File: `references/xnm-persuasive-design-review.md`

# Persuasive design review: e-commerce pack

Additions for online retail and marketplaces. Apply them on top of the skill; where the two differ, the stricter one applies. Every code here carries this pack's tag (`ECOM-`) and is the pack's own check: it adds to the skill's checks and never replaces one. Legal points are risks to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| ECOM-PD-01 | Stock counts, countdown timers and "people are viewing" messages come from real, current data, and the source is on record. | M |
| ECOM-PD-02 | Reference prices and discounts are genuine under the market's rules (to confirm). | M |
| ECOM-PD-03 | Nothing is added to the basket without a clear choice. | M |
| ECOM-PD-04 | Reviews are from real buyers; how they are collected and ordered is stated. | M |
| ECOM-PD-05 | Cancelling a subscription takes no more steps than subscribing. | M |

Levels are a starting point: raise to C where the claim is false, the exit is blocked, or the person is in a vulnerable situation.

---

## File: `references/xnm-review-orchestrator.md`

# Review Orchestrator: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
Mobile app · mobile web · desktop web · email and messages for order updates.

## Chains
- Before handover: if the product has a mobile web channel with a checkout and it is not in the requested scope, propose adding it, with the share of traffic or orders it carries where the user has that figure. Do not add it without the user's agreement, and do not assume it carries the most traffic.
- Finishing the UI: `xnm-web-audit` PERF group is mandatory for listing and product pages.

## Topics triggered by what the inventory finds
| Seen in the design | Add |
|---|---|
| Search, listing, filters | groups DSC, NAV |
| Product page | groups PDP, REV, TRU · `xnm-writing-review` |
| Cart and checkout | groups CART, CHK · `xnm-cognitive-walkthrough-goms` · `xnm-abnormal-case-finder` |
| Orders, returns, subscriptions | groups ORD, RET, SUB |
| A marketplace | group MKT |

## Merge order
Unexpected cost and consumer-law risk first, then checkout blockers, then discovery.

---

## File: `references/xnm-review-publisher.md`

# Review Publisher: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Jira labels: `checkout`, `pdp`, `search`, `returns`, and `consumer-law` for findings on price display, cancellation or withdrawal.
- Stakeholder summary: order risks as unexpected cost and legal exposure first, then checkout blockers, then conversion.
- Where funnel data exists, attach the affected step and its drop-off to each finding.

---

## File: `references/xnm-rtl-ltr-bidi-review.md`

# RTL / LTR / Bidi Review: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Must not mirror
- Product photographs, packaging images and brand logos.
- Prices, order numbers, tracking codes and phone numbers: digits stay LTR within an RTL line.
- Size charts with numeric scales: confirm column order with a native reviewer.

## Checks
| Code | Addition | Level |
|---|---|---|
| BIDI-03 | Checkout steppers, carousels, rating stars and progress of delivery run in the reading direction | M |
| BIDI-04 | Currency and discount percentages sit on the correct side; "-20%" does not render as "%20-" | M |

---

## File: `references/xnm-spec-traceability.md`

# Spec Traceability: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Trace each legal requirement of the target markets (price display, order button wording, withdrawal function, seller identity) to a screen; a required element with no screen is C.
- TRACE-06: the state list adds out of stock, price changed, payment failed, payment outcome unknown, order cancelled, return in progress, refunded.
- Emails and messages sent by the flow are part of the design: list them in the matrix with the screens.

---

## File: `references/xnm-spec-writer.md`

# Spec Writer: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Sections to add
- Price logic: which price is shown (regular, sale, member, unit), tax inclusive or exclusive per market, rounding, currency.
- Stock and availability states: in stock, low stock (with the real threshold), back-order, pre-order, out of stock, discontinued.
- Promotions: eligibility, stacking, what is shown when a code fails.
- Cart rules: merge on sign-in, expiry, price or stock change since adding.
- Checkout: fields per country, validation, payment methods per market, 3-D Secure outcomes, order creation versus payment capture.
- Post-order: status model, cancel and change windows, return and refund flow, messages sent at each status.
- Legal texts and button labels per market, with their IDs.

## Rules
- Any countdown, stock message or "popular" badge has its data source written in the spec; none is static.

---

## File: `references/xnm-translation-check.md`

# Translation Check: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| L10N-05 | Price format, tax wording (incl./excl. VAT, GST), sizes (EU/UK/US), weights and measures, date format for delivery estimates, address format per country | M |
| ECOM-L10N-12 | Terms with legal weight (withdrawal, warranty, guarantee, refund, order with obligation to pay) use the wording the market's law expects | C |
| ECOM-L10N-11 | Product data from a catalogue is checked separately from interface strings; untranslated catalogue text is reported, not silently accepted | m |

---

## File: `references/xnm-ui-pixel-qa.md`

# UI Pixel QA: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| ECOM-PX-01 | Product grids keep equal card heights with one-line and three-line titles, with and without badges | M |
| PX-08 | Long product names, long prices with currency, and long variant names are not clipped in the cart or the order summary | M |
| PX-11 | Product images are not stretched or cropped so that the product is cut | M |
| PX-15 | Break test with the longest translated button labels ("Add to cart", "Buy now") at the narrowest breakpoint | M |

---

## File: `references/xnm-usability-test-plan.md`

# Usability Test Plan: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Give tasks with a real constraint (a budget, a deadline, a size) rather than "buy a product".
- Test on the participant's own phone where possible; mobile web as well as the app.
- Use the payment provider's test mode and a test address; never real payment details.
- Tasks to cover: find a specific product, choose a variant, understand total cost and delivery date, change the cart at checkout, cancel or return an order, cancel a subscription.
- Measures: findability, checkout completion, form errors per field, whether the participant can state total cost and return terms before paying.
- Add a first-click or tree test for category structure before visual design is final.

---

## File: `references/xnm-use-case-writer.md`

# Use Case Writer: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Template fields
```
Primary actor: Guest shopper | Signed-in customer | Subscriber | Marketplace seller | Support agent | System
Secondary actors: payment provider, carrier, warehouse, tax service, fraud screening
States allowed: guest or signed in · cart state · order status (placed, paid, packed, shipped, delivered, returned, refunded)   ← state how behaviour differs
```

## Writing rules
- Every purchase UC has flows for: item out of stock during checkout, price changed, payment declined, payment outcome unknown, address undeliverable, promotion invalid.
- Post-order UCs (cancel, change, return, refund) are written as first-class use cases, not as exceptions.

---

## File: `references/xnm-ux-metrics-heart.md`

# UX Metrics (HEART): e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## HEART signals
| Dimension | Suggested signals |
|---|---|
| Happiness | Post-purchase and post-delivery CSAT; review rating of the shop; complaints per 1,000 orders |
| Engagement | Sessions with a search or a product view; items saved; share of sessions with add-to-cart |
| Adoption | First purchase rate of new visitors; account creation after guest checkout; use of a new payment method |
| Retention | Repeat purchase rate at 30/90 days; subscription renewals; churn after a bad delivery |
| Task success | Search success (a product view after a search), cart-to-checkout rate, checkout completion by step, payment success, form error rate |

## Measures the industry requires
- Funnel conversion by device, with drop-off per checkout step.
- Zero-result search rate.
- Return rate and reasons; "item not as described" is a design signal for the product page.
- "Where is my order" contacts per 100 orders.
- Cancellations of subscriptions started and completed (a gap signals a blocked exit).
Do not treat conversion alone as success: pair it with returns, cancellations and complaints.

---

## File: `references/xnm-ux-writing.md`

# UX Writer: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the references of every `xnm-ux-writing` skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
Mobile, web, plus transactional email and messages (order confirmation, dispatch, delay, refund). Marketing copy is out of scope unless asked.

## Checks against real conditions
- States of an order: placed is not paid, paid is not shipped, shipped is not delivered, returned is not refunded.
- Price words: "from", "up to" and "was" carry conditions and must keep them. A discount names its reference price.
- Availability: "in stock" is a claim; "usually ships in" is an estimate and says so.
- Free means free: "free delivery" with a minimum spend states the minimum beside it.
- Urgency and scarcity copy is used only when the data behind it is real.

## Risk level 1 strings
Besides the general kinds: prices and discounts, the order button, subscription and renewal terms, cancellation and withdrawal text, delivery promises, warranty and guarantee wording, anything consumer law prescribes.

## Copy guide additions
- The order button states the obligation and the amount: "Buy now · €49.90", "Order and pay".
- Add-to-cart confirms what was added and offers the next step without blocking.
- Errors at payment say whether the order exists and whether money was taken.
- No confirm-shaming: the decline option is neutral ("No thanks"), never a put-down.
- Empty cart and no-results states suggest a next step.
- Delivery copy gives a date or a range, not "soon".

## Vocabulary
| Term | Plain wording |
|---|---|
| Withdrawal / cooling-off | Changing your mind and sending it back within the legal period |
| Back-order / pre-order | Not in stock yet; we send it when it arrives |
| Duties | Import charges your country may add |
| Seller of record | The business you are buying from |

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only.

---

## File: `references/xnm-web-audit.md`

# Web Audit: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Storefronts, marketplaces, product listing and product detail pages, cart and checkout, account and order pages, landing pages for campaigns.

## Inputs to ask for
Markets and currencies; tax display rule per market; seller model; return policy; the platform (hosted checkout or own).

## Checks
The app pack's groups DSC, PDP, CART, CHK, ORD, RET, SUB, REV, MKT and TRU apply to web with the same codes. Where one of these covers the same ground as the skill's own COM or BOOK checks (ECOM-CHK-02 with COM-01, ECOM-CART-02 with COM-02, ECOM-CHK-06 with COM-04), report the problem once under the skill's code and cite the pack's code beside it. Web adds:

| Code | Check | Level |
|---|---|---|
| COM-01 | Unit price is shown where the market requires it, and price including tax for consumers | C |
| ECOM-NAV-01 | Category structure, breadcrumbs and a persistent cart with item count on every page | M |
| ECOM-NAV-02 | Listing pages keep filter, sort and scroll position when the user returns from a product | M |
| ECOM-SEO-01 | The design leaves room for structured product data, unique titles and indexable category pages; faceted filters do not create duplicate pages | m |
| PERF-01 | The product image is the LCP element: sized, prioritised, with a placeholder of fixed ratio | M |
| PERF-03 | Late-loading price, stock badges, banners and recommendation rows do not shift the layout | M |
| A11Y-04 | Image galleries, zoom and carousels work with keyboard and without dragging | M |
| A11Y-06 | Checkout fields have autocomplete attributes, correct input types and inline errors | M |
| ECOM-COOK-01 | The consent banner offers refusal as easily as acceptance and does not cover the buy button | M |
| ECOM-INTL-01 | Country, language and currency are chosen separately and remembered; duties and delivery limits for the destination are shown before checkout | M |
| ECOM-LEG-01 | Trader identity, contact details, terms, returns and privacy are reachable from every page | M |

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
