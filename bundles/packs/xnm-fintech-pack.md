# xnm-fintech-pack

> Fintech industry pack: what banking, payments, cards, lending, investing and insurance add to each general skill. Loaded on top of a general skill when the request says --fintech. Not a skill to run alone.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Fintech pack

The general skills of this library are written for any industry. This pack holds what fintech adds to them: financial products (retail banking, payments, wallets, cards, lending, investing, insurance). It is not a skill to run on its own. Scope is global: where law differs by market, the files name the regulators and laws of the US, EU, UK, China, India, Singapore, Vietnam and the Gulf as starting points.

## How to use it
1. Run the general skill the task calls for.
2. Open the file in this pack named after that skill (table below); if there is none, open `references/domain-brief.md` and apply it on top of the skill: extra inputs to ask for, extra checks and codes, vocabulary, law. Where the skill and the pack differ, the stricter one applies. Codes: a bare skill code in a pack file (`ACT-01`) is that same check in this field's wording, and replaces the skill's wording and level. A code with this pack's tag (`FIN-PAY-01`) is the pack's own check and adds to the skill. Report each problem once. When two packs, or a pack and the skill, describe the same problem under different codes, report it once, cite every code, and keep the strictest level.
3. Markets and law: `references/law-and-standards.md`. Published research behind the checks: `references/xnm-design-benchmark-research.md`. Open them only when the task touches them.
4. In the report, state that the fintech pack was applied.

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

# Domain brief: fintech pack

This file is the pack's fallback. A general skill that has no file of its own in this pack (for example an interview guide, a roadmap, an ideation session, an information architecture) reads this brief and applies it. Scope: financial products: banking, payments, wallets, cards, lending, investing, insurance.

## People and roles
Everyday account holder, first-time or anxious user, person on a tight budget or in financial difficulty, sender of money abroad, small-business owner, beginner investor, person acting for another, fraud victim, support and compliance staff.

## Contexts and moments that matter
Moments with money at stake and no undo; payment under time pressure in a shop; salary day and bill dates; fraud attempts and social engineering; identity verification; disputes and lock-outs.

## Sensitive data
Account numbers, balances, transactions, identity documents, income, credit history, biometrics. Financial hardship is sensitive even where the law does not list it.

## Doing research in this field
Never ask participants to sign in to real accounts on a shared recording, to show real balances, or to move real money; use test accounts and realistic fake data. Screen for financial vulnerability and plan support. Incentives must not look like inducement to take a product.

## Law and regulation (risks to confirm, never findings)
Strong authentication and payee verification, disclosure of fees, rates and risk, cooling-off and withdrawal, vulnerable customers, identity checks against money laundering, accessibility. The rows by market, with dates and sources: `references/law-and-standards.md`.

## Vocabulary
Pending and cleared, available balance, payee, standing order and direct debit, chargeback, representative rate, step-up authentication, identity verification.

## Applying it by type of work
- Research: ask about the last real incident (a failed payment, a suspected fraud), not about attitudes to money.
- Strategy and prioritisation: regulatory and fraud items are fixed constraints; trust is an outcome to measure. Protection has a price in genuine payments that are not completed: measure both.
- Design and IA: users look first for balance, recent activity and the way to pay; fees and risk are shown before commitment; every money action states whether it can be reversed.
- Experiments: never test a variant that hides a cost or weakens a warning; more trades, more credit or fewer cancellations are not a success by themselves; compliance signs off variants.

## What a specialist must still check
Compliance review of disclosures and consent, fraud and security review, the regulator's rules for the specific product and market.

## In the report
Say that the fintech pack was applied through its domain brief and that the pack has no checks specific to the skill that was run.

---

## File: `references/law-and-standards.md`

# Law and standards for financial products

Starting points for searching. Every row is a risk for compliance or counsel to confirm, never a finding of violation. Read only the rows for the target market. State of 30 December 2026.

"Official" means a page of the regulator or lawmaker was read. "Secondary" means a law firm, a bank or the press: confirm it in the text of the law first.

