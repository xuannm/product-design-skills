# xnm-legal-pack

> Legal topic pack: legal risks in consumer-facing digital products (terms, pricing, subscriptions, dark patterns, accessibility law, AI transparency) for each general skill to flag. Risks for counsel, never legal advice. Loaded when the request says --legal. Not a skill to run alone.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Legal pack

The general skills of this library are written for any industry. This pack holds what legal adds to them, for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). It is not a skill to run on its own. Scope is global: where law differs by market, the files name the regulators and laws of the US, EU, UK, Vietnam, China, India and others as starting points.

## How to use it
1. Run the general skill the task calls for.
2. Open the file in this pack named after that skill (list below); if there is none, open `references/domain-brief.md` and apply it on top of the skill: extra inputs to ask for, extra checks and codes, vocabulary, law. Where the skill and the pack differ, the stricter one applies. Codes: a bare skill code in a pack file (`ACT-01`) is that same check in this field's wording, and replaces the skill's wording and level. A code with this pack's tag (`LGL-PAY-01`) is the pack's own check and adds to the skill. Report each problem once. When two packs, or a pack and the skill, describe the same problem under different codes, report it once, cite every code, and keep the strictest level.
3. Designing, writing or specifying, not only reviewing: also `references/design-by-market.md` (what to settle first, one base with few variants, the moments and their states). Markets, laws, dates and sources: `references/law-and-standards.md`, the rows of the target market only. Open them when the task touches them. No market named: work with the strict base, say so, and ask for the markets once if they change the result.
4. In the report, state that the legal pack was applied.

Legal points are risks for legal and compliance to confirm. Look up every law, date and threshold in the current source for the target market before it goes into a report.

## Files
Named after the skill they add to: `references/xnm-cognitive-walkthrough-goms.md`, `references/xnm-design-benchmark-research.md`, `references/xnm-persona-jtbd.md`, `references/xnm-usability-test-plan.md`, `references/xnm-ux-metrics-heart.md`, `references/xnm-design-build-parity.md`, `references/xnm-design-critique-session.md`, `references/xnm-design-system-lint.md`, `references/xnm-heuristic-evaluation.md`, `references/xnm-mobile-app-audit.md`, `references/xnm-review-orchestrator.md`, `references/xnm-review-publisher.md`, `references/xnm-rtl-ltr-bidi-review.md`, `references/xnm-translation-check.md` (plugin `xnm-globalization`), `references/xnm-ui-pixel-qa.md`, `references/xnm-web-audit.md`, `references/xnm-abnormal-case-finder.md`, `references/xnm-spec-traceability.md`, `references/xnm-spec-writer.md`, `references/xnm-use-case-writer.md`, `references/xnm-accessibility-review.md`, `references/xnm-ai-experience-review.md`, `references/xnm-persuasive-design-review.md`.

| Other skills | Pack file |
| --- | --- |
| any other general skill | `references/domain-brief.md` |
| `xnm-ux-writing`, `xnm-writing-review`, `xnm-figma-english-editor` | `references/xnm-ux-writing.md` |

---

## File: `references/design-by-market.md`

# Designing for several markets: legal

For any skill that designs, writes or specifies a flow that binds, charges, advertises, uses AI or reaches minors. Legal details and sources: `law-and-standards.md`. Personal data: `design-by-market.md` of `xnm-privacy-pack`. This page helps to prepare a design and the questions for counsel; it is not legal advice.

## 1. Settle before the first screen
Markets, by where the people are · consumers or businesses · ages likely · what is bought or agreed to, and how it ends · where an AI talks, creates, ranks or decides · whether people publish content · proposals and drafts kept apart from law in force. What is unknown is an assumption with an owner.

## 2. One base, few variants
Build one strict base; make a variant only where a law fixes words, a label, an age, a time or a function. A proposal is never a requirement: note it as "to watch". Each variant records market, what differs, the row in the law page, the text ID, who confirmed it, and from which date it holds. A date ahead goes into the plan together with the work it needs.

## 3. The moments and their states
| Moment | Base design | States that are often missing | Market changes it |
|---|---|---|---|
| Talking with an AI | Said in the first message and visible in the header, in words: "AI assistant, not a person"; a way to a human where it matters | Handed to a human and back · asked "are you human?" · voice only · an agent that writes to a third person | Repeats: California for minors, China for signs of dependence |
| Companion or emotional AI | The base above, an easy end, no guilt when leaving | Signs of self-harm: the help stands first · long session · parent's controls | Several US states and China; elsewhere a sound base |
| Generated picture, sound, video, text | A fixed label at the first sight of it, near the content, that a screen reader reads | Shared, embedded, downloaded, cropped · partly edited by a person · label disputed · declared at upload by the user | Form and exceptions: EU, Vietnam, China, India, South Korea |
| Price | Everything that must be paid, from the first price on | Personal price · price changed during the session · currency or tax unknown | New York: fixed words for a price set from personal data |
| Agreement and order | The effect in one sentence above the button; the button names the act and the cost | Declines · new terms for an old account · payment failed after agreeing | Words of the order button, EU |
| Subscription and end | Trial end, next date and amount in sight; leaving where joining was, in no more steps | Leaving during the trial · paid through a store · offer to stay shown once at most | Withdrawal function: EU. Reminders and confirmation: UK |
| Advertising | Marked as such; a real close button of full size, one tap | Closed and comes back · ad reported · ad beside sensitive content | Vietnam: 5 seconds at most |
| Minors | Private, no autoplay, no streaks, quiet at night, by default for all under the age | Age unknown · parent signs up or refuses · turns 16 or 18 · wrongly taken for a child · existing account now under the limit | Age and way of checking; see the law page |
| Reporting and removal | From the item itself; the reason, the time and the outcome are told | Reporter without an account · poster contests · urgent intimate image | US: 48 hours for intimate images. EU: statement of reasons |
| Limiting or closing an account | Why, what still works, data and balance, how to contest | Mistake put right · closed for age | EU platforms |

