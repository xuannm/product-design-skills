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
