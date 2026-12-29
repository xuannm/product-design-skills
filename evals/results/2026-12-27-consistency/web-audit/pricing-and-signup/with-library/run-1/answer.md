# Web audit: pricing, sign-up, payment, first dashboard visit

**Do not release yet.** Two problems are critical: the 12% platform fee only becomes a real number at payment, and nothing confirms a payment once it is made. The sign-up form should be fixed in the same round, because everyone who buys has to get through it.

**Summary:** 2 Critical · 9 Major · 1 Minor

I worked from your written description, not from the design file or a live page. Problems with "not drawn" may exist in a frame I haven't seen.

## Fix in this order

1. **Show the full price on the plan cards (PRC-010).** Best option: build the fee into the price. Otherwise, show the total on each card in normal text.

   | Plan | Card shows | Customer pays, per user per month |
   |---|---|---|
   | Starter | 9 | 10.08 |
   | Team | 29 | 32.48 |
   | Business | 79 | 88.48 |

2. **Design what happens after "Pay" (PRC-030).** Confirm the payment, plan, amount, next charge and receipt. This can be a panel at the top of the dashboard, so it need not be a new screen. Draw the declined-card and processing states too.
3. **Repair the sign-up form (PRC-020).** Add visible labels and written error messages, allow paste in the password field, and cut the fields that aren't needed. Allowing paste is probably the quickest fix on this list.
4. **Give the first dashboard visit a starting point (PRC-040).** Say what will appear in the table and offer one action to begin.
5. **Fix the pricing page controls (PRC-010).** Rename the "Submit" buttons, and stop the banner rotating or add a pause control.

The headline (#11) and the "Pay" label (#12) are text changes. Include them if you are editing those screens anyway.

## Findings

The file doesn't separate desktop from mobile for these points, so treat each as applying to both 1440 and 390 until checked. "Measured" means calculated from values in the file. "Stated" means the file says so directly. "Inferred" means my judgement from what it says.

| # | Code | Level | Where | Problem | Evidence | Proposed fix | Confidence |
|---|---|---|---|---|---|---|---|
| 1 | COM-01, PD-04, WTR-02 | Critical | PRC-010 to PRC-030, price | People choose a plan on one price and meet a higher one at the last step. The fee is mentioned earlier, but only in small print and never as an amount. | "Prices exclude a 12 % platform fee, added at payment"; total "first visible here" on PRC-030 | Include the fee in the price, or show the total on each card. Repeat the same total through to payment. | Stated |
| 2 | COM-04, WFM-06 | Critical | PRC-030, after "Pay" | A customer who has just paid gets no sign that it worked. They may pay again or contact support. | "No confirmation screen is drawn"; note says "goes to dashboard" | Confirm the amount, plan, next charge date, reference and receipt email, with a link to billing. | Stated; effect inferred |
| 3 | A11Y-06, WFM-02 | Major | PRC-020, all six fields | Placeholder text disappears on typing, so people cannot check what a field was for. | "placeholder text only, no labels" | Put a permanent label above each field. | Stated |
| 4 | A11Y-06, WFM-04 | Major | PRC-020, errors | A red border doesn't say what is wrong or how to fix it, and people who can't distinguish the colour may miss it. | "red border only, after pressing the button" | Add a message beside the field, such as "Enter an email address like name@company.com". Check each field when the person leaves it, and keep what they typed. | Stated |
| 5 | A11Y-07, WFM-03 | Major | PRC-020, password | Blocking paste gets in the way of password managers and forces people to type long passwords. | "blocks paste" | Allow paste and autofill. Add a show-password control. | Stated |
| 6 | WFM-01 | Major | PRC-020, Phone, Company size, How did you hear about us | Three required fields have no obvious role in creating an account. | "All required" | Remove them, make them optional, or ask after sign-up. If phone is needed, say why. | Inferred |
| 7 | A11Y-01 | Major | PRC-010, fee note | The note explaining the extra cost is the hardest text on the page to read. | 11 px, #9AA0A6 on white = 2.64:1; needs 4.5:1 | Use the body text colour and size. If fix 1 removes the note, this closes too. | Measured |
| 8 | A11Y-09, WHP-04 | Major | PRC-010, banner | Offers change before some people finish reading, and the movement distracts from comparing plans. | Changes every 4 seconds; "no pause control" | Show one static offer. If it must rotate, add pause, previous and next. | Stated |
| 9 | WCT-03, WNV-05 | Major | PRC-010, card buttons | "Submit" doesn't say what happens next, and it is the same on all three plans. | Buttons: "Submit" | "Choose Starter", "Choose Team", "Choose Business". | Stated |
| 10 | WST-01, SAAS-ONB-01 | Major | PRC-040, table | A new customer's first view after paying is column headers with no explanation. | "empty table with column headers and no text" | One line on what belongs here, one main action, and sample data or an import if useful. | Stated |
| 11 | WCT-01 | Major | PRC-010, headline | "Welcome to Flowdesk" doesn't tell a first-time visitor what the product does. | Headline text | Name the product's purpose and audience. I can't write the final line without knowing what Flowdesk does. | Inferred |
| 12 | WCT-03 | Minor | PRC-030, button | "Pay" doesn't repeat the amount at the moment of commitment. | Button: "Pay" | "Pay 32.48", with the currency and the actual total. | Inferred |

## Already working

- The footer names the company and gives a registered address and contact link.
- Body text contrast is reported as 12.6:1, well above the 4.5:1 minimum. I couldn't recalculate it without the colours.
- The page has a one-column layout at 390.

## Questions that could change the result

1. **Where does the customer choose the number of users?** Prices are per user, but no step mentions quantity. If there is none, this is another release blocker: ten Team users would cost 324.80 a month with the fee, not 32.48.
2. **Can the 12% fee be avoided?** If every customer pays it, it belongs in the price.
3. **Which currency is used, is tax included, and is billing monthly or yearly?** None of these is stated.
4. **What backs up "Most popular"?** Keep the badge if sales data supports it; otherwise remove it or use "Recommended for teams" with a reason.
5. **Where are the renewal, cancellation and refund terms, and the privacy information?** They should be visible before people pay or hand over their data.

**For legal to confirm:** the late fee total, the wording of the "Pay" button, and the renewal terms may carry consumer-law or subscription-law risk, depending on the market and whether you sell to consumers. Accessibility law may also apply to sign-up and payment.

## Not checked

- **Needs the design file:** touch target sizes, focus styles, button and error contrast, tablet layout, main navigation, and the payment form's labels and errors.
- **Needs a working page:** keyboard and screen reader use, 200% zoom, layout at 320 px, loading speed.

**Basis:** the `web-audit` checklist with the SaaS pack, plus the hidden-cost and popularity-claim checks from `persuasive-design-review`. The legal and privacy packs were not applied.
