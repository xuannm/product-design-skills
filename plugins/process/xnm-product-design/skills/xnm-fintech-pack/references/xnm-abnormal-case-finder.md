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

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
