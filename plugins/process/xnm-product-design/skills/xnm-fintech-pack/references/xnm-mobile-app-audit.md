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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