## What touches the interface
| Market | Rule and state | What it means for the design | Source |
|---|---|---|---|
| EU | Payee verification for credit transfers: euro area since 9 October 2025, other member states by 9 July 2027 | Before the payment is authorised, free of charge, the payer sees one of: match, close match, no match, could not be checked. Four states to design, not two. FIN-PAY-02 | Official: https://www.ecb.europa.eu/paym/retail/instant_payments/html/instant_payments_regulation.ca.html |
| EU | PSD2 with strong customer authentication applies today. The Payment Services Regulation and PSD3 were adopted by Parliament on 15 December 2026 and signed; not yet in the Official Journal at the time of checking. The Regulation applies 21 months after it enters into force | Plan for: spending limits the customer sets, a rise asked for remotely taking effect only after 4 hours, all charges shown before payment, one place to see and withdraw data permissions, a human to talk to and not only a chatbot, a refund route for impersonation of the bank. FIN-SEC-06, FIN-FEE-01, FIN-OB-01, FIN-DSP-01 | Official, on the deal: https://www.europarl.europa.eu/news/en/press-room/20251121IPR31540/payment-services-deal-more-protection-from-online-fraud-and-hidden-fees · Secondary, on the dates: https://www.stibbe.com/publications-and-insights/what-changes-now-that-the-european-parliament-has-adopted-psd3-and-the |
| EU | Consumer Credit Directive 2023/2225, applies since 20 November 2026; covers pay-later and loans under €200 | Advertising carries the warning "Caution! Borrowing money costs money" or an equivalent; no agreement through pre-ticked boxes; 14 days to withdraw; where the assessment is automated, a person can be asked for. FIN-LND-01, FIN-LND-03, FIN-LND-05, FIN-WDR-01 | Official: https://eur-lex.europa.eu/EN/legal-content/summary/consumer-credit-agreements-2023.html |
| EU | Withdrawal function for distance contracts, financial services included (Directive 2023/2673), since 19 June 2026 | FIN-WDR-01 | Secondary: https://www.hoganlovells.com/en/publications/eu-consumer-protection-law-update-new-mandatory-withdrawal-button-what-online-traders-need-to-know |
| UK | Reimbursement of authorised push payment scams: up to £85,000 per claim, an excess of up to £100, for consumers, microbusinesses and charities, payments inside the UK | Reporting starts from the payment; the route says what is covered, what is asked and when an answer comes. FIN-DSP-01 | Official: https://www.psr.org.uk/information-for-consumers/app-scams-reimbursement-dashboard/ |
| UK | Pay-later (deferred payment credit) is regulated since 15 July 2026 | Key information and the effect of a missed payment before the agreement; free debt advice named before enforcement; affordability checked for small sums too. FIN-LND-03, FIN-LND-04 | Official: https://www.fca.org.uk/firms/regulating-buy-now-pay-later · Secondary: https://www.freshfields.com/en/our-thinking/blogs/risk-and-compliance/uk-bnpl-regime-fca-publishes-final-rules-102mkqc |
| UK | Promotions of crypto-assets | Risk warning on its own page with a clear way to leave; the cooling-off time shown neutrally, then an open choice to go on or leave; the knowledge questions do not steer and repeated tries are limited. FIN-INV-01 | Official: https://www.fca.org.uk/publications/good-and-poor-practice/assessing-compliance-back-end-cryptoasset-financial-promotions-rules |
| UK | Consumer Duty and customers in vulnerable circumstances | Needs are recorded once and shared, so that nobody has to repeat them; telling is easy and its use is explained. FIN-VUL-01 | Official: https://www.fca.org.uk/publications/good-and-poor-practice/delivering-vulnerable-customers |
| US | Regulation E, error resolution (12 CFR 1005.11): notice within 60 days of the statement; decision in 10 business days, or up to 45 days with a provisional credit in the first 10; longer for new accounts, card payments in shops and foreign transfers | The dispute flow shows which date applies, whether money was credited for the time being, and that it can be taken back. FIN-DSP-01 | Text of the rule: https://www.law.cornell.edu/cfr/text/12/1005.11 |
| US | Open banking rule (section 1033): enforcement stopped by a court and the rule under reconsideration when last checked in June 2026 | Do not design to its dates. Clear consent and easy withdrawal stay good practice. FIN-OB-01 | Secondary: https://www.openbankingtracker.com/guides/section-1033-status |
| India | Authentication of digital payments, since 1 April 2026: two different factors, one of them created for this payment (not where the card is present); exemptions exist | Design the second factor and its failure, not only the one-time code. ACT-03, PLAT-05 | Official: https://rbi.org.in/scripts/NotificationUser.aspx?Id=12898&Mode=0 |
| India | Digital lending directions 2025 | Key fact statement; all matching offers with lender, amount, term, yearly rate, instalment and penalties, and the lenders that did not match; at least one day to step back; no access to contacts, files or call logs; no automatic rise of the limit; the complaints officer named in the app. FIN-LND-01 to FIN-LND-04 | Official: https://rbi.org.in/scripts/NotificationUser.aspx?Id=12848&Mode=0 |
| Singapore | Shared Responsibility Framework for phishing, since 16 December 2024 | At least 12 hours of waiting after a new device or token before high-risk actions; alerts in real time; a channel open day and night to report and to block the account oneself. FIN-SEC-05, FIN-SEC-07 | Official: https://www.mas.gov.sg/news/media-releases/2024/mas-and-imda-announce-implementation-of-shared-responsibility-framework-from-16-december-2024 · Secondary, on the duties: https://www.dbs.com.sg/personal/support/general-shared-responsibility-framework.html |
| Vietnam | Circular 50/2024/TT-NHNN, changed by 77/2025/TT-NHNN, since 1 March 2026 | The app stops on a rooted or unlocked phone, under a debugger or when it was altered, and tells the customer why. FIN-SEC-05 | Secondary: https://luatvietnam.vn/linh-vuc-khac/diem-moi-thong-tu-77-2025-tt-nhnn-ve-bao-mat-online-banking-883-106480-article.html |
| Vietnam | Decision 2345/QD-NHNN, since 1 July 2024 | A biometric check above VND 10 million for one transfer or VND 20 million in a day, so a small transfer can need it too: say why. Design the failed face scan and the way without it. ACT-03 | Secondary: https://tapchicongthuong.vn/chinh-thuc-tu-1-7-2024--chuyen-tien-tren-10-trieu-dong-phai-xac-thuc-bang-khuon-mat--van-tay-122879.htm |
| Vietnam | Personal Data Protection Law 91/2025/QH15, since 1 January 2026 | Consent for credit scoring; notice when account data leaks | Text: https://thuvienphapluat.vn/van-ban/Bo-may-hanh-chinh/Law-91-2025-QH15-Personal-Data-Protection-665440.aspx |
| UAE | The central bank had banks move away from codes by text message and e-mail by 31 March 2026 | Approval in the app; design the lost phone and roaming. PLAT-05 | Press: https://gulfnews.com/amp/story/living-in-uae%2Fbanking%2Fuae-banking-explained-how-online-payment-verification-works-without-sms-otps-1.500677143 |
| Saudi Arabia | Consumer protection principles of the central bank | Complaints in the app with a reference number; reasons for a refusal; 30 days' notice of changes; a line open day and night for lost cards and fraud. FIN-DSP-01, FIN-LND-02 | Official: https://rulebook.sama.gov.sa/en/node/1989 |
| China | Policy of 15 March 2026: all costs of a loan disclosed to the borrower, by 1 August 2026 | One figure for the whole cost, not interest here and service fees there. FIN-LND-01 | Press: https://www.caixinglobal.com/2026-04-01/china-tightens-grip-on-consumer-lending-platforms-to-force-down-interest-rates-102430039.html |
| All | WCAG 2.2, 3.3.8 accessible authentication | Copying a code by hand does not pass as the only way. Paste and autofill work, also where the code has six separate boxes. PLAT-05 | Official: https://www.w3.org/WAI/WCAG22/Understanding/accessible-authentication-minimum.html |

