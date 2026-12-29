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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
