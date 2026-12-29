# xnm-fintech-pack

> Fintech industry pack: what banking, payments, cards, lending, investing and insurance add to each general skill. Loaded on top of a general skill when the request says --fintech. Not a skill to run alone.

*How to use this file with any AI assistant: upload or paste it, then say what you want done. The assistant should treat everything below as its working instructions for the task. Where the text refers to a file such as `references/x.md` or `scripts/y.py`, that file is included further down in this document.*

---

# Fintech pack

The general skills of this library are written for any industry. This pack holds what fintech adds to them: financial products (retail banking, payments, wallets, cards, lending, investing, insurance). It is not a skill to run on its own. Scope is global: where law differs by market, the files name the regulators and laws of the US, EU, UK, China, India and the Gulf as starting points.

## How to use it
1. Run the general skill the task calls for.
2. Open the file in this pack named after that skill (table below); if there is none, open `references/domain-brief.md` and apply it on top of the skill: extra inputs to ask for, extra checks and codes, vocabulary, law. Where the skill and the pack differ, the stricter one applies. Codes: a bare skill code in a pack file (`ACT-01`) is that same check in this field's wording, and replaces the skill's wording and level. A code with this pack's tag (`FIN-PAY-01`) is the pack's own check and adds to the skill. Report each problem once. When two packs, or a pack and the skill, describe the same problem under different codes, report it once, cite every code, and keep the strictest level.
3. In the report, state that the fintech pack was applied.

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
Strong authentication and payee-verification rules, disclosure of fees, rates and risk, cooling-off and withdrawal rights, treatment of vulnerable customers, anti-money-laundering identity checks, accessibility law for banking services. All differ by market and are for compliance to confirm.

## Vocabulary
Pending and cleared, available balance, payee, standing order and direct debit, chargeback, representative rate, step-up authentication, identity verification.

## Applying it by type of work
- Research: ask about the last real incident (a failed payment, a suspected fraud), not about attitudes to money.
- Strategy and prioritisation: regulatory and fraud items are fixed constraints; trust is an outcome to measure.
- Design and IA: users look first for balance, recent activity and the way to pay; fees and risk are shown before commitment; every money action states whether it can be reversed.
- Experiments: never test a variant that hides a cost or weakens a warning; compliance signs off variants.

## What a specialist must still check
Compliance review of disclosures and consent, fraud and security review, the regulator's rules for the specific product and market.

## In the report
Say that the fintech pack was applied through its domain brief and that the pack has no checks specific to the skill that was run.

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
Incumbent banks' apps, digital-only banks, wallets and super-apps, payment schemes' own apps, brokers and robo-advisers, lenders and BNPL providers. Take leaders from each target market: payment habits differ sharply (cards and ACH in the US, instant account-to-account and wallets in the EU and UK, UPI in India, QR wallets in China, cash-on-delivery and wallets in the Gulf).

## Sources
Store listings and release notes, help centres, fee schedules and terms, regulator registers, public complaints data where a regulator publishes it, pattern libraries, walkthrough videos. Most flows sit behind sign-up and identity checks: say which screens could not be seen.

## Extra profiling criteria
Onboarding and identity verification (steps, time, documents); authentication and step-up; adding a payee and sending money (steps, checks, warnings); fee and exchange-rate transparency; handling of pending and failed payments; card controls; dispute and fraud reporting; statements and exports; support channels; accessibility.

## Technical constraints
Payment scheme rules and cut-off times; core banking latency; open banking APIs and consent; tokenisation; device binding; fraud scoring; offline behaviour.

## Law and standards by market (starting points; legal to confirm)
- EU: PSD2 and strong customer authentication (SCA) apply today. PSD3 and the Payment Services Regulation were adopted by the European Parliament on 15 December 2026 and apply after a transition of about 21 months from entry into force; check which regime governs the release date. Also: Instant Payments Regulation (payee name check), MiCA for crypto-assets, DORA, the Consumer Credit Directive, the AML package, GDPR, the European Accessibility Act (consumer banking services are in scope), and the online withdrawal function for distance contracts including financial services (Directive (EU) 2023/2673, applying since 19 June 2026).
- UK: FCA Consumer Duty, Payment Services Regulations 2017, APP fraud reimbursement rules, Confirmation of Payee.
- US: Regulation E (electronic transfers and error resolution), Regulation Z / TILA (credit disclosures), UDAAP, GLBA (privacy), ECOA (adverse action notices), state money transmitter rules, ADA for accessibility.
- India: RBI rules on digital lending, tokenisation and additional factor authentication; NPCI rules for UPI; KYC master direction; DPDP Act.
- China: PBOC rules for non-bank payment institutions, real-name requirements, PIPL.
- Gulf: the central bank of each state (for example SAMA, CBUAE) and its open banking and consumer protection frameworks.
- Card data: PCI DSS. Security testing: OWASP MASVS for mobile.