## Named only: look up before use
- US: Regulation Z / TILA, UDAAP, GLBA, ECOA (notices of refusal), state money transmitter rules, ADA.
- EU: MiCA, DORA, the anti-money-laundering package, GDPR, the European Accessibility Act (consumer banking in scope). UK: Payment Services Regulations 2017.
- China: central bank rules for non-bank payment, real-name rules, PIPL; the rules on online marketing of financial products released in April 2026. India: NPCI rules for UPI, KYC direction, tokenisation, DPDP Act (most duties from May 2027).
- Gulf: open banking frameworks of each state.
- Everywhere: PCI DSS for card data; OWASP MASVS for mobile security; what may be said to a customer whose money is held for a money-laundering check.

## Not checked, ask the specialist
Insurance conduct rules, securities rules outside the UK, tax reporting, deposit protection wording, and every market not named here.

---

## File: `references/xnm-abnormal-case-finder.md`

# Abnormal Case Finder: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Situation dimensions: fintech values
| Dimension | Examples of abnormal values |
|---|---|
| V1 Product state | Account pending verification, restricted, frozen, dormant, closed; card expired or blocked |
| V3 Connectivity | Connection drops after "Send"; scheme or bank outage; maintenance window; third-party provider down |
| V5 User / profile | Joint account; minor; delegate; business with maker and approver; deceased holder; name change |
| V6 Data | Zero, negative and very large amounts; many decimals; a currency with no minor unit; a payee name with special characters; a duplicate payee |
| V7 Time | Cut-off time and bank holidays; payment dated on a non-working day; exchange-rate quote expired; daylight saving on a schedule; month end |
| V8 Concurrency | Two devices send the same payment; an incoming debit while the user pays; an approver acts while the maker edits |
| V10 Language & region | Change of country of residence; a currency not supported; a market where the product is not licensed |
| V13 Safety & security | Wrong PIN repeatedly; SIM swap; new device; suspected account takeover; the user is being coached by a scammer on a call; sanctions or fraud hold; chargeback |
| V14 Money | Insufficient funds; limit reached; partial success of a batch; returned payment; refund to a closed card; fee changes between quote and execution |

## Hard cases
Walk these through when the product has the function. A case is solved when the last column has an answer on the screen.

| Case | Why it is hard | What the design must answer |
|---|---|---|
| Outcome unknown after "Send" | Neither app nor bank can say yet whether money moved; the user wants to try again | Where the state will appear and by when; do not pay twice; what to show the shop at the till |
| Payee check: close match or not available | The payee may be right (maiden name, trading name) or a fraud | What was compared, what to ask the payee, and by which channel, not through the message that brought the account number |
| The user is coached by a scammer on the phone | The user answers every question as told and trusts the caller more than the app | Buttons to stop, save or call the bank; a sentence naming the trick; no question whose "right" answer the scammer can dictate |
| New phone abroad | Waiting period, no text messages in roaming, card as the only other way | What works at once, what waits until when, how to reach a person |
| Limit raised for a purchase today | The rise takes effect later | The time before the request, another way to pay, no surprise at the till |
| Account frozen before salary or rent | The reason may not be told; the bills go on | What still works, which payments will fail, whom to call; support sees the same wording |
| One holder leaves or dies | Shared money, cards and standing orders; the other holder still needs access | What each may do from which day, which papers, what happens to cards and subscriptions |
| Goods bought in instalments are partly returned | Shop and lender know different sums | New plan with each date, which instalment falls away, what is due until the shop confirms |
| Refund and dispute at the same time | The money comes twice and one part is taken back | Which one counts, that a credit is for the time being, the date of the decision |
| Face, fingerprint or document scan fails for good | Age, disability, injury, a changed face, no chip in the document | Another way of the same standing, not a dead end after three tries |
| Exchange rate expires during approval by a second person | The maker saw another sum than the approver | Which rate counts, who must confirm again |

## Pairs that are often forgotten
Send and get back · freeze and unfreeze · add a payee and remove one · give access and take it away · raise a limit and lower it · open and close · accept credit and withdraw · payment alert and "this was not me".

---

