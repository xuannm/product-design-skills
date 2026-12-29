# Pricing and sign-up audit

**Verdict: not ready to release.** Fix the price display first. The real price is 12% higher than the plan cards say, and the only warning is a line most people will miss. After that, fix the payment step, then the sign-up form, then the banner.

I worked from the written description, not from rendered screens or code. Legal points are flags for your counsel, not legal advice.

## Fix before release, in this order

### 1. Show the real price on the plan cards (PRC-010, PRC-030)
The cards show 9, 29 and 79. A mandatory 12% fee is mentioned only in 11 px grey text, and the total first appears at payment. That text has a contrast of about 2.6:1, and WCAG AA requires 4.5:1.

This misleads buyers at the point where they compare plans, and it is likely to cost you trust and completed payments. Leaving a mandatory fee out of the headline price is also restricted in consumer sales in several markets, including the EU and UK.

**Fix:** put the fee in the card price.

| Plan | Shown now | Actually charged, per user per month |
|---|---|---|
| Starter | 9 | 10.08 |
| Team | 29 | 32.48 |
| Business | 79 | 88.48 |

- Better still, drop the separate fee and set round all-in prices.
- Add the currency, and say whether tax is included. Neither is in the description.
- Darkening the grey text alone does not solve this.

### 2. Make the payment step clear (PRC-030)
"Pay" does not say how much or for what. Prices are per user, but no screen asks for or shows the number of users, so it is unclear how the total is worked out.

**Fix:**
- Show a summary above the button: plan, users × price, fee and tax if separate, total, billing period, renewal date and how to cancel.
- Put the amount in the button: "Pay €97.44 per month" (example: Team, 3 users, fee included, assuming euros and no added tax).
- If you sell to consumers in the EU, the button must make the obligation to pay explicit. Have the wording checked.

### 3. Add a payment confirmation and failure states (PRC-030 to PRC-040)
After paying, people land on an empty table. Nothing tells them the payment worked, so some may pay again or contact support.

**Fix:**
- Show a confirmation with plan, amount, next billing date and where the receipt was sent. This can be a screen or a clear message at the top of the dashboard.
- Design the processing, declined card and bank verification states. Prevent double submission, and keep safe-to-retain entries after a failure.

### 4. Repair the sign-up form (PRC-020)

| Problem | Why it matters | Fix |
|---|---|---|
| Placeholders are the only labels | The prompt disappears on typing, so people cannot check their entries. Likely fails WCAG 3.3.2 (A). | Permanent visible labels, linked to the fields in code |
| Errors are only a red border | It does not say what is wrong, and colour alone excludes some users. Fails WCAG 3.3.1 and 1.4.1 (both A). | A text message by each field, linked in code; move focus to the first error or an error summary |
| Password blocks paste | Can obstruct password managers and encourages weaker passwords | Allow paste and autofill; add show/hide; state the rules before submission |
| All six fields are required | Phone, company size and "How did you hear about us" do not appear necessary to open an account | Keep email and password; ask for the rest later or mark it optional |

Example error: "Enter an email address in the format name@example.com."

If the same paste block is on the **login** page, check it against WCAG 3.3.8 (AA) too.

### 5. Stop the rotating banner (PRC-010)
It changes every 4 seconds with no way to pause, which fails WCAG 2.2.2 (A). It also pulls attention from the plan comparison and may move on before people finish reading.

**Fix:** show one static offer. If you must keep three, let people move through them manually.

## Fix next

6. **Card buttons (PRC-010).** Three identical "Submit" buttons do not say what happens. Use "Choose Starter", "Choose Team" and "Choose Business". This is a quick text change, so include it in the release if you can.
7. **Empty dashboard (PRC-040).** Explain what will appear in the table and offer one first action, such as "Create your first [item]".
8. **Headline (PRC-010).** "Welcome to Flowdesk" does not help anyone choose. Say what the product does and for whom.
9. **"Most popular" badge (PRC-010).** Keep it only if sales data supports it. Otherwise remove it, or use "Recommended for…" with a real reason.
10. **Plan continuity (PRC-020).** The description shows no reminder of the chosen plan during sign-up. Add the plan, its price and a "Change" link.

## Already working
- Body text contrast of 12.6:1 is well above the 4.5:1 minimum.
- The page reflows to one column at 390 px.
- The footer has the company name, registered address and a contact link.

## Not checked
- Keyboard use, focus visibility, screen reader output and 200% zoom
- Reflow at 320 px, which is the width WCAG 1.4.10 uses
- Contrast of placeholders, buttons, borders and the badge
- Labels and errors on the card form
- What each plan includes; no features are listed in the description
- Links to terms, privacy and cancellation information

## Questions that could change the fixes
1. Do you sell to consumers, businesses or both, and in which countries? This decides which pricing and button rules apply.
2. Can the 12% fee ever be avoided? If not, it belongs in the headline price.
3. Where do people set the number of users?
4. Is there a free trial, or are people charged immediately?

**If you only have time for one change today:** put the full price on the cards. I would still hold the release until items 1 to 5 are done.