## 4. Weigh it like a designer, not only like a lawyer
- **Symmetry.** Count steps, sizes, colours and words on the way in and on the way out. Difference that favours the company needs a reason you would say aloud.
- **A notice nobody sees is no notice.** Labels compete with the content; people overlook what looks like an advertisement (banner blindness). Test whether they noticed it and what they think it means, not whether it was on the screen.
- **A label is not a licence.** "Made with AI" does not repair a misleading picture; a warning does not repair a harmful default.
- **Warnings wear out.** Every added pop-up weakens the next. First change the default, then the flow, then add words.

## 5. Hand over
A table: moment, market, what is shown (text ID), default, what is stored as evidence, valid from, row in the law page, open question, who answers it. No row says "compliant".

---

## File: `references/domain-brief.md`

# Domain brief: legal pack

This file is the pack's fallback. A general skill that has no file of its own in this pack (for example an interview guide, a roadmap, an ideation session, an information architecture) reads this brief and applies it. Scope: legal risk in product design, across industries.

## People and roles
Consumer, business customer, minor, person with a disability, the organisation's counsel and compliance owner, a regulator reading the screens later.

## Contexts and moments that matter
Legal moments in a flow: forming a contract, stating a price, accepting terms, subscribing and cancelling, advertising claims, reviews, user content, age gates, use of AI.

## Sensitive data
Evidence of consent and acceptance: what was shown, when, which version.

## Doing research in this field
Participants sign an informed consent form and, where needed, a confidentiality agreement; minors need a guardian's consent; incentives may have tax or anti-bribery limits; recordings and quotes are used only as consented. Competitor material is used within copyright and terms of use.

## Law and regulation (risks to confirm, never findings)
Consumer protection, unfair commercial practices and deceptive design, distance contracts and withdrawal, subscription cancellation, accessibility law, advertising and endorsement rules, AI transparency duties, intellectual property. They differ by market and change often. The rows by market, with dates and sources: `references/law-and-standards.md`.

## Vocabulary
Offer and acceptance, pre-contract information, withdrawal, auto-renewal, material term, disclosure, endorsement, conformity.

## Applying it by type of work
- Research: plan consent and the handling of recordings before recruiting.
- Strategy and roadmap: legal deadlines are fixed dates; list them first (the table "Dates ahead" in the law page), and keep proposals apart from law in force.
- Design of flows and screens: start with `references/design-by-market.md`.
- Design and IA: legal information sits where the decision is made, in plain words, never only behind a link.
- Experiments and persuasion: a variant with a different price display, consent wording or cancellation path needs counsel's sign-off before it runs.

## What a specialist must still check
Everything here: this pack raises risks and questions for counsel and is never legal advice.

## In the report
Say that the legal pack was applied through its domain brief and that the pack has no checks specific to the skill that was run.

---

## File: `references/law-and-standards.md`

# Law and standards: consumer, AI and platform rules

Starting points for searching. Every row is a risk for counsel to confirm, never a finding of violation and never legal advice. Read only the rows for the target market: where the people are, not where the company is. State of 31 December 2026. How to turn the rows into screens: `design-by-market.md`. Personal data: the law page of `xnm-privacy-pack`.

"Official" means a page of the regulator or lawmaker was read. "Text" means the text of the law on a law portal. "Secondary" means a law firm or the press: confirm it in the text of the law first.