## File: `references/xnm-accessibility-review.md`

# Accessibility review: fintech pack

Additions for financial products: banking, payments, wallets, cards, lending, investing, insurance. Apply them on top of the skill; where the two differ, the stricter one applies. Every code here carries this pack's tag (`FIN-`) and is the pack's own check: it adds to the skill's checks and never replaces one. Legal points are risks to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| FIN-AX-01 | Statements, transaction tables and charts have an accessible structure or an equivalent table. | M |
| FIN-AX-02 | Authentication offers a route that needs neither a memory test nor transcribing a code under a time limit. | M |
| FIN-AX-03 | Session timeouts warn and can be extended without losing a transaction in progress. | M |
| FIN-AX-04 | Amounts, signs and currency are read correctly by a screen reader; colour is never the only sign of money in or out. | M |

Levels are a starting point: raise to C where the problem blocks a task for some users.

---

## File: `references/xnm-cognitive-walkthrough-goms.md`

# Cognitive Walkthrough & GOMS: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Friction is sometimes the goal. Count separately the steps that protect the user (confirmation, payee check, step-up) and the steps that only slow them; propose cutting the second kind.
- Question 3 of the walkthrough: check that the label of the final button states the action and the amount ("Send €250"), not "Confirm".
- Add a memory check: does the user have to carry an account number, a code or an amount from one screen or app to another?
- Estimate time for the first payment to a new payee and for a repeat payment; they should differ clearly.

---

## File: `references/xnm-design-benchmark-research.md`

# Design Benchmark Research: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Targets
Incumbent banks' apps, digital-only banks, wallets and super-apps, payment schemes' own apps, brokers and robo-advisers, lenders and BNPL providers. Take leaders from each target market: payment habits differ sharply (cards and ACH in the US, instant account-to-account and wallets in the EU and UK, UPI in India, QR wallets in China, instant transfers by QR in Vietnam, cash-on-delivery and wallets in the Gulf).

## What published research supports
Use these as reasons to look, not as rules, and say how far they reach.

| Finding | Reach | Source |
|---|---|---|
| Against scams, ways to act beat words: buttons to cancel, save for later or call the bank cut fraudulent payments by 12 points (22% in the control group), with a risk-based warning by 18. Warning text alone gave 4 and wore off. The price: 7 to 20 points fewer genuine payments were completed. FIN-PAY-10 | 8,958 UK adults in a mock bank app, no real money | https://www.nottingham.ac.uk/cedex/documents/papers/cedex-discussion-paper-2023-08.pdf |
| Push notifications raised the number of trades by 11%, points and a prize draw by 12%, and moved money to riskier investments; more so for people with low financial knowledge, women and ages 18 to 34. Flashing prices and leader boards had no significant effect. FIN-INV-04 | Over 9,000 people in a simulated trading app, UK regulator | https://www.fca.org.uk/publication/research-notes/research-note-digital-engagement-practices-trading-apps-experiment.pdf |
| Only 4 in 10 customers in vulnerable circumstances had told a firm: silence is no proof that nobody needs help. FIN-VUL-01 | UK | https://www.fca.org.uk/publications/good-and-poor-practice/delivering-vulnerable-customers |
| Partners use payment references, joint products and shared logins to control and threaten. FIN-JNT-02 | Design work with 12 people (6 survivors, 6 bank staff), UK: ideas, not proof of effect | https://openaccess.city.ac.uk/id/eprint/36260/1/Designing%20Out%20Economic%20Abuse%20Report%202025.pdf |

## Sources
Store listings and release notes, help centres, fee schedules and terms, regulator registers, public complaints data where a regulator publishes it, pattern libraries, walkthrough videos. Most flows sit behind sign-up and identity checks: say which screens could not be seen.

## Extra profiling criteria
Onboarding and identity verification (steps, time, documents); authentication and step-up; adding a payee and sending money (steps, checks, warnings); fee and exchange-rate transparency; handling of pending and failed payments; card controls; dispute and fraud reporting; statements and exports; support channels; accessibility.

## Technical constraints
Payment scheme rules and cut-off times; core banking latency; open banking APIs and consent; tokenisation; device binding; fraud scoring; offline behaviour.

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only.

---

## File: `references/xnm-design-build-parity.md`

# Design–Build Parity: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Compare with test accounts in every money state: zero, negative, pending, very large balance.
- PAR-02: a wrong amount format, currency or disclosure text in the build is C.
- PAR-01: a missing confirmation step, step-up prompt or scam warning in the build is C.
- Mask real account data in every capture before sharing.

---

## File: `references/xnm-design-critique-session.md`

# Design Critique Session: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Goals and constraints name the regulated product, the market, and the risk the flow carries (loss of money, debt, fraud, lock-out).
- Bring the fee and disclosure requirements and the fraud team's rules to the session; they are constraints, not preferences.
- When ranking feedback, risk of financial harm to the user outranks conversion.

---

## File: `references/xnm-design-system-lint.md`

# Design System Lint: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| FIN-DS-01 | Colours for money in, money out, pending and failed are tokens, and meaning never relies on red/green alone | M |
| FIN-DS-02 | Amounts use tabular (fixed-width) figures so columns align | m |
| DS-07 | Components for amount input, payee row, transaction row and status badge exist with all states, including pending and failed | M |
| FIN-DS-17 | Masked and revealed variants exist for card number, account number and balance | m |

---