Sources checked December 2026 for the two dated items: https://finreg.aoshearman.com/european-parliament-adopts-payment-services-package · https://www.hoganlovells.com/en/publications/eu-consumer-protection-law-update-new-mandatory-withdrawal-button-what-online-traders-need-to-know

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
| FIN-PAY-02 | The payee's name is checked against the account where the scheme offers it, and a mismatch is explained before the user decides | C |
| FIN-PAY-03 | A scam warning that fits the payment purpose, shown at the moment of risk, not as a generic banner | M |
| FIN-PAY-04 | Whether a payment can be cancelled or recalled is stated before sending; an irreversible payment says so | C |
| FIN-PAY-05 | Scheduled and recurring payments: next date, end date, how to pause or cancel, what happens on insufficient funds | M |
| FIN-PAY-06 | Every transaction has a receipt with a reference that can be shared and used in a dispute | M |
| FIN-PAY-07 | A payment cannot be sent twice by a double tap, a retry after a timeout, or going back to the confirmation screen. When the outcome is not known, the app says so, shows where the status will appear, and tells the user not to repeat the payment meanwhile | C |
| FIN-PAY-08 | An international transfer shows both amounts (sent and received), the exchange rate and how long it is held, every fee including those other banks may take, and the expected arrival; a rate that expires during entry is refreshed in front of the user, not silently | C |
| FIN-PAY-09 | A request for money, a payment link or a QR code shows who is asking and for what before the user pays, and a scanned code never starts a payment without a review step | C |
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
| FIN-INV-01 | Risk warnings and "capital at risk" statements appear at the point of decision, with past performance not presented as a forecast | C |
| FIN-INV-02 | An order shows type, price or limit, fees, and estimated total; a market order states the price can move | C |
| FIN-INV-03 | Transfers of crypto-assets and other payments that cannot be reversed name the network and check the address format, warn that a wrong address cannot be recovered, and show the network fee before sending | C |
| FIN-INS-01 | Insurance: before purchase, a summary states what is covered, the main exclusions, the excess, the period and how to claim; cover that starts later or needs a waiting period says so | C |
| FIN-INS-02 | A claim states what evidence is needed before starting, can be saved and resumed, shows its status and the expected time, and a refusal gives the reason and the route to challenge it | M |
| FIN-SEC-01 | Session timeout with a warning; re-authentication keeps the user's place and unsent input | M |
| FIN-SEC-02 | A list of signed-in devices with remote sign-out; alerts for a new device and a changed contact detail | M |
| FIN-SEC-03 | Sensitive screens hide content in the app switcher and screenshots where the platform allows | m |
| FIN-OB-01 | Linking an account or sharing data with another provider states who receives it, which accounts and data, for how long, and how to stop; active connections are listed in one place with their expiry and a revoke action | C |
| FIN-JNT-01 | Shared and business accounts show who can see and do what; a payment that needs a second approver shows its state to both people, with limits per role, and the activity list names who acted | M |
| FIN-CLS-01 | Closing an account states what happens to the balance, pending items, scheduled payments and statements, offers a data and statement export first, and confirms the closure in writing | M |
| FIN-VUL-01 | There are findable routes for acting for someone else (power of attorney, bereavement) and for telling the firm about a circumstance that affects how it should communicate; they do not require signing in as the other person | M |
| FIN-DSP-01 | Reporting fraud or disputing a transaction starts from the transaction itself and states the next steps and time frames | C |
| FIN-FEE-01 | No fee, margin or exchange-rate mark-up appears for the first time after the user has committed | C |
| NOTIF-02 | Transaction and security alerts cannot be switched off together with marketing | C |
| FIN-NOTIF-01 | The text of a push notification never shows a full account number, a balance or a one-time code on the lock screen | C |
| PLAT-05 | Authentication never relies on memorising or transcribing a code from another device with no alternative | M |

## Dark patterns to flag
Pre-ticked add-ons (insurance, overdraft), urgency around credit offers, a cancel route that is harder than the sign-up, fees shown only in a tooltip.