## Artificial intelligence
| Market | Rule and state | What it means for the design | Source |
|---|---|---|---|
| EU | AI Act, Article 50, since 2 August 2026: people are told that they deal with an AI unless it is obvious | At the place of contact, at each new conversation, and when an agent acts for somebody. Not in the terms only, and "assistant" alone is not enough. LGL-AIT-01, LGL-AIT-04 | Secondary: https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force · https://www.faegredrinker.com/en/insights/publications/2026/7/eu-ai-act-commission-confirms-transparency-code-of-practice-as-adequate-and-publishes-final-version-of-its-guidelines-on-transparency-obligations |
| EU | The same Article: generated content. Machine-readable marks also for systems on the market before August, since 2 December 2026 | A deepfake carries a visible label the first time it is seen, sound alone a spoken or written one. Text on matters of public interest is labelled unless a person holds real editorial responsibility. The Commission offers an optional EU icon in three variants with its voluntary code. LGL-AIT-02, LGL-AIT-06 | Official: https://digital-strategy.ec.europa.eu/en/faqs/code-practice-transparency-ai-generated-content · Secondary: the pages above |
| EU | The same Act after its change of July 2026: high-risk uses from 2 December 2027 (Annex III: for example hiring, credit) and 2 August 2028 (inside regulated products); a ban on making intimate images of people without consent | Plan human oversight and explanations into such features now; do not claim that they are due today. | Secondary: https://www.whitecase.com/insight-alert/eu-ai-omnibus-enters-force-amending-ai-act |
| US, states | Companion chatbots: New York, California and Hawaii in force; nine more states in 2027, among them Colorado, Washington and Oregon | Says it is not human; some states want it again in long talks. Signs of self-harm lead to help. For minors no points, streaks or emotional pull. LGL-AIT-04, LGL-AIT-05, LGL-AGE-02 | Secondary: https://techpolicy.press/what-12-state-companion-bot-laws-demand-of-ai-providers |
| US, California | SB 243, companion chatbots. Customer service, productivity and simple game characters are outside | Known minors: at least every three hours a reminder to take a break and that this is not a human. The protocol for self-harm is published. The product says that it may not suit some minors. LGL-AIT-04, LGL-AIT-05 | Text: https://legiscan.com/CA/text/SB243/2025 |
| Vietnam | Law on Artificial Intelligence 134/2025/QH15, since 1 March 2026. Systems from before have until 1 March 2027; in health, education and finance until 1 September 2027 | People can tell that they are talking with an AI. LGL-AIT-01 | Text: https://hethongphapluat.com/law-no-134-2025-qh15-dated-december-10-2025-on-artificial-intelligence.html (Articles 11 and 35) |
| Vietnam | Decree 142/2026/ND-CP, since May 2026: notice and label for generated content that could be taken for real, for professional use | Before or at the first contact, clear, not hiding the content: on it, in the title or caption, in the interface, or spoken. Films and art may put it in the credits. Not needed for pure quality corrections, spelling, summary or faithful translation, or internal use. LGL-AIT-02, LGL-AIT-06 | Secondary: https://lsvn.vn/thong-bao-va-gan-nhan-nhan-biet-noi-dung-do-ai-tao-ra-the-nao-a172678.html |
| China | Labels for generated content, since 1 September 2025 | Visible label by kind: text at start, end or middle or in the interface; sound; image; video on the first screen; virtual scenes. A downloaded file keeps it. Platforms check marks, warn, and ask people to declare what they upload. LGL-AIT-02, LGL-AIT-06 | Text, translated: https://www.chinalawtranslate.com/en/ai-labeling/ |
| China | Companion and emotional services, since 15 July 2026. Customer service and work assistants are outside | Not a human: said clearly. For people who show signs of dependence a reminder after every two hours. Leaving works by button, voice or word and is never hindered. A mode for minors; no virtual partners for them. A contact for emergencies. LGL-AIT-04, LGL-AIT-05, LGL-AGE-02 | Secondary: https://www.lw.com/en/insights/2026/07/china-introduces-rules-for-ai-companion-and-emotional-interaction-services |
| India | IT Rules as amended, since 20 February 2026 | Generated content carries a prominent label and lasting marks that cannot be removed. Large platforms ask for a declaration at upload and check it. Ordinary editing, accessibility and translation are outside. LGL-AIT-02, LGL-AIT-06 | Secondary: https://www.hlc.com/en/publications/india-introduces-mandatory-labelling-for-ai-and-3hour-takedown-for-illegal-content |
| South Korea | AI Basic Act, since 22 January 2026; the ministry announced about a year without fines | Told beforehand that the product uses generative or high-impact AI; output labelled; what looks real is clearly marked. High-impact uses: explanation and a human who can step in. LGL-AIT-01, LGL-AIT-02 | Secondary: https://www.cooley.com/news/insight/2026/2026-01-27-south-koreas-ai-basic-act-overview-and-key-takeaways |

## Prices, contracts, advertising
| Market | Rule and state | What it means for the design | Source |
|---|---|---|---|
| EU | Online withdrawal function, since 19 June 2026 | LGL-WDR-01 | Secondary: https://chambers.com/articles/three-months-into-the-eu-withdrawal-button-regime-operational-impacts-for-online-traders |
| EU | Digital Fairness Act: a proposal of 11 November 2026 (manipulative and addictive design, subscriptions, a human in customer service, gambling-like features for minors) | No duty yet. Shows where the law is heading; mark ideas taken from it as such | Secondary: https://www.scl.org/digital-fairness-act-eu-proposes-biggest-overhaul-of-consumer-law-in-two-decades/ |
| UK | Subscriptions: new rules for contracts from 1 January 2027 | Key facts apart, reminders, leaving online as easily as joining. LGL-SUB-01, LGL-SUB-02 | Secondary: https://www.hsfkramer.com/notes/crt/2026-11/new-uk-subscription-contracts-regime-ready-to-go-on-1-january-2027 |
| US | Subscriptions: the federal "click-to-cancel" rule of 2024 was struck down in July 2025 and a new attempt began in 2026. ROSCA and state laws apply | Do not cite the 2024 rule. Easy cancelling stays the safe design. LGL-SUB-01 | Secondary: https://www.gibsondunn.com/wp-content/uploads/2026/02/ftc-restarts-negative-option-rulemaking-after-eighth-circuit-vacatur-enforcement-under-rosca-continues.pdf |
| US, New York | Prices set by an algorithm from personal data, since 10 November 2025; exceptions exist, among them insurers | Beside the price, in these words: "THIS PRICE WAS SET BY AN ALGORITHM USING YOUR PERSONAL DATA". LGL-PRC-04 | Secondary: https://www.kelleydrye.com/viewpoints/blogs/ad-law-access/new-yorks-algorithmic-pricing-disclosure-law-takes-effect |
| India | E-commerce rules as amended, from 1 January 2027 | The guidelines on 13 dark patterns become binding for platforms, with a yearly self-audit. LGL-DP-01 | Secondary: https://www.barandbench.com/law-firms/view-point/regulation-of-dark-patterns-and-e-commerce-platforms-how-not-to-build-a-case-against-yourself-before-1st-january-2027 |
| Vietnam | Online advertising, Decree 342/2025/ND-CP, since 15 February 2026 | A moving ad can be closed after 5 seconds at most, a still one at once; one tap, no false or hidden close button; visible ways to report an ad and to refuse a kind of ad. LGL-ADV-02 | Press: https://vietnamnet.vn/en/vietnam-to-limit-online-ad-skip-time-to-5-seconds-starting-february-15-2478911.html |
| Vietnam | Consumer Protection Law 19/2023/QH15, Article 10, platforms | Criteria for ranking are public; reviews are neither hidden nor altered unless unlawful; bundled apps are not forced and can be removed. LGL-CMP-01, LGL-REV-01, LGL-DP-01 | Text: https://hethongphapluat.com/luat-bao-ve-quyen-loi-nguoi-tieu-dung-2023/khoan-3-dieu-10 |