## File: `references/xnm-heuristic-evaluation.md`

# Heuristic Evaluation: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Set A: check questions for fintech
| # | Check question |
|---|---|
| N1 | Is the real state of the money visible: pending, completed, failed, reversed? Is the balance fresh? |
| N2 | Are IBAN, APR, settlement, margin and other terms explained in plain words where they are used? |
| N3 | Can a payment be cancelled before it leaves? Is it clear when it no longer can? |
| N5 | Are payee, amount and currency confirmed before sending? Are duplicate payments and wrong-account payments prevented? |
| N9 | Does a declined payment say why and what to do, without exposing fraud rules? |

## Set D: money-specific heuristics
| # | Heuristic |
|---|---|
| D1 | No surprise cost: every fee and rate is known before commitment |
| D2 | Irreversibility is announced: the user knows which step cannot be undone |
| D3 | Proof is always available: a receipt and a reference exist for every movement of money |
| D4 | Security is felt but not obstructive: protection is visible at moments of risk and quiet otherwise |
| D5 | The user is never left unsure whether money has moved |
| D6 | Help from a human is reachable when money is missing or an account is locked |

## Severity
Any problem that can cause loss of money, unintended debt or account lock-out is at least level 3.

---

## File: `references/xnm-mobile-app-audit.md`

# Mobile App Audit: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Retail banking, wallets, payments and transfers, cards, lending and buy-now-pay-later, investing and trading, insurance, crypto-asset apps.

## Inputs to ask for
- Licence type and markets; which products are regulated in which market.
- Which actions move money, create debt or change security settings; limits and cut-off times.
- The authentication and step-up policy; the fraud and scam controls; who handles disputes.

## Checks
| Code | Check | Level |
|---|---|---|
| ACT-01 | A payment shows its real state: initiated, pending, completed, failed, returned, reversed. "Sent" is never shown as "received" | C |
| ACT-03 | Step-up authentication before a new payee, a high-value transfer, a limit change or a device change | C |
| FIN-PAY-01 | Before confirming: amount, currency, payee name, account identifier, all fees, exchange rate and expected arrival time on one screen | C |
| FIN-PAY-02 | The payee's name is checked against the account where the scheme offers it. Match, close match, no match and "could not be checked" each have their own message, and the last three are explained before the user decides | C |
| FIN-PAY-03 | A scam warning that fits the payment purpose, shown at the moment of risk, not as a generic banner | M |
| FIN-PAY-04 | Whether a payment can be cancelled or recalled is stated before sending; an irreversible payment says so | C |
| FIN-PAY-05 | Scheduled and recurring payments: next date, end date, how to pause or cancel, what happens on insufficient funds | M |
| FIN-PAY-06 | Every transaction has a receipt with a reference that can be shared and used in a dispute | M |
| FIN-PAY-07 | A payment cannot be sent twice by a double tap, a retry after a timeout, or going back to the confirmation screen. When the outcome is not known, the app says so, shows where the status will appear, and tells the user not to repeat the payment meanwhile | C |
| FIN-PAY-08 | An international transfer shows both amounts (sent and received), the exchange rate and how long it is held, every fee including those other banks may take, and the expected arrival; a rate that expires during entry is refreshed in front of the user, not silently | C |
| FIN-PAY-09 | A request for money, a payment link or a QR code shows who is asking and for what before the user pays, and a scanned code never starts a payment without a review step | C |
| FIN-PAY-10 | A payment judged risky offers ways out as buttons next to "Continue": cancel, save for later, call the firm. A warning text alone is not enough. A payment judged normal is not slowed down | M |
| FIN-BAL-01 | Available balance and booked balance are told apart; pending items are marked; the time of the last update is shown | M |
| FIN-KYC-01 | Identity verification says which documents are accepted, why they are needed, how long review takes, and allows save and resume | M |
| FIN-KYC-02 | A rejected or failed verification gives a reason the user can act on and a human route | M |
| FIN-CRD-01 | Card freeze, unfreeze, report lost, view PIN and limits are reachable in two steps from the card | M |
| FIN-CRD-02 | Card number and CVV are masked by default and time-limited when revealed | M |
| FIN-CRD-03 | Recurring card payments and subscriptions are listed with merchant, amount and next date, and can be stopped or disputed from that list | M |
| FIN-LND-01 | Credit shows total cost, APR, repayment schedule and what happens on a missed payment before acceptance | C |
| FIN-LND-02 | A decline gives the main reasons and what the user can do next, without blame | M |
| FIN-LND-03 | Pay-later and instalment offers show every instalment with its date and amount, the total, late fees and the effect of a missed payment before acceptance; pay-later is never the pre-selected method, and paying early is possible without a penalty hidden in the flow | C |
| FIN-LND-04 | A person who misses a payment or signals difficulty is shown the options (a payment plan, a pause, a contact route) in neutral wording, before any collections language | M |
| FIN-LND-05 | Where a credit, limit or claim decision is automated, the person is told so and finds the way to a human who can look again | M |
| FIN-INV-01 | Risk warnings and "capital at risk" statements appear at the point of decision, with past performance not presented as a forecast | C |
| FIN-INV-02 | An order shows type, price or limit, fees, and estimated total; a market order states the price can move | C |
| FIN-INV-03 | Transfers of crypto-assets and other payments that cannot be reversed name the network and check the address format, warn that a wrong address cannot be recovered, and show the network fee before sending | C |
| FIN-INV-04 | Notifications, points, prize draws and celebrations do not reward trading more often or at higher risk | M |
| FIN-INS-01 | Insurance: before purchase, a summary states what is covered, the main exclusions, the excess, the period and how to claim; cover that starts later or needs a waiting period says so | C |
| FIN-INS-02 | A claim states what evidence is needed before starting, can be saved and resumed, shows its status and the expected time, and a refusal gives the reason and the route to challenge it | M |
| FIN-SEC-01 | Session timeout with a warning; re-authentication keeps the user's place and unsent input | M |
| FIN-SEC-02 | A list of signed-in devices with remote sign-out; alerts for a new device and a changed contact detail | M |
| FIN-SEC-03 | Sensitive screens hide content in the app switcher and screenshots where the platform allows | m |
| FIN-SEC-05 | When the app stops or limits itself (altered phone, new device, waiting period), it says why, until when, and how to reach the money and help meanwhile | C |
| FIN-SEC-06 | Lowering a limit works at once; raising it is confirmed and says when it takes effect. The user learns of the delay when setting the limit, not when paying | M |
| FIN-SEC-07 | A person who fears a takeover can block payments and access at any hour, also from another device; the screen says what stops, what still runs (standing orders, direct debits) and how to lift the block | C |
| FIN-HOLD-01 | Held or frozen money: which sum, since when, what still works (salary, rent, cards), the next step and a contact. The wording is agreed with compliance, because some reasons may not be told | C |
| FIN-OB-01 | Linking an account or sharing data with another provider states who receives it, which accounts and data, for how long, and how to stop; active connections are listed in one place with their expiry and a revoke action | C |
| FIN-JNT-01 | Shared and business accounts show who can see and do what; a payment that needs a second approver shows its state to both people, with limits per role, and the activity list names who acted | M |
| FIN-JNT-02 | Shared products are safe for a person under pressure from the other holder: abusive payment references can be hidden and reported, a new address or phone number is not shown to the other side, and there is a way to ask for help that leaves no visible trace | M |
| FIN-CLS-01 | Closing an account states what happens to the balance, pending items, scheduled payments and statements, offers a data and statement export first, and confirms the closure in writing | M |
| FIN-VUL-01 | There are findable routes for acting for someone else (power of attorney, bereavement) and for telling the firm about a circumstance that affects how it should communicate; they do not require signing in as the other person | M |
| FIN-DSP-01 | Reporting fraud or disputing a transaction starts from the transaction itself, gives a reference, and states the next steps and time frames, and whether a credit is final or for the time being | C |
| FIN-FEE-01 | No fee, margin or exchange-rate mark-up appears for the first time after the user has committed | C |
| NOTIF-02 | Transaction and security alerts cannot be switched off together with marketing | C |
| FIN-NOTIF-01 | The text of a push notification never shows a full account number, a balance or a one-time code on the lock screen | C |
| PLAT-05 | Authentication never relies on memorising or transcribing a code from another device with no alternative; code fields accept paste and autofill, split boxes included | M |

