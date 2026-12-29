# Pre-release audit: pricing, sign-up, payment, first visit

**Verdict: not ready to release.** Fix the hidden 12 % fee first. The advertised prices are not the prices people pay, and the only notice is the least readable text on the page. Then fix the sign-up form, which some people will not be able to complete.

I reviewed the written description, not the live pages or code. Items marked *check* need confirming there.

## Fix first, in this order

### Blockers: fix before release

**1. The real price first appears at payment (PRC-010, PRC-030)**

The cards leave out a mandatory 12 % fee. The note about it is 11 px grey (#9AA0A6 on white), with a contrast of 2.64:1; WCAG AA needs 4.5:1. The total first appears after people have filled in six fields.

| Plan | Card shows | Actually pays, per user per month |
|---|---|---|
| Starter | 9 | 10.08 |
| Team | 29 | 32.48 |
| Business | 79 | 88.48 |

- **Fix:** put the full price on the cards, or drop the fee and set the prices you want. Making the grey note darker is not enough.
- At payment, itemise plan × users, fee, tax and total.
- **Ask legal before release.** Leaving a mandatory fee out of the advertised price can breach consumer pricing rules in some markets, including the EU and UK. How far this applies depends on where you sell and whether you sell to consumers or only to businesses.

**2. Sign-up errors do not say what is wrong (PRC-020)**

A red border alone is invisible to some users and explains nothing to anyone. This fails WCAG 1.4.1 (use of colour) and 3.3.1 (error identification), both Level A.

- **Fix:** add a text message beside each field, such as "Enter an email address, like name@company.com". Link it to the field in code, keep what the user typed, and move focus to the first error.

**3. Sign-up fields have no labels (PRC-020)**

The placeholder disappears as soon as someone types, so they cannot check what a field was for. This is a likely failure of WCAG 3.3.2 (labels or instructions, Level A).

- **Fix:** put a permanent label above every field and connect it in code. Show the password rules before submission.

**4. The commitment and outcome of paying are unclear (PRC-030)**

"Pay" gives no amount, and no confirmation is drawn. People may wonder whether the payment worked, and some may try again.

- **Fix:** use a button such as "Pay 32.48 per month", with the currency and the calculated total. State the renewal date and how to cancel beside it.
- After payment, show the plan, amount, next charge date and where the receipt went. This can be a clear message at the top of the dashboard; it does not need its own page.
- Design the processing, declined-card and bank-verification states. Prevent double charging in the backend as well as the button.

**5. The banner cannot be paused (PRC-010)**

It changes every 4 seconds beside other content, which fails WCAG 2.2.2 (pause, stop, hide, Level A).

- **Fix:** replace it with one static offer. This is simpler than adding controls and stops it competing with the plans.

### Fix next: ideally in the same release

**6. The password field blocks paste (PRC-020).** This gets in the way of password managers and encourages weaker passwords. Allow paste and add a "Show password" control. It is a very small change, so do it alongside items 2 and 3. If login does the same, *check* it against WCAG 3.3.8.

**7. Sign-up asks for too much (PRC-020).** Keep email and password. Remove phone, company size and "How did you hear about us", or ask later as optional questions. Keep company only if account setup or invoicing needs it.

**8. All plan buttons say "Submit" (PRC-010).** Use "Choose Starter", "Choose Team" and "Choose Business". Carry the choice through sign-up and show it at payment, with a way to change it.

**9. The first dashboard is a dead end (PRC-040).** Say what will appear there and offer one main action, such as "Create your first [item]". I don't know what the table holds, so the wording needs your input.

### Polish

**10. The headline says nothing about the product (PRC-010).** Replace "Welcome to Flowdesk" with what it does and for whom, or simply "Choose your plan".

**11. "Most popular" needs evidence (PRC-010).** Keep it only if sales data supports it. Otherwise use "Recommended for…" with a reason.

## What already works

- Body text contrast is strong at 12.6:1.
- The page reflows to one column at 390 px. Also *check* 320 px, the width WCAG 1.4.10 uses.
- The footer gives the company name, address and a contact link.

## Questions that could change the design

1. What is the platform fee for, and can it be folded into the price?
2. Which countries do you sell to, and are any customers consumers?
3. Which currency applies, and is tax included? Neither is stated.
4. Where does the buyer choose the number of users? The price is per user, but no screen shows this.
5. Is there a free trial, and how do renewal and cancellation work?

## Not checked

Keyboard use, focus visibility, screen-reader output, touch target size, plan feature comparison, card-form labels and errors, and page speed. The description does not cover them. Before release, complete the whole flow once by keyboard, once with a screen reader and once on a phone, including a declined card.

**If you only have time for a little:** fix items 1 to 5 and allow paste. Hold the release if item 1 is still open.