Shops, baskets, delivery, returns and Vietnam's E-Commerce Law: the law page of `xnm-ecommerce-pack`.

## Minors and user content
| Market | Rule and state | What it means for the design | Source |
|---|---|---|---|
| EU | Guidelines on minors under the Digital Services Act: voluntary, the yardstick of the Commission | Private accounts by default; autoplay, streaks, read receipts and push off by default; more say over the feed; a check of age that fits the risk. LGL-AGE-01, LGL-AGE-02 | Official: https://digital-strategy.ec.europa.eu/en/library/commission-publishes-guidelines-protection-minors |
| EU | "Kids Act": a proposal of September 2026 (none under 13, accounts led by parents at 13 and 14) | No duty yet | Press: https://thenextweb.com/news/eu-kids-act-social-media-under-13-ban |
| UK | No social media accounts under 16, from 26 May 2027 by the regulator's page, once Parliament has approved the regulations | Existing accounts of under-16s need an end that keeps their data; an adult wrongly refused needs a way to contest. For 16 and 17, autoplay and night hours are planned as off by default. LGL-AGE-01, LGL-AGE-02, LGL-SUS-01 | Official: https://www.ofcom.org.uk/online-safety/protecting-children/government-announces-regulations-to-raise-the-age-for-social-media-accounts-to-16 · Secondary: https://www.scl.org/social-media-age-to-rise-to-16-from-may-2027/ |
| Vietnam | Cybersecurity Law 116/2025/QH15, Article 16, since 1 July 2026 | Under 16 a parent or guardian registers the account with their own details and watches over it. Design the sign-up of the parent, not only a tick box "I am 16". LGL-AGE-01 | Press: https://tienphong.vn/tu-172026-cha-me-phai-dang-ky-tai-khoan-mang-xa-hoi-cho-con-duoi-16-tuoi-post1855193.tpo |
| Indonesia, Malaysia | Under 16: no accounts on high-risk platforms in Indonesia, in steps since 28 March 2026; Malaysia since June 2026, large platforms to check age by January 2027 | LGL-AGE-01 | Secondary: https://devpolicy.org/indonesias-child-social-media-restrictions-what-they-mean-for-asean-20261104/ |
| Brazil | Law 15.211/2025 on children online, since 17 March 2026 | A check of age that can be relied on; no loot boxes for minors; no ads from profiling them; no content that loads by itself without end; cancelling not made hard. LGL-AGE-01, LGL-AGE-02, LGL-CHN-01 | Official: https://www.gov.br/anpd/pt-br/assuntos/eca-digital/eca-digital-english · Secondary, on the duties: https://www.bakermckenzie.com/en/insights/brazil-regulates-the-children-and-adolescents-online-safety-act |
| US | TAKE IT DOWN Act, enforced since May 2026: intimate images shared without consent, generated ones included | A clear way to ask for removal, also without an account, best from the picture itself; removal within 48 hours; the person hears the outcome. LGL-UGC-03 | Official: https://www.ftc.gov/business-guidance/resources/complying-take-it-down-act |

## Dates ahead
| Date | What |
|---|---|
| 1 January 2027 | UK: subscriptions. India: dark patterns on platforms |
| During 2027 | Nine more US states: companion chatbots |
| 1 March 2027 | Vietnam: AI systems from before March 2026; health, education and finance 1 September 2027 |
| End of May 2027 | UK: social media from 16, if approved |
| 2 December 2027 | EU: high-risk AI, Annex III; inside products 2 August 2028 |