## Dark patterns to flag
Pre-ticked add-ons (insurance, overdraft), urgency around credit offers, a cancel route that is harder than the sign-up, fees shown only in a tooltip.

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only.

---

## File: `references/xnm-persona-jtbd.md`

# Persona & JTBD: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Starting personas (provisional; verify with market data)
| Code | Group | Points to watch |
|---|---|---|
| P1 | Everyday spender | Checks balance often, wants speed, low tolerance for friction at payment |
| P2 | Anxious first-time user | Fears mistakes and scams, needs reassurance and confirmation |
| P3 | Person on a tight budget | Needs to see pending items, fees and due dates; overdraft and late fees hurt most |
| P4 | Sender of money abroad | Cares about total cost, exchange rate and arrival time; often multilingual |
| P5 | Small business owner or freelancer | Mixes personal and business money, needs invoices, exports, several users |
| P6 | Older or less digital user | Larger text, fewer steps, strong fear of fraud, may rely on a helper |
| P7 | Beginner investor | Overconfidence or fear; needs risk explained in plain words |
| P8 | Person in financial difficulty | Shame and stress; needs non-judging language and a route to help |
| P9 | Carer or person acting for another | Delegated access, limits, audit of what was done |

## Job story example
"When I pay someone for the first time, I want to be sure the money goes to the right person, so that I do not lose it to a mistake or a scam."

## Journey map
Stages: discover and compare / apply and verify identity / fund / first payment / regular use / something goes wrong (fraud, dispute, lock-out) / close or switch.

---

## File: `references/xnm-persuasive-design-review.md`

# Persuasive design review: fintech pack

Additions for financial products: banking, payments, wallets, cards, lending, investing, insurance. Apply them on top of the skill; where the two differ, the stricter one applies. Every code here carries this pack's tag (`FIN-`) and is the pack's own check: it adds to the skill's checks and never replaces one. Legal points are risks to confirm, never findings of violation.

## Added checks
| Code | Check | Level |
|---|---|---|
| FIN-PD-01 | No urgency or scarcity on credit, investment or insurance decisions; cooling-off information is shown where it applies. | M |
| FIN-PD-02 | Risk warnings are as prominent as the benefit claimed. | M |
| FIN-PD-03 | Defaults never choose the costlier option (overdraft, add-on insurance, tipping, currency conversion). | M |
| FIN-PD-04 | Gamification of trading or borrowing (streaks, confetti, leaderboards) is treated as a risk to raise. | M |
| FIN-PD-05 | People showing signs of financial difficulty are not targeted with credit offers. | M |

