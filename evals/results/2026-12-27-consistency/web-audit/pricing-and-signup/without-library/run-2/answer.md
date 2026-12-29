# Release audit: pricing, sign-up, payment, first dashboard

**Don't release yet. Fix the platform fee first:** the advertised prices are 12% lower than what people pay, and the only warning is 11 px pale grey text. After that, fix the sign-up form and add a payment confirmation.

I worked from the written description, not from rendered screens or code. "Not checked" at the end lists what that leaves open.

## Fix before release, in this order

### 1. The real price is hidden until payment (PRC-010, PRC-030)
The cards show a price nobody can pay:

| Plan | Shown | Charged with 12% fee |
|---|---|---|
| Starter | 9 | 10.08 |
| Team | 29 | 32.48 |
| Business | 79 | 88.48 |

*(per user per month, before any tax)*

The disclosure has a contrast of about 2.6:1. WCAG 2.2 AA requires 4.5:1 for text this size (1.4.3). The fee amount first appears next to the "Pay" button, after the person has filled in the whole sign-up form.

**Fix:** put the full price on the cards, for example "32.48 per user per month, including platform fee". Best of all, fold the fee into the plan price. Making the grey text darker is not enough. Also add the currency and say whether tax is included.

**Legal check:** mandatory fees added late ("drip pricing") are restricted in several markets, especially for sales to consumers. Ask counsel about the markets you sell in.

### 2. Sign-up is hard to complete and fails accessibility (PRC-020)
- **No labels.** Placeholders disappear on typing, so people cannot check what a field was for. Add a visible label above each field, linked to it in code (WCAG 3.3.2, 1.3.1).
- **Errors are only a red border.** This does not say what is wrong, and some people won't see the colour (3.3.1, 1.4.1). Add a message under the field, such as "Enter an email address like name@company.com". Keep what was typed and move focus to the first error.
- **Password blocks paste.** This obstructs password managers and pushes people to weaker passwords. Allow paste, and show the password rules before submission. If the login screen does the same, check it against 3.3.8.

### 3. Nothing confirms the payment (PRC-030 → PRC-040)
After "Pay", people land on an empty table. They cannot tell whether the payment worked, so they may pay again or contact support.

**Fix:** add a confirmation with the plan, number of users, amount charged, next billing date and where the receipt was sent. A clear success message at the top of the dashboard could also do this. Draw the processing, declined and double-click states too.

Before "Pay", show the plan, number of users, plan price, fee, total, renewal terms and how to cancel, with a way to go back and edit. Name the amount in the button, for example "Pay 32.48".

### 4. The banner cannot be paused (PRC-010)
It changes every 4 seconds with no control, which fails WCAG 2.2.2 (level A) if it starts automatically and keeps rotating beside other content. It also competes with the plan choice.

**Fix:** show one static offer. This is less work than building an accessible carousel.

## Fix next

5. **Plan buttons say "Submit" (PRC-010).** Nothing is being submitted, and all three sound the same. Use "Choose Starter", "Choose Team" and "Choose Business".
6. **The dashboard is empty (PRC-040).** Say what will appear there and offer one first action, such as "Create your first [item]". I don't know your main object, so the noun is yours to fill in.
7. **Six required fields (PRC-020).** Keep email and password. Move company size and "How did you hear about us" to after sign-up, or make them optional. Drop phone unless you can state why you need it.
8. **The headline says nothing about the product (PRC-010).** "Welcome to Flowdesk" does not help anyone choose. State what it does and for whom.
9. **"Most popular" needs evidence (PRC-010).** Keep it only if sales data supports it.

## Already fine
- Body text contrast of 12.6:1 is well above the minimum.
- The footer has the company name, address and contact link.
- The layout reflows to one column at 390 px. WCAG 1.4.10 is tested at 320 px, so check that width as well.

## Not checked
- Keyboard use, focus visibility, screen reader output, target sizes and zoom: these need the built pages.
- Colours other than the two contrast values above.
- What each plan includes. The description gives only names and prices; if the cards show no features or limits, treat that as a release blocker too.
- Login, password reset, emails, cancellation and refunds.

## Questions for you
1. **Where does the buyer set the number of users?** Prices are per user, but no screen described asks for it. If the step is missing, the total cannot be right for teams, and this joins item 1 as a blocker.
2. **Can the fee be folded into the plan price?** If finance needs it itemised, show the full price on the card and the breakdown at payment.
3. **Which countries do you sell to, and do you sell to consumers or only businesses?** This decides which pricing, tax and checkout rules apply.

If you only have time for one change today, put the full price on the cards.