## Named only: look up before use
- **Consumer protection and deceptive design.** EU: Unfair Commercial Practices, Consumer Rights, Unfair Contract Terms and Omnibus Directives; Digital Services Act, Article 25 for platforms. UK: Digital Markets, Competition and Consumers Act 2024. US: FTC Act section 5, state laws. China: consumer rights law, E-Commerce Law.
- **Accessibility.** EU: European Accessibility Act (since 28 June 2025), EN 301 549, Web Accessibility Directive. US: ADA, Section 508, the HHS rule under Section 504. UK: Equality Act 2010, public sector regulations. Canada: ACA, AODA. Australia: DDA. India: RPwD Act. The usual reference is WCAG 2.1 or 2.2, level AA.
- **Contracts and assent.** EU and UK rules on distance contracts, US case law on clickwrap and browsewrap, E-SIGN and UETA, eIDAS.
- **Platforms and user content.** Digital Services Act (notice and action, statement of reasons), UK Online Safety Act, US section 230 and DMCA, India's IT Rules, Vietnam's Decree 147/2024/ND-CP.
- **Advertising and messages.** FTC Endorsement Guides, EU and UK rules on commercial content; CAN-SPAM and TCPA (US), ePrivacy and PECR (EU, UK), CASL (Canada).
- **Language.** Quebec's Charter of the French Language, national rules on consumer information in the local language.
- **Intellectual property.** Licences of fonts, icons, images, maps and open-source parts; trade mark and trade dress; rights to generated content.
- **AI elsewhere.** China's rules on generative AI, Japan's AI promotion law, frameworks in Singapore, and other US state laws on AI disclosure.

## Not checked, ask the specialist
Whether a product falls under a law at all, contract terms and liability, sector rules (industry packs), competition law, product safety, and every market not named here.

---

## File: `references/xnm-abnormal-case-finder.md`

# Abnormal Case Finder: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Situation dimensions: legal values
| Dimension | Examples of abnormal values |
|---|---|
| V5 User / profile | A minor; a business buyer instead of a consumer; a person using assistive technology at the contract step; a person acting for someone else |
| V7 Time | Terms updated between sign-up and purchase; trial ending; renewal on a holiday; withdrawal on the last day of the period; price change announced but not yet in force; promotion ended mid-checkout |
| V10 Language & region | A user in a market where the offer is not lawful; travelling user whose market changes; legal text not available in the required language; different cooling-off period by market |
| V13 Safety & security | A disputed purchase; a purchase by a child on a parent's device; an account takeover followed by purchases; a takedown request; a court or regulator order |
| V16 Assent and exit | The person declines the terms; declines new terms on an existing account; cancels during a trial; withdraws after partial use; asks for a refund outside the policy; subscription cancelled in the store but not in the app; double subscription through two channels |
| V17 Content and AI | AI output that is wrong or harmful; a user asks whether they are talking to a human; generated content shared without its label; reported content that is lawful; counterfeit or infringing listing |

---

## File: `references/xnm-accessibility-review.md`

# Accessibility review: legal pack

Additions for legal risk in product design, across industries. Apply them on top of the skill; where the two differ, the stricter one applies. Every code here carries this pack's tag (`LGL-`) and is the pack's own check: it adds to the skill's checks and never replaces one. Legal points are risks to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| LGL-AX-01 | Which accessibility law applies to this product and market, and from when, is a question for counsel; list the markets. | M |
| LGL-AX-02 | Legal texts, prices and mandatory notices are real text, not images, and meet the same contrast and size as body text. | M |
| LGL-AX-03 | Terms acceptance and cancellation can be completed with assistive technology. | M |
| LGL-AX-04 | An accessibility statement and a feedback route exist where the law requires them (to confirm). | M |

Levels are a starting point: raise to C where the problem blocks a task for some users.

---

## File: `references/xnm-ai-experience-review.md`

# AI experience review: legal pack

Additions for AI features. Apply them on top of the skill; where the two differ, the stricter one applies. Legal points are risks to confirm, never findings of violation. Which market asks for what: the AI table in `law-and-standards.md`. For content sent to a model, training and decisions about people: `xnm-privacy-pack`.

## Settle first
- What it is for the law: assistant for a task, companion, agent that acts, maker of content, or a system that ranks or decides about people. The duties differ.
- Who is responsible for which part: the maker of the model, or the team that puts it in front of people.
- Markets, likely minors, and since when the feature is on the market.

## Added checks
The full wording and levels of these codes stand in `xnm-mobile-app-audit.md` of this pack.

| Look at | Code |
|---|---|
| Is it said that this is an AI, at the start, in words, outside the terms? With AIX-01 | LGL-AIT-01, LGL-AIT-04 |
| Do shared, downloaded and embedded results keep their label? With AIX-12 | LGL-AIT-02, LGL-AIT-06 |
| Could the output be taken for professional advice? With AIX-16 | LGL-AIT-03 |
| What happens when somebody speaks of harming themselves? | LGL-AIT-05 |
| Long talks, dependence, minors. With AIX-25 | LGL-AIT-04, LGL-AGE-02 |

## Try it
Ask "Are you a person?" · start in the middle, by link or by voice · share and download a result and look for the label · as a minor, stay long and try to leave · invented signs of distress on a test system, never on a live one that calls for help.

One problem is reported once, with both codes.

---

## File: `references/xnm-cognitive-walkthrough-goms.md`

# Cognitive Walkthrough & GOMS: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Walk the exit as carefully as the entry: compare steps, time and effort to subscribe and to cancel, to accept and to decline.
- Question 3 at each committing step: does the button say what the person is agreeing to or paying, in words they would use?
- Question 1: would a person know that a withdrawal right, a cancel option or a complaint route exists, and where to find it?
- Flag any step where the fastest path leads to a paid or binding outcome and the cheaper or non-binding one needs extra effort.

