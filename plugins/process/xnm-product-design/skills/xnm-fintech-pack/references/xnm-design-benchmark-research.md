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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
