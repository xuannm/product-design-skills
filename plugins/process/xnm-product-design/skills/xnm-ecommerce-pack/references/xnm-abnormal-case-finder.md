# Abnormal Case Finder: e-commerce pack

Additions for e-commerce products (online shops, marketplaces, grocery and quick commerce, subscriptions). Apply them on top of the skill; where the two differ, the stricter one applies. Codes not in the skill's own table are defined here. Laws and standards are starting points for searching and risks for legal to confirm, never findings of violation.

## Situation dimensions: e-commerce values
| Dimension | Examples of abnormal values |
|---|---|
| V1 Product state | Out of stock between cart and payment; last item bought by someone else; pre-order; item discontinued; seller suspended |
| V3 Connectivity | Connection drops during payment; return from the bank's 3-D Secure page fails; carrier tracking unavailable |
| V5 User / profile | Guest then signs in with a cart on both; two people share an account; a business buyer needing an invoice; a minor buying an age-restricted item |
| V6 Data | No image; very long title; price 0; price with many digits; 50 variants; quantity above stock; an address with no postcode; a PO box |
| V7 Time | Sale ends during checkout; coupon expired; delivery slot taken; cut-off for same-day delivery passed; return window ended yesterday |
| V8 Concurrency | Double tap on "Place order"; same cart edited on two devices; stock reserved by another checkout |
| V10 Language & region | Delivery to a country not served; currency switch mid-session; duties due on delivery; a restricted product for the destination |
| V13 Safety & security | Suspected fraudulent order; account takeover with saved cards; repeated failed payments |
| V14 Order and money | Partial shipment; split payment; partial refund; refund to an expired card; gift card plus card; return of a discounted bundle; delivery failed, parcel lost or damaged |

## Hard cases
Walk these through when the product has the function. Write what buyer, seller, carrier and support each see at that minute.

| Case | Why it is hard | What the design must answer |
|---|---|---|
| Money taken, no order | Bank and shop disagree; the buyer orders again | Does the order exist, where will the answer appear and by when, when does the money come back |
| Price or stock changes between basket and payment | The buyer decided on another sum | What changed, a new consent, never a silent change in either direction |
| Part of an order goes back | Coupon, "3 for 2", free delivery from a sum | The refund before sending, line by line, and why it is less than the price |
| One basket, three sellers | Three deliveries, three return rules, one payment | Who sends what and when, which rules apply to which line, whom to ask |
| Duty asked for at the door | The buyer believes the shop has cheated or that it is a fraud | What was said before payment, how to tell a real request from a false one, what a refusal costs |
| A trial turns into a subscription | The person forgot, or cancelled in the wrong place (app store or shop) | The reminder in time, where this contract is held, confirmation of the end |
| Age check fails at the door | The buyer is away, somebody else opens | What happens to goods, costs and a second try |
| "Delivered", but nothing is there | The photo shows another door; carrier and shop point at each other | One place to report it, who acts next, by which date |
| A gift is returned | The receiver has no account and must not see the price; the giver should not be told | Return without the buyer's account, credit instead of the card |
| Refund and dispute at the bank run together | The money comes twice or not at all | Which one counts and what the buyer has to do |
| The seller vanishes or is suspended | Open orders, returns, guarantees | What the marketplace takes over, until when |
| Order by an assistant or an automatic reorder | Nobody looked at the price or the variant | Limits set beforehand, confirmation, a way back |

## Pairs that are often forgotten
Order and change of the order · add a coupon and remove it · subscribe, pause, end · save a card and delete it · write a review and correct it · restock alert and its end · deliver and collect a return · guest order and later account.

---

© 2026 xuannm. Product Design Skills. License CC BY-ND 4.0. Origin ID: udt-d82cbdd0c0c5