Levels are a starting point: raise to C where the claim is false, the exit is blocked, or the person is in a vulnerable situation.

---

## File: `references/xnm-review-orchestrator.md`

# Review Orchestrator: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
Mobile app · web (public pages, application flows, online banking) · branch or ATM screens where in scope.

## Chains
- Fixing the flow: always run `xnm-abnormal-case-finder` with this pack before the audit; money flows fail in more ways than most.
- Finishing the UI: add `xnm-translation-check` for every market with its own amount format.

## Topics triggered by what the inventory finds
| Seen in the design | Add |
|---|---|
| A payment, transfer or order | `xnm-mobile-app-audit` groups PAY, FEE, DSP · `xnm-cognitive-walkthrough-goms` |
| Onboarding and identity checks | groups KYC, APP · `xnm-usability-test-plan` |
| Credit, BNPL, investing | groups LND, INV, DISC · `xnm-writing-review` for disclosures |
| Sign-in and security settings | group SEC |

## Merge order
Loss of money and fraud first, then regulatory disclosure, then task blockers.

---

## File: `references/xnm-review-publisher.md`

# Review Publisher: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Jira labels: add `compliance` for a finding that touches a disclosure, a fee or authentication, and `fraud` for scam and security findings.
- Stakeholder summary: risks are ordered loss of money and fraud, then regulatory disclosure, then lock-out, then the rest.
- Never put real account numbers, names or balances in a published capture.

---

## File: `references/xnm-rtl-ltr-bidi-review.md`

# RTL / LTR / Bidi Review: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Must not mirror
- Account numbers, IBANs, card numbers, reference codes and amounts: digits stay LTR inside an RTL line.
- Charts with a time axis: confirm the direction with the brand; many keep time left to right.

## Checks
| Code | Addition | Level |
|---|---|---|
| BIDI-04 | Currency symbol or code and the minus sign sit on the correct side of the amount for the locale, and do not jump when digits are LTR | C |
| BIDI-05 | One numeral system for all amounts in a product; never mixed within a statement | M |

---

## File: `references/xnm-spec-traceability.md`

# Spec Traceability: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Trace every disclosure and consent text to the regulation or policy that requires it and to the screen where it appears; a required disclosure with no screen is C.
- TRACE-06: the state list adds pending, failed, returned, reversed, frozen and outcome unknown. A missing money state is C.
- Keep the version of each legal text in the matrix; a design that shows an older version is a finding.

---

## File: `references/xnm-spec-writer.md`

# Spec Writer: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Sections to add for every screen that moves money
- Money states: initiated, pending, completed, failed, returned, reversed; who can see each and for how long.
- Limits and cut-off times; behaviour at the limit.
- Authentication: when step-up is required and what happens when it fails.
- Idempotency: what the user sees when a request is sent twice or the connection drops after sending.
- Fees and exchange rate: where each is shown, how long a quoted rate holds, what happens when it expires.
- Disclosures and consents: the exact text ID, the version, and the evidence stored that the user saw and accepted it.
- Audit: what is logged for a dispute.

## Rules
- Amounts: currency, precision, rounding rule and the display format per locale are written in the spec, never left to the developer.
- A requirement that touches a disclosure, a fee or authentication is marked for compliance review.

---

## File: `references/xnm-translation-check.md`

# Translation Check: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| L10N-05 | Amount format per locale: decimal and thousands separators, currency position, negative sign, lakh/crore grouping for India | C |
| FIN-L10N-12 | Regulated terms (APR, overdraft, deposit protection wording, risk warnings) use the wording the regulator of that market requires, not a free translation | C |
| FIN-L10N-11 | Legal and disclosure strings are translated by or reviewed with legal for each market; a shortened translation is never proposed for them | C |

---

## File: `references/xnm-ui-pixel-qa.md`

# UI Pixel QA: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

| Code | Addition | Level |
|---|---|---|
| FIN-PX-01 | Amounts in a list align on the decimal separator or the right edge | M |
| PX-08 | A long amount, a long currency code or a long payee name is never truncated in a confirmation or a receipt | C |
| FIN-PX-02 | Break test with the largest plausible amounts and negative amounts in every locale format | M |

---

## File: `references/xnm-usability-test-plan.md`

# Usability Test Plan: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

- Use a sandbox with test accounts and fake money. Never ask a participant to sign in to a real account or reveal real balances.
- Recruit across financial confidence and include people with low digital skills and people who have been targeted by a scam.
- Tasks to cover: first payment to a new payee, reading the fees, finding a pending payment, freezing a card, disputing a transaction, recovering access.
- Measures: errors with a money consequence (wrong payee, wrong amount), whether the participant can state the total cost and the arrival time afterwards, whether a scam warning was read.
- Comprehension tests for disclosures: ask the participant to explain the fee, the risk and the right to cancel in their own words.
- Ethics: money and debt are sensitive; allow skipping, and do not record real financial details.

---

## File: `references/xnm-use-case-writer.md`

# Use Case Writer: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Template fields
```
Primary actor: Account holder | Joint holder | Delegate / carer | Business user (maker, approver) | Support agent | System
Secondary actors: payment scheme, card network, identity provider, fraud engine, credit bureau
States allowed: account status (pending verification, active, restricted, frozen, closed) · verification level · limits   ← state how behaviour differs
Money outcome: no movement | pending | moved | reversed
```