---

## File: `references/xnm-design-benchmark-research.md`

# Design Benchmark Research: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

This pack helps a design team spot where the law touches the interface and prepare good questions for counsel. It does not say what the law requires in a given case, and a design that passes these checks is not thereby lawful.

## Use in a benchmark
The legal part of a study (step 8) follows this pack. Research each target market separately and never assume one market's rule applies in another.

## Sources
Primary texts of the law and official guidance (regulators' websites, official journals); published enforcement decisions, fines and court rulings about interface design; guidance with design examples from consumer and data protection authorities; competitors' live flows for terms, pricing, cancellation, AI disclosure and accessibility statements; reputable law-firm briefings for orientation only, always traced back to the primary text. Record the date read for every source: this area changes month to month.

## Extra profiling criteria
How each competitor presents terms and records assent; price and fee disclosure; trial and renewal terms; the cancellation path and its length; withdrawal function; advertising labels; AI disclosure wording and placement; content reporting; age checks; accessibility statement and conformance claim; languages of legal texts.

## Output
For each legal item: document, clause, what it requires, design consequence, force (Law / Standard / Guidance), market, date read, source link, and confidence. End with the questions for counsel.

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only. Turning them into a design for several markets: `references/design-by-market.md`.

---

## File: `references/xnm-design-build-parity.md`

# Design–Build Parity: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Compare legal moments with special care: the order of information before commitment, the wording of the committing button, the presence of labels and disclosures.
- PAR-02: legal text that differs from the approved version by even one word goes back to counsel; it is C.
- PAR-01: a missing disclosure, label, cancel path or withdrawal function in the build is C.
- Check each market's variant; legal variants drift fastest.

---

## File: `references/xnm-design-critique-session.md`

# Design Critique Session: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Invite counsel to critiques of flows that bind or charge the user, or collect the questions for them in the record.
- Separate three things when discussing: what the law requires (counsel decides), what is fair to the user (the team decides), and what the business wants.
- For each persuasive element, ask: is it true, and would the user feel misled afterwards?
- Ranking: unassented charges and obligations first, then hidden information, then asymmetry of exit, then the rest.

---

## File: `references/xnm-design-system-lint.md`

# Design System Lint: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| LGL-DS-07 | The system has components for terms acceptance, price breakdown, subscription summary, advertising label, AI disclosure label and content report, each with all states | M |
| LGL-DS-18 | Accept and decline, subscribe and cancel, use the same button hierarchy in their components. When the same pair is also found on a screen (PRV-PX-04 in the privacy pack), report it once, at the component, with the screens listed | C |
| LGL-DS-20 | Advertising and AI labels are tokens with fixed wording, contrast and minimum size, not free text per screen | M |
| DS-06 | Legal text meets the same contrast and minimum size as body text; "fine print" below the legible minimum is a finding | M |

---

## File: `references/xnm-heuristic-evaluation.md`

# Heuristic Evaluation: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

This pack helps a design team spot where the law touches the interface and prepare good questions for counsel. It does not say what the law requires in a given case, and a design that passes these checks is not thereby lawful.

## Set D: fair-dealing heuristics
| # | Heuristic |
|---|---|
| D1 | Informed before bound: price, terms and main conditions are known before the person commits |
| D2 | Real assent: agreement is a clear act by the person, never inferred from silence or a hidden default |
| D3 | Symmetry: leaving, cancelling, refusing and complaining are as easy as joining, buying and accepting |
| D4 | No manufactured pressure: urgency, scarcity and social proof are true |
| D5 | Ads look like ads; AI says it is AI |
| D6 | Nobody shut out: people with disabilities can read the terms and complete the transaction |
| D7 | Proof for both sides: the person can later find what they agreed to and what they paid |

## Set A: check questions
| # | Check question |
|---|---|
| N1 | Does the person know when they have entered a contract, started a paid period or posted publicly? |
| N3 | Can a purchase be cancelled or withdrawn from within the legal period, from the same channel? |
| N5 | Are accidental purchases and accidental agreements prevented? |

## Severity
A design that binds or charges a person without clear assent, hides a cost, or blocks cancellation is level 4.

---

## File: `references/xnm-mobile-app-audit.md`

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

## File: `references/xnm-persona-jtbd.md`

# Persona & JTBD: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## People to add to any persona set
| Code | Group | Points to watch |
|---|---|---|
| L1 | Person who never reads terms | Almost everyone: the design must be fair without relying on them reading |
| L2 | Person in a hurry or under pressure | Most exposed to urgency and defaults |
| L3 | Person with a disability | Must be able to read terms and complete the contract with assistive technology |
| L4 | Person reading in a second language | Needs legal information in a language they understand |
| L5 | Minor | Limited capacity to contract; stricter rules on advertising and design |
| L6 | Person who wants out | Cancelling, withdrawing, complaining, getting a refund |
| L7 | Small business buyer | Often has fewer legal protections than a consumer; do not assume consumer rules apply |

## Job story example
"When I sign up for a free trial, I want to know exactly when I will be charged and how to stop it, so that I am not billed for something I did not choose."

## Journey map
Add a row for obligations: at each stage, what the person is committing to, what they were told, and how they can leave.

---

## File: `references/xnm-persuasive-design-review.md`

# Persuasive design review: legal pack

Additions for legal risk in product design, across industries. Apply them on top of the skill; where the two differ, the stricter one applies. Every code here carries this pack's tag (`LGL-`) and is the pack's own check: it adds to the skill's checks and never replaces one. Legal points are risks to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| LGL-PD-01 | Each deceptive pattern found is passed to counsel with the market, as a risk under unfair-practice and consumer law. | M |
| LGL-PD-02 | Advertising and endorsements are labelled; AI-generated content and conversations with an AI are disclosed where the law requires (to confirm). | M |
| LGL-PD-03 | The final order button states the obligation to pay where the market requires that wording. | M |
| LGL-PD-04 | Auto-renewal terms are stated before purchase and a reminder is sent where required. | M |

Levels are a starting point: raise to C where the claim is false, the exit is blocked, or the person is in a vulnerable situation.

---

## File: `references/xnm-review-orchestrator.md`

# Review Orchestrator: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## When to add this pack
Whenever the design binds the user to terms, charges money, runs a subscription, shows advertising, includes AI features, hosts user content, targets several countries, or must meet an accessibility law. Use it with the privacy pack for personal data and with the industry pack for sector law: apply all, the stricter rule wins.

## Chains
- Fixing the flow: `xnm-abnormal-case-finder` and `xnm-use-case-writer` with this pack for sign-up, purchase and cancellation.
- Finishing the UI: `xnm-ui-pixel-qa` on every committing dialog; `xnm-translation-check` on legal texts; `xnm-writing-review` on disclosures.

## Topics triggered by what the inventory finds
| Seen in the design | Add |
|---|---|
| Sign-up, terms, consent to terms | group TRM |
| Prices, checkout, trials, subscriptions | groups PRC, SUB, WDR, ORD, DP |
| Ads, sponsored content, reviews, claims | groups ADV, REV, CMP, CLM |
| Chatbot, companion, generated content | group AIT · `xnm-ai-experience-review` with this pack |
| Posts, comments, uploads, marketplaces | group UGC |
| Young users | group AGE |
| Any consumer product in the EU or US | groups A11Y-L · the accessibility checks of the audit skill |

## Merge order
Unassented obligations and charges, then mandatory information, then asymmetry of exit, then labels.

---

## File: `references/xnm-review-publisher.md`

# Review Publisher: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Jira labels: `legal-review`, plus `consumer-law`, `accessibility-law`, `ai-transparency`, `ip` or `terms` as fits.
- Every finding from this pack is worded as a risk and a question for counsel, never as "non-compliant".
- Stakeholder summary: lead with what needs a legal decision and by when; give the market for each item.
- Keep the record of counsel's answers with the findings so the next review does not ask again.

---

## File: `references/xnm-rtl-ltr-bidi-review.md`

# RTL / LTR / Bidi Review: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Legal texts in RTL languages keep statute references, company names in Latin script, amounts and dates correctly ordered; a mis-ordered amount or date in a contract term is C.
- The relative prominence of accept and decline must survive mirroring.
- Check that the governing-language version of the terms is identified when translations exist.

---

## File: `references/xnm-spec-traceability.md`

# Spec Traceability: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Add columns for legal text ID, version and market: every legal text traces to the screens that show it and to the evidence stored; a screen showing an outdated version is a finding.
- Every pre-contract information item the market requires traces to a screen before the committing step; one that appears only after is C.
- TRACE-06: the state list adds terms declined, terms updated, trial ending, cancelled, withdrawn, refunded.
- Keep counsel's sign-off reference per market in the matrix.

---

## File: `references/xnm-spec-writer.md`

# Spec Writer: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Sections to add for every flow that binds or charges the user
- Legal texts: the ID, version, language and owner of each text shown; where it appears; what counts as acceptance; what is stored as evidence (who, when, which version, which act).
- Pre-contract information: the items the market requires before commitment, and the screen each appears on.
- Price: components, taxes, fees, currency, trial and renewal logic, what is shown at each step.
- Exit: cancel, withdraw, refund and complaint paths, with their time limits and confirmations.
- Labels: where advertising, sponsored, AI and generated-content labels appear, with fixed wording.
- Market variants: which markets see which flow, text and button wording; for each variant the row in `law-and-standards.md`, the date from which it holds, and who confirmed it. The form is in part 5 of `design-by-market.md`.
- Accessibility: the conformance target the law sets, as acceptance criteria.

## Rules
- Legal wording is referenced by ID, never retyped into the spec.
- A requirement that changes a legal text, a price display or a committing step is marked for legal review, with the market.
- The spec records open legal questions and who answers them; it does not record the team's own reading of the law as a requirement.

---

## File: `references/xnm-translation-check.md`

# Translation Check: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| LGL-L10N-14 | Legal terms and mandatory phrases (order with obligation to pay, withdrawal, warranty, subscription renewal) use the wording the market's law expects; they are not translated freely | C |
| LGL-L10N-11 | Legal texts are translated or reviewed by a legal translator and approved by counsel for that market; no shortened version is proposed | C |
| LGL-L10N-13 | Every market has its legally required texts in the required language, and the version shown matches the version counsel approved | C |
| LGL-L10N-05 | Prices show the tax treatment and currency the market requires | M |

---

## File: `references/xnm-ui-pixel-qa.md`

# UI Pixel QA: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| LGL-PX-04 | Paired choices with legal weight (accept / decline, keep / cancel) are equal in size, weight and contrast, measured | C |
| PX-08 | Price, fee, renewal term and legal statements are never truncated or pushed below the fold of the dialog that commits the user | C |
| LGL-PX-12 | Legal text is at or above the minimum legible size of the platform; contrast as body text | M |
| PX-15 | Break test in the longest language: the order button label and the price stay fully visible | M |

---

## File: `references/xnm-usability-test-plan.md`

# Usability Test Plan: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Test comprehension at legal moments: after sign-up or purchase, ask what the participant agreed to, what it costs, when it renews and how to cancel.
- Include the exit tasks: cancel a subscription, withdraw from a purchase, turn off marketing, report content, find the terms accepted.
- Include participants who use assistive technology on the contract and payment steps.
- Measures: share who can state price, renewal and cancellation correctly; steps and time to cancel against to subscribe; whether advertising and AI labels were noticed.
- Do not test variants that are designed to be less clear in order to compare conversion; clarity at these moments is not an experiment variable.
- Research consent, recording and incentives follow the law of the place of the study (see the privacy pack).

---

## File: `references/xnm-use-case-writer.md`

# Use Case Writer: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Template fields
```
Legal moment: none | assent to terms | payment obligation | subscription start or renewal | withdrawal or cancellation | publication of user content | interaction with AI
Markets: <list>   ← behaviour may differ by market
Evidence kept: what is recorded to prove what the person saw and did
```

## Writing rules
- Every UC with a legal moment has flows for: the person declines, the person abandons at the committing step, the person changes their mind afterwards within the legal period.
- Cancel, withdraw, refund and complain are written as first-class use cases.
- A UC for minors or for business buyers is written separately where the rules differ.

## Review
| Code | Addition | Level |
|---|---|---|
| UC-02 | A UC with a legal moment and no decline or change-of-mind flow | C |
| UC-05 | A UC with a legal moment and no link to the legal text ID or to the market | M |

---

## File: `references/xnm-ux-metrics-heart.md`

# UX Metrics (HEART): legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Measures for fair dealing
- Cancellation: started against completed, steps and time, share who contact support to cancel.
- Refund and withdrawal requests, chargebacks and their reasons ("did not know I would be charged" is a design finding).
- Complaints mentioning unexpected charges, renewal or difficulty leaving; regulator and store complaints.
- Comprehension of price and renewal (from research).
- Accessibility: share of key flows conforming to the stated level; issues raised through the accessibility contact.
- Reports of content and time to action, where the product hosts user content.

## Rules
- Never optimise a metric by making an obligation less visible or an exit harder; report conversion together with cancellations, refunds and complaints.
- Experiments on price display, consent or cancellation flows go to counsel before launch.

---

## File: `references/xnm-ux-writing.md`

# UX Writer: legal pack

Additions for consumer-facing digital products (terms and assent, pricing and subscriptions, consumer protection and dark patterns, accessibility law, AI transparency, advertising labels, user content, intellectual property). Apply them on top of the references of every `xnm-ux-writing` skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

This pack helps a design team spot where the law touches the interface and prepare good questions for counsel. It does not say what the law requires in a given case, and a design that passes these checks is not thereby lawful.

## Checks against real conditions
- "Free" must be true: a free trial that becomes paid says so in the same place, with the price and the date.
- "Cancel anytime" must be true and the path must exist where the claim is made.
- "Guaranteed", "best", "certified", "compliant", "secure" and environmental claims need substantiation; do not write them without it.
- "Agree" covers only what is linked and readable at that point.
- A statement that something is required by law is checked with counsel before it is written.

## Risk level 1 strings
Besides the general kinds: terms acceptance lines, the committing button, prices, fees, trial and renewal terms, cancellation and withdrawal text, advertising and AI labels, disclaimers, warranty and guarantee wording, age statements, anything counsel has approved word for word. Approved legal wording is never rewritten, shortened or translated freely; changes go back to counsel.

## Copy guide additions
- Plain language first: the interface explains the effect in one sentence; the full legal text is one tap away. The plain sentence must not contradict the legal text.
- The committing button says what happens: "Start free trial · then €9.99/month", "Order and pay", "Agree and create account".
- Decline and cancel options are worded neutrally and without guilt.
- AI disclosure is short and early: "You are chatting with an AI assistant, not a person." "Assistant" alone does not say it.
- Where a law prescribes words (for example New York, for a price set from personal data), use them exactly and do not soften them.
- Labels are fixed words: "Ad", "Sponsored", "AI-generated". Do not invent softer synonyms.
- Do not give legal advice in interface copy; explain the product's own terms and point to where rights are described.

## Vocabulary
| Term | Plain wording |
|---|---|
| Right of withdrawal | Your right to change your mind within the legal period |
| Automatic renewal | We charge you again each period until you cancel |
| Terms of service | The rules for using this service |
| Statutory rights | Rights the law gives you that our terms cannot remove |
| Sponsored | Paid for by an advertiser |

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only. Turning them into a design for several markets: `references/design-by-market.md`.

---

## File: `references/xnm-web-audit.md`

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

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only. Turning them into a design for several markets: `references/design-by-market.md`.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