## Law and standards by market (starting points; legal to confirm)
- EU: PSD2 and strong customer authentication (SCA) apply today. PSD3 and the Payment Services Regulation were adopted by the European Parliament on 15 December 2026 and apply after a transition of about 21 months from entry into force; check which regime governs the release date. Also: Instant Payments Regulation (payee name check), MiCA for crypto-assets, DORA, the Consumer Credit Directive, the AML package, GDPR, the European Accessibility Act (consumer banking services are in scope), and the online withdrawal function for distance contracts including financial services (Directive (EU) 2023/2673, applying since 19 June 2026).
- UK: FCA Consumer Duty, Payment Services Regulations 2017, APP fraud reimbursement rules, Confirmation of Payee.
- US: Regulation E (electronic transfers and error resolution), Regulation Z / TILA (credit disclosures), UDAAP, GLBA (privacy), ECOA (adverse action notices), state money transmitter rules, ADA for accessibility.
- India: RBI rules on digital lending, tokenisation and additional factor authentication; NPCI rules for UPI; KYC master direction; DPDP Act.
- China: PBOC rules for non-bank payment institutions, real-name requirements, PIPL.
- Gulf: the central bank of each state (for example SAMA, CBUAE) and its open banking and consumer protection frameworks.
- Card data: PCI DSS. Security testing: OWASP MASVS for mobile.

Sources checked December 2026 for the two dated items: https://finreg.aoshearman.com/european-parliament-adopts-payment-services-package · https://www.hoganlovells.com/en/publications/eu-consumer-protection-law-update-new-mandatory-withdrawal-button-what-online-traders-need-to-know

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

## Law and standards by market (starting points; legal to confirm)
- EU: PSD2 and strong customer authentication (SCA) apply today. PSD3 and the Payment Services Regulation were adopted by the European Parliament on 15 December 2026 and apply after a transition of about 21 months from entry into force; check which regime governs the release date. Also: Instant Payments Regulation (payee name check), MiCA for crypto-assets, DORA, the Consumer Credit Directive, the AML package, GDPR, the European Accessibility Act (consumer banking services are in scope), and the online withdrawal function for distance contracts including financial services (Directive (EU) 2023/2673, applying since 19 June 2026).
- UK: FCA Consumer Duty, Payment Services Regulations 2017, APP fraud reimbursement rules, Confirmation of Payee.
- US: Regulation E (electronic transfers and error resolution), Regulation Z / TILA (credit disclosures), UDAAP, GLBA (privacy), ECOA (adverse action notices), state money transmitter rules, ADA for accessibility.
- India: RBI rules on digital lending, tokenisation and additional factor authentication; NPCI rules for UPI; KYC master direction; DPDP Act.
- China: PBOC rules for non-bank payment institutions, real-name requirements, PIPL.
- Gulf: the central bank of each state (for example SAMA, CBUAE) and its open banking and consumer protection frameworks.
- Card data: PCI DSS. Security testing: OWASP MASVS for mobile.

Sources checked December 2026 for the two dated items: https://finreg.aoshearman.com/european-parliament-adopts-payment-services-package · https://www.hoganlovells.com/en/publications/eu-consumer-protection-law-update-new-mandatory-withdrawal-button-what-online-traders-need-to-know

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

## Law and standards by market (starting points; legal to confirm)
- EU: PSD2 and strong customer authentication (SCA) apply today. PSD3 and the Payment Services Regulation were adopted by the European Parliament on 15 December 2026 and apply after a transition of about 21 months from entry into force; check which regime governs the release date. Also: Instant Payments Regulation (payee name check), MiCA for crypto-assets, DORA, the Consumer Credit Directive, the AML package, GDPR, the European Accessibility Act (consumer banking services are in scope), and the online withdrawal function for distance contracts including financial services (Directive (EU) 2023/2673, applying since 19 June 2026).
- UK: FCA Consumer Duty, Payment Services Regulations 2017, APP fraud reimbursement rules, Confirmation of Payee.
- US: Regulation E (electronic transfers and error resolution), Regulation Z / TILA (credit disclosures), UDAAP, GLBA (privacy), ECOA (adverse action notices), state money transmitter rules, ADA for accessibility.
- India: RBI rules on digital lending, tokenisation and additional factor authentication; NPCI rules for UPI; KYC master direction; DPDP Act.
- China: PBOC rules for non-bank payment institutions, real-name requirements, PIPL.
- Gulf: the central bank of each state (for example SAMA, CBUAE) and its open banking and consumer protection frameworks.
- Card data: PCI DSS. Security testing: OWASP MASVS for mobile.

Sources checked December 2026 for the two dated items: https://finreg.aoshearman.com/european-parliament-adopts-payment-services-package · https://www.hoganlovells.com/en/publications/eu-consumer-protection-law-update-new-mandatory-withdrawal-button-what-online-traders-need-to-know

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