## Writing rules
- Every UC that moves money has flows for: insufficient funds, limit exceeded, step-up failed, suspected fraud hold, timeout with unknown outcome, duplicate submission.
- State who bears the loss and what the user can do in each exception flow.

## Review
| Code | Addition | Level |
|---|---|---|
| UC-01 | Account status and verification level missing from the allowed states | C |
| UC-02 | A money-moving UC with no "outcome unknown" flow | C |

---

## File: `references/xnm-ux-metrics-heart.md`

# UX Metrics (HEART): fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## HEART signals
| Dimension | Suggested signals |
|---|---|
| Happiness | CSAT after a payment or a dispute; complaints per 1,000 active users |
| Engagement | Active days; share of payments made in the app |
| Adoption | Share of applicants who pass identity verification; time to first funded account; time to first payment |
| Retention | Still the primary account after 3 and 12 months; dormant accounts |
| Task success | Payment success rate, failed and returned payments, time to add a payee, abandoned applications by step |

## Measures the industry requires
- Payments sent to the wrong payee or duplicated; recalls requested.
- Fraud and scam reports per 1,000 payments; share of scam warnings acted on.
- Disputes opened and time to resolution; support contacts about "where is my money".
- Share of users who can find the fee they paid.
- Outcome measures for vulnerable customers where the regulator expects them.
Financial data is highly sensitive: log events, never amounts with identity, without a lawful basis.

---

## File: `references/xnm-ux-writing.md`

# UX Writer: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the references of every `xnm-ux-writing` skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Channels
Mobile and web as in the general rules. Notifications: never put a full account number, a full card number or a one-time code next to an instruction to share it. Voice and chat: never read out or ask for a full card number or PIN.

## Checks against real conditions
- States of money: initiated is not sent, sent is not received, pending is not completed, authorised is not settled, refunded is not credited.
- Balances: available is not booked; a limit is not a balance.
- Rates and cost: interest rate is not APR; a quote is not a guaranteed rate; "free" must be true for the whole transaction.
- Estimates: arrival times and returns are estimates and say so. Past performance is never worded as a forecast.
- Never write a sentence that could be read as financial advice unless the firm is licensed to give it and has approved it.

## Risk level 1 strings
Besides the general kinds: fees and rates, credit terms, risk warnings, consent and disclosure text, fraud and scam warnings, anything a regulator prescribes word for word. Prescribed wording is never rewritten or shortened; translation of it goes through legal.

## Copy guide additions
- Buttons that move money state the action and the amount: "Send €250", "Pay now · £12.40".
- Errors on payments say whether money has moved: "Payment not sent. No money has left your account."
- Declines give a reason the user can act on without revealing fraud rules.
- Scam warnings are specific and direct: who might be asking, what a real bank never asks.
- Tone for debt, arrears and declined credit: plain, respectful, no blame, with a route to help.
- Amounts follow the locale format and always carry the currency where more than one can appear.

## Vocabulary
| Term | Plain wording |
|---|---|
| APR | The yearly cost of borrowing, including fees |
| Pending | We have the instruction; the money has not moved yet |
| Available balance | What you can spend now |
| Standing order / recurring payment | A payment you set to repeat |
| Chargeback / dispute | Asking for a card payment to be reversed |
| KYC / identity verification | Checking who you are, as the law requires |

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only.

---

## File: `references/xnm-web-audit.md`

# Web Audit: fintech pack

Additions for financial products (retail banking, payments, wallets, cards, lending, investing, insurance). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Scope
Public product and pricing pages, application and onboarding flows, online banking, broker and insurance portals, checkout and payment pages operated by a financial firm.

## Inputs to ask for
Licence and markets; the required disclosures for each product page; which flows are concluded online as distance contracts.

## Checks
| Code | Check | Level |
|---|---|---|
| COM-01 | Representative rates, fees and the total cost of credit appear next to the headline offer, at comparable prominence | C |
| FIN-DISC-01 | Required disclosures (risk warnings, deposit protection, representative example, regulator statement) are present on the page where the decision is made, not only in the footer | C |
| FIN-DISC-02 | Calculators state their assumptions and that the result is an estimate, not an offer | M |
| FIN-APP-01 | An application form saves progress, states how long it takes and which documents are needed before it starts | M |
| FIN-APP-02 | A credit application says whether it leaves a mark on the credit file before the user submits | C |
| FIN-APP-03 | Terms and key information documents can be downloaded and kept before acceptance; acceptance is an explicit act | C |
| FIN-WDR-01 | Where a right of withdrawal applies, an online withdrawal function is easy to find for the whole withdrawal period | C (EU) |
| FIN-SEC-04 | Sign-in, timeout and re-authentication as in the app pack; no sensitive data in URLs | M |
| A11Y-06 | Error messages on financial forms name the field, the rule and an example of a valid value | M |
| FIN-A11Y-11 | Statements, tables of transactions and charts are available in an accessible form (structured table, text alternative, accessible PDF or HTML) | M |
| PERF-02 | Rate tables, calculators and trading widgets stay responsive while data refreshes | M |
| FIN-COOK-01 | The consent banner does not block access to the account area, and analytics do not run on authenticated pages without a lawful basis | M |

## Law and standards by market
`references/law-and-standards.md`: the rows for the target market only.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
