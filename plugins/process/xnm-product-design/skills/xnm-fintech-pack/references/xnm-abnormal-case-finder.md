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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
