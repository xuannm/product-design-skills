# Web audit: Flowdesk pricing, sign-up, payment, first dashboard

**Don't release yet.** Two problems are critical, and both concern money: the 12% fee is not in the advertised prices, and nothing confirms a payment. The sign-up form comes next, because some people will not be able to complete it.

## Fix in this order

1. **Put the 12% fee in the price on the cards.** If everyone pays it, show the full price:

   | Plan | Shown now | Actually charged, per user per month |
   |---|---|---|
   | Starter | 9 | 10.08 |
   | Team | 29 | 32.48 |
   | Business | 79 | 88.48 |

   If the fee applies only in some cases, say which ones next to each price. Making the small print darker is not enough.
2. **Add a payment confirmation.** Show the plan, number of users, amount charged, next billing date, that a receipt has been emailed, and a button to start.
3. **Repair the sign-up form.** Add visible labels and written error messages, and allow paste in the password field.
4. **Stop the banner rotating.** One static offer is simplest. Otherwise add a visible pause control.
5. **Rename the "Submit" buttons and fill the empty dashboard.** Use "Choose Starter", "Choose Team" and "Choose Business". On the dashboard, say what will appear there and offer one first action.

I would hold the release for 1 to 4. Item 5 is quick to improve with copy alone, so I would include it too.

## Findings

2 Critical, 9 Major. All are based on your written description. "Measured" means calculated from values in it. "Stated" means your file says so directly. "Inferred" is my reading of it.

| # | Level | Where | Problem | Fix | Basis | Rule |
|---|---|---|---|---|---|---|
| 1 | Critical | PRC-010 and PRC-030, all breakpoints | The cards show prices without the 12% fee. Only faint 11 px text mentions it, and the real total first appears at payment, after the visitor has filled in six fields. | Show the full price on the cards and the same total through to payment. | Stated; totals calculated | COM-01, PD-04 |
| 2 | Critical | PRC-030 to PRC-040, all breakpoints | No confirmation is drawn after "Pay". The customer lands on an empty table and may wonder whether the payment worked, or try to pay again. | Add a confirmation screen and email. Also draw the processing and declined-card states, and link the refund terms. | Stated; consequence inferred | COM-04, WFM-06 |
| 3 | Major | PRC-020, all breakpoints | Errors are only a red border, shown after pressing the button. People who cannot see the colour get no signal, and nobody is told what to correct. | Put a message beside the field with the cause and remedy, such as "Enter an email address like name@company.com". Check each field when the visitor leaves it, and keep what was typed. | Stated | A11Y-06, WFM-04 |
| 4 | Major | PRC-020, all breakpoints | Fields have placeholders but no labels, so the question disappears once someone types. | Put a permanent label above each field, linked to it in code. | Stated | WFM-02, A11Y-06 |
| 5 | Major | PRC-020, password | Blocking paste obstructs password managers and forces people to retype. | Allow paste and autofill. Show the password rules before typing, and offer a show/hide control. | Stated | A11Y-07, WFM-03 |
| 6 | Major | PRC-010, banner, all breakpoints | It changes every 4 seconds and cannot be paused. It distracts from comparing plans and may move on before people finish reading. | Use one static offer, or add pause, previous and next controls. | Stated | A11Y-09 (WCAG 2.2.2), WHP-04 |
| 7 | Major | PRC-010, fee text, all breakpoints | #9AA0A6 on white is 2.6:1; the minimum is 4.5:1. This is the text that discloses the extra cost. | If any fee text remains, use the body text colour and size, beside the price. | Measured | A11Y-01 |
| 8 | Major | PRC-010, card buttons, all breakpoints | "Submit" says neither which plan is chosen nor what happens next. Three identical names are also hard to tell apart with a screen reader. | "Choose Team" and so on, then show the chosen plan and total at the top of sign-up. | Stated; consequence inferred | WCT-03, CRO-02 |
| 9 | Major | PRC-040, all breakpoints | A new, paying customer sees column headers and no guidance. | Add one sentence on what the table holds, one main action, and sample data or an import option. | Stated | WST-01, SAAS-ONB-01 |
| 10 | Major | PRC-020, all breakpoints | All six fields are required, including phone, company size and "How did you hear about us". No reason is given for asking for a phone number. | Keep email and password. Ask for company only if billing needs it. Make the rest optional, or ask later. | Stated | WFM-01, CRO-11 |
| 11 | Major | PRC-010, headline, all breakpoints | "Welcome to Flowdesk" does not say what the product does or that this is where you choose a plan. | Use a pattern such as "Plans for [who] to [main benefit]". I need the product's purpose to write the final line. | Stated | WCT-01, CRO-06 |

## What works: keep it

- Body text contrast is 12.6:1, well above the minimum.
- The footer has the company name, registered address and a contact link.
- The page reflows to one column at 390.
- All three prices use the same unit, so they are easy to compare once the fee is included.

## To confirm before release

**With the team**
- Is "Most popular" on Team backed by current sales data? If not, remove it or say who the plan suits, for example "Best for teams of 5 to 20" if that is true.
- Are the banner's three offers real and current?
- Do the designs show a currency, tax treatment, billing period and renewal terms? Your file does not mention them.
- Does the 12% fee apply to every customer and payment method?

**With legal**
- **Price:** a mandatory fee left out of the headline price may be a risk under consumer pricing rules, depending on the market and whether you sell to consumers.
- **Accessibility:** findings 3 to 7 may matter under accessibility law, such as the European Accessibility Act if you sell to consumers in the EU.
- **Personal data:** check whether sign-up needs a privacy notice, especially for the phone number. Your file mentions none.

## Not checked

- **Needs the design files:** visual layout, target sizes, button and border contrast, focus styles, and differences between desktop and mobile.
- **Needs a working build:** keyboard use, screen-reader output, loading speed, reflow at 320 px, zoom to 200%, and card form behaviour.
- **Not described in your file:** navigation, sign-in and password reset, loading and connection errors, plan features, cancellation, and roles or inviting teammates.

**Scope:** web audit plus a check for deceptive pricing patterns, with software-as-a-service checks added because Flowdesk appears to be business software. I also used a few conversion checks, but this was not a full conversion or accessibility review.

**Which markets will you sell in, and does the fee always apply?** Those two answers settle the price wording and what legal needs to check.
