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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
